"""Messages per chat and hook message: real scams (dev set) vs. synthetic scams (batch 1, all splits).

Run:
    python -X utf8 -m src.evaluation.plot_length_hook
Output:
    results/figures/length_hook_real_vs_synthetic.png
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

SPLITS = Path("data/processed/splits")
BG, CARD, GRID, FG, MUTED = "#0F131A", "#171D27", "#283141", "#E8ECF2", "#8C96A8"
SYN, REAL = "#8C96A8", "#FF5A6E"


def main() -> None:
    syn = pd.concat([pd.read_json(SPLITS / f"{s}_chats.jsonl", lines=True) for s in ("train", "val", "test")])
    syn = syn[syn["label"] != "legit"]
    real = pd.read_json(SPLITS / "real_test_chats.jsonl", lines=True)
    real = real[real["source"] == "real"]
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.3), facecolor=BG)
    panels = [
        ("Messages per chat", lambda d: d["messages"].map(len).clip(upper=21), "messages (21 = 21 or more)"),
        ("Hook message", lambda d: d["hook_msg"].astype(int).clip(upper=21), "message where the scam request starts"),
    ]
    for ax, (title, get, xlabel) in zip(axes, panels):
        bins = np.arange(0.5, 22.5, 1)
        for d, col, name, off in ((syn, SYN, f"synthetic scams (n = {len(syn):,})", -0.2), (real, REAL, f"real scams (n = {len(real)})", 0.2)):
            h, _ = np.histogram(get(d), bins=bins)
            ax.bar(np.arange(1, 22) + off, 100 * h / len(d), width=0.4, color=col, label=name, zorder=3)
        ax.set_title(title, color=FG, fontsize=11, loc="left", fontweight="bold")
        ax.set_xlabel(xlabel, color=MUTED, fontsize=9)
        ax.set_facecolor(CARD)
        ax.tick_params(colors=MUTED, labelsize=8)
        ax.set_xticks([1, 2, 3, 5, 10, 15, 20])
        ax.grid(axis="y", color=GRID, linewidth=0.8, zorder=0)
        for s in ax.spines.values():
            s.set_color(GRID)
    axes[0].set_ylabel("% of chats", color=MUTED, fontsize=9)
    axes[1].axvline(2.5, color=FG, linestyle="--", linewidth=0.9, zorder=4)
    axes[1].text(2.7, axes[1].get_ylim()[1] * 0.92, "generator: hook\nfrom message 3", color=FG, fontsize=8, va="top")
    axes[0].legend(frameon=False, labelcolor=FG, fontsize=8, loc="upper center", bbox_to_anchor=(0.55, 1.0))
    fig.tight_layout()
    out = Path("results/figures/length_hook_real_vs_synthetic.png")
    fig.savefig(out, dpi=220, facecolor=BG)
    print(out, len(syn), len(real))


if __name__ == "__main__":
    main()
