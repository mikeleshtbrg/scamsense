"""Training curves of DeBERTa runs: train loss, val loss and val chat macro-F1 against the epoch.

Reads results/experiment_logs/deberta/<run>_train_log.json, writes results/figures/<name>.png.

Usage (repo root):
    python -m src.evaluation.plot_deberta_curves --prefix deberta_v1_ --name deberta_v1_curves
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

LOGS = Path("results/experiment_logs/deberta")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prefix", required=True)
    ap.add_argument("--name", required=True)
    args = ap.parse_args()
    logs = sorted(LOGS.glob(f"{args.prefix}*_train_log.json"))
    if not logs:
        raise SystemExit("no training logs found")

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.2))
    for p in logs:
        log = json.loads(p.read_text(encoding="utf-8"))
        run = log["run"]
        h = log["log_history"]
        tr = [(x["epoch"], x["loss"]) for x in h if "loss" in x]
        ev = [(x["epoch"], x["eval_loss"], x["eval_chat_macro_f1"]) for x in h if "eval_loss" in x]
        line, = axes[0].plot(*zip(*tr), label=run, lw=1.2)
        c = line.get_color()
        axes[1].plot([e for e, _, _ in ev], [l for _, l, _ in ev], "o-", color=c, label=run)
        axes[2].plot([e for e, _, _ in ev], [f for _, _, f in ev], "o-", color=c, label=run)
        best = log.get("best", {}).get("best_val_chat_macro_f1")
        if best is not None:
            be = [e for e, _, f in ev if f == best][0]
            axes[2].plot(be, best, "*", ms=14, color=c)
    axes[0].set(title="train loss (every 25 steps)", xlabel="epoch", ylabel="loss")
    axes[1].set(title="val loss", xlabel="epoch", ylabel="loss")
    axes[2].set(title="val chat macro-F1 (star = reloaded best)", xlabel="epoch", ylabel="macro-F1")
    for ax in axes:
        ax.grid(alpha=0.3)
    axes[0].legend(fontsize=8)
    fig.tight_layout()
    out = Path("results/figures") / f"{args.name}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=130)
    print("saved", out)


if __name__ == "__main__":
    main()
