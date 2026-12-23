"""The final run: every model once on the final real test set and on the synthetic test split.

    check   predict the dev set (real_test) and compare with the saved predictions. Opens no final set.
    run     the same check first; only a model that passes it predicts final_test and test. A finished
            predictions file is never replaced.
    llama   turn the answers of src/models/llm_api_eval.py (--final-run) into final files (no model is called)
    table   results/experiment_logs/final/final_results.md from the saved files

Models (settings and weights as in their saved dev runs): keyword rules, TF-IDF + LR and SBERT + LR (trained again
with the same data, config and seed), the chat-only DeBERTa (3 seeds) and Qwen + LoRA (saved weights).
The prediction is the most likely class (no alert threshold). [EVENT] lines are removed for the chat-only models.

Writes, for each run and set:
    results/predictions/final_<run>_<set>.csv
    results/metrics/final_<run>_<set>.json          metrics + config, marked "frozen": true
    results/metrics/final_<run>_<set>_per_chat.csv, _report.txt
and the same for final_test with typos, slang and without the word "scam": final_<run>_<variant>_final_test.
How the numbers are read was written before the run: results/experiment_logs/final/final_run_rule.md

Usage (repo root):
    python -m src.evaluation.final_run check --runs v1_rules v1_tfidf
    python -m src.evaluation.final_run run --weights-root /kaggle/input        (all models, needs a GPU)
    python -m src.evaluation.final_run llama --name llama_zs_v2 --csv results/experiment_logs/llm_api/final_llama_zs_v2/final_llama_zs_v2.csv
    python -m src.evaluation.final_run table
"""

from __future__ import annotations

import argparse
import glob
import hashlib
import json
import os
import time
import traceback
from pathlib import Path

import pandas as pd

from src.data.events import is_event_line
from src.evaluation.evaluate import LABELS, evaluate, save_metrics

SPLITS = Path("data/processed/splits")
PREDS = Path("results/predictions")
METRICS = Path("results/metrics")
LOGS = Path("results/experiment_logs/final")
DEV = "real_test"
FINAL_SETS = ["final_test", "test"]
# Share of the dev prefixes that may differ from the saved predictions. Saved weights: only rounding. TF-IDF and SBERT
# are trained again, and another library version or computer moves a few prefixes (1-2% was measured on the dev set).
MAX_DIFF = 0.01
MAX_DIFF_RETRAINED = 0.03
COLS = ["chat_id", "k", "y_true", "y_pred", "hook_msg", "source"]
# run -> (kind, config). tfidf_v1 is the TF-IDF trained without the scam prefixes before the hook
BASELINES = {"v1_rules": ("rules", None), "v1_tfidf": ("tfidf", "configs/baselines.yaml"),
             "tfidf_v1": ("tfidf", "configs/baselines_v1.yaml"), "v1_sbert": ("sbert", "configs/baselines.yaml")}
VARIANTS = ["typo10", "typo20", "slang", "noscam"]     # noev is not here: the final chats have no [EVENT] line
QWEN = "qwen25_05b_lora_noev_s42"
DEBERTA = [f"deberta_v1_lr2e5_noev_s{s}" for s in (42, 43, 44)]
LLAMA = ["llama_zs_v2", "llama_fs2_v2"]
RUNS = [*BASELINES, *DEBERTA, QWEN]
TABLE = [("Keyword rules", ["v1_rules"]), ("TF-IDF + LR", ["v1_tfidf"]),
         ("TF-IDF + LR, no pre-hook prefixes in train", ["tfidf_v1"]), ("SBERT + LR", ["v1_sbert"]),
         ("**DeBERTa-v3-base chat only (chosen, 3 seeds)**", DEBERTA), ("Qwen2.5-0.5B + LoRA", [QWEN]),
         ("Llama-3.1-8B zero-shot", ["llama_zs_v2"]), ("Llama-3.1-8B few-shot (2 per class)", ["llama_fs2_v2"])]


