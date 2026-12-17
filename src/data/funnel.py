"""Filtering funnel per class for one generation batch.

Counts how many chats are left after each stage (generated -> filters 1-3 ->
near-duplicate removal -> LLM judge), per class, and breaks the judge stage
down by reason. Writes two CSV files and one bar chart.

Usage:
    python -m src.data.funnel --batch batch1
"""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

CLASSES = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]
# Order used to give each rejected chat one main reason (a chat can fail several checks).
REASONS = ["label", "hook", "code", "realism"]
REASON_TEXT = {
    "label": "judge label differs from the config label",
    "hook": "first harmful message not at hook_msg",
    "code": "code checks (money in trade / terms from another game)",
    "realism": "judge realism below 4",
}


def count_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return Counter(json.loads(line)["label"] for line in f if line.strip())


def judge_reasons(row):
    failed = []
    if row["label_ok"] != "True":
        failed.append("label")
    if row["hook_ok"] != "True":
        failed.append("hook")
    if row["code_ok"] != "True":
        failed.append("code")
    if float(row["j_realism"] or 0) < 4:
        failed.append("realism")
    return failed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", default="batch1")
    args = ap.parse_args()
    b = args.batch
    logs = Path("results/experiment_logs") / b

    summary = json.loads((logs / "summary_f1_f3.json").read_text(encoding="utf-8"))
    generated = Counter({c: summary["per_class"][c]["in"] for c in CLASSES})
    after_f3 = count_jsonl(f"data/processed/{b}_filtered_f3.jsonl")
    after_dedup = count_jsonl(f"data/processed/{b}_f4_dedup.jsonl")

    with open(logs / f"judge_12b_{b}.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    after_judge = Counter(r["label"] for r in rows if r["judge_keep"] == "True")
    any_reason = {c: Counter() for c in CLASSES}
    main_reason = {c: Counter() for c in CLASSES}
    for r in rows:
        if r["judge_keep"] == "True":
            continue
        failed = judge_reasons(r)
        for x in failed:
            any_reason[r["label"]][x] += 1
        main_reason[r["label"]][failed[0] if failed else "other"] += 1

    stages = [
        ("generated", generated),
        ("after filters 1-3 (schema, consistency, text)", after_f3),
        ("after near-duplicate removal", after_dedup),
        ("after LLM judge", after_judge),
    ]

    # Table 1: funnel
    out1 = logs / f"funnel_{b}.csv"
    with open(out1, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["stage"] + CLASSES + ["total"])
        for name, cnt in stages:
            w.writerow([name] + [cnt[c] for c in CLASSES] + [sum(cnt[c] for c in CLASSES)])
        w.writerow(["kept % of generated"]
                   + [f"{100 * after_judge[c] / generated[c]:.1f}" for c in CLASSES]
                   + [f"{100 * sum(after_judge.values()) / sum(generated.values()):.1f}"])

    # Table 2: why the judge stage removed chats
    out2 = logs / f"judge_reasons_{b}.csv"
    with open(out2, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["reason", "description", "count_as"] + CLASSES + ["total"])
        for kind, table in [("main reason", main_reason), ("any reason (overlapping)", any_reason)]:
            for x in REASONS + (["other"] if kind == "main reason" else []):
                vals = [table[c][x] for c in CLASSES]
                if x == "other" and not sum(vals):
                    continue
                w.writerow([x, REASON_TEXT.get(x, ""), kind] + vals + [sum(vals)])

    # Bar chart
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    labels = ["generated", "filters 1-3", "dedup", "LLM judge"]
    x = np.arange(len(CLASSES))
    width = 0.2
    fig, ax = plt.subplots(figsize=(10, 5))
    for i, (name, cnt) in enumerate(stages):
        vals = [cnt[c] for c in CLASSES]
        bars = ax.bar(x + (i - 1.5) * width, vals, width, label=labels[i])
        if i == len(stages) - 1:
            for bar, c in zip(bars, CLASSES):
                pct = 100 * cnt[c] / generated[c]
                ax.annotate(f"{pct:.0f}%", (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                            ha="center", va="bottom", fontsize=9)
    ax.set_xticks(x)
    ax.set_xticklabels(CLASSES)
    ax.set_ylabel("chats")
    ax.set_title(f"Filtering funnel per class ({b}); % = kept of generated")
    ax.legend()
    fig.tight_layout()
    out3 = Path("visuals/result_figures") / f"funnel_{b}.png"
    out3.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out3, dpi=150)

    print(f"wrote {out1}\nwrote {out2}\nwrote {out3}")
    for name, cnt in stages:
        print(f"{name}: {sum(cnt.values())}")


if __name__ == "__main__":
    main()
