"""Descriptive checks behind the final slides, added after the final run. No model is run, no label or prediction changed.

    early          scams whose right type stands at or before the hook (and stays to the end), on the three sets
    final_10       right type and macro-F1 of the final set without final_10, and with its label from before commit b0b1da4
    hook_request   fake middleman chats of the final set: our hook against the first message that asks for the item
    ablation       DeBERTa with and without [EVENT] lines on the dev set, per seed, with a paired bootstrap interval

The item-request messages in ITEM_REQUEST were read by hand after the final run. They are not gold labels.

Usage (repo root): python -X utf8 -m src.evaluation.post_final_early
Output: results/experiment_logs/post_final/early.md and .json
"""

from __future__ import annotations

import json

import numpy as np
import pandas as pd

from src.evaluation.evaluate import per_chat_table
from src.evaluation.final_intervals import MODELS, N_BOOT, OUT, PREDS, SEED, macro_f1

SEEDS = (42, 43, 44)
SETS = {"synthetic test": "final_{}_test.csv", "dev": "{}_real_test.csv", "final": "final_{}_final_test.csv"}
DEB = "DeBERTa (3 seeds)"
ITEM_REQUEST = {"final_04": 77, "final_06": 67, "final_13": 150, "final_16": 58, "final_17": 99, "final_20": 114}


def stable_from(g: pd.DataFrame) -> int | None:
    """First message from which the right type stays to the last message. None if the last prediction is wrong."""
    g = g.sort_values("k")
    ok = (g["y_pred"] == g["y_true"]).to_numpy()
    if not ok[-1]:
        return None
    wrong = np.flatnonzero(~ok)
    return int(g["k"].iloc[wrong[-1] + 1 if len(wrong) else 0])


def early() -> list[dict]:
    rows = []
    for model, runs in MODELS.items():
        for name, f in SETS.items():
            hits, n = [], 0
            for r in runs:
                d = pd.read_csv(PREDS / f.format(r))
                chats = [g for _, g in d[d["y_true"] != "legit"].groupby("chat_id")]
                n = len(chats)
                hits.append(sum((s := stable_from(g)) is not None and s <= g["hook_msg"].iloc[0] for g in chats))
            rows.append({"model": model, "set": name, "scams": n, "right type at or before the hook": round(float(np.mean(hits)), 1),
                         "per seed": ", ".join(map(str, hits))})
    return rows


def final_10() -> list[dict]:
    rows = []
    for model, runs in MODELS.items():
        ts = [per_chat_table(pd.read_csv(PREDS / SETS["final"].format(r))).sort_values("chat_id") for r in runs]
        y, ids = ts[0]["y_true"].to_numpy(), ts[0]["chat_id"].to_numpy()
        rest, old = ids != "final_10", np.where(ids == "final_10", "fake_middleman", y)
        ps = [t["final_pred"].to_numpy() for t in ts]
        found = lambda gold: round(float(np.mean([((p == gold) & (gold != "legit")).sum() for p in ps])), 1)
        rows.append({"model": model, "right type /15": found(y), "per seed": ", ".join(str(int(((p == y) & (y != "legit")).sum())) for p in ps),
                     "right type /15, old label": found(old),
                     "macro-F1": round(float(np.mean([macro_f1(y, p) for p in ps])), 3),
                     "macro-F1 without final_10": round(float(np.mean([macro_f1(y[rest], p[rest]) for p in ps])), 3),
                     "macro-F1, old label": round(float(np.mean([macro_f1(old, p) for p in ps])), 3)})
    return rows


def hook_request() -> list[dict]:
    frames = [pd.read_csv(PREDS / SETS["final"].format(r)) for r in MODELS[DEB]]
    rows = []
    for chat, ask in ITEM_REQUEST.items():
        gs = [d[d["chat_id"] == chat] for d in frames]
        hook, st = int(gs[0]["hook_msg"].iloc[0]), [stable_from(g) for g in gs]
        rows.append({"chat": chat, "messages": len(gs[0]), "hook": hook, "item request": ask, "gap": ask - hook,
                     "right type stays from (seeds 42, 43, 44)": ", ".join("-" if s is None else str(s) for s in st),
                     "seeds in time for the request": sum(s is not None and s <= ask for s in st)})
    return rows


def ablation() -> dict:
    load = lambda r: per_chat_table(pd.read_csv(PREDS / SETS["dev"].format(r))).sort_values("chat_id")
    ev, no = ([load(f"deberta_v1_lr2e5_{x}s{s}") for s in SEEDS] for x in ("", "noev_"))
    y = ev[0]["y_true"].to_numpy()
    rng = np.random.default_rng(SEED)
    out = {}
    for name, ix, val in (("right type", np.flatnonzero(y != "legit"), lambda t: (t["final_pred"].to_numpy() == y).astype(float)),
                          ("false alarm", np.flatnonzero(y == "legit"),
                           lambda t: t["false_alarm"].fillna(False).astype(bool).to_numpy().astype(float))):
        a, b = (np.array([val(t) for t in ts]) for ts in (ev, no))
        diff = b.mean(0) - a.mean(0)
        draws = diff[rng.choice(ix, (N_BOOT, len(ix)))].sum(1)
        out[name] = {"of": len(ix), "with events, per seed": a[:, ix].sum(1).astype(int).tolist(),
                     "chat only, per seed": b[:, ix].sum(1).astype(int).tolist(), "difference": round(float(diff[ix].sum()), 2),
                     "ci95": [round(float(v), 2) for v in np.percentile(draws, [2.5, 97.5])]}
    return out


def md(rows: list[dict]) -> list[str]:
    head = list(rows[0])
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + \
           ["| " + " | ".join(str(r[h]) for h in head) + " |" for r in rows] + [""]


def main() -> None:
    res = {"early": early(), "final_10": final_10(), "hook_request": hook_request(), "ablation": ablation()}
    abl = [{"dev set": k, "of": v["of"], "with events, seeds 42, 43, 44": ", ".join(map(str, v["with events, per seed"])),
            "chat only, seeds 42, 43, 44": ", ".join(map(str, v["chat only, per seed"])), "mean difference": f"{v['difference']:+.1f}",
            "95% interval": "[{:+.1f}, {:+.1f}]".format(*v["ci95"])} for k, v in res["ablation"].items()]
    lines = ["# How early, one relabeled chat, and the events ablation", "",
             "Descriptive, added after the final run. No model was run and no label or prediction was changed.",
             "Script: `src/evaluation/post_final_early.py`.", "",
             "## Right type at or before the hook, and kept to the last message", ""] + md(res["early"]) + [
             "The one final scam that DeBERTa names in time, in every seed, is `final_10`. With its earlier label it is 0 of 15.", "",
             "## Final set and `final_10`", "",
             "`final_10` is the only impersonation chat, so it is one quarter of the 4-class macro-F1. Both of us changed its label "
             "from fake_middleman to impersonation in commit b0b1da4, before any model predicted this set.", ""] + md(res["final_10"]) + [
             "## Hook against the first request for the item", "",
             "The hook of a fake middleman chat is the first proposal of the middleman (`docs/labeling_guide.md`). In 6 of the 11 "
             "chats the request to send the item comes much later. The request messages were read by hand after the run.", ""] + md(res["hook_request"]) + [
             "## Events ablation on the dev set", "",
             f"Paired bootstrap over chats ({N_BOOT:,} draws, seed {SEED}), each chat is the mean over the seeds. The 21 scams are "
             "real, the 18 legit chats were written by LLMs. The dev set was used to choose the chat-only model.", ""] + md(abl)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "early.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    (OUT / "early.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
