"""Per-class F1 of the baselines and the first DeBERTa run on synthetic validation and on the real test set.

Reads the metric files written by src/evaluation/evaluate.py and draws one figure
with two panels (val, real). Classes without examples in a set are left out of
that panel (the real test set has no fake_payment and no real legit chats).

Run:
    python -X utf8 -m src.evaluation.plot_baselines
Output:
    results/figures/baselines_per_class_f1.png
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

RUNS = [
    ("rules", "keyword rules"),
    ("tfidf", "TF-IDF + LR"),
    ("sbert", "MiniLM + LR"),
    ("llama_zs", "Llama-3.1-8B zero-shot"),
    ("deberta_e1", "DeBERTa-v3, first run"),
]
CLASSES = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]
COLORS = ["#8C96A8", "#3FD0FF", "#B9A1FF", "#F2B36B", "#E8ECF2"]
BG, CARD, GRID, FG, MUTED = "#0F131A", "#171D27", "#283141", "#E8ECF2", "#8C96A8"


def per_class(metrics_dir: Path, run: str, split: str, source: str) -> dict:
    data = json.loads((metrics_dir / f"{run}_{split}.json").read_text(encoding="utf-8"))
    return data["metrics"][source]["chat_level"]["per_class_f1"]


def panel(ax, metrics_dir: Path, split: str, source: str, title: str) -> None:
    scores = {run: per_class(metrics_dir, run, split, source) for run, _ in RUNS}
    classes = [c for c in CLASSES if any(scores[r].get(c) is not None for r, _ in RUNS)]
    width = 0.8 / len(RUNS)
    for i, ((run, name), color) in enumerate(zip(RUNS, COLORS)):
        xs = [k + (i - (len(RUNS) - 1) / 2) * width for k in range(len(classes))]
        ys = [scores[run].get(c) or 0.0 for c in classes]
        ax.bar(xs, ys, width * 0.92, color=color, label=name, zorder=3)
    ax.set_xticks(range(len(classes)))
    ax.set_xticklabels([c.replace("_", "\n") for c in classes], color=FG, fontsize=10)
    ax.set_ylim(0, 1.05)
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.tick_params(axis="y", colors=MUTED, labelsize=9)
    ax.tick_params(axis="x", length=0)
    ax.grid(axis="y", color=GRID, linewidth=0.8, zorder=0)
    ax.set_facecolor(CARD)
    for side in ax.spines.values():
        side.set_visible(False)
    ax.set_title(title, color=FG, fontsize=12, loc="left", pad=10, fontweight="bold")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--metrics-dir", default="results/metrics")
    parser.add_argument("--out", default="results/figures/baselines_per_class_f1.png")
    args = parser.parse_args()

    metrics_dir = Path(args.metrics_dir)
    fig, axes = plt.subplots(
        1, 2, figsize=(12, 4.4), gridspec_kw={"width_ratios": [5, 3]}, facecolor=BG
    )
    panel(axes[0], metrics_dir, "val", "synthetic", "Synthetic validation · 231 chats")
    panel(axes[1], metrics_dir, "real_test", "real", "Real scam chats · 21 chats")
    axes[0].set_ylabel("chat-level F1", color=MUTED, fontsize=10)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles, labels, loc="lower center", ncol=len(RUNS), frameon=False,
        labelcolor=FG, fontsize=9.5, bbox_to_anchor=(0.5, -0.01),
    )
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=200, facecolor=BG)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
