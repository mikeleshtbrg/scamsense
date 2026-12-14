"""Stratified bootstrap and count summaries on the real dev set (39 chats: 21 real scams + 18 other-LLM legit).

Stratified: chats are resampled with replacement inside each true scam type, so every type is
present in every resample (the plain bootstrap in bootstrap_ci.py can drop fake_middleman, which has 2 chats).
Also writes, per model: scams warned / right type (of 21), other-LLM legit flagged (of 18), synthetic val
legit flagged (of 81); agreement of final labels with DeBERTa; a split by chat length (1-2 messages vs longer);
and the bar under a false-alarm cap (at most 8 of 81 val legit and 2 of 18 other-LLM legit).

Usage: python -X utf8 -m src.evaluation.bootstrap_ci_stratified
Output: results/metrics/bootstrap_real_dev_stratified.json
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from src.evaluation.bootstrap_ci import macro_f1

METRIC_DIR = Path("results/metrics")
CHATS = Path("data/processed/splits/real_test_chats.jsonl")
RUNS = {  # run name -> val metrics file with the same model and link setting
    "rules_nolookalike": "rules_nolookalike_val",
    "tfidf_drop_prehook_nolookalike": "tfidf_drop_prehook_nolookalike_val",
    "tfidf_nolookalike": "tfidf_nolookalike_val",
    "sbert_nolookalike": "sbert_nolookalike_val",
    "llama_zs": "llama_zs_val",
    "deberta_e1": "deberta_e1_val",
}
BAR_REFERENCE = "llama_zs"  # the bar: best baseline under the false-alarm cap
N_VAL_LEGIT, CAP_VAL, CAP_OTHER = 81, 8, 2
N_BOOT, SEED = 2000, 42


def main() -> None:
    chats = pd.read_json(CHATS, lines=True)
    n_msgs = dict(zip(chats["chat_id"], chats["messages"].map(len)))
    per = {r: pd.read_csv(METRIC_DIR / f"{r}_real_test_per_chat.csv").sort_values("chat_id").reset_index(drop=True)
           for r in RUNS}
    real = {r: d[d["source"] == "real"].reset_index(drop=True) for r, d in per.items()}
    y = real["deberta_e1"]["y_true"].to_numpy()
    ids = real["deberta_e1"]["chat_id"].tolist()
    short = np.array([n_msgs[c] <= 2 for c in ids])
    hook = real["deberta_e1"]["hook_msg"].to_numpy()

    rng = np.random.default_rng(SEED)
    strata = [np.flatnonzero(y == t) for t in sorted(set(y))]
    idx = np.array([np.concatenate([rng.choice(s, size=len(s), replace=True) for s in strata]) for _ in range(N_BOOT)])
    boots = {r: np.array([macro_f1(y[i], d["final_pred"].to_numpy()[i]) for i in idx]) for r, d in real.items()}

    out = {"n_real_scams": len(ids), "n_other_llm_legit": int((per["deberta_e1"]["source"] != "real").sum()),
           "n_boot": N_BOOT, "seed": SEED, "strata": {t: int((y == t).sum()) for t in sorted(set(y))},
           "real_scams_1_2_messages": int(short.sum()),
           "real_hook_at_message_1": int((hook == 1).sum()), "real_hook_at_message_1_or_2": int((hook <= 2).sum()),
           "runs": {}}
    for r, d in real.items():
        other = per[r][per[r]["source"] != "real"]
        val = json.loads((METRIC_DIR / f"{RUNS[r]}.json").read_text(encoding="utf-8"))["metrics"]["all"]
        p = d["final_pred"].to_numpy()
        b = boots[r]
        e = {"macro_f1": macro_f1(y, p), "ci95_stratified": [float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))],
             "warned_of_21": int((p != "legit").sum()), "right_type_of_21": int((p == y).sum()),
             "other_llm_legit_flagged_of_18": int(other["false_alarm"].fillna(0).astype(bool).sum()),
             "val_legit_flagged_of_81": int(round(val["false_alarms"]["chat_rate"] * N_VAL_LEGIT)),
             "short_right_type": int((p == y)[short].sum()), "short_warned": int((p != "legit")[short].sum()),
             "long_right_type": int((p == y)[~short].sum()), "long_warned": int((p != "legit")[~short].sum())}
        if r != "deberta_e1":
            e["same_final_label_as_deberta_of_21"] = int((p == real["deberta_e1"]["final_pred"].to_numpy()).sum())
        if r != BAR_REFERENCE:
            diff = b - boots[BAR_REFERENCE]
            e["diff_to_" + BAR_REFERENCE] = {"point": e["macro_f1"] - macro_f1(y, real[BAR_REFERENCE]["final_pred"].to_numpy()),
                                             "ci95": [float(np.percentile(diff, 2.5)), float(np.percentile(diff, 97.5))]}
        out["runs"][r] = e
    capped = [r for r, e in out["runs"].items() if r != "deberta_e1"
              and e["val_legit_flagged_of_81"] <= CAP_VAL and e["other_llm_legit_flagged_of_18"] <= CAP_OTHER]
    out["bar_rule"] = f"baseline with <= {CAP_VAL}/81 val legit and <= {CAP_OTHER}/18 other-LLM legit flagged; ranked by right type, then macro-F1"
    out["bar_candidates"] = capped
    out["bar"] = max(capped, key=lambda r: (out["runs"][r]["right_type_of_21"], out["runs"][r]["macro_f1"])) if capped else None
    (METRIC_DIR / "bootstrap_real_dev_stratified.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "runs"}, indent=1))
    for r, e in out["runs"].items():
        print(r, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in e.items() if not isinstance(v, (list, dict))},
              [round(x, 3) for x in e["ci95_stratified"]])


if __name__ == "__main__":
    main()