# ---------------------------------------------------------------- models: each loader returns predict(texts, y_true)

def _yaml(path) -> dict:
    import yaml
    return yaml.safe_load(open(path, encoding="utf-8"))


def _find(root: str, tail: str) -> str:
    hits = sorted(glob.glob(f"{root}/**/{tail}", recursive=True))
    if not hits:
        raise FileNotFoundError(f"{tail} was not found under {root}")
    return os.path.dirname(hits[0])


def load_baseline(run: str, root: str):
    from src.models.baselines import fit_sbert, fit_tfidf, load_split, predict_rules
    from src.utils.seed import set_seed
    kind, config = BASELINES[run]
    if kind == "rules":
        return lambda texts, y: predict_rules(texts), {"model": "rules"}
    cfg = _yaml(config)
    seed = set_seed(cfg["seed"])
    train = load_split(str(SPLITS), "train")
    if cfg["drop_pre_hook_scam_from_train"]:
        train = train[~((train["y_true"] != "legit") & train["pre_hook"])]
    predict, _ = (fit_tfidf if kind == "tfidf" else fit_sbert)(train, cfg[kind], seed)
    return lambda texts, y: predict(texts), {"model": kind, "seed": seed, "config_file": config, "train_prefixes": len(train), kind: cfg[kind]}


def load_deberta(run: str, root: str):
    import numpy as np
    import torch
    from transformers import AutoModelForSequenceClassification, AutoTokenizer, DataCollatorWithPadding
    cfg = _yaml(f"configs/deberta_v1/{run}.yaml")
    wdir = _find(root, f"{run}/final/config.json")
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    try:
        tok = AutoTokenizer.from_pretrained(wdir)
    except Exception:                                   # tokenizer not saved with the weights
        tok = AutoTokenizer.from_pretrained(cfg["model"])
    tok.truncation_side = cfg["truncation_side"]
    model = AutoModelForSequenceClassification.from_pretrained(wdir).to(dev).eval()
    id2label = {int(i): l for i, l in model.config.id2label.items()}
    assert [id2label[i] for i in range(len(LABELS))] == LABELS, f"label order of {run}: {id2label}"
    collate = DataCollatorWithPadding(tok)

    def predict(texts, y):
        enc = tok(list(texts), truncation=True, max_length=cfg["max_length"])
        order = np.argsort([len(x) for x in enc["input_ids"]])
        pred = np.zeros(len(order), dtype=int)
        with torch.no_grad():
            for i in range(0, len(order), 32):
                idx = order[i:i + 32]
                batch = collate([{"input_ids": enc["input_ids"][j], "attention_mask": enc["attention_mask"][j]}
                                 for j in idx]).to(dev)
                with torch.autocast(device_type="cuda", dtype=torch.float16,
                                    enabled=(dev == "cuda") and bool(cfg.get("fp16"))):
                    pred[idx] = model(**batch).logits.float().argmax(-1).cpu().numpy()
        return [LABELS[i] for i in pred]
    return predict, {"model": cfg["model"], "seed": cfg["seed"], "weights_of": run, "max_length": cfg["max_length"],
                     "decision": "argmax, no alert threshold"}


def load_qwen(run: str, root: str):
    import torch
    from peft import PeftModel
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from transformers import __version__ as tf_version

    from src.training.train_qwen_lora import PromptBuilder, generate_labels, load_prompt, parse_answer, wrong_label
    cfg = _yaml(f"configs/qwen_lora/{run}.yaml")
    adapter = _find(root, f"{run}/adapter/adapter_config.json")
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    tok = AutoTokenizer.from_pretrained(cfg["model"])
    end_id = tok.convert_tokens_to_ids("<|im_end|>")
    dtype_arg = "dtype" if int(tf_version.split(".")[0]) >= 5 else "torch_dtype"
    model = AutoModelForCausalLM.from_pretrained(cfg["model"], **{dtype_arg: torch.float32})
    model = PeftModel.from_pretrained(model, adapter).to(dev).eval()
    build = PromptBuilder(tok, *load_prompt(cfg["prompt"]), cfg["max_chat_tokens"])
    info = {"model": cfg["model"], "seed": cfg["seed"], "weights_of": run, "prompt": cfg["prompt"],
            "decoding": "greedy", "unreadable_mapped_to": "an error: legit on scam chats, phishing on legit chats"}

    def predict(texts, y):
        raw = generate_labels(model, tok, build, list(texts), cfg["predict_batch_size"], cfg["max_new_tokens"], end_id)
        parsed = [parse_answer(r) for r in raw]
        info["unreadable_answers"] = sum(p is None for p in parsed)
        return [p or wrong_label(t) for p, t in zip(parsed, y)]
    return predict, info


