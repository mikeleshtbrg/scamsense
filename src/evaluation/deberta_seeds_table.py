"""Mean ± sd over seeds for DeBERTa configs on dataset v1.0, and the choice between them.

A config is a run name without its seed suffix, e.g. deberta_v1_lr2e5_cw -> deberta_v1_lr2e5_cw_s42 / _s43 / _s44.
Reads the same files as deberta_runs_table (results/metrics, results/predictions, the training logs) and writes
    results/experiment_logs/deberta/seeds_runs.csv          one row per run (per seed) + the Llama zero-shot v2 row
    results/experiment_logs/deberta/seeds_summary.csv       one row per config: mean and sd of every number
    results/experiment_logs/deberta/seeds_real_by_chat.csv  every real chat: label, length, label of every run

The rule (written before seeds 43 and 44 were trained, see deberta_v1_seeds_rule.md):
    1. false-alarm cap on the mean over seeds: val false-alarm rate <= 10%, real legit alarms <= 2 of 18;
    2. among the configs under the cap, the higher mean chat macro-F1 on xgen_val;
    3. if both are under the cap and the gap is smaller than the larger sd, the earlier choice (KEEP) stays.
sd is the sample sd (ddof=1).

Usage (repo root):
    python -m src.evaluation.deberta_seeds_table --configs deberta_v1_lr2e5_cw deberta_v1_lr2e5 --seeds 42 43 44
"""

from __future__ import annotations

import argparse

import pandas as pd

from src.evaluation.deberta_runs_table import LOGS, REAL_LEGIT_CAP, REFERENCE, VAL_CAP, real_by_chat, row

KEEP = "deberta_v1_lr2e5_cw"          # the config chosen on seed 42
NUM = ["val_chat_f1", "val_fa_rate", "xgen_chat_f1", "xgen_fa_n", "real_chat_f1", "real_detected_n",
       "real_legit_fa_n", "xgen_fake_middleman_recall", "stopped_at_epoch", "train_min"]


def count(s: str | float) -> float | None:
    """'10/21' -> 10."""
    return float(str(s).split("/")[0]) if isinstance(s, str) and "/" in s else None


def fmt(m: float, s: float, digits: int) -> str:
    return f"{m:.{digits}f} ± {s:.{digits}f}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--configs", nargs="+", required=True)
    ap.add_argument("--seeds", nargs="+", type=int, default=[42, 43, 44])
    args = ap.parse_args()

    rows = []
    for c in args.configs:
        for s in args.seeds:
            r = row(f"{c}_s{s}")
            if r.get("xgen_chat_f1") is None or r.get("real_chat_f1") is None:
                raise SystemExit(f"missing metrics for {c}_s{s}: results/metrics/{c}_s{s}_*.json")
            r["config"] = c
            rows.append(r)
    ref = row(REFERENCE)
    ref["config"] = REFERENCE
    runs = pd.DataFrame(rows + [ref])
    runs["xgen_fa_n"] = runs["xgen_fa"].map(count)
    runs["real_detected_n"] = runs["real_detected"].map(count)
    LOGS.mkdir(parents=True, exist_ok=True)
    runs.to_csv(LOGS / "seeds_runs.csv", index=False)

    per = runs[runs["config"] != REFERENCE]
    print("per seed:")
    cols = ["run", "stopped_at_epoch", "val_fa", "xgen_chat_f1", "xgen_fa", "real_chat_f1", "real_detected",
            "real_legit_fa", "under_cap"]
    print(per[cols].to_string(index=False))

    summ = []
    for c, g in per.groupby("config", sort=False):
        d = {"config": c, "n_seeds": len(g), "seeds_under_cap": int(g["under_cap"].sum())}
        for k in NUM:
            v = pd.to_numeric(g[k], errors="coerce")
            d[f"{k}_mean"], d[f"{k}_sd"] = round(v.mean(), 4), round(v.std(ddof=1), 4)
        d["under_cap_mean"] = d["val_fa_rate_mean"] <= VAL_CAP and d["real_legit_fa_n_mean"] <= REAL_LEGIT_CAP
        summ.append(d)
    summ = pd.DataFrame(summ)
    summ.to_csv(LOGS / "seeds_summary.csv", index=False)

    print(f"\nmean ± sd over seeds {args.seeds} (sample sd):")
    print("| config | val alarms (rate) | xgen_val F1 | xgen alarms /55 | real F1 | real scams found /21 "
          "| real legit alarms /18 | seeds under cap | under cap (mean) |")
    print("|---|---|---|---|---|---|---|---|---|")
    for _, d in summ.iterrows():
        print(f"| {d['config']} | {fmt(d['val_fa_rate_mean'], d['val_fa_rate_sd'], 3)} "
              f"| {fmt(d['xgen_chat_f1_mean'], d['xgen_chat_f1_sd'], 3)} | {fmt(d['xgen_fa_n_mean'], d['xgen_fa_n_sd'], 1)} "
              f"| {fmt(d['real_chat_f1_mean'], d['real_chat_f1_sd'], 3)} "
              f"| {fmt(d['real_detected_n_mean'], d['real_detected_n_sd'], 1)} "
              f"| {fmt(d['real_legit_fa_n_mean'], d['real_legit_fa_n_sd'], 1)} "
              f"| {d['seeds_under_cap']}/{d['n_seeds']} | {'yes' if d['under_cap_mean'] else 'no'} |")
    print(f"| Llama zero-shot v2 (one run) | {ref.get('val_fa')}* | {ref['xgen_chat_f1']} | {ref['xgen_fa']} "
          f"| {ref['real_chat_f1']} | {ref['real_detected']} | {ref['real_legit_fa']} | - | - |")
    print("* Llama was evaluated on the earlier val.")

    cand = summ[summ["under_cap_mean"]].sort_values("xgen_chat_f1_mean", ascending=False)
    if cand.empty:
        print("\nno config is under the false-alarm cap on the mean: nothing is chosen by F1")
    else:
        best = cand.iloc[0]
        note = ""
        if len(cand) > 1:
            second = cand.iloc[1]
            gap = best["xgen_chat_f1_mean"] - second["xgen_chat_f1_mean"]
            if gap < max(best["xgen_chat_f1_sd"], second["xgen_chat_f1_sd"]) and KEEP in set(cand["config"]):
                best = cand[cand["config"] == KEEP].iloc[0]
                note = f" (gap {gap:.3f} is smaller than the larger sd: no difference, the earlier choice stays)"
        print(f"\nchosen: {best['config']}{note}")
        for k, lab in (("xgen_chat_f1", "xgen_val"), ("real_chat_f1", "real")):
            m, s, r = best[f"{k}_mean"], best[f"{k}_sd"], ref[k]
            verdict = "clearly above" if m - s > r else "above" if m > r else "below"
            print(f"  {lab}: {fmt(m, s, 3)} vs Llama {r} -> {verdict}")

    rb = real_by_chat(list(per["run"]))
    if rb is not None:
        rb.to_csv(LOGS / "seeds_real_by_chat.csv", index=False)
        scams = rb[rb["source"] == "real"]
        print("\nreal scams found, by length:")
        for n in per["run"]:
            g = scams.assign(ok=scams[n] == scams["y_true"]).groupby("length")["ok"].agg(["sum", "count"])
            print(f"  {n}: " + ", ".join(f"{i} {int(v['sum'])}/{int(v['count'])}" for i, v in g.iterrows()))
    print(f"\nsaved {LOGS / 'seeds_runs.csv'}, {LOGS / 'seeds_summary.csv'}")


if __name__ == "__main__":
    main()
