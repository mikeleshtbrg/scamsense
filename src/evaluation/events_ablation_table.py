"""Events ablation: does the chat + [EVENT] input beat chat only? Mean ± sd over seeds, per set, class, length.

Two arms of the same DeBERTa config, trained with the same seeds:
    chat + events   e.g. deberta_v1_lr2e5_s42 / _s43 / _s44        (the runs from the seed study)
    chat only       e.g. deberta_v1_lr2e5_noev_s42 / _s43 / _s44   (drop_events: true in the config)
The prefixes are the same rows in both arms (same chat_id and k), so every number is paired by seed:
delta = (chat + events) - (chat only) for each seed, then mean ± sd of the three deltas.

Reported separately for every evaluation set, because the real chats have no [EVENT] lines:
    val        synthetic, same generator as train (events present)
    xgen_val   synthetic, other generators (they wrote no [EVENT] lines, so both arms see chat only here)
    real_test  real scams (source "real") + legit chats from other models (source "synthetic_other");
               on real chats the chat + events model sees chat only, so a gain on val that is gone here
               is a shortcut of the generator configs, not a skill that transfers.

Breakdowns
    per class        chat-level F1 per class (B-15 / Q15: the shortcut "no trade offer -> scam")
    per length       short 1-5 / normal 6-20 / long 21+ messages (the bands of configs/attribute_space_v2.yaml)
    per trade offer  chats with / without a "[EVENT] trade_offer" line: legit false alarms and
                     fake_middleman / fake_payment recall in each group; the shortcut shows up as more
                     false alarms on legit chats without an offer in the chat + events arm
    events in data   share of chats with any [EVENT] line and with a trade_offer, per set and class

Reads results/predictions/<run>_<set>.csv and data/processed/splits/<set>_prefixes.jsonl (for the events and the
chat length), writes
    results/experiment_logs/deberta/events_ablation_runs.csv     one row per run x set x slice x metric
    results/experiment_logs/deberta/events_ablation_summary.csv  mean / sd per arm and the paired delta
    results/experiment_logs/deberta/events_ablation_events.csv   events in the data (per set and class)
    results/experiment_logs/deberta/events_ablation.md           the tables in Markdown, and the verdict by
                                                                 the rule in events_ablation_rule.md

Usage (repo root):
    python -m src.evaluation.events_ablation_table --with-events deberta_v1_lr2e5 --chat-only deberta_v1_lr2e5_noev
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import f1_score

from src.evaluation.evaluate import LABELS, SCAM_LABELS, per_chat_table

PREDS = Path("results/predictions")
LOGS = Path("results/experiment_logs/deberta")
SETS = ["val", "xgen_val", "real_test"]
BANDS = [("short 1-5", 1, 5), ("normal 6-20", 6, 20), ("long 21+", 21, 10_000)]
OFFER = re.compile(r"^\s*\[EVENT\] trade_offer(?:\s|$)", re.M)      # not trade_offer_changed
EVENT = re.compile(r"^\s*\[EVENT\]", re.M)
ARMS = ("chat_events", "chat_only")


def band(n: int) -> str:
    return next(name for name, lo, hi in BANDS if lo <= n <= hi)


def chat_info(splits_dir: str, set_name: str) -> pd.DataFrame:
    """Per chat: number of messages, any [EVENT] line, any trade_offer line (over all its prefixes)."""
    p = pd.read_json(Path(splits_dir) / f"{set_name}_prefixes.jsonl", lines=True)
    p = p.assign(has_event=p["text"].str.contains(EVENT), has_offer=p["text"].str.contains(OFFER))
    g = p.groupby("chat_id").agg(y_true=("y_true", "first"), n_messages=("k", "max"),
                                 has_event=("has_event", "any"), has_offer=("has_offer", "any"),
                                 source=("source", "first"))
    g["length"] = g["n_messages"].map(band)
    return g


def macro(y_true, y_pred) -> float:
    present = [l for l in LABELS if l in set(y_true)]
    return float(f1_score(y_true, y_pred, labels=present, average="macro", zero_division=0)) if present else np.nan


def run_metrics(run: str, set_name: str, info: pd.DataFrame) -> list[dict]:
    """All numbers of one run on one set, as long rows (slice, metric, value)."""
    p = PREDS / f"{run}_{set_name}.csv"
    if not p.exists():
        raise SystemExit(f"missing {p}")
    df = pd.read_csv(p)
    chats = per_chat_table(df).set_index("chat_id").join(info[["n_messages", "length", "has_offer"]])
    rows = []

    def add(slice_, metric, value, n):
        rows.append({"slice": slice_, "metric": metric, "value": value, "n_chats": int(n)})

    # the headline subsets: everything on the synthetic sets; real scams and the 18 legit chats apart on real_test
    if set_name == "real_test":
        scams, legit = chats[chats["source"] == "real"], chats[chats["source"] != "real"]
        add("all", "chat_macro_f1_real_scams", macro(scams["y_true"], scams["final_pred"]), len(scams))
        add("all", "chat_macro_f1_all_39", macro(chats["y_true"], chats["final_pred"]), len(chats))
        add("all", "scams_found_exact", float((scams["final_pred"] == scams["y_true"]).sum()), len(scams))
        add("all", "legit_false_alarms", float(legit["false_alarm"].astype(bool).sum()), len(legit))
        head = scams
    else:
        legit = chats[chats["y_true"] == "legit"]
        add("all", "chat_macro_f1", macro(chats["y_true"], chats["final_pred"]), len(chats))
        add("all", "legit_false_alarms", float(legit["false_alarm"].astype(bool).sum()), len(legit))
        sc = chats[chats["y_true"] != "legit"]
        alerts = sc["alert_exact"].dropna()
        add("all", "alert_time_median_exact", float(alerts.median()) if len(alerts) else np.nan, len(alerts))
        head = chats

    # per class: chat-level F1 (on real_test: over the real scams, i.e. recall-driven, plus the legit alarms above)
    pc = f1_score(head["y_true"], head["final_pred"], labels=LABELS, average=None, zero_division=0)
    for lab, f in zip(LABELS, pc):
        n = int((head["y_true"] == lab).sum())
        if n:
            add(f"class={lab}", "chat_f1", float(f), n)
            add(f"class={lab}", "chat_recall", float((head.loc[head["y_true"] == lab, "final_pred"] == lab).mean()), n)

    # per length band
    for name, _, _ in BANDS:
        sub = chats[chats["length"] == name]
        if not len(sub):
            continue
        sc, lg = sub[sub["y_true"] != "legit"], sub[sub["y_true"] == "legit"]
        if set_name == "real_test":
            sc = sub[sub["source"] == "real"]
            lg = sub[sub["source"] != "real"]
        else:
            add(f"length={name}", "chat_macro_f1", macro(sub["y_true"], sub["final_pred"]), len(sub))
        if len(sc):
            add(f"length={name}", "scam_recall_exact", float((sc["final_pred"] == sc["y_true"]).mean()), len(sc))
        if len(lg):
            add(f"length={name}", "legit_false_alarm_rate", float(lg["false_alarm"].astype(bool).mean()), len(lg))

    # per trade offer: the shortcut check (only where the set has events)
    if info["has_event"].any():
        for has, tag in ((True, "with offer"), (False, "no offer")):
            sub = chats[chats["has_offer"] == has]
            lg = sub[sub["y_true"] == "legit"]
            if len(lg):
                add(f"offer={tag}", "legit_false_alarm_rate", float(lg["false_alarm"].astype(bool).mean()), len(lg))
            for lab in ("fake_middleman", "fake_payment"):
                s = sub[sub["y_true"] == lab]
                if len(s):
                    add(f"offer={tag}", f"recall_{lab}", float((s["final_pred"] == lab).mean()), len(s))
    return rows


def events_in_data(splits_dir: str, sets: list[str]) -> pd.DataFrame:
    rows = []
    for s in sets:
        path = Path(splits_dir) / f"{s}_prefixes.jsonl"
        if not path.exists():
            continue
        info = chat_info(splits_dir, s)
        for lab, g in [("all", info)] + list(info.groupby("y_true")):
            rows.append({"set": s, "class": lab, "n_chats": len(g),
                         "share_with_any_event": round(float(g["has_event"].mean()), 3),
                         "share_with_trade_offer": round(float(g["has_offer"].mean()), 3)})
    return pd.DataFrame(rows)


def fmt(m: float, s: float, d: int = 3) -> str:
    if pd.isna(m):
        return "-"
    return f"{m:.{d}f} ± {s:.{d}f}" if not pd.isna(s) else f"{m:.{d}f}"


def verdict(summ: pd.DataFrame) -> list[str]:
    """The rule of events_ablation_rule.md, applied to the summary."""
    def get(set_name, metric):
        r = summ[(summ["set"] == set_name) & (summ["slice"] == "all") & (summ["metric"] == metric)]
        return r.iloc[0] if len(r) else None

    out = []
    real_f1, real_fa = get("real_test", "chat_macro_f1_real_scams"), get("real_test", "legit_false_alarms")
    hurt_f1 = real_f1 is not None and real_f1["delta_mean"] < 0 and abs(real_f1["delta_mean"]) > real_f1["delta_sd"]
    hurt_fa = real_fa is not None and real_fa["delta_mean"] >= 1
    out.append(f"1. real_test: delta F1 on real scams {fmt(real_f1['delta_mean'], real_f1['delta_sd'])}, "
               f"delta legit alarms {fmt(real_fa['delta_mean'], real_fa['delta_sd'], 1)} /18 -> "
               + ("events HURT on real chats: drop them" if (hurt_f1 or hurt_fa)
                  else "events do not hurt on real chats: they may stay"))
    gains = {}
    for s, m in (("val", "chat_macro_f1"), ("xgen_val", "chat_macro_f1")):
        r = get(s, m)
        if r is not None:
            gains[s] = r["delta_mean"] > r["delta_sd"] and r["delta_mean"] > 0
            out.append(f"   {s}: delta chat macro-F1 {fmt(r['delta_mean'], r['delta_sd'])} -> "
                       + ("events help here (gain larger than its sd)" if gains[s] else "no clear gain"))
    real_gain = real_f1 is not None and real_f1["delta_mean"] > real_f1["delta_sd"] and real_f1["delta_mean"] > 0
    if gains.get("val") and not real_gain:
        out.append("2. gain on val but not on real chats (which have no events): the contribution is a shortcut of the "
                   "generator configs, not a transferable skill")
    elif not gains.get("val"):
        out.append("2. no clear gain from events even on val: the model does not need them")
    else:
        out.append("2. gain on val and on real chats: unexpected (real chats have no events), check the real predictions")
    nofa = summ[(summ["set"] == "val") & (summ["slice"] == "offer=no offer") & (summ["metric"] == "legit_false_alarm_rate")]
    if len(nofa):
        r = nofa.iloc[0]
        flag = r["delta_mean"] > max(r["delta_sd"], 0) and r["delta_mean"] > 0
        out.append(f"3. val legit chats without a trade offer (n={int(r['n_chats'])}): false-alarm rate "
                   f"chat + events {fmt(r['chat_events_mean'], r['chat_events_sd'])} vs chat only "
                   f"{fmt(r['chat_only_mean'], r['chat_only_sd'])} -> "
                   + ("the 'no offer -> scam' shortcut is used: go back to the trade_offer probabilities in "
                      "configs/attribute_space_v2.yaml" if flag else "no sign of the 'no offer -> scam' shortcut"))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--with-events", default="deberta_v1_lr2e5", help="config name of the chat + events arm")
    ap.add_argument("--chat-only", default="deberta_v1_lr2e5_noev", help="config name of the chat-only arm")
    ap.add_argument("--seeds", nargs="+", type=int, default=[42, 43, 44])
    ap.add_argument("--splits-dir", default="data/processed/splits")
    ap.add_argument("--sets", nargs="+", default=SETS)
    args = ap.parse_args()

    infos = {s: chat_info(args.splits_dir, s) for s in args.sets}
    rows = []
    for arm, cfg in zip(ARMS, (args.with_events, args.chat_only)):
        for seed in args.seeds:
            for s in args.sets:
                for r in run_metrics(f"{cfg}_s{seed}", s, infos[s]):
                    rows.append({"arm": arm, "seed": seed, "set": s, **r})
    runs = pd.DataFrame(rows)
    LOGS.mkdir(parents=True, exist_ok=True)
    runs.to_csv(LOGS / "events_ablation_runs.csv", index=False)

    key = ["set", "slice", "metric"]
    wide = runs.pivot_table(index=key + ["seed"], columns="arm", values="value", aggfunc="first").reset_index()
    n = runs.groupby(key)["n_chats"].first()
    wide["delta"] = wide["chat_events"] - wide["chat_only"]
    summ = wide.groupby(key, sort=False).agg(
        chat_events_mean=("chat_events", "mean"), chat_events_sd=("chat_events", "std"),
        chat_only_mean=("chat_only", "mean"), chat_only_sd=("chat_only", "std"),
        delta_mean=("delta", "mean"), delta_sd=("delta", "std"), n_seeds=("seed", "nunique")).reset_index()
    summ = summ.join(n, on=key)
    order = {s: i for i, s in enumerate(args.sets)}
    summ = summ.sort_values("set", key=lambda c: c.map(order), kind="stable")
    summ.round(4).to_csv(LOGS / "events_ablation_summary.csv", index=False)
    ev = events_in_data(args.splits_dir, ["train"] + args.sets)
    ev.to_csv(LOGS / "events_ablation_events.csv", index=False)

    md = [f"# Events ablation: chat + events (`{args.with_events}`) vs chat only (`{args.chat_only}`)", "",
          f"Seeds {args.seeds}; mean ± sd (sample sd) over seeds; delta = chat + events - chat only, paired by seed.",
          "Counts (false alarms, scams found) are numbers of chats; rates and F1 are 0-1.", ""]
    for s in args.sets:
        md += [f"## {s}", "", "| slice | metric | n chats | chat + events | chat only | delta |", "|---|---|---|---|---|---|"]
        for _, r in summ[summ["set"] == s].iterrows():
            d = 1 if r["metric"] in ("legit_false_alarms", "scams_found_exact", "alert_time_median_exact") else 3
            md.append(f"| {r['slice']} | {r['metric']} | {int(r['n_chats'])} | {fmt(r['chat_events_mean'], r['chat_events_sd'], d)} "
                      f"| {fmt(r['chat_only_mean'], r['chat_only_sd'], d)} | {fmt(r['delta_mean'], r['delta_sd'], d)} |")
        md.append("")
    md += ["## Events in the data", "", "| " + " | ".join(ev.columns) + " |", "|" + "---|" * len(ev.columns)]
    md += ["| " + " | ".join(str(x) for x in r) + " |" for r in ev.itertuples(index=False)] + [""]
    v = verdict(summ)
    md += ["## Verdict (rule in events_ablation_rule.md)", ""] + v + [""]
    (LOGS / "events_ablation.md").write_text("\n".join(md), encoding="utf-8")

    show = summ[summ["slice"] == "all"]
    print(show[["set", "metric", "n_chats", "chat_events_mean", "chat_events_sd", "chat_only_mean", "chat_only_sd",
                "delta_mean", "delta_sd"]].round(3).to_string(index=False))
    print("\nevents in the data:\n" + ev.to_string(index=False))
    print("\n" + "\n".join(v))
    print(f"\nsaved {LOGS / 'events_ablation.md'}, events_ablation_summary.csv, events_ablation_runs.csv, events_ablation_events.csv")


if __name__ == "__main__":
    main()
