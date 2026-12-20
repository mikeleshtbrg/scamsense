"""One table for the DeBERTa grid on dataset v1.0, and the choice of the config.

Reads results/metrics/<run>_{val,xgen_val,real_test}.json and the training logs, writes
    results/experiment_logs/deberta/runs.csv          one row per run + the Llama zero-shot v2 reference row
    results/experiment_logs/deberta/real_by_chat.csv  every real chat: label, length, DeBERTa and TF-IDF labels

The choice rule (written before looking at the numbers):
    1. false-alarm cap: at most 10% of the legit chats in val flagged, and at most 2 of the 18 legit
       chats from other models in real_test flagged;
    2. among the runs under the cap, the highest chat macro-F1 on xgen_val (chats from other generators).
The synthetic val is saturated and the 21 real scams are too few, so neither decides.

Usage (repo root):
    python -m src.evaluation.deberta_runs_table --runs deberta_v1_lr2e5_s42 deberta_v1_lr2e5_cw_s42 ...
    python -m src.evaluation.deberta_runs_table --prefix deberta_v1_        # every run whose name starts so
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

METRICS = Path("results/metrics")
PREDS = Path("results/predictions")
LOGS = Path("results/experiment_logs/deberta")
REFERENCE = "llama_zs_v2"            # the only baseline under the false-alarm cap
TFIDF = "tfidf_v1"                   # TF-IDF on the same data, for the label comparison on real scams
VAL_CAP, REAL_LEGIT_CAP = 0.10, 2


def load(name: str, s: str) -> dict | None:
    p = METRICS / f"{name}_{s}.json"
    return json.loads(p.read_text(encoding="utf-8"))["metrics"] if p.exists() else None


def fa(block: dict) -> tuple[float | None, int | None, int]:
    f = block["false_alarms"]
    n = f["n_legit_chats"]
    r = f["chat_rate"]
    return r, (None if r is None else round(r * n)), n


def chat_recall(name: str, s: str, label: str) -> float | None:
    p = PREDS / f"{name}_{s}.csv"
    if not p.exists():
        return None
    d = pd.read_csv(p).sort_values(["chat_id", "k"]).groupby("chat_id").tail(1)
    d = d[d["y_true"] == label]
    return round(float((d["y_pred"] == label).mean()), 3) if len(d) else None


def row(name: str) -> dict:
    r = {"run": name}
    log_p = LOGS / f"{name}_train_log.json"
    if log_p.exists():
        log = json.loads(log_p.read_text(encoding="utf-8"))
        c = log["config"]
        r.update(learning_rate=c["learning_rate"], class_weights=c.get("class_weights"), seed=c["seed"],
                 epochs_planned=c["epochs"], stopped_at_epoch=log.get("best", {}).get("stopped_at_epoch"),
                 best_val_chat_f1_during_training=log.get("best", {}).get("best_val_chat_macro_f1"),
                 train_min=round(log["timing"]["train_sec_total"] / 60, 1))
    val, xg, real = load(name, "val"), load(name, "xgen_val"), load(name, "real_test")
    if val:
        rate, n, tot = fa(val["all"])
        r.update(val_chat_f1=round(val["all"]["chat_level"]["macro_f1"], 3), val_fa_rate=rate,
                 val_fa=f"{n}/{tot}")
    if xg:
        rate, n, tot = fa(xg["all"])
        r.update(xgen_chat_f1=round(xg["all"]["chat_level"]["macro_f1"], 3), xgen_fa_rate=rate,
                 xgen_fa=f"{n}/{tot}")
    if real:
        at = real["real"]["alert_time"]["exact"]
        rate, n, tot = fa(real["synthetic_other"])
        r.update(real_chat_f1=round(real["real"]["chat_level"]["macro_f1"], 3),
                 real_detected=f"{at['detected']}/{at['n_chats']}", real_legit_fa_n=n, real_legit_fa=f"{n}/{tot}")
    r["val_fake_middleman_recall"] = chat_recall(name, "val", "fake_middleman")
    r["xgen_fake_middleman_recall"] = chat_recall(name, "xgen_val", "fake_middleman")
    r["under_cap"] = (r.get("val_fa_rate") is not None and r["val_fa_rate"] <= VAL_CAP
                      and r.get("real_legit_fa_n") is not None and r["real_legit_fa_n"] <= REAL_LEGIT_CAP)
    return r


def real_by_chat(runs: list[str]) -> pd.DataFrame | None:
    """Last-prefix label of every real_test chat for every run and for TF-IDF, with the chat length."""
    frames = {}
    for name in runs + [TFIDF, REFERENCE]:
        p = PREDS / f"{name}_real_test.csv"
        if p.exists():
            d = pd.read_csv(p).sort_values(["chat_id", "k"]).groupby("chat_id").tail(1).set_index("chat_id")
            frames[name] = d
    if not frames:
        return None
    first = next(iter(frames.values()))
    out = first[["y_true", "source", "k"]].rename(columns={"k": "n_messages"})
    out["length"] = out["n_messages"].map(lambda n: "1-2 messages" if n <= 2 else "3+ messages")
    for name, d in frames.items():
        out[name] = d["y_pred"]
    return out.reset_index()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="*", default=[])
    ap.add_argument("--prefix", help="add every run with metrics whose name starts with this")
    args = ap.parse_args()
    runs = list(args.runs)
    if args.prefix:
        found = {p.name[: -len("_train_log.json")] for p in LOGS.glob(f"{args.prefix}*_train_log.json")}
        runs += sorted(found - set(runs))       # one row per trained run (not per *_val.json: xgen_val matches too)
    if not runs:
        raise SystemExit("no runs given / found")

    table = pd.DataFrame([row(n) for n in runs] + [row(REFERENCE)])
    LOGS.mkdir(parents=True, exist_ok=True)
    table.to_csv(LOGS / "runs.csv", index=False)
    cols = ["run", "learning_rate", "class_weights", "stopped_at_epoch", "val_chat_f1", "val_fa", "xgen_chat_f1",
            "xgen_fa", "real_chat_f1", "real_detected", "real_legit_fa", "xgen_fake_middleman_recall", "under_cap"]
    print(table[[c for c in cols if c in table]].to_string(index=False))

    cand = table[(table["run"] != REFERENCE) & table["under_cap"]]
    if len(cand):
        best = cand.sort_values("xgen_chat_f1", ascending=False).iloc[0]
        ref = table[table["run"] == REFERENCE].iloc[0]
        print(f"\nchosen: {best['run']} (xgen_val chat macro-F1 {best['xgen_chat_f1']}, "
              f"Llama zero-shot v2 {ref.get('xgen_chat_f1')})")
    else:
        print("\nno run is under the false-alarm cap; report this instead of choosing by F1")

    rb = real_by_chat(runs)
    if rb is not None:
        rb.to_csv(LOGS / "real_by_chat.csv", index=False)
        scams = rb[rb["source"] == "real"]
        if TFIDF in rb:
            for n in runs:
                if n in rb:
                    same = (scams[n] == scams[TFIDF]).sum()
                    print(f"{n}: same label as TF-IDF on {same}/{len(scams)} real scams")
        print("\nreal scams detected, by length (last prefix label == true label):")
        for n in runs:
            if n in rb:
                g = scams.assign(ok=scams[n] == scams["y_true"]).groupby("length")["ok"].agg(["sum", "count"])
                print(f"  {n}: " + ", ".join(f"{i} {int(v['sum'])}/{int(v['count'])}" for i, v in g.iterrows()))
    print(f"\nsaved {LOGS / 'runs.csv'}")


if __name__ == "__main__":
    main()
