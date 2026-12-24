"""Descriptive checks behind the last version of the final slides. No model is run, no label or prediction changed.

    early_baselines  how early DeBERTa and few-shot Llama name the right scam type, and what is said just before the hook
    human_reference  each annotator alone against the settled label of the final set, and the scams agreed on from the start

Usage (repo root): python -X utf8 -m src.evaluation.post_final_v4
Output: results/experiment_logs/post_final/early_baselines.md and human_reference.md (and .json)
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from src.evaluation.final_intervals import OUT, PREDS
from src.evaluation.post_final_early import SETS, md, stable_from

DEBERTA = tuple(f"deberta_v1_lr2e5_noev_s{s}" for s in (42, 43, 44))
RUNS = {"DeBERTa (3 seeds)": DEBERTA, "Llama few-shot": ("llama_fs2_v2",), "TF-IDF + LR": ("v1_tfidf",)}
ADJUDICATION = Path("data/samples/real_test/final_test_v1_adjudication.csv")
NOTE = "Descriptive, added after the final run. No model was run and no label or prediction was changed."


def load(run: str, name: str) -> pd.DataFrame:
    return pd.read_csv(PREDS / SETS[name].format(run))


def scam_chats(d: pd.DataFrame) -> list[pd.DataFrame]:
    return [g for _, g in d[d["y_true"] != "legit"].groupby("chat_id")]


def pred_at(g: pd.DataFrame, k: int) -> str:
    return g.loc[g["k"] == k, "y_pred"].iloc[0]


def counts(chats: list[pd.DataFrame]) -> dict:
    """Scams of one run: right by the hook and kept, right at the hook, and right / any warning one message before it."""
    res = dict(kept=0, at_hook=0, later_hook=0, right_before=0, warned_before=0)
    for g in chats:
        hook, gold, stable = int(g["hook_msg"].iloc[0]), g["y_true"].iloc[0], stable_from(g)
        res["kept"] += stable is not None and stable <= hook
        res["at_hook"] += pred_at(g, hook) == gold
        if hook > 1:
            before = pred_at(g, hook - 1)
            res["later_hook"] += 1
            res["right_before"] += before == gold
            res["warned_before"] += before != "legit"
    return res


def early_baselines() -> list[dict]:
    rows = []
    for model, runs in RUNS.items():
        for name in SETS:
            per_run = [counts(scam_chats(load(r, name))) for r in runs]
            mean = lambda key: round(float(np.mean([c[key] for c in per_run])), 1)
            rows.append({"model": model, "set": name, "scams": len(scam_chats(load(runs[0], name))),
                         "by the hook, and kept": mean("kept"), "at the hook message": mean("at_hook"),
                         "scams with a hook after message 1": per_run[0]["later_hook"],
                         "right type one message before the hook": mean("right_before"),
                         "any warning one message before the hook": mean("warned_before")})
    return rows


def human_reference() -> dict:
    preds = [load(r, "final").sort_values(["chat_id", "k"]) for r in DEBERTA]
    last = [d.groupby("chat_id").tail(1).set_index("chat_id") for d in preds]
    gold = last[0]["y_true"]
    adj = pd.read_csv(ADJUDICATION, encoding="utf-8-sig").set_index("id")
    if not (adj["final_label"] == gold.loc[adj.index]).all():
        raise SystemExit("the adjudication file and the predictions disagree on a final label")
    labels = {x: gold.copy() for x in ("a", "b")}
    for x, s in labels.items():
        s.loc[adj.index] = adj[f"label_{x}"]
    scam = gold != "legit"
    agreed = [c for c in gold.index[scam] if labels["a"][c] == gold[c] and labels["b"][c] == gold[c]]
    both_scam = [c for c in gold.index if labels["a"][c] != "legit" and labels["b"][c] != "legit"]
    hooks = adj.loc[adj.index.isin(both_scam), ["hook_msg_a", "hook_msg_b"]]
    same_hook = len(both_scam) - int((hooks["hook_msg_a"] != hooks["hook_msg_b"]).sum())
    return {
        "annotators": {x: {"right": int((s[scam] == gold[scam]).sum()), "legit_called_scam": int((s[~scam] != "legit").sum()),
                           "different": {c: s[c] for c in gold.index if s[c] != gold[c]}} for x, s in labels.items()},
        "scams": int(scam.sum()), "legit": int((~scam).sum()),
        "deberta_right": round(float(np.mean([(t["y_pred"] == gold)[scam].sum() for t in last])), 1),
        "deberta_legit_called_scam": round(float(np.mean([(t["y_pred"] != "legit")[~scam].sum() for t in last])), 1),
        "agreed_from_start": agreed,
        "deberta_right_on_agreed": round(float(np.mean([(t["y_pred"] == gold).loc[agreed].sum() for t in last])), 1),
        "both_called_scam": len(both_scam), "same_hook_message": same_hook,
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    early, human = early_baselines(), human_reference()
    a, b = human["annotators"]["a"], human["annotators"]["b"]
    lines = ["# How early, with few-shot Llama and TF-IDF as baselines", "", NOTE, "Script: `src/evaluation/post_final_v4.py`.", "",
             "- **By the hook, and kept:** the last prediction is right, and the unbroken run of right predictions that ends there starts at or before the hook.",
             "- **At the hook message:** the prediction at the hook message is the right type. It may change later.",
             "- **One message before the hook:** only scams whose hook comes after message 1.", ""] + md(early) + [
             "DeBERTa is the mean of 3 seeds. In the final set few-shot Llama also warns in all 6 legit chats, so a warning before the hook is not proof that it found the scam."]
    table = [{"who": f"annotator {n}, alone", "scams with the final label": f"{v['right']} of {human['scams']}",
              "legit chats called a scam": f"{v['legit_called_scam']} of {human['legit']}",
              "different from the final label": ", ".join(f"{c} ({x})" for c, x in v["different"].items())}
             for n, v in (("A", a), ("B", b))]
    table.append({"who": "DeBERTa, last message", "scams with the final label": f"{human['deberta_right']} of {human['scams']}",
                  "legit chats called a scam": f"{human['deberta_legit_called_scam']} of {human['legit']}", "different from the final label": "mean of 3 seeds"})
    human_lines = ["# Human reference on the final set", "", NOTE, "Script: `src/evaluation/post_final_v4.py`.",
                   f"Source of the first labels: `{ADJUDICATION.as_posix()}`. A chat that is not in this file had the same label from both of us.", ""] + md(table) + [
                   "The human numbers are optimistic: the same two people settled the final labels, and one of them had transcribed the chats. "
                   "People read the whole chat, so the fair comparison is DeBERTa at the last message.", "",
                   f"**Scams where both of us gave the final label from the start:** {len(human['agreed_from_start'])} ({', '.join(human['agreed_from_start'])}). "
                   f"DeBERTa has the right type at the last message in {human['deberta_right_on_agreed']} of them.", "",
                   f"**Hook:** both of us called {human['both_called_scam']} chats a scam, and in {human['same_hook_message']} of them we marked the same message."]
    for name, res, text in (("early_baselines", early, lines), ("human_reference", human, human_lines)):
        (OUT / f"{name}.md").write_text("\n".join(text).rstrip() + "\n", encoding="utf-8")
        (OUT / f"{name}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
        print("\n".join(text), "\n")


if __name__ == "__main__":
    main()
