"""Robustness checks: synthetic -> real gap, input perturbations and subgroups, in one table.

Steps (each one a subcommand; run from the repo root):

    baselines (CPU)  train a baseline once (same config and seed as its saved run) and predict every
                     evaluation set in its original form and in every perturbed form
                     (src/evaluation/perturb.py must have written data/processed/robustness/ first):
        python -m src.evaluation.robustness baselines --model tfidf --config configs/baselines.yaml --name v1_tfidf

    deberta (GPU)    load the saved weights of each DeBERTa run and predict the perturbed sets
                     (inference only, no training). Used by notebooks/10_deberta_robustness.ipynb on Kaggle:
        python -m src.evaluation.robustness deberta --runs deberta_v1_lr2e5_s42 --weights-root /kaggle/input

    table (CPU)      read every predictions CSV and write the tables:
        python -m src.evaluation.robustness table

    examples (CPU)   list chats whose label changes under a perturbation, to pick the 2 examples of the write-up:
        python -m src.evaluation.robustness examples

Run names: <run>_<variant>_<set>, e.g. v1_tfidf_typo20_real_test, deberta_v1_lr2e5_s42_noev_val,
llama_zs_v2_slang_real_test. The original input keeps the usual name <run>_<set>.
Which variant is applied to which set (a variant that cannot change a set is skipped):
    noev    val only (xgen_val and real_test have no [EVENT] lines)
    noscam  real_test only (the question is whether the real chats are caught because they say "scam")
    typo10, typo20, slang   val, xgen_val, real_test

Outputs of `table` (results/experiment_logs/robustness/):
    robustness_main.md / .csv          one row per model: synthetic val, val without [EVENT], other generators,
                                       real scams (F1 between types, warned, right type, alert time), false alarms
    robustness_perturb.md / .csv       every model x set x variant, with the change from the original input
    robustness_subgroups.md / .csv     generator of the val chat, length band, "scam" in the real chat, platform,
                                       generator of the xgen_val chat
The test split is never read (the final run is a separate task).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import time
from pathlib import Path

import numpy as np
import pandas as pd

from src.data.events import is_event_line
from src.evaluation.evaluate import LABELS, evaluate, save_metrics
from src.evaluation.perturb import SCAM_WORD, VARIANTS

PREDS = Path("results/predictions")
METRICS = Path("results/metrics")
LOGS = Path("results/experiment_logs/robustness")
SPLITS = Path("data/processed/splits")
ROB = Path("data/processed/robustness")
REAL_SAMPLES = Path("data/samples/real_test")
CONFIG_DIR = Path("configs/deberta_v1")
SETS = ["val", "xgen_val", "real_test"]
APPLY = {"noev": ["val"], "typo10": SETS, "typo20": SETS, "slang": SETS, "noscam": ["real_test"]}
COLS = ["chat_id", "k", "y_true", "y_pred", "hook_msg", "source"]
BANDS = [(1, 5, "1-5"), (6, 20, "6-20"), (21, 10**6, "21+")]
GENERATOR = {"s42": "v8 (batch 1)", "s43": "v9 30-60-10 (gate_v9)", "s44": "v9 45-40-15 (batches 2-3)"}

# label, runs (several = seeds), and for Llama the run of the v1.0 val (the first val run had batch 1 only)
MODELS = [
    {"label": "Keyword rules", "runs": ["v1_rules"]},
    {"label": "TF-IDF + LR", "runs": ["v1_tfidf"]},
    {"label": "SBERT + LR", "runs": ["v1_sbert"]},
    {"label": "DeBERTa-v3-base chat + events (lr 2e-5, 3 seeds)",
     "runs": ["deberta_v1_lr2e5_s42", "deberta_v1_lr2e5_s43", "deberta_v1_lr2e5_s44"]},
    # the model that continues: trained and evaluated without [EVENT] lines, so its saved val run is already "noev"
    {"label": "DeBERTa-v3-base chat only, chosen (lr 2e-5, 3 seeds)", "chat_only": True,
     "runs": ["deberta_v1_lr2e5_noev_s42", "deberta_v1_lr2e5_noev_s43", "deberta_v1_lr2e5_noev_s44"]},
    {"label": "Llama-3.1-8B zero-shot v2", "runs": ["llama_zs_v2"], "val_run": "llama_zs_v2_v1"},
    {"label": "Llama-3.1-8B few-shot v2 (2 per class)", "runs": ["llama_fs2_v2"], "val_run": "llama_fs2_v2_v1"},
]


def variant_sets(variant: str) -> list[str]:
    return APPLY[variant]


def load_prefixes(path: Path) -> pd.DataFrame:
    df = pd.read_json(path, lines=True)
    if (df.get("split") == "test").any():
        raise SystemExit("the synthetic test split is kept for the final run")
    df["hook_msg"] = df["hook_msg"].astype("Int64")
    return df


def set_input(set_name: str, variant: str) -> Path:
    return SPLITS / f"{set_name}_prefixes.jsonl" if variant == "orig" else ROB / variant / f"{set_name}_prefixes.jsonl"


def file_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def check_inputs() -> list[str]:
    """Runs made elsewhere (DeBERTa on Kaggle) must have read the same perturbed files as the local ones."""
    stats = Path("results/experiment_logs/robustness/perturb_stats.csv")
    if not stats.exists():
        return ["perturb_stats.csv not found: run python -m src.evaluation.perturb first"]
    local = {(r["variant"], r["set"]): r["sha256"] for _, r in pd.read_csv(stats, dtype=str).iterrows()}
    bad = []
    for p in sorted(METRICS.glob("*.json")):
        try:
            cfg = json.loads(p.read_text(encoding="utf-8")).get("config", {})
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        sha, v, s = cfg.get("eval_input_sha256"), cfg.get("variant"), cfg.get("eval_set")
        if sha and local.get((v, s)) and sha != local[(v, s)]:
            bad.append(f"{p.name}: input {sha} != local {local[(v, s)]} ({v}/{s})")
    return bad


def save_run(df: pd.DataFrame, run: str, config: dict) -> dict:
    from src.models.baselines import write_report
    PREDS.mkdir(parents=True, exist_ok=True)
    df[COLS].to_csv(PREDS / f"{run}.csv", index=False)
    path = save_metrics(df[COLS], run, METRICS, config)
    write_report(df[COLS], METRICS / f"{run}_report.txt")
    return json.loads(path.read_text(encoding="utf-8"))["metrics"]


def same_as_saved(df: pd.DataFrame, run: str) -> str:
    saved = PREDS / f"{run}.csv"
    if not saved.exists():
        return "no saved run"
    old = pd.read_csv(saved)
    m = df[["chat_id", "k", "y_pred"]].merge(old[["chat_id", "k", "y_pred"]], on=["chat_id", "k"],
                                             suffixes=("", "_saved"))
    return f"{(m['y_pred'] == m['y_pred_saved']).mean():.4f} of {len(m)} prefixes equal to the saved run"


def one_line(m: dict) -> str:
    parts = []
    for src, mm in m.items():
        fa, at = mm["false_alarms"], mm["alert_time"]["any_scam"]
        parts.append(f"[{src}] F1 {mm['chat_level']['macro_f1']:.3f}"
                     + (f" FA {round(fa['chat_rate'] * fa['n_legit_chats'])}/{fa['n_legit_chats']}" if fa["n_legit_chats"] else "")
                     + (f" warned {at['detected']}/{at['n_chats']}" if at["n_chats"] else ""))
    return " ".join(parts)


# ---------------------------------------------------------------- baselines (CPU)

def run_baselines(args) -> None:
    import yaml

    from src.models.baselines import RULES, fit_sbert, fit_tfidf, load_split, predict_rules
    from src.utils.seed import set_seed

    cfg = yaml.safe_load(open(args.config, encoding="utf-8"))
    seed = set_seed(cfg["seed"])
    if args.model == "rules":
        predict, info = predict_rules, {"rules": [[lab, pat.pattern] for lab, pat in RULES]}
    else:
        train = load_split(cfg["splits_dir"], "train")
        if cfg["drop_pre_hook_scam_from_train"]:
            train = train[~((train["y_true"] != "legit") & train["pre_hook"])]
        print(f"training {args.model} on {len(train)} prefixes (config {args.config}, seed {seed}) ...")
        predict, _ = (fit_tfidf if args.model == "tfidf" else fit_sbert)(train, cfg[args.model], seed)
        info = {"train_prefixes": int(len(train)), args.model: cfg[args.model]}

    for s in SETS:
        df = load_prefixes(set_input(s, "orig"))
        df["y_pred"] = predict(df["text"].tolist())
        check = same_as_saved(df, f"{args.name}_{s}")
        print(f"{args.name}_{s}: {check}")
        if not (PREDS / f"{args.name}_{s}.csv").exists():          # e.g. xgen_val of the v1 baselines
            save_run(df, f"{args.name}_{s}", {"model": args.model, "eval_set": s, "seed": seed,
                                              "config_file": args.config, **info})
        for v in args.variants:
            if s not in variant_sets(v):
                continue
            d = load_prefixes(set_input(s, v))
            t0 = time.time()
            d["y_pred"] = predict(d["text"].tolist())
            run = f"{args.name}_{v}_{s}"
            m = save_run(d, run, {"model": args.model, "eval_set": s, "seed": seed, "config_file": args.config,
                                  "variant": v, "eval_input": f"data/processed/robustness/{v}/{s}_prefixes.jsonl",
                                  "eval_input_sha256": file_sha(set_input(s, v)),
                                  "original_input_check": check, **info})
            print(f"  {run} ({time.time() - t0:.0f}s): {one_line(m)}")


# ---------------------------------------------------------------- deberta (GPU)

def run_deberta(args) -> None:
    import torch
    import yaml
    from transformers import AutoModelForSequenceClassification, AutoTokenizer, DataCollatorWithPadding

    from src.evaluation.deberta_threshold import find_weights

    dev = "cuda" if torch.cuda.is_available() else "cpu"
    jobs = [("real_test", "orig")] + [(s, v) for v in args.variants for s in SETS if s in variant_sets(v)]
    if args.smoke:
        jobs = [("real_test", "orig"), ("real_test", "typo20")]
    data = {(s, v): load_prefixes(set_input(s, v)) for s, v in jobs}
    for run in args.runs:
        cfg = yaml.safe_load(open(CONFIG_DIR / f"{run}.yaml", encoding="utf-8"))
        wdir = find_weights(args.weights_root, run)
        print(f"{run}: weights {wdir} | device {dev}", flush=True)
        try:
            tok = AutoTokenizer.from_pretrained(wdir)
        except Exception:                                   # tokenizer not saved with the weights
            tok = AutoTokenizer.from_pretrained(cfg["model"])
        tok.truncation_side = cfg["truncation_side"]
        model = AutoModelForSequenceClassification.from_pretrained(wdir).to(dev).eval()
        id2label = {int(i): l for i, l in model.config.id2label.items()}
        assert [id2label[i] for i in range(len(LABELS))] == LABELS, f"label order of {run}: {id2label}"
        collate = DataCollatorWithPadding(tok)
        chat_only = bool(cfg.get("drop_events"))
        for (s, v), d in data.items():
            if chat_only and v == "noev":
                continue                                    # same input as its saved run
            t0 = time.time()
            texts = d["text"].tolist()
            if chat_only:                                   # trained without [EVENT] lines: never show it one
                texts = ["\n".join(l for l in t.split("\n") if not is_event_line(l)) for t in texts]
            enc = tok(texts, truncation=True, max_length=cfg["max_length"])
            order = np.argsort([len(x) for x in enc["input_ids"]])
            pred = np.zeros(len(d), dtype=int)
            with torch.no_grad():
                for i in range(0, len(order), args.batch_size):
                    idx = order[i:i + args.batch_size]
                    batch = collate([{"input_ids": enc["input_ids"][j], "attention_mask": enc["attention_mask"][j]}
                                     for j in idx]).to(dev)
                    with torch.autocast(device_type="cuda", dtype=torch.float16,
                                        enabled=(dev == "cuda") and bool(cfg.get("fp16"))):
                        pred[idx] = model(**batch).logits.float().argmax(-1).cpu().numpy()
            out = d.copy()
            out["y_pred"] = [LABELS[i] for i in pred]
            if v == "orig":
                print(f"  {s} original input: {same_as_saved(out, f'{run}_{s}')} ({time.time() - t0:.0f}s)", flush=True)
                continue
            name = f"{run}_{v}_{s}"
            m = save_run(out, name, {"model": cfg["model"], "weights_of": run, "eval_set": s, "variant": v,
                                     "eval_input": f"data/processed/robustness/{v}/{s}_prefixes.jsonl",
                                     "eval_input_sha256": file_sha(set_input(s, v)),
                                     "events_removed_before_the_model": chat_only,
                                     "max_length": cfg["max_length"], "truncation_side": cfg["truncation_side"]})
            print(f"  {name} ({time.time() - t0:.0f}s): {one_line(m)}", flush=True)
        del model
        if dev == "cuda":
            torch.cuda.empty_cache()


# ---------------------------------------------------------------- table (CPU)

def pred_file(model: dict, run: str, variant: str, s: str) -> tuple[Path, str]:
    """Predictions CSV of one run on one set and variant, and a note (empty if nothing to say)."""
    if variant == "noev" and model.get("chat_only"):        # its input never has [EVENT] lines
        return PREDS / f"{run}_{s}.csv", ""
    if variant == "orig":
        if s == "val" and model.get("val_run"):
            p = PREDS / f"{model['val_run']}_val.csv"
            if p.exists():
                return p, ""
            return PREDS / f"{run}_val.csv", "val of batch 1 only (231 chats), not v1.0"
        return PREDS / f"{run}_{s}.csv", ""
    if s == "val" and model.get("val_run"):
        return PREDS / f"{model['val_run']}_{variant}_val.csv", ""
    return PREDS / f"{run}_{variant}_{s}.csv", ""


def read_preds(path: Path) -> pd.DataFrame | None:
    if not path.exists():
        return None
    d = pd.read_csv(path)
    d["hook_msg"] = d["hook_msg"].astype("Int64")
    return d[COLS]


def summarize(df: pd.DataFrame, s: str) -> dict:
    """The numbers the tables use, for one predictions frame of one set."""
    out = {}
    syn = df[df["source"] != "real"]
    real = df[df["source"] == "real"]
    if s in ("val", "xgen_val"):
        m = evaluate(df)
        fa = m["false_alarms"]
        out.update(f1=m["chat_level"]["macro_f1"], fa_n=round(fa["chat_rate"] * fa["n_legit_chats"]),
                   n_legit=fa["n_legit_chats"], fa_rate=fa["chat_rate"],
                   warned=m["alert_time"]["any_scam"]["detected"], n_scam=m["alert_time"]["any_scam"]["n_chats"])
        return out
    if len(real):
        m = evaluate(real)
        rl = real[real["y_true"] == "legit"]
        out.update(f1=m["chat_level"]["macro_f1"], classes=len(m["chat_level"]["classes_in_macro"]),
                   warned=m["alert_time"]["any_scam"]["detected"], right=m["alert_time"]["exact"]["detected"],
                   n_scam=m["alert_time"]["exact"]["n_chats"], alert_median=m["alert_time"]["exact"]["median"],
                   n_real_legit=int(rl["chat_id"].nunique()))
        if len(rl):
            fr = m["false_alarms"]
            out["real_fa_n"] = round(fr["chat_rate"] * fr["n_legit_chats"])
    if len(syn):
        fo = evaluate(syn)["false_alarms"]
        out.update(other_fa_n=round(fo["chat_rate"] * fo["n_legit_chats"]), n_other=fo["n_legit_chats"])
    return out


def collect() -> pd.DataFrame:
    """One row per model x run x set x variant that has a predictions file."""
    rows = []
    for model in MODELS:
        for run in model["runs"]:
            for s in SETS:
                for v in ["orig"] + VARIANTS:
                    if v != "orig" and s not in variant_sets(v):
                        continue
                    path, note = pred_file(model, run, v, s)
                    d = read_preds(path)
                    if d is None:
                        continue
                    rows.append({"model": model["label"], "run": run, "set": s, "variant": v, "file": path.name,
                                 "note": note, **summarize(d, s)})
    return pd.DataFrame(rows)


def agg(g: pd.DataFrame, col: str) -> tuple[float | None, float | None, int]:
    vals = g[col].dropna() if col in g else pd.Series(dtype=float)
    if not len(vals):
        return None, None, 0
    return float(vals.mean()), (float(vals.std(ddof=1)) if len(vals) > 1 else None), len(vals)


def fmt(mean, sd, digits=3, pct=False) -> str:
    if mean is None:
        return "—"
    if pct:
        return f"{mean:.0%}" + (f" ± {sd:.0%}" if sd is not None else "")
    return f"{mean:.{digits}f}" + (f" ± {sd:.{digits}f}" if sd is not None else "")


def cell(df, model, s, v, col, **kw) -> str:
    g = df[(df["model"] == model) & (df["set"] == s) & (df["variant"] == v)]
    mean, sd, n = agg(g, col)
    return fmt(mean, sd, **kw)


def count_cell(df, model, s, v, col, denom_col) -> str:
    g = df[(df["model"] == model) & (df["set"] == s) & (df["variant"] == v)]
    mean, sd, n = agg(g, col)
    if mean is None:
        return "—"
    den = int(g[denom_col].dropna().iloc[0]) if denom_col in g and g[denom_col].notna().any() else "?"
    num = f"{mean:.0f}" if sd is None and float(mean).is_integer() else f"{mean:.1f}"
    return f"{num}/{den}" + (f" (sd {sd:.1f})" if sd else "")


def md_table(header: list[str], rows: list[list[str]]) -> str:
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def main_table(df: pd.DataFrame) -> tuple[str, pd.DataFrame]:
    header = ["model", "val (GPT-5-mini) chat F1", "val without [EVENT]", "xgen_val (other LLMs) chat F1",
              "real: F1 between types", "real: warned", "real: right type", "real: alert time (median, right type)",
              "false alarms val", "false alarms val without [EVENT]", "false alarms xgen_val legit",
              "false alarms synthetic_other (legit by other LLMs)", "false alarms real legit",
              "drop val -> real", "drop val without [EVENT] -> real"]
    rows, csv_rows = [], []
    for model in [m["label"] for m in MODELS]:
        g = df[df["model"] == model]
        if g.empty:
            continue
        val, noev, real = (agg(g[(g["set"] == s) & (g["variant"] == v)], "f1")[0]
                           for s, v in (("val", "orig"), ("val", "noev"), ("real_test", "orig")))
        n_real_legit = agg(g[(g["set"] == "real_test") & (g["variant"] == "orig")], "n_real_legit")[0]
        real_fa = (count_cell(df, model, "real_test", "orig", "real_fa_n", "n_real_legit") if n_real_legit
                   else "not measured (0 real legit chats)")
        notes = sorted(set(n for n in g["note"] if n))
        rows.append([model + (" *" if notes else ""), cell(df, model, "val", "orig", "f1"),
                     cell(df, model, "val", "noev", "f1"), cell(df, model, "xgen_val", "orig", "f1"),
                     cell(df, model, "real_test", "orig", "f1"),
                     count_cell(df, model, "real_test", "orig", "warned", "n_scam"),
                     count_cell(df, model, "real_test", "orig", "right", "n_scam"),
                     cell(df, model, "real_test", "orig", "alert_median", digits=1),
                     cell(df, model, "val", "orig", "fa_rate", pct=True),
                     cell(df, model, "val", "noev", "fa_rate", pct=True),
                     count_cell(df, model, "xgen_val", "orig", "fa_n", "n_legit"),
                     count_cell(df, model, "real_test", "orig", "other_fa_n", "n_other"), real_fa,
                     "—" if val is None or real is None else f"{val - real:.3f}",
                     "—" if noev is None or real is None else f"{noev - real:.3f}"])
        csv_rows.append(dict(zip(header, rows[-1])) | {"notes": "; ".join(notes)})
    return md_table(header, rows), pd.DataFrame(csv_rows)


def perturb_table(df: pd.DataFrame) -> tuple[str, pd.DataFrame]:
    out_md, long_rows = [], []
    for s in SETS:
        vs = ["orig"] + [v for v in VARIANTS if s in variant_sets(v)]
        metric = "F1 between types (real scams)" if s == "real_test" else "chat macro-F1"
        header = ["model"] + [f"{v} {metric if v == 'orig' else '(change)'}" for v in vs]
        rows = []
        for model in [m["label"] for m in MODELS]:
            g = df[(df["model"] == model) & (df["set"] == s)]
            if g.empty:
                continue
            base = agg(g[g["variant"] == "orig"], "f1")[0]
            r = [model]
            for v in vs:
                mean, sd, n = agg(g[g["variant"] == v], "f1")
                if mean is None:
                    r.append("—")
                    continue
                extra = []
                if s == "real_test":
                    extra.append(f"warned {count_cell(df, model, s, v, 'warned', 'n_scam')}")
                    extra.append(f"FA other {count_cell(df, model, s, v, 'other_fa_n', 'n_other')}")
                else:
                    extra.append(f"FA {count_cell(df, model, s, v, 'fa_n', 'n_legit')}")
                txt = fmt(mean, sd) if v == "orig" else f"{fmt(mean, sd)} ({mean - base:+.3f})" if base is not None else fmt(mean, sd)
                r.append(f"{txt}; " + "; ".join(extra))
                long_rows.append({"model": model, "set": s, "variant": v, "f1_mean": mean, "f1_sd": sd, "n_runs": n,
                                  "change_vs_orig": None if base is None else mean - base})
            rows.append(r)
        out_md.append(f"### {s}\n\n" + md_table(header, rows))
    return "\n\n".join(out_md), pd.DataFrame(long_rows)


def chat_meta() -> dict[str, dict[str, dict]]:
    """Per set: chat_id -> generator / length band / 'scam' word / platform."""
    platform = {}
    for p in sorted(REAL_SAMPLES.glob("*.jsonl")):
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            if "id" in r and r.get("platform"):
                platform[r["id"]] = r["platform"]
    meta = {}
    for s in SETS:
        meta[s] = {}
        path = SPLITS / f"{s}_chats.jsonl"
        if not path.exists():
            continue
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            n = len(r["messages"])
            band = next(b for lo, hi, b in BANDS if lo <= n <= hi)
            text = "\n".join(r["messages"])
            meta[s][r["chat_id"]] = {
                "length band (messages)": band,
                "generator": (GENERATOR.get(str(r.get("config_id", r["chat_id"]))[:3]) if s == "val"
                              else r.get("generator") if s == "xgen_val" else None),
                "says scam/scammer": ("yes" if SCAM_WORD.search(text) else "no") if s == "real_test" else None,
                "platform": platform.get(r["chat_id"]) if s == "real_test" else None,
            }
    return meta


def subgroup_table() -> tuple[str, pd.DataFrame]:
    meta = chat_meta()
    plan = [("val", "generator"), ("val", "length band (messages)"), ("xgen_val", "generator"),
            ("xgen_val", "length band (messages)"), ("real_test", "length band (messages)"),
            ("real_test", "says scam/scammer"), ("real_test", "platform")]
    long_rows = []
    for model in MODELS:
        for run in model["runs"]:
            for s, key in plan:
                path, note = pred_file(model, run, "orig", s)
                d = read_preds(path)
                if d is None or not meta.get(s):
                    continue
                if s == "real_test":
                    d = d[d["source"] == "real"]
                d = d.assign(group=d["chat_id"].map(lambda c: (meta[s].get(c) or {}).get(key)))
                for grp, gd in d.groupby("group"):
                    m = evaluate(gd)
                    fa = m["false_alarms"]
                    long_rows.append({"model": model["label"], "run": run, "set": s, "by": key, "group": grp,
                                      "chats": gd["chat_id"].nunique(), "f1": m["chat_level"]["macro_f1"],
                                      "fa_n": round(fa["chat_rate"] * fa["n_legit_chats"]) if fa["n_legit_chats"] else None,
                                      "n_legit": fa["n_legit_chats"],
                                      "warned": m["alert_time"]["any_scam"]["detected"],
                                      "right": m["alert_time"]["exact"]["detected"],
                                      "n_scam": m["alert_time"]["exact"]["n_chats"], "note": note})
    df = pd.DataFrame(long_rows)
    if df.empty:
        return "(no predictions found)", df
    md = []
    for (s, key), g in df.groupby(["set", "by"], sort=False):
        order = {b: i for i, (_, _, b) in enumerate(BANDS)}
        groups = sorted(dict.fromkeys(g["group"]), key=lambda x: (order.get(x, 99), str(x)))
        header = ["model"] + [f"{grp} ({int(g[g['group'] == grp]['chats'].iloc[0])} chats)" for grp in groups]
        rows = []
        for model in dict.fromkeys(g["model"]):
            r = [model]
            for grp in groups:
                x = g[(g["model"] == model) & (g["group"] == grp)]
                if x.empty:
                    r.append("—")
                elif s == "real_test":
                    r.append(f"warned {x['warned'].mean():.1f}/{int(x['n_scam'].iloc[0])}, "
                             f"right type {x['right'].mean():.1f}/{int(x['n_scam'].iloc[0])}")
                else:
                    f1 = fmt(*agg(x, "f1")[:2])
                    fa = (f"; FA {x['fa_n'].mean():.1f}/{int(x['n_legit'].iloc[0])}" if x["n_legit"].iloc[0] else "")
                    r.append(f"F1 {f1}{fa}")
            rows.append(r)
        md.append(f"### {s} by {key}\n\n" + md_table(header, rows))
    return "\n\n".join(md), df


def run_table(args) -> None:
    LOGS.mkdir(parents=True, exist_ok=True)
    df = collect()
    if df.empty:
        raise SystemExit("no predictions found under results/predictions")
    df.to_csv(LOGS / "robustness_all_runs.csv", index=False)
    main_md, main_csv = main_table(df)
    pert_md, pert_csv = perturb_table(df)
    sub_md, sub_csv = subgroup_table()
    notes = sorted(set(n for n in df["note"] if n))
    legend = (
        "DeBERTa: mean ± sd over seeds 42/43/44 (counts are means). The chat-only DeBERTa (the model that continues) "
        "is trained and evaluated without [EVENT] lines, so its val column is already val without [EVENT]. F1 = chat-level macro-F1 (last prefix). "
        "real = the real scam chats of the real test set (dev, 21 chats); F1 between types = macro-F1 over the scam "
        "classes present there. warned = the last prediction is a scam class; right type = the last prediction is the "
        "gold class; alert time = k of the first prefix from which the right type stays, minus the hook message. "
        "false alarms = legit chats with at least one prefix predicted as a scam. synthetic_other = 18 legit chats "
        "written with other LLMs, kept in the real test file. * = " + ("; ".join(notes) if notes else "-")
    )
    (LOGS / "robustness_main.md").write_text(f"# Robustness: main table\n\n{main_md}\n\n{legend}\n", encoding="utf-8")
    main_csv.to_csv(LOGS / "robustness_main.csv", index=False)
    (LOGS / "robustness_perturb.md").write_text(
        "# Robustness: perturbed input (change from the original input in brackets)\n\n" + pert_md + "\n", encoding="utf-8")
    pert_csv.to_csv(LOGS / "robustness_perturb.csv", index=False)
    (LOGS / "robustness_subgroups.md").write_text(
        "# Robustness: subgroups (original input)\n\n" + sub_md + "\n", encoding="utf-8")
    sub_csv.to_csv(LOGS / "robustness_subgroups.csv", index=False)
    print(main_md)
    bad = check_inputs()
    print("\nperturbed inputs: " + ("same files as here (sha256)" if not bad else "MISMATCH:\n  " + "\n  ".join(bad)))
    missing = [(m["label"], v, s) for m in MODELS for v in ["orig"] + VARIANTS for s in SETS
               if (v == "orig" or s in variant_sets(v))
               and df[(df["model"] == m["label"]) & (df["variant"] == v) & (df["set"] == s)].empty]
    print(f"\n{len(df)} predictions files read; {len(missing)} model/variant/set cells have no file yet:")
    for x in missing:
        print("  ", *x)
    print(f"saved {LOGS}/robustness_main.md, robustness_perturb.md, robustness_subgroups.md (+ .csv)")


# ---------------------------------------------------------------- examples (CPU)

def final_labels(run_files: list[Path]) -> pd.DataFrame:
    """chat_id -> majority label on the last prefix over the given runs, and how many runs agree."""
    frames = [read_preds(p) for p in run_files if p.exists()]
    if not frames:
        return pd.DataFrame(columns=["chat_id", "label", "agree", "runs"])
    lasts = [f.sort_values("k").groupby("chat_id").tail(1).set_index("chat_id")["y_pred"] for f in frames]
    both = pd.concat(lasts, axis=1)
    lab = both.mode(axis=1)[0]
    return pd.DataFrame({"label": lab, "agree": (both.eq(lab, axis=0)).sum(axis=1), "runs": len(frames)})


def chat_text(s: str, chat_id: str, variant: str, max_lines: int = 14) -> str:
    path = set_input(s, variant)
    rows = [json.loads(l) for l in open(path, encoding="utf-8") if f'"{chat_id}"' in l]
    rows = [r for r in rows if r["chat_id"] == chat_id]
    if not rows:
        return "(text not found)"
    text = max(rows, key=lambda r: r["k"])["text"]
    lines = [l if len(l) <= 180 else l[:177] + "..." for l in text.split("\n")]
    if len(lines) > max_lines:
        lines = lines[:max_lines] + [f"... ({len(lines) - max_lines} more lines)"]
    return "\n".join(lines)


def run_examples(args) -> None:
    deb = next(m for m in MODELS if m.get("chat_only"))["runs"]
    if not (PREDS / f"{deb[0]}_typo20_real_test.csv").exists():   # chosen model not run on the variants yet
        deb = next(m for m in MODELS if m["runs"][0] == "deberta_v1_lr2e5_s42")["runs"]
    llama = next(m for m in MODELS if m["runs"] == ["llama_zs_v2"])
    out = [f"# Example candidates (DeBERTa = {deb[0][:-4]}, label = majority of the 3 seeds on the last prefix)\n"]
    for s, v in [("real_test", "typo20"), ("real_test", "slang"), ("real_test", "noscam"), ("val", "noev"),
                 ("xgen_val", "typo20")]:
        orig = final_labels([PREDS / f"{r}_{s}.csv" for r in deb])
        pert = final_labels([PREDS / f"{r}_{v}_{s}.csv" for r in deb])
        if orig.empty or pert.empty:
            out.append(f"## {s} / {v}: no DeBERTa predictions yet\n")
            continue
        gold = read_preds(PREDS / f"{deb[0]}_{s}.csv").groupby("chat_id")["y_true"].first()
        j = orig.add_suffix("_orig").join(pert.add_suffix("_pert")).join(gold)
        flips = j[j["label_orig"] != j["label_pert"]]
        right_to_wrong = flips[(flips["label_orig"] == flips["y_true"])]
        out.append(f"## {s} / {v}: {len(flips)} of {len(j)} chats change label "
                   f"({len(right_to_wrong)} from right to wrong)\n")
        for cid, r in flips.sort_values("label_orig").head(args.per_case).iterrows():
            out.append(f"### {cid}: gold {r['y_true']} | original {r['label_orig']} ({r['agree_orig']}/{r['runs_orig']} "
                       f"seeds) -> {v} {r['label_pert']} ({r['agree_pert']}/{r['runs_pert']} seeds)\n")
            out.append("Original:\n```\n" + chat_text(s, cid, "orig") + "\n```\n")
            out.append(f"{v}:\n```\n" + chat_text(s, cid, v) + "\n```\n")
    # real scams that every DeBERTa seed misses and Llama zero-shot catches (and the other way round)
    deb_real = final_labels([PREDS / f"{r}_real_test.csv" for r in deb])
    zs = final_labels([PREDS / f"{llama['runs'][0]}_real_test.csv"])
    if not deb_real.empty and not zs.empty:
        gold = read_preds(PREDS / f"{deb[0]}_real_test.csv")
        gold = gold[gold["source"] == "real"].groupby("chat_id")["y_true"].first()
        j = deb_real.add_suffix("_deb").join(zs.add_suffix("_llama")).join(gold, how="inner")
        for title, sel in [("DeBERTa (all seeds) says legit, Llama zero-shot warns",
                            (j["label_deb"] == "legit") & (j["agree_deb"] == j["runs_deb"]) & (j["label_llama"] != "legit")),
                           ("Llama zero-shot says legit, DeBERTa (majority) warns",
                            (j["label_llama"] == "legit") & (j["label_deb"] != "legit"))]:
            x = j[sel]
            out.append(f"## Real scams: {title}: {len(x)}\n")
            for cid, r in x.head(args.per_case).iterrows():
                out.append(f"### {cid}: gold {r['y_true']} | DeBERTa {r['label_deb']} | Llama zs {r['label_llama']}\n")
                out.append("```\n" + chat_text("real_test", cid, "orig") + "\n```\n")
    LOGS.mkdir(parents=True, exist_ok=True)
    (LOGS / "example_candidates.md").write_text("\n".join(out), encoding="utf-8")
    print(f"saved {LOGS / 'example_candidates.md'}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("baselines")
    b.add_argument("--model", required=True, choices=["rules", "tfidf", "sbert"])
    b.add_argument("--config", default="configs/baselines.yaml")
    b.add_argument("--name", required=True, help="run name of the saved run, e.g. v1_tfidf")
    b.add_argument("--variants", nargs="+", default=VARIANTS, choices=VARIANTS)
    d = sub.add_parser("deberta")
    d.add_argument("--runs", nargs="+", required=True)
    d.add_argument("--weights-root", default="/kaggle/input")
    d.add_argument("--batch-size", type=int, default=32)
    d.add_argument("--variants", nargs="+", default=VARIANTS, choices=VARIANTS)
    d.add_argument("--smoke", action="store_true", help="real_test only, original + typo20")
    sub.add_parser("table")
    e = sub.add_parser("examples")
    e.add_argument("--per-case", type=int, default=4)
    args = ap.parse_args()
    {"baselines": run_baselines, "deberta": run_deberta, "table": run_table, "examples": run_examples}[args.cmd](args)


if __name__ == "__main__":
    main()
