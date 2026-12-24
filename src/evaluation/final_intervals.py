"""95% intervals for the final set and the dev set. Descriptive, added after the final run.

Bootstrap over chats: scams (and legit chats) are drawn with replacement, and each chat carries its mean over the seeds
of the model, so the interval covers which chats were collected, not only the seeds. Every model is scored on the same
draws, so differences between models are paired. When every chat of a group has the same result (6 of 6), the bootstrap
has no width; the exact Clopper-Pearson interval is given next to it for one-run models and for such cases.

Usage (repo root): python -X utf8 -m src.evaluation.final_intervals
Output: results/experiment_logs/post_final/intervals.md and .json
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import beta

from src.evaluation.evaluate import LABELS, per_chat_table

PREDS, OUT = Path("results/predictions"), Path("results/experiment_logs/post_final")
FILES = {"final": "final_{}_final_test.csv", "dev": "{}_real_test.csv"}
MODELS = {
    "Keyword rules": ["v1_rules"], "TF-IDF + LR": ["v1_tfidf"], "TF-IDF + LR, no pre-hook": ["tfidf_v1"],
    "MiniLM + LR": ["v1_sbert"], "Llama zero-shot": ["llama_zs_v2"], "Llama few-shot": ["llama_fs2_v2"],
    "Qwen + LoRA": ["qwen25_05b_lora_noev_s42"],
    "DeBERTa (3 seeds)": [f"deberta_v1_lr2e5_noev_s{s}" for s in (42, 43, 44)],
}
N_BOOT, SEED = 10_000, 42


def exact(x: int, n: int) -> list[float]:
    lo = 0.0 if x == 0 else beta.ppf(0.025, x, n - x + 1)
    hi = 1.0 if x == n else beta.ppf(0.975, x + 1, n - x)
    return [float(lo), float(hi)]


def macro_f1(y: np.ndarray, p: np.ndarray) -> float:
    f = []
    for lab in LABELS:
        if (y == lab).any():
            tp = ((y == lab) & (p == lab)).sum()
            f.append(2 * tp / ((y == lab).sum() + (p == lab).sum()))
    return float(np.mean(f))


def main() -> None:
    result = {}
    lines = ["# 95% intervals, final set and dev set", "",
             "Descriptive, added after the final run. Script: `src/evaluation/final_intervals.py`. Bootstrap over chats "
             f"({N_BOOT:,} draws, seed {SEED}), each chat is the mean over the seeds. Counts of chats; [low, high].", ""]
    for which in ("final", "dev"):
        tabs = {m: [per_chat_table(pd.read_csv(PREDS / FILES[which].format(r))).sort_values("chat_id") for r in runs]
                for m, runs in MODELS.items()}
        y = tabs["DeBERTa (3 seeds)"][0]["y_true"].to_numpy()
        scam, legit = np.flatnonzero(y != "legit"), np.flatnonzero(y == "legit")
        rng = np.random.default_rng(SEED)
        ds, dl = (rng.choice(ix, (N_BOOT, len(ix))) for ix in (scam, legit))
        rows, boots = {}, {}
        for m, ts in tabs.items():
            fin = [t["final_pred"].to_numpy() for t in ts]
            per = {"right type": (np.mean([p == y for p in fin], 0), ds),
                   "any warning": (np.mean([p != "legit" for p in fin], 0), ds),
                   "false alarm": (np.mean([t["false_alarm"].fillna(False).astype(bool).to_numpy() for t in ts], 0), dl),
                   "still flagged": (np.mean([p != "legit" for p in fin], 0), dl)}
            rows[m] = {}
            for k, (v, draw) in per.items():
                ix, b = (scam if draw is ds else legit), v[draw].sum(1)
                boots[m, k] = b
                rows[m][k] = {"count": float(v[ix].sum()), "of": len(ix), "ci95": np.percentile(b, [2.5, 97.5]).tolist()}
                if len(ts) == 1:
                    rows[m][k]["exact95_share"] = exact(int(v[ix].sum()), len(ix))
            f1 = np.array([np.mean([macro_f1(y[i], p[i]) for p in fin])
                           for i in np.concatenate([ds, dl], 1)[:2000]])
            rows[m]["macro-F1"] = {"value": float(np.mean([macro_f1(y, p) for p in fin])),
                                   "ci95": np.percentile(f1, [2.5, 97.5]).tolist()}
        diffs = {}
        for other in ("Llama few-shot", "Llama zero-shot"):
            for k in ("right type", "false alarm"):
                d = boots["DeBERTa (3 seeds)", k] - boots[other, k]
                diffs[f"DeBERTa - {other}, {k}"] = {
                    "difference": rows["DeBERTa (3 seeds)"][k]["count"] - rows[other][k]["count"],
                    "ci95": np.percentile(d, [2.5, 97.5]).tolist(), "share of draws above 0": float((d > 0).mean())}
        result[which] = {"models": rows, "paired_differences": diffs}
        n, m_ = len(scam), len(legit)
        lines += [f"## {which}: {n} scams, {m_} legit chats", "",
                  f"| model | right type /{n} | any warning /{n} | false alarm /{m_} | flagged at the last message /{m_} | macro-F1 |",
                  "|---|---|---|---|---|---|"]
        fmt = lambda c: f"{c['count']:.1f} [{c['ci95'][0]:.1f}, {c['ci95'][1]:.1f}]"
        for m, r in rows.items():
            lines.append(f"| {m} | " + " | ".join(fmt(r[k]) for k in ("right type", "any warning", "false alarm",
                         "still flagged")) + f" | {r['macro-F1']['value']:.3f} [{r['macro-F1']['ci95'][0]:.3f}, "
                         f"{r['macro-F1']['ci95'][1]:.3f}] |")
        lines += ["", "| paired difference, chats | value | 95% interval | draws above 0 |", "|---|---|---|---|"]
        lines += [f"| {k} | {v['difference']:+.1f} | [{v['ci95'][0]:+.1f}, {v['ci95'][1]:+.1f}] | "
                  f"{v['share of draws above 0']:.0%} |" for k, v in diffs.items()]
        lines.append("")
    e = exact(6, 6)
    lines += [f"6 of 6 has no bootstrap width. Exact (Clopper-Pearson) 95% interval for 6 of 6: {e[0]:.0%} to {e[1]:.0%}."]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "intervals.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (OUT / "intervals.json").write_text(json.dumps(result, indent=1), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
