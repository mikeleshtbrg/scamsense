"""Bootstrap 95% CI of chat-level macro-F1 on the real dev set (real scam chats only).

Resamples the real chats with replacement (fixed seed). macro-F1 is computed exactly as in
src/evaluation/evaluate.py: per-class F1 over the classes present in the resample's gold labels.
Also gives a paired CI of the difference to the reference run (same resampled chats for both).

Usage: python -X utf8 -m src.evaluation.bootstrap_ci
Output: results/metrics/bootstrap_real_dev.json
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import f1_score

from src.evaluation.evaluate import LABELS

METRIC_DIR = Path("results/metrics")
RUNS = ["rules", "tfidf", "tfidf_drop_prehook", "sbert", "llama_zs", "deberta_e1",
        "rules_nolookalike", "tfidf_nolookalike", "tfidf_drop_prehook_nolookalike", "sbert_nolookalike"]
REFERENCE = "rules_nolookalike"
N_BOOT, SEED = 2000, 42


def macro_f1(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    present = [lab for lab in LABELS if lab in set(y_true)]
    return float(np.mean(f1_score(y_true, y_pred, labels=present, average=None, zero_division=0)))


def load(run: str) -> pd.DataFrame | None:
    path = METRIC_DIR / f"{run}_real_test_per_chat.csv"
    if not path.exists():
        return None
    df = pd.read_csv(path)
    return df[df["source"] == "real"].sort_values("chat_id").reset_index(drop=True)


def main() -> None:
    data = {r: d for r in RUNS if (d := load(r)) is not None}
    ids = next(iter(data.values()))["chat_id"].tolist()
    for r, d in data.items():
        assert d["chat_id"].tolist() == ids, r
    y = next(iter(data.values()))["y_true"].to_numpy()
    rng = np.random.default_rng(SEED)
    idx = rng.integers(0, len(ids), size=(N_BOOT, len(ids)))
    n_fm = sum("fake_middleman" not in set(y[i]) for i in idx)

    boots = {r: np.array([macro_f1(y[i], d["final_pred"].to_numpy()[i]) for i in idx]) for r, d in data.items()}
    out = {"n_chats": len(ids), "n_boot": N_BOOT, "seed": SEED, "unit": "real scam chat (resampled with replacement)",
           "resamples_without_fake_middleman": int(n_fm), "reference_for_difference": REFERENCE, "runs": {}}
    for r, d in data.items():
        b = boots[r]
        entry = {"macro_f1": macro_f1(y, d["final_pred"].to_numpy()),
                 "ci95": [float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))]}
        if REFERENCE in boots and r != REFERENCE:
            diff = b - boots[REFERENCE]
            entry["diff_to_reference"] = {
                "point": entry["macro_f1"] - macro_f1(y, data[REFERENCE]["final_pred"].to_numpy()),
                "ci95": [float(np.percentile(diff, 2.5)), float(np.percentile(diff, 97.5))]}
        out["runs"][r] = entry
        print(f"{r:32s} {entry['macro_f1']:.3f} [{entry['ci95'][0]:.3f}, {entry['ci95'][1]:.3f}]"
              + (f"  diff vs {REFERENCE}: {entry['diff_to_reference']['point']:+.3f} "
                 f"[{entry['diff_to_reference']['ci95'][0]:+.3f}, {entry['diff_to_reference']['ci95'][1]:+.3f}]"
                 if "diff_to_reference" in entry else ""))
    (METRIC_DIR / "bootstrap_real_dev.json").write_text(json.dumps(out, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
