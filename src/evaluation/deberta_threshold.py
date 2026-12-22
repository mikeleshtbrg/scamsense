"""Alert threshold for DeBERTa: flag a prefix as a scam only if 1 - p(legit) >= tau.

Two steps:
    predict   (GPU) load the saved weights of each run and write the class probabilities of every prefix:
              results/predictions/<run>_<set>_probs.csv   chat_id, k, y_true, hook_msg, source, p_<label> x5
              and check that the argmax of these probabilities gives the saved predictions (<run>_<set>.csv).
    analyze   (CPU) pick tau per run on the calibration sets only (val and xgen_val legit chats, never real_test),
              apply it to every set and report the numbers with and without the threshold.

The rule (written before the probabilities were computed, see deberta_v1_threshold_rule.md):
    tau = the smallest value on the grid 0.50, 0.51, ..., 0.99 for which
        (a) at most XGEN_CAP of the 55 xgen_val legit chats get an alert at any prefix (Llama zero-shot level), and
        (b) at most VAL_CAP of the val legit chats get an alert at any prefix.
    With the threshold, a prefix is legit if 1 - p(legit) < tau, else the most likely scam class.
    Without the threshold = the saved argmax predictions.
    If no tau on the grid meets (a) and (b), the run keeps tau = 0.99 and this is reported.

Writes (analyze):
    results/predictions/<run>_thr_<set>.csv and results/metrics/<run>_thr_<set>.json (+ _per_chat.csv, _report.txt)
    results/experiment_logs/deberta/threshold_curve.csv     every run x every tau: alerts on the calibration sets
    results/experiment_logs/deberta/threshold_runs.csv      one row per run and mode (argmax / threshold)
    results/experiment_logs/deberta/threshold_summary.csv   mean and sd over the seeds (ddof=1) per mode

Usage (repo root):
    python -m src.evaluation.deberta_threshold predict --runs deberta_v1_lr2e5_s42 deberta_v1_lr2e5_s43 \
        deberta_v1_lr2e5_s44 --weights-root /kaggle/input
    python -m src.evaluation.deberta_threshold analyze --runs deberta_v1_lr2e5_s42 deberta_v1_lr2e5_s43 \
        deberta_v1_lr2e5_s44
    For the chat-only runs (drop_events: true in the config) predict removes the [EVENT] lines first, as in training.
    analyze --tag noev writes threshold_noev_*.csv, so the tables of the chat + events runs stay as they are.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import time
from pathlib import Path

import numpy as np
import pandas as pd

from src.evaluation.evaluate import LABELS, SCAM_LABELS, save_metrics
from src.evaluation.perturb import is_event_line

PREDS = Path("results/predictions")
METRICS = Path("results/metrics")
LOGS = Path("results/experiment_logs/deberta")
CONFIG_DIR = Path("configs/deberta_v1")
SPLITS = Path("data/processed/splits")
SETS = ["val", "xgen_val", "real_test"]
CALIB = ["val", "xgen_val"]                 # tau is chosen on these only
GRID = [round(x, 2) for x in np.arange(0.50, 0.995, 0.01)]
XGEN_CAP = 2                                # Llama-3.1-8B zero-shot v2: 2 of 55 xgen_val legit chats
VAL_CAP = 0.10                              # the false-alarm cap on val used for every DeBERTa choice
REFERENCE = "llama_zs_v2"
COLS = ["chat_id", "k", "y_true", "y_pred", "hook_msg", "source"]
PCOLS = [f"p_{lab}" for lab in LABELS]


# ---------------------------------------------------------------- predict (GPU)

def find_weights(root: str, run: str) -> str:
    hits = sorted(glob.glob(f"{root}/**/{run}/final/config.json", recursive=True))
    if not hits:
        raise SystemExit(f"no weights for {run} under {root}: add the notebook output that holds outputs/{run}/final")
    return os.path.dirname(hits[0])


def predict(runs: list[str], weights_root: str, batch_size: int) -> None:
    import torch
    import yaml
    from transformers import AutoModelForSequenceClassification, AutoTokenizer, DataCollatorWithPadding

    from src.models.baselines import load_split

    dev = "cuda" if torch.cuda.is_available() else "cpu"
    data = {s: load_split(str(SPLITS), s) for s in SETS}
    PREDS.mkdir(parents=True, exist_ok=True)
    for run in runs:
        cfg = yaml.safe_load(open(CONFIG_DIR / f"{run}.yaml", encoding="utf-8"))
        wdir = find_weights(weights_root, run)
        print(f"{run}: weights {wdir}")
        try:
            tok = AutoTokenizer.from_pretrained(wdir)
        except Exception:                                   # tokenizer not saved with the weights
            tok = AutoTokenizer.from_pretrained(cfg["model"])
        tok.truncation_side = cfg["truncation_side"]
        model = AutoModelForSequenceClassification.from_pretrained(wdir).to(dev).eval()
        id2label = {int(i): l for i, l in model.config.id2label.items()}
        assert [id2label[i] for i in range(len(LABELS))] == LABELS, f"label order of {run}: {id2label}"
        collate = DataCollatorWithPadding(tok)
        for s, d in data.items():
            t0 = time.time()
            texts = d["text"].tolist()
            if cfg.get("drop_events"):                      # trained without [EVENT] lines: never show it one
                texts = ["\n".join(l for l in t.split("\n") if not is_event_line(l)) for t in texts]
            enc = tok(texts, truncation=True, max_length=cfg["max_length"])
            order = np.argsort([len(x) for x in enc["input_ids"]])        # similar lengths in one batch
            probs = np.zeros((len(d), len(LABELS)), dtype=np.float32)
            with torch.no_grad():
                for i in range(0, len(order), batch_size):
                    idx = order[i:i + batch_size]
                    batch = collate([{"input_ids": enc["input_ids"][j], "attention_mask": enc["attention_mask"][j]}
                                     for j in idx]).to(dev)
                    with torch.autocast(device_type="cuda", dtype=torch.float16, enabled=(dev == "cuda")
                                        and bool(cfg.get("fp16"))):
                        logits = model(**batch).logits
                    probs[idx] = torch.softmax(logits.float(), dim=-1).cpu().numpy()
            out = d[["chat_id", "k", "y_true", "hook_msg", "source"]].copy()
            for c, lab in enumerate(LABELS):
                out[f"p_{lab}"] = probs[:, c]
            out.to_csv(PREDS / f"{run}_{s}_probs.csv", index=False)
            saved = PREDS / f"{run}_{s}.csv"
            msg = ""
            if saved.exists():
                old = pd.read_csv(saved)
                m = out.assign(y_new=[LABELS[i] for i in probs.argmax(1)]).merge(
                    old[["chat_id", "k", "y_pred"]], on=["chat_id", "k"], how="inner")
                diff = int((m["y_new"] != m["y_pred"]).sum())
                msg = f" | argmax differs from the saved predictions on {diff}/{len(m)} prefixes"
            print(f"  {s}: {len(out)} prefixes, {time.time() - t0:.0f}s{msg}")
        del model
        if dev == "cuda":
            torch.cuda.empty_cache()


# ---------------------------------------------------------------- analyze (CPU)

def load_probs(run: str, s: str) -> pd.DataFrame:
    d = pd.read_csv(PREDS / f"{run}_{s}_probs.csv")
    d["hook_msg"] = d["hook_msg"].astype("Int64")
    return d


def labels_at(d: pd.DataFrame, tau: float | None) -> list[str]:
    """tau None = argmax over the 5 classes; else legit unless 1 - p(legit) >= tau, then the top scam class."""
    p = d[PCOLS].to_numpy()
    if tau is None:
        return [LABELS[i] for i in p.argmax(1)]
    top_scam = [SCAM_LABELS[i] for i in p[:, 1:].argmax(1)]
    alarm = (1 - p[:, 0]) >= tau - 1e-9
    return [s if a else "legit" for s, a in zip(top_scam, alarm)]


def legit_alerts(d: pd.DataFrame, y_pred: list[str]) -> tuple[int, int]:
    """Legit chats with an alert at any prefix, and the number of legit chats."""
    x = d.assign(y_pred=y_pred)
    x = x[x["y_true"] == "legit"]
    per_chat = x.groupby("chat_id")["y_pred"].agg(lambda s: (s != "legit").any())
    return int(per_chat.sum()), int(len(per_chat))


def choose_tau(probs: dict[str, pd.DataFrame], run: str, curve: list[dict]) -> tuple[float, bool]:
    chosen = None
    for tau in GRID:
        xa, xn = legit_alerts(probs["xgen_val"], labels_at(probs["xgen_val"], tau))
        va, vn = legit_alerts(probs["val"], labels_at(probs["val"], tau))
        ok = xa <= XGEN_CAP and va / vn <= VAL_CAP
        curve.append({"run": run, "tau": tau, "xgen_legit_alerts": xa, "xgen_legit_chats": xn,
                      "val_legit_alerts": va, "val_legit_chats": vn, "meets_rule": ok})
        if ok and chosen is None:
            chosen = tau
    return (chosen, True) if chosen is not None else (GRID[-1], False)


def numbers(name: str) -> dict:
    """The numbers of the seeds table, read from the saved metrics of one run (or run + _thr)."""
    m = {s: json.loads((METRICS / f"{name}_{s}.json").read_text(encoding="utf-8"))["metrics"] for s in SETS}
    real, other = m["real_test"]["real"], m["real_test"]["synthetic_other"]
    xg, val = m["xgen_val"]["all"], m["val"]["all"]
    at = real["alert_time"]["exact"]
    per = pd.read_csv(METRICS / f"{name}_real_test_per_chat.csv")
    short = per[(per["source"] == "real") & (per["n_prefixes"] <= 2)]
    return {
        "val_alerts": round(val["false_alarms"]["chat_rate"] * val["false_alarms"]["n_legit_chats"]),
        "xgen_f1": round(xg["chat_level"]["macro_f1"], 3),
        "xgen_alerts": round(xg["false_alarms"]["chat_rate"] * xg["false_alarms"]["n_legit_chats"]),
        "real_f1": round(real["chat_level"]["macro_f1"], 3),
        "real_found": at["detected"],
        "real_scams": at["n_chats"],
        "real_legit_alerts": round(other["false_alarms"]["chat_rate"] * other["false_alarms"]["n_legit_chats"]),
        "short_found": int((short["final_pred"] == short["y_true"]).sum()),
        "short_scams": int(len(short)),
        "alert_time_median": at["median"],
        "alert_time_mean": None if at["mean"] is None else round(at["mean"], 2),
        "xgen_alert_time_median": xg["alert_time"]["exact"]["median"],
    }


def analyze(runs: list[str], tag: str = "") -> None:
    stem = f"threshold_{tag}" if tag else "threshold"
    LOGS.mkdir(parents=True, exist_ok=True)
    curve, rows = [], []
    for run in runs:
        probs = {s: load_probs(run, s) for s in SETS}
        tau, met = choose_tau(probs, run, curve)
        for s, d in probs.items():
            out = d.assign(y_pred=labels_at(d, tau))[COLS]
            name = f"{run}_thr_{s}"
            out.to_csv(PREDS / f"{name}.csv", index=False)
            save_metrics(out, name, METRICS, {"base_run": run, "eval_set": s, "tau": tau, "rule_met": met,
                                              "rule": f"alert iff 1 - p(legit) >= tau; tau = smallest on "
                                                      f"0.50..0.99 with <= {XGEN_CAP}/55 xgen_val legit alerts "
                                                      f"and <= {VAL_CAP:.0%} val legit alerts"})
        for mode, name in (("argmax", run), ("threshold", f"{run}_thr")):
            r = {"run": run, "mode": mode, "tau": tau if mode == "threshold" else None,
                 "rule_met": met if mode == "threshold" else None, **numbers(name)}
            rows.append(r)
        print(f"{run}: tau = {tau}{'' if met else ' (no tau on the grid meets the rule)'}")
    pd.DataFrame(curve).to_csv(LOGS / f"{stem}_curve.csv", index=False)
    runs_df = pd.DataFrame(rows)
    runs_df.to_csv(LOGS / f"{stem}_runs.csv", index=False)

    num = ["tau", "val_alerts", "xgen_f1", "xgen_alerts", "real_f1", "real_found", "real_legit_alerts",
           "short_found", "alert_time_median", "alert_time_mean", "xgen_alert_time_median"]
    summ = []
    for mode, g in runs_df.groupby("mode", sort=False):
        d = {"mode": mode, "n_seeds": len(g)}
        for k in num:
            v = pd.to_numeric(g[k], errors="coerce")
            d[f"{k}_mean"], d[f"{k}_sd"] = round(v.mean(), 4), round(v.std(ddof=1), 4)
        summ.append(d)
    summ = pd.DataFrame(summ)
    summ.to_csv(LOGS / f"{stem}_summary.csv", index=False)

    ref = numbers(REFERENCE) if (METRICS / f"{REFERENCE}_xgen_val.json").exists() else None
    print("\nper seed:")
    print("| run | mode | tau | val alerts /259 | xgen_val F1 | xgen alerts /55 | real F1 | real scams found /21 "
          "| real legit alerts /18 | short scams found /7 | alert time median (mean) |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for _, r in runs_df.iterrows():
        print(f"| {r['run']} | {r['mode']} | {'-' if pd.isna(r['tau']) else r['tau']} | {r['val_alerts']} "
              f"| {r['xgen_f1']:.3f} | {r['xgen_alerts']} | {r['real_f1']:.3f} | {r['real_found']} "
              f"| {r['real_legit_alerts']} | {r['short_found']} | {r['alert_time_median']} ({r['alert_time_mean']}) |")
    f = lambda d, k, n: f"{d[f'{k}_mean']:.{n}f} ± {d[f'{k}_sd']:.{n}f}"
    print("\nmean ± sd over the seeds:")
    print("| mode | tau | xgen_val F1 | xgen alerts /55 | real F1 | real scams found /21 | real legit alerts /18 "
          "| short scams found /7 | alert time median |")
    print("|---|---|---|---|---|---|---|---|---|")
    for _, d in summ.iterrows():
        tau = "-" if d["mode"] == "argmax" else f(d, "tau", 2)
        print(f"| {d['mode']} | {tau} | {f(d, 'xgen_f1', 3)} | {f(d, 'xgen_alerts', 1)} | {f(d, 'real_f1', 3)} "
              f"| {f(d, 'real_found', 1)} | {f(d, 'real_legit_alerts', 1)} | {f(d, 'short_found', 1)} "
              f"| {f(d, 'alert_time_median', 1)} |")
    if ref:
        print(f"| Llama zero-shot v2 (one run) | - | {ref['xgen_f1']:.3f} | {ref['xgen_alerts']} | {ref['real_f1']:.3f} "
              f"| {ref['real_found']} | {ref['real_legit_alerts']} | {ref['short_found']} | {ref['alert_time_median']} |")
    print(f"\nsaved {LOGS / f'{stem}_runs.csv'}, {LOGS / f'{stem}_summary.csv'}, {LOGS / f'{stem}_curve.csv'}")


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("predict")
    p.add_argument("--runs", nargs="+", required=True)
    p.add_argument("--weights-root", default="/kaggle/input")
    p.add_argument("--batch-size", type=int, default=32)
    a = sub.add_parser("analyze")
    a.add_argument("--runs", nargs="+", required=True)
    a.add_argument("--tag", default="", help="added to the names of the three threshold_*.csv tables, e.g. noev")
    args = ap.parse_args()
    if args.cmd == "predict":
        predict(args.runs, args.weights_root, args.batch_size)
    else:
        analyze(args.runs, args.tag)


if __name__ == "__main__":
    main()