def loader(run: str):
    if run in BASELINES:
        return load_baseline
    return load_deberta if run in DEBERTA else load_qwen


# ---------------------------------------------------------------- data and files

def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_text(encoding="utf-8").encode("utf-8")).hexdigest()[:16]


def load_set(name: str, drop_events: bool) -> pd.DataFrame:
    df = pd.read_json(SPLITS / f"{name}_prefixes.jsonl", lines=True)
    df["hook_msg"] = df["hook_msg"].astype("Int64")
    if drop_events:
        df["text"] = ["\n".join(l for l in t.split("\n") if not is_event_line(l)) for t in df["text"]]
    return df


def load_variant(variant: str, drop_events: bool) -> pd.DataFrame:
    """final_test with typos, slang or without the word scam: the same changes as in the dev robustness table."""
    from src.evaluation.perturb import perturb_text
    d = load_set("final_test", drop_events)
    d["text"] = [perturb_text(t, variant, c) for t, c in zip(d["text"], d["chat_id"])]
    return d


def chat_only(run: str) -> bool:
    return "noev" in run


def not_done(run: str, set_name: str) -> None:
    if (PREDS / f"final_{run}_{set_name}.csv").exists():
        raise FileExistsError(f"final_{run}_{set_name}.csv exists: the final run is done once and not replaced")


def freeze(df: pd.DataFrame, run: str, set_name: str, config: dict, variant: str | None = None) -> Path:
    from src.models.baselines import write_report
    base, run = run, f"{run}_{variant}" if variant else run
    not_done(run, set_name)
    PREDS.mkdir(parents=True, exist_ok=True)
    METRICS.mkdir(parents=True, exist_ok=True)
    name = f"final_{run}_{set_name}"
    path = save_metrics(df[COLS], name, METRICS, {
        "base_run": base, "eval_set": set_name, "variant": variant or "original", "input_sha256": file_hash(SPLITS / f"{set_name}_prefixes.jsonl"),
        "events_removed": chat_only(base), **config})
    res = json.loads(path.read_text(encoding="utf-8"))
    path.write_text(json.dumps({"name": res["name"], "frozen": True, "date": time.strftime("%Y-%m-%d"),
                                **{k: v for k, v in res.items() if k != "name"}}, indent=2, ensure_ascii=False),
                    encoding="utf-8")
    write_report(df[COLS], METRICS / f"{name}_report.txt")
    df[COLS].to_csv(PREDS / f"{name}.csv", index=False)          # last: this file means "done"
    return path


def dev_check(run: str, predict) -> bool:
    d = load_set(DEV, chat_only(run))
    d["y_pred"] = predict(d["text"].tolist(), d["y_true"].tolist())
    old = pd.read_csv(PREDS / f"{run}_{DEV}.csv")
    m = d[["chat_id", "k", "y_pred"]].merge(old[["chat_id", "k", "y_pred"]], on=["chat_id", "k"], suffixes=("", "_old"))
    if not len(m) == len(d) == len(old):
        print(f"{run}: CHECK FAILED, the dev prefixes are not the ones of the saved run ({len(d)} / {len(old)})")
        return False
    diff = int((m["y_pred"] != m["y_pred_old"]).sum())
    ok = diff <= (MAX_DIFF_RETRAINED if run in BASELINES and run != "v1_rules" else MAX_DIFF) * len(m)
    new_n, old_n = numbers(d), numbers(old)
    print(f"{run}: differs from the saved dev predictions on {diff}/{len(m)} prefixes -> "
          f"{'CHECK PASSED' if ok else 'CHECK FAILED'}\n  dev, right type {new_n['right']} (saved {old_n['right']}) of "
          f"{new_n['scams']}, legit with a false alarm {new_n['alarms']} (saved {old_n['alarms']}) of {new_n['legit']}",
          flush=True)
    return ok


