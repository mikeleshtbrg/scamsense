"""Shared evaluation for every ScamSense model (baselines and trained models).

Input: one row per prefix, with these columns
    chat_id   id of the chat
    k         number of messages in the prefix (1-based, [EVENT] lines not counted)
    y_true    gold label of the chat (same on every prefix of the chat)
    y_pred    the model's label for this prefix
    hook_msg  1-based index of the hook message; empty for legit
    source    optional: "real" / "synthetic", to report them separately

Every chat must have one row for every prefix k = 1..n (no missing rows),
so a partial predictions file cannot give better metrics than it should.

Metrics
    prefix_level   macro-F1 and per-class F1 over all prefixes
                   (macro-F1 averages the classes that have gold examples in the data)
    chat_level     macro-F1 and per-class F1 on the last prefix of each chat
    false_alarms   legit chats: share of prefixes, and share of chats with at least
                   one prefix, predicted as a scam class
    alert_time     scam chats: k of the first prefix from which the prediction is
                   correct and stays correct, minus hook_msg.
                   0 = warned at the hook, negative = before it. A chat whose last
                   prediction is wrong is "missed" and has no alert time.
                   "exact" needs the right scam class; "any_scam" accepts any
                   non-legit class.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import f1_score

LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]
SCAM_LABELS = LABELS[1:]
REQUIRED = ["chat_id", "k", "y_true", "y_pred", "hook_msg"]


def _check(df: pd.DataFrame) -> pd.DataFrame:
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"missing columns: {missing}")
    df = df.copy()
    df["k"] = df["k"].astype(int)
    bad = set(df["y_true"]).union(df["y_pred"]) - set(LABELS)
    if bad:
        raise ValueError(f"unknown labels: {sorted(bad)}")
    if df.duplicated(["chat_id", "k"]).any():
        raise ValueError("the same (chat_id, k) appears twice")
    per_chat = df.groupby("chat_id").agg(
        n_true=("y_true", "nunique"), n_hook=("hook_msg", lambda s: s.nunique(dropna=False))
    )
    if (per_chat["n_true"] > 1).any() or (per_chat["n_hook"] > 1).any():
        raise ValueError("y_true and hook_msg must be the same on every prefix of a chat")
    if (df["k"] < 1).any():
        raise ValueError("k counts messages from 1")
    ks = df.groupby("chat_id")["k"].agg(["min", "max", "size"])
    gaps = ks[(ks["min"] != 1) | (ks["max"] != ks["size"])]
    if len(gaps):
        raise ValueError(
            f"{len(gaps)} chats do not have every prefix k = 1..n "
            f"(missing prediction rows), e.g. {list(gaps.index[:3])}"
        )
    legit = df["y_true"] == "legit"
    if df.loc[legit, "hook_msg"].notna().any():
        raise ValueError("legit chats must have an empty hook_msg")
    if df.loc[~legit, "hook_msg"].isna().any():
        raise ValueError("scam chats need a hook_msg")
    return df.sort_values(["chat_id", "k"]).reset_index(drop=True)


def _f1(y_true, y_pred) -> dict:
    """Per-class F1 for the 5 classes. A class with no gold examples here gets None
    and is left out of macro-F1, so a small subset is not punished for a class it lacks."""
    per_class = f1_score(y_true, y_pred, labels=LABELS, average=None, zero_division=0)
    present = set(y_true)
    scores = {lab: (float(f) if lab in present else None) for lab, f in zip(LABELS, per_class)}
    used = [f for f in scores.values() if f is not None]
    return {
        "n": int(len(y_true)),
        "macro_f1": float(np.mean(used)) if used else None,
        "classes_in_macro": [lab for lab in LABELS if lab in present],
        "per_class_f1": scores,
    }


def _first_stable(ks: list[int], ok: list[bool]):
    """k of the first prefix from which every prediction is correct; None if the last is wrong."""
    first = None
    for k, good in zip(reversed(ks), reversed(ok)):
        if not good:
            break
        first = k
    return first


def _summary(values: list) -> dict:
    found = [v for v in values if v is not None]
    return {
        "n_chats": len(values),
        "detected": len(found),
        "detection_rate": len(found) / len(values) if values else None,
        "mean": float(np.mean(found)) if found else None,
        "median": float(np.median(found)) if found else None,
        "share_at_or_before_hook": (sum(v <= 0 for v in found) / len(found)) if found else None,
    }


def per_chat_table(df: pd.DataFrame) -> pd.DataFrame:
    """One row per chat: final prediction, false alarm flag, alert times."""
    df = _check(df)
    rows = []
    for chat_id, g in df.groupby("chat_id", sort=False):
        y = g["y_true"].iloc[0]
        ks = g["k"].tolist()
        preds = g["y_pred"].tolist()
        row = {"chat_id": chat_id, "y_true": y, "final_pred": preds[-1], "n_prefixes": len(ks)}
        if "source" in g.columns:
            row["source"] = g["source"].iloc[0]
        if y == "legit":
            row["hook_msg"] = None
            row["false_alarm"] = any(p != "legit" for p in preds)
            row["alert_exact"] = row["alert_any_scam"] = None
        else:
            hook = int(g["hook_msg"].iloc[0])
            row["hook_msg"] = hook
            row["false_alarm"] = None
            for name, ok in (
                ("alert_exact", [p == y for p in preds]),
                ("alert_any_scam", [p != "legit" for p in preds]),
            ):
                first = _first_stable(ks, ok)
                row[name] = None if first is None else first - hook
        rows.append(row)
    return pd.DataFrame(rows)


def evaluate(df: pd.DataFrame) -> dict:
    """All metrics for one set of predictions (one row per prefix)."""
    df = _check(df)
    chats = per_chat_table(df)
    last = df.groupby("chat_id").tail(1)
    legit_rows = df[df["y_true"] == "legit"]
    legit_chats = chats[chats["y_true"] == "legit"]
    scam_chats = chats[chats["y_true"] != "legit"]

    def alerts(col, sub):
        return [None if pd.isna(v) else int(v) for v in sub[col]]

    return {
        "prefix_level": _f1(df["y_true"], df["y_pred"]),
        "chat_level": _f1(last["y_true"], last["y_pred"]),
        "false_alarms": {
            "n_legit_chats": int(len(legit_chats)),
            "prefix_rate": float((legit_rows["y_pred"] != "legit").mean()) if len(legit_rows) else None,
            "chat_rate": float(legit_chats["false_alarm"].astype(bool).mean()) if len(legit_chats) else None,
        },
        "alert_time": {
            "exact": _summary(alerts("alert_exact", scam_chats)),
            "any_scam": _summary(alerts("alert_any_scam", scam_chats)),
            "exact_per_class": {
                lab: _summary(alerts("alert_exact", scam_chats[scam_chats["y_true"] == lab]))
                for lab in SCAM_LABELS
            },
        },
    }


def evaluate_all(df: pd.DataFrame) -> dict:
    """Metrics on everything, and per source when a source column exists."""
    out = {"all": evaluate(df)}
    if "source" in df.columns:
        for src, g in df.groupby("source"):
            out[str(src)] = evaluate(g)
    return out


def save_metrics(df: pd.DataFrame, name: str, out_dir: str | Path = "results/metrics",
                 config: dict | None = None) -> Path:
    """Write <name>.json (metrics + config) and <name>_per_chat.csv to out_dir."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    result = {"name": name, "config": config or {}, "metrics": evaluate_all(df)}
    path = out_dir / f"{name}.json"
    path.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    per_chat_table(df).to_csv(out_dir / f"{name}_per_chat.csv", index=False)
    return path


def main() -> None:
    ap = argparse.ArgumentParser(description="Compute ScamSense metrics from a predictions CSV.")
    ap.add_argument("--preds", required=True, help="CSV with chat_id,k,y_true,y_pred,hook_msg[,source]")
    ap.add_argument("--name", required=True, help="run name, used for the output file names")
    ap.add_argument("--out", default="results/metrics")
    args = ap.parse_args()
    path = save_metrics(pd.read_csv(args.preds), args.name, args.out, {"preds": args.preds})
    m = json.loads(path.read_text(encoding="utf-8"))["metrics"]["all"]
    print(f"saved {path}")
    print(f"chat macro-F1 {m['chat_level']['macro_f1']:.3f} | prefix macro-F1 {m['prefix_level']['macro_f1']:.3f}")
    print(f"false alarms (chats) {m['false_alarms']['chat_rate']}")
    print(f"alert time exact: median {m['alert_time']['exact']['median']}, detected {m['alert_time']['exact']['detected']}/{m['alert_time']['exact']['n_chats']}")


if __name__ == "__main__":
    main()
