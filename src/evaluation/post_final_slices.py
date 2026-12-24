"""Descriptive slices of saved predictions, added after the final run. No model is run or changed.

    length      right-type rate by chat length (synthetic test) and by whether the hook message is still in the
                512-token input at the last message (synthetic test and final set)
    type_mix    synthetic test results per type, weighted to the type mix of the final set
    alert_time  dev alert time without the scams that open with the hook, and the first warning of any type
                against the hook (dev and final)

Rule for reading them: they describe the frozen final run and change no model, setting or label. The final set is only
sliced, never used for a choice.

Usage (repo root; `length` needs data/processed/splits, with final_test_prefixes.jsonl from src.data.build_final_test):
    python -X utf8 -m src.evaluation.post_final_slices
Output: results/experiment_logs/post_final/{length,type_mix,alert_time}.md and .json
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from src.evaluation.evaluate import SCAM_LABELS, per_chat_table

PREDS, SPLITS = Path("results/predictions"), Path("data/processed/splits")
OUT = Path("results/experiment_logs/post_final")
NOTE = "Descriptive, added after the final run. No model, setting or label was changed. Counts are mean over seeds."
DEB = [f"deberta_v1_lr2e5_noev_s{s}" for s in (42, 43, 44)]
MODELS = {"DeBERTa (3 seeds)": DEB, "Llama zero-shot": ["llama_zs_v2"], "Llama few-shot": ["llama_fs2_v2"]}
FILES = {"dev": "{}_real_test.csv", "final": "final_{}_final_test.csv", "test": "final_{}_test.csv"}
BANDS = [("1-5", 1, 5), ("6-20", 6, 20), ("21+", 21, 10**6)]


def load(run: str, which: str) -> pd.DataFrame:
    return pd.read_csv(PREDS / FILES[which].format(run))


def scams(runs: list[str], which: str) -> pd.DataFrame:
    """One row per scam chat: type, hook, length, share of seeds with the right type and with any warning at the end."""
    parts = []
    for r in runs:
        t = per_chat_table(load(r, which))
        t = t[t["y_true"] != "legit"].set_index("chat_id")
        parts.append(t.assign(right=(t["final_pred"] == t["y_true"]).astype(float),
                              warned=(t["final_pred"] != "legit").astype(float)))
    out = parts[0][["y_true", "hook_msg", "n_prefixes"]].copy()
    out["right"] = sum(p["right"] for p in parts) / len(parts)
    out["warned"] = sum(p["warned"] for p in parts) / len(parts)
    return out


def hook_in_input(split: str) -> pd.Series:
    """True when the hook message is still in the text of the last prefix (newest 512 tokens)."""
    last = {}
    for line in open(SPLITS / f"{split}_prefixes.jsonl", encoding="utf-8"):
        p = json.loads(line)
        last[p["chat_id"]] = p
    out = {}
    for cid, p in last.items():
        if p["hook_msg"] is not None:
            kept = sum(l.startswith("<USER") for l in p["text"].split("\n"))
            out[cid] = p["hook_msg"] > p["k"] - kept
    return pd.Series(out)


def write(name: str, title: str, tables: list[tuple[str, pd.DataFrame]], text: list[str]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    lines = [f"# {title}", "", NOTE, "Script: `src/evaluation/post_final_slices.py`.", ""]
    for head, df in tables:
        lines += [f"## {head}", "", "| " + " | ".join(df.columns) + " |", "|" + "---|" * len(df.columns)]
        lines += ["| " + " | ".join("" if x is None else str(x) for x in r) + " |" for r in df.itertuples(index=False)]
        lines.append("")
    (OUT / f"{name}.md").write_text("\n".join(lines + text) + "\n", encoding="utf-8")
    (OUT / f"{name}.json").write_text(json.dumps({h: d.to_dict("records") for h, d in tables}, indent=1,
                                                 ensure_ascii=False), encoding="utf-8")
    print("\n".join(lines + text))


def rate(d: pd.DataFrame, col: str = "right") -> dict:
    n = len(d)
    return {"scams": n, "right type": round(float(d[col].sum()), 1), "share": f"{d[col].mean():.1%}" if n else "-"}


def length() -> None:
    bands, inside = [], []
    for name, runs in MODELS.items():
        t = scams(runs, "test")
        bands += [{"model": name, "messages": b, **rate(t[t["n_prefixes"].between(lo, hi)])} for b, lo, hi in BANDS]
        for which, split, label in (("test", "test", "synthetic test"), ("final", "final_test", "final set")):
            t = scams(runs, which)
            t["inside"] = hook_in_input(split).reindex(t.index).astype(bool)
            sub = [("in the input", t[t["inside"]]), ("outside the input", t[~t["inside"]])]
            if which == "test":        # the long chats alone: the fair comparison for the hook position
                sub += [("in the input, 21+ messages", t[t["inside"] & (t["n_prefixes"] >= 21)])]
            inside += [{"model": name, "set": label, "hook at the last message": h, **rate(d),
                        "any warning": round(float(d["warned"].sum()), 1)} for h, d in sub]
    write("length", "Chat length and the 512-token input",
          [("Synthetic test, by chat length", pd.DataFrame(bands)),
           ("Is the hook message still in the input at the last message?", pd.DataFrame(inside))], [])


def type_mix() -> None:
    mix = scams(DEB, "final")["y_true"].value_counts()
    rows, text = [], []
    for name, runs in MODELS.items():
        per_type = scams(runs, "test").groupby("y_true")["right"].agg(["mean", "size"])
        weighted = sum(per_type.loc[t, "mean"] * n for t, n in mix.items()) / mix.sum()
        fin = scams(runs, "final")["right"]
        rows.append({"model": name, **{t: f"{per_type.loc[t, 'mean']:.1%} of {per_type.loc[t, 'size']}"
                                       for t in SCAM_LABELS},
                     "synthetic test, own mix": f"{scams(runs, 'test')['right'].mean():.1%}",
                     "synthetic test, final mix": f"{weighted:.1%}", "final set": f"{fin.mean():.1%}"})
    text.append("Final mix: " + ", ".join(f"{n} {t}" for t, n in mix.items()) + ".")
    write("type_mix", "Synthetic test weighted to the type mix of the final set",
          [("Scams with the right type", pd.DataFrame(rows))], text)


def median(values) -> float | None:
    v = [x for x in values if x is not None and not pd.isna(x)]
    return float(np.median(v)) if v else None


def alert_time() -> None:
    rows, first = [], []
    for name, runs in MODELS.items():
        for which in ("dev", "final"):
            for only_late in (False, True):
                stats, fw = [], []
                for r in runs:
                    df = load(r, which)
                    t = per_chat_table(df)
                    t = t[t["y_true"] != "legit"]
                    if only_late:
                        t = t[t["hook_msg"] > 1]
                    a = t["alert_exact"].dropna().astype(float)
                    stats.append((len(t), len(a), median(a), int((a <= 0).sum())))
                    d = df[df["chat_id"].isin(t["chat_id"]) & (df["y_pred"] != "legit")]
                    f = (d.groupby("chat_id")["k"].min() - t.set_index("chat_id")["hook_msg"]).dropna()
                    fw.append((len(t), len(f), median(f), int((f < 0).sum()), int((f == 0).sum()), int((f > 0).sum())))
                kind = "hook after message 1" if only_late else "all"
                if which == "final" and only_late:
                    continue           # no final scam opens with the hook
                s, f = np.array(stats, float).mean(0).round(1), np.array(fw, float).mean(0).round(1)
                rows.append({"model": name, "set": which, "scams": kind, "n": int(s[0]), "right type at the end": s[1],
                             "median (messages after the hook)": s[2], "at or before the hook": s[3]})
                first.append({"model": name, "set": which, "scams": kind, "n": int(f[0]), "ever warned": f[1],
                              "median (messages after the hook)": f[2], "before the hook": f[3], "at the hook": f[4],
                              "after the hook": f[5], "never warned": round(f[0] - f[1], 1)})
    write("alert_time", "Alert time: the stable right type, and the first warning of any type",
          [("First message from which the right type stays (only scams that end with the right type)", pd.DataFrame(rows)),
           ("First warning of any scam type, even if it later goes away or has the wrong type", pd.DataFrame(first))],
          ["An early first warning is not proof that the model saw the scam: it also warns in legit chats "
           "(DeBERTa: 5.7 of 6 on the final set, 3.7 of 18 on dev)."])


if __name__ == "__main__":
    length()
    type_mix()
    alert_time()