def execute(runs: list[str], weights_root: str, sets: list[str]) -> list[str]:
    """Check every run on dev, then predict `sets` (empty = check only). Returns the runs that did not finish."""
    failed = []
    for run in runs:
        t0 = time.time()
        try:
            for s in sets:
                not_done(run, s)
            predict, info = loader(run)(run, weights_root)
            if not dev_check(run, predict):
                failed.append(run)
                continue
            for s in sets:
                d = load_set(s, chat_only(run))
                d["y_pred"] = predict(d["text"].tolist(), d["y_true"].tolist())
                freeze(d, run, s, info)
                print(f"  {s}: {d['chat_id'].nunique()} chats, {len(d)} prefixes, frozen", flush=True)
            for v in VARIANTS if sets else []:           # robustness, only after the original input is frozen
                d = load_variant(v, chat_only(run))
                d["y_pred"] = predict(d["text"].tolist(), d["y_true"].tolist())
                freeze(d, run, "final_test", info, v)
        except Exception:                               # the other models still run; the log says what is missing
            traceback.print_exc()
            print(f"{run}: FAILED", flush=True)
            failed.append(run)
        print(f"  {run}: {time.time() - t0:.0f} s", flush=True)
    print("\nALL PASSED" if not failed else f"\nNOT FINISHED: {failed}")
    return failed


def from_llama(name: str, csv: str, run_json: str | None, variant: str | None = None) -> None:
    if name not in LLAMA:
        raise SystemExit(f"--name must be one of {LLAMA}")
    df = pd.read_csv(csv)
    df["hook_msg"] = df["hook_msg"].astype("Int64")
    if set(df["set"]) - set(FINAL_SETS):
        raise SystemExit(f"the csv has other sets than {FINAL_SETS}: {sorted(set(df['set']))}")
    info = json.loads(Path(run_json).read_text(encoding="utf-8")) if run_json else {}
    keep = ("model", "providers_answered", "quantization", "decoding", "prompt", "shots_per_class", "examples")
    for s, d in df.groupby("set"):
        want = load_set(s, False)[["chat_id", "k"]]
        if len(want.merge(d[["chat_id", "k"]], on=["chat_id", "k"])) != len(want) or len(want) != len(d):
            raise SystemExit(f"{s}: the csv does not have exactly the prefixes of the set")
        freeze(d, name, s, {**{k: info[k] for k in keep if k in info},
                            "unreadable_answers": int((~d["parsed"].astype(bool)).sum()),
                            "unreadable_mapped_to": "legit", "cost_usd": round(float(d["cost"].fillna(0).sum()), 6)}, variant)
        print(f"{name} {variant or ''} {s}: {len(d)} prefixes, frozen")


# ---------------------------------------------------------------- table

def numbers(df: pd.DataFrame) -> dict:
    """Counts of one run on one set of real or synthetic chats."""
    df = df.assign(hook_msg=df["hook_msg"].astype("Int64"))
    m = evaluate(df)
    last = df.sort_values(["chat_id", "k"]).groupby("chat_id").tail(1)
    legit = last[last["y_true"] == "legit"]
    fa, at = m["false_alarms"], m["alert_time"]
    return {"right": at["exact"]["detected"], "warned": at["any_scam"]["detected"], "scams": at["exact"]["n_chats"],
            "alarms": round((fa["chat_rate"] or 0) * fa["n_legit_chats"]), "legit": fa["n_legit_chats"],
            "legit_wrong_last": int((legit["y_pred"] != "legit").sum()),
            "alert": at["exact"]["median"], "f1": m["chat_level"]["macro_f1"]}


def cell(rows: list[dict], key: str, total: str | None = None, digits: int = 1) -> str:
    vals = pd.Series([r[key] for r in rows if r[key] is not None], dtype=float)
    if vals.empty:
        return "-"
    if len(vals) == 1 and total:
        txt = f"{vals[0]:.0f}"
    else:
        txt = f"{vals.mean():.{digits}f}" + (f" ± {vals.std(ddof=1):.{digits}f}" if len(vals) > 1 else "")
    return txt + (f" / {rows[0][total]}" if total else "")


def make_table() -> str:
    def read(name):
        p = PREDS / f"{name}.csv"
        return pd.read_csv(p) if p.exists() else None

    def section(title, pick, note):
        out = [f"## {title}\n\n{note}\n", "| model | scams, right type | scams warned (any type) | legit with a false "
               "alarm | legit wrong at the last message | alert time, median | chat macro-F1 |",
               "|---|---|---|---|---|---|---|"]
        for label, runs in TABLE:
            frames = [pick(r) for r in runs]
            if any(f is None for f in frames):
                out.append(f"| {label} | not run | | | | | |")
                continue
            rows = [numbers(f) for f in frames]
            out.append("| " + " | ".join([label, cell(rows, "right", "scams"), cell(rows, "warned", "scams"),
                                          cell(rows, "alarms", "legit"), cell(rows, "legit_wrong_last", "legit"),
                                          cell(rows, "alert"), cell(rows, "f1", digits=3)]) + " |")
        return "\n".join(out)

    parts = ["# Final run: results\n\nRule: `final_run_rule.md`. DeBERTa: mean ± sd over 3 seeds. Alert time: messages after "
             "the hook, over the scams found with the right type.",
             section("Final real test set", lambda r: read(f"final_{r}_final_test"),
                     "Real chats, opened once. No phishing and no impersonation in this set. Macro-F1 over 3 classes."),
             section("Dev set, for comparison", lambda r: read(f"{r}_{DEV}"),
                     "Used for the choices. Its 18 legit chats were written by other LLMs. Macro-F1 over 4 classes, "
                    "legit included (the F1 of the real scams alone, reported in the README, is lower)."),
             section("Synthetic test split", lambda r: read(f"final_{r}_test"),
                     "Same generator as the training data, opened once."),
             *[section(f"Final real test set, {title}", lambda r, v=v: read(f"final_{r}_{v}_final_test"),
                       "Robustness, descriptive only.") for v, title in
               (("typo10", "typos in about 10% of the words"), ("typo20", "typos in about 20% of the words"),
                ("slang", "chat slang"), ("noscam", "without the word scam"))]]
    return "\n\n".join(parts) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for cmd in ("check", "run"):
        p = sub.add_parser(cmd)
        p.add_argument("--runs", nargs="+", default=RUNS, choices=RUNS)
        p.add_argument("--weights-root", default="/kaggle/input")
    p = sub.add_parser("llama")
    p.add_argument("--name", required=True)
    p.add_argument("--csv", required=True)
    p.add_argument("--run-json")
    p.add_argument("--variant", choices=VARIANTS, help="the csv answers a perturbed copy of final_test")
    sub.add_parser("table")
    args = ap.parse_args()
    if args.cmd in ("check", "run"):
        failed = execute(args.runs, args.weights_root, FINAL_SETS if args.cmd == "run" else [])
        raise SystemExit(1 if failed else 0)
    if args.cmd == "llama":
        from_llama(args.name, args.csv, args.run_json, args.variant)
    else:
        LOGS.mkdir(parents=True, exist_ok=True)
        (LOGS / "final_results.md").write_text(make_table(), encoding="utf-8")
        print(make_table())


if __name__ == "__main__":
    main()
