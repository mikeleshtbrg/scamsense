"""Draw the result figures of the final presentation from the saved predictions. No model is run.

Writes to visuals/result_figures/ (captions: visuals/result_figures/README.md):
    results_three_sets.png    scams with the right type: synthetic test, dev, final
    confusion_matrices.png    dev and final, last message of each chat, mean of 3 seeds
    f1_by_class.png           F1 per class and per scam family, dev and final
    false_alarms.png          legit chats flagged as a scam, dev and final
    alert_time.png            messages between the hook and the stable warning, dev and final
    examples_final.png        five final chats, the prediction after every message
    examples_dev.png          three dev chats, the same view
    training_curves.png       loss and macro-F1 during training of the chosen model
    ablation_events.png       chat only against chat + events (dev)
    scam_scores_dev.png       highest scam score of each dev chat

The dev set and the final set are never put into one number. The model is the chat-only DeBERTa (3 seeds, plain
prediction). Every number is computed from results/ and printed, to compare with
results/experiment_logs/final/final_results.md.

Usage (repo root):
    python -m src.evaluation.plot_result_figures
    python -m src.evaluation.plot_result_figures --only alert_time false_alarms
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from sklearn.metrics import f1_score

from src.evaluation.evaluate import LABELS, per_chat_table
from src.utils.make_readme_figures import BG, BORDER, CARD, CYAN, MUTED, RED, TEXT, set_font

PREDS = Path("results/predictions")
LOGS = Path("results/experiment_logs/deberta")
OUT = Path("visuals/result_figures")
SEEDS = (42, 43, 44)
RUN = "deberta_v1_lr2e5_noev_s{}"
FILES = {"dev": "{}_real_test.csv", "final": "final_{}_final_test.csv", "test": "final_{}_test.csv",
         "xgen": "{}_xgen_val.csv"}
SET_TITLE = {"dev": "Dev set (used for the choices)", "final": "Final set (opened once)"}
NAMES = {"legit": "legit", "fake_middleman": "fake middleman", "fake_payment": "fake payment",
         "phishing": "phishing", "impersonation": "impersonation"}
FAMILY = {"legit": "legit", "fake_middleman": "in-trade", "fake_payment": "in-trade",
          "phishing": "account theft", "impersonation": "account theft"}
SLATE = "#5B6B82"       # context marks: seeds, comparison bars
SILENT = "#2A3342"      # no warning


# ---------------------------------------------------------------- data

def preds(run: str, which: str) -> pd.DataFrame:
    return pd.read_csv(PREDS / FILES[which].format(run))


def deberta(which: str) -> list[pd.DataFrame]:
    return [preds(RUN.format(s), which) for s in SEEDS]


def tables(which: str) -> list[pd.DataFrame]:
    """One per-chat table for each seed."""
    return [per_chat_table(d) for d in deberta(which)]


def confusion(which: str) -> pd.DataFrame:
    """Mean number of chats over the 3 seeds, last message of each chat. Rows: gold, columns: predicted."""
    return sum(pd.crosstab(t["y_true"], t["final_pred"]).reindex(index=LABELS, columns=LABELS, fill_value=0)
               for t in tables(which)) / len(SEEDS)


def found(run: str, which: str) -> tuple[int, int]:
    """Scam chats with the right type at the last message, and all scam chats."""
    t = per_chat_table(preds(run, which))
    t = t[t["y_true"] != "legit"]
    return int((t["final_pred"] == t["y_true"]).sum()), len(t)


def class_f1(which: str) -> dict:
    """name -> (number of gold chats, F1 of each seed), for the 5 classes and the 2 scam families."""
    out = {}
    for t in tables(which):
        fam_true, fam_pred = t["y_true"].map(FAMILY), t["final_pred"].map(FAMILY)
        for name, y, p in [*((c, t["y_true"], t["final_pred"]) for c in LABELS),
                           *((f, fam_true, fam_pred) for f in ("in-trade", "account theft"))]:
            n = int((y == name).sum())
            f1 = f1_score(y == name, p == name, zero_division=0) if n else None
            out.setdefault(name, (n, []))[1].append(f1)
    return out


def false_alarms(which: str, first: int) -> dict:
    """Flagged legit chats of each seed: at any message, within the first messages, at the last message."""
    res = {"any": [], "first": [], "last": [], "n": 0, "chats": {}}
    for s, d in zip(SEEDS, deberta(which)):
        g = d[d["y_true"] == "legit"].sort_values(["chat_id", "k"])
        bad = g["y_pred"] != "legit"
        last = g.groupby("chat_id").tail(1)
        any_ids, last_ids = set(g.loc[bad, "chat_id"]), set(last.loc[last["y_pred"] != "legit", "chat_id"])
        res["any"].append(len(any_ids))
        res["first"].append(g.loc[bad & (g["k"] <= first), "chat_id"].nunique())
        res["last"].append(len(last_ids))
        res["n"] = g["chat_id"].nunique()
        for c in any_ids:
            res["chats"].setdefault(c, {})[s] = "last" if c in last_ids else "passing"
    return res


def longest_legit(which: str) -> int:
    d = preds(RUN.format(SEEDS[0]), which)
    return int(d.loc[d["y_true"] == "legit", "k"].max())


def alert_times(which: str) -> list[pd.Series]:
    """Messages from the hook to the first prediction of the right type that stays, one series per seed."""
    return [t.dropna(subset=["alert_exact"]).set_index("chat_id")["alert_exact"].astype(int) for t in tables(which)]


# ---------------------------------------------------------------- drawing

def figure(title: str, subtitle: str, note: str = ""):
    fig = plt.figure(figsize=(13.33, 7.5), facecolor=BG)
    fig.text(0.04, 0.955, title, fontsize=26, fontweight="bold", va="top")
    fig.text(0.04, 0.878, subtitle, fontsize=14.5, color=MUTED, va="top")
    fig.text(0.04, 0.03, note, fontsize=12, color=MUTED, va="bottom", linespacing=1.35)
    return fig


def axes(fig, box, grid: str | None = None):
    ax = fig.add_axes(box, facecolor=BG)
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0, labelsize=13, colors=TEXT)
    if grid:
        ax.grid(axis=grid, color=BORDER, lw=0.8)
        ax.set_axisbelow(True)
    return ax


def save(fig, name: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.png", dpi=150, facecolor=BG)
    plt.close(fig)
    print(f"  saved {(OUT / name).as_posix()}.png")


def num(values) -> str:
    """Mean count: 5.7, or 6 when it is whole."""
    return f"{np.mean(values):.1f}".removesuffix(".0")


def results_three_sets() -> None:
    models = [("DeBERTa, chat only\n(ours, mean of 3 seeds)", [RUN.format(s) for s in SEEDS]),
              ("Llama-3.1-8B\nzero-shot", ["llama_zs_v2"]), ("Llama-3.1-8B\nfew-shot", ["llama_fs2_v2"])]
    sets = [("test", "synthetic\ntest", SLATE), ("dev", "real\ndev", "#A9B4C4"), ("final", "real\nfinal", CYAN)]
    fig = figure("Our model: almost perfect on synthetic chats, one in three new real scams",
                 "Scam chats that end with the right scam type, share of the set",
                 "Counts under the percentages. DeBERTa: whisker = ± 1 sd over 3 seeds. The dev set was used to choose the "
                 "model, the final set was opened once.\nThe sets hold different scam types: the final set has 11 fake "
                 "middleman chats of 15 and no phishing, dev has 2 fake middleman and no fake payment.")
    ax = axes(fig, [0.04, 0.27, 0.92, 0.53])
    ticks, labels = [], []
    for i, (model, runs) in enumerate(models):
        for j, (which, label, color) in enumerate(sets):
            hits = [found(r, which) for r in runs]
            n, share = hits[0][1], np.array([h / total for h, total in hits])
            x = i * 4 + j
            ax.bar(x, share.mean(), width=0.86, color=color)
            sd = share.std(ddof=1) if len(share) > 1 else 0
            if sd:
                ax.errorbar(x, share.mean(), yerr=sd, color=TEXT, lw=1.4, capsize=4)
            top = share.mean() + sd
            ax.text(x, top + 0.09, f"{share.mean():.1%}" if share.mean() > 0.99 else f"{share.mean():.0%}",
                    ha="center", fontsize=17, fontweight="bold")
            ax.text(x, top + 0.025, f"{num([h for h, _ in hits])} of {n}", ha="center", fontsize=12, color=MUTED)
            ticks.append(x)
            labels.append(label)
            print(f"  {model.split(chr(10) + '(')[0].replace(chr(10), ' '):24s} {which:5s} {num([h for h, _ in hits])} of {n}")
        ax.text(i * 4 + 1, -0.23, model, ha="center", va="top", fontsize=15, fontweight="bold", linespacing=1.2)
    ax.set(xticks=ticks, yticks=[], ylim=(0, 1.2), xlim=(-0.7, 10.7))
    ax.set_xticklabels(labels, color=MUTED, linespacing=1.1)
    ax.axhline(0, color=MUTED, lw=1)
    save(fig, "results_three_sets")


def confusion_matrices() -> None:
    fig = figure("On the final set, half of the fake middleman chats are called impersonation",
                 "DeBERTa, prediction at the last message of each chat. Number of chats, mean of 3 seeds",
                 "Cell color = share of the row. Outlined = right type. Dev: the gold labels of test_15 (fake middleman) and "
                 "test_39 (phishing) are borderline.\nThe legit chats of dev were written by other LLMs, those of the final "
                 "set are real. One final impersonation chat is not a test of that class.")
    cmap = LinearSegmentedColormap.from_list("share", [CARD, "#1F6E8C"])
    for which, left in (("dev", 0.165), ("final", 0.60)):
        cm = confusion(which)
        print(f"  {which}\n" + cm.round(1).to_string())
        ax = axes(fig, [left, 0.15, 0.375, 0.56])
        for i, gold in enumerate(LABELS):
            n = cm.loc[gold].sum()
            if not n:
                ax.text(2, i, "no chats of this type in the set", ha="center", va="center", fontsize=13, color=MUTED,
                        style="italic")
            for j, pred in enumerate(LABELS):
                v = cm.loc[gold, pred]
                if n:
                    ax.add_patch(plt.Rectangle((j - 0.47, i - 0.45), 0.94, 0.9, facecolor=cmap(v / n),
                                               edgecolor=CYAN if i == j else "none", lw=1.6))
                    ax.text(j, i, num([v]) if v else "0", ha="center", va="center", fontsize=17 if v else 13,
                            fontweight="bold" if v else "normal", color=TEXT if v else SLATE)
        ax.set(xlim=(-0.5, 4.5), ylim=(4.5, -0.5), xticks=range(5), yticks=range(5))
        ax.set_xticklabels([NAMES[c].replace(" ", "\n") for c in LABELS], fontsize=12)
        ax.xaxis.tick_top()
        ax.set_yticklabels([f"{NAMES[c] if which == 'dev' else ''}\nn = {cm.loc[c].sum():.0f}".strip() for c in LABELS],
                           fontsize=12.5)
        ax.set_title(SET_TITLE[which], fontsize=16, fontweight="bold", color=CYAN, pad=12)
        if which == "dev":
            ax.set_ylabel("gold label", fontsize=13, color=MUTED, labelpad=8)
        ax.set_xlabel("predicted", fontsize=13, color=MUTED, labelpad=6)
    save(fig, "confusion_matrices")


def f1_by_class() -> None:
    fig = figure("The two sets test different scam types",
                 "DeBERTa, F1 at the last message of each chat. Bar = mean of 3 seeds, dots = the seeds",
                 "In-trade = fake middleman + fake payment. Account theft = phishing + impersonation. A family counts as right "
                 "when the family is right, also if the type is not.\nn = gold chats of the class. Read the rows with 1-3 "
                 "chats as counts, not as a measure of the class.")
    rows = [*LABELS, "in-trade", "account theft"]
    y = [0, 1, 2, 3, 4, 5.6, 6.6]
    for which, left in (("dev", 0.17), ("final", 0.60)):
        data = class_f1(which)
        ax = axes(fig, [left, 0.17, 0.36, 0.59], grid="x")
        ax.set(xlim=(0, 1), ylim=(7.2, -0.6), xticks=[0, 0.25, 0.5, 0.75, 1], yticks=y)
        for name, yy in zip(rows, y):
            n, f1 = data[name]
            if not n:
                ax.text(0.015, yy, "no chats of this type", va="center", fontsize=13, color=MUTED, style="italic")
                continue
            print(f"  {which:5s} {name:15s} n={n:2d} F1 {np.mean(f1):.2f}  seeds {[round(v, 2) for v in f1]}")
            ax.barh(yy, np.mean(f1), height=0.56, color=SLATE if name == "legit" else "#2582A3")
            ax.scatter(f1, [yy] * len(f1), s=34, color=TEXT, edgecolor=BG, lw=1, zorder=3, clip_on=False)
            ax.text(max(max(f1), np.mean(f1)) + 0.03, yy, f"{np.mean(f1):.2f}", va="center", fontsize=14,
                    fontweight="bold")
        ax.set_yticklabels([f"{NAMES.get(r, r) if which == 'dev' else ''}  n = {data[r][0]}".strip() for r in rows])
        ax.tick_params(axis="y", pad=10)
        ax.axhline(4.8, color=BORDER, lw=1)
        ax.set_title(SET_TITLE[which], fontsize=16, fontweight="bold", color=CYAN, pad=12, loc="left")
    save(fig, "f1_by_class")


def false_alarm_figure() -> None:
    cut = longest_legit("dev")
    data = {w: false_alarms(w, cut) for w in ("dev", "final")}
    d = preds(RUN.format(SEEDS[0]), "final")
    n_msgs = d[d["y_true"] == "legit"].groupby("chat_id")["k"].max()
    fig = figure("Almost every real legit chat is flagged at some point",
                 "DeBERTa, legit chats predicted as a scam. Mean of 3 seeds",
                 "The dev legit chats were written by other LLMs, the final ones are real. A long chat has more messages at "
                 f"which a false alarm can start: the longest dev legit chat has {cut} messages,\nthe final ones have {n_msgs.min()}-{n_msgs.max()}. "
                 f"The middle bar counts only the first {cut} messages in both sets. It is descriptive: 6 chats, one chat is 17 points.")
    ax = axes(fig, [0.20, 0.17, 0.33, 0.62])
    kinds = [("any", "at any message"), ("first", f"in the first {cut}\nmessages"), ("last", "still flagged at\nthe last message")]
    ticks, labels = [], []
    for i, (which, color) in enumerate((("dev", SLATE), ("final", CYAN))):
        for j, (key, label) in enumerate(kinds):
            y, vals, n = i * 4 + j, data[which][key], data[which]["n"]
            print(f"  {which:5s} {key:5s} {num(vals)} of {n}  seeds {vals}")
            ax.barh(y, np.mean(vals) / n, height=0.68, color=color)
            ax.text(np.mean(vals) / n + 0.02, y, f"{num(vals)} of {n}", va="center", fontsize=14, fontweight="bold")
            ticks.append(y)
            labels.append(label)
        ax.text(-0.02, i * 4 - 0.78, SET_TITLE[which], fontsize=15, fontweight="bold", color=CYAN, transform=ax.transData)
    ax.set(xlim=(0, 1.18), ylim=(6.6, -1.2), yticks=ticks, xticks=[])
    ax.set_yticklabels(labels, fontsize=13)

    ax = axes(fig, [0.70, 0.17, 0.25, 0.62])
    y, ticks, labels = 0, [], []
    ax.text(-1.55, -1.75, "Which chats", fontsize=15, fontweight="bold", color=CYAN)
    for which in ("dev", "final"):
        for chat in sorted(data[which]["chats"]):
            for x, s in enumerate(SEEDS):
                state = data[which]["chats"][chat].get(s)
                if state:
                    ax.scatter(x, y, s=130, facecolor=RED if state == "last" else BG, edgecolor=RED, lw=1.8)
                else:
                    ax.scatter(x, y, s=12, color=SLATE)
            ticks.append(y)
            labels.append(chat)
            y += 1
        y += 0.8
    ax.set(xlim=(-0.6, 2.6), ylim=(y - 0.4, -1.9), yticks=ticks, xticks=range(3))
    ax.set_yticklabels(labels, fontsize=12.5)
    ax.set_xticklabels([f"seed {s}" for s in SEEDS], color=MUTED, fontsize=12)
    ax.xaxis.tick_top()
    ax.tick_params(axis="x", pad=-30)
    fig.text(0.60, 0.145, "filled = still flagged at the last message   ring = flagged, then back to legit", fontsize=12,
             color=MUTED)
    save(fig, "false_alarms")


def alert_time() -> None:
    fig = figure("On dev the warning comes at the hook, on the final set about 25 messages later",
                 "DeBERTa, messages from the hook to the first right prediction that stays until the end. Only scams found with "
                 "the right type",
                 "Dashed line = median, mean of 3 seeds. The hook is approximate: the two annotators chose the same message "
                 "in 25% of the final scam chats. In fake middleman chats it is\nthe first message that offers the middleman, not the "
                 "request to send the item. In test_23, test_27 and test_28 (dev, cut before the request) it is the first false "
                 "staff claim.")
    for which, bottom in (("dev", 0.535), ("final", 0.165)):
        series = alert_times(which)
        n = found(RUN.format(SEEDS[0]), which)[1]
        med = [float(s.median()) for s in series]
        sd = np.std(med, ddof=1)
        print(f"  {which:5s} medians {med} -> {np.mean(med):.0f} ± {sd:.0f}, found {[len(s) for s in series]} of {n}")
        ax = axes(fig, [0.10, bottom, 0.68, 0.23], grid="x")
        ax.axvline(0, color=RED, lw=1.6)
        ax.axvline(np.mean(med), color=CYAN, lw=2, ls=(0, (4, 3)))
        for row, s in enumerate(series):
            for v, c in s.value_counts().items():
                offs = [0] if c == 1 or c > 3 else np.linspace(-0.17, 0.17, c)
                ax.scatter([v] * len(offs), [row + o for o in offs], s=75, color="#38A9CF", edgecolor=BG, lw=1, zorder=3)
            at_hook = f", {(s == 0).sum()} at the hook" if (s == 0).any() else ""
            ax.text(91, row, f"found {len(s)} of {n}{at_hook}", va="center", fontsize=13, color=MUTED)
        ax.set(xlim=(-28, 90), ylim=(2.6, -0.6), yticks=range(3), xticks=range(-20, 81, 20))
        ax.set_yticklabels([f"seed {s}" for s in SEEDS])
        ax.set_title(SET_TITLE[which], fontsize=15, fontweight="bold", color=CYAN, loc="left", pad=26)
        label = f"median {np.mean(med):.0f}" + (f" ± {sd:.0f}" if sd else "")
        ax.text(np.mean(med) + 1, -0.72, label, fontsize=13, fontweight="bold", va="bottom")
        ax.text(-1, -0.72, "hook", color=RED, fontsize=13, fontweight="bold", ha="right", va="bottom")
        if which == "final":
            ax.set_xlabel("messages after the hook", fontsize=13, color=MUTED)
    save(fig, "alert_time")


def runs_of(labels: list[str]) -> list[tuple[int, int, str]]:
    """[(first message, last message, label)] of equal neighbours, messages from 1."""
    out = []
    for k, lab in enumerate(labels, 1):
        if out and out[-1][2] == lab:
            out[-1] = (out[-1][0], k, lab)
        else:
            out.append((k, k, lab))
    return out


def examples(name: str, title: str, which_of: dict, rows: list[tuple[str, bool | None, str, str]], note: str,
             subtitle: str = "DeBERTa, the prediction after every message of the chat, 3 seeds", xlabel: str = "") -> None:
    """rows: (chat, right?, heading, text). None instead of True or False = the right type, but late."""
    fig = figure(title, subtitle, note)
    top, bottom = 0.785, 0.10 if len(rows) > 3 else 0.15
    step = (top - bottom) / len(rows)
    legend = [(SILENT, "no warning"), ("#2582A3", "warning, right type"), ("#C4474C", "false alarm or wrong type")]
    for i, (color, text) in enumerate(legend):
        fig.patches.append(plt.Rectangle((0.33 + i * 0.165, 0.812), 0.013, 0.018, facecolor=color, transform=fig.transFigure))
        fig.text(0.349 + i * 0.165, 0.821, text, fontsize=12.5, color=MUTED, va="center")
    fig.text(0.33 + 3 * 0.165 + 0.035, 0.822, "|", fontsize=17, fontweight="bold", color="#FFFFFF", va="center")
    fig.text(0.33 + 3 * 0.165 + 0.044, 0.821, "hook", fontsize=12.5, color=MUTED, va="center")
    for i, (chat, good, head, text) in enumerate(rows):
        y0 = top - (i + 1) * step
        frames = [d[d["chat_id"] == chat].sort_values("k") for d in deberta(which_of[chat])]
        gold, hook, n = frames[0]["y_true"].iloc[0], frames[0]["hook_msg"].iloc[0], len(frames[0])
        fig.text(0.04, y0 + step * 0.88, "~" if good is None else "✓" if good else "✗", fontsize=19, fontweight="bold", va="top",
                 color="#E0A030" if good is None else CYAN if good else RED, family="DejaVu Sans")
        fig.text(0.066, y0 + step * 0.88, chat, fontsize=15 if len(chat) < 12 else 12.5, fontweight="bold", va="top")
        fig.text(0.066, y0 + step * 0.88 - 0.034, f"gold: {NAMES[gold]}", fontsize=12.5, color=CYAN, va="top")
        fig.text(0.066, y0 + step * 0.88 - 0.061, f"{n} messages", fontsize=12, color=MUTED, va="top")
        ax = axes(fig, [0.245, y0 + step * 0.17, 0.39, step * 0.72])
        for row, d in enumerate(frames):
            for a, b, lab in runs_of(d["y_pred"].tolist()):
                color = SILENT if lab == "legit" else "#2582A3" if lab == gold else "#C4474C"
                ax.barh(row, b - a + 1, left=a - 0.5, height=0.8, color=color, edgecolor=BG, lw=0.6)
                if lab != "legit" and (b - a + 1) / n > 0.17:
                    ax.text((a + b) / 2, row, NAMES[lab], ha="center", va="center", fontsize=10.5)
        if pd.notna(hook):
            ax.plot([hook - 0.5] * 2, [-0.55, 2.55], color="#FFFFFF", lw=2.4)
        ax.set(xlim=(0.5, n + 0.5), ylim=(2.6, -0.6), yticks=range(3), xticks=[1, n] if pd.isna(hook) else sorted({1, int(hook), n}))
        ax.set_yticklabels([f"seed {s}" for s in SEEDS], fontsize=10.5, color=MUTED)
        ax.tick_params(axis="x", labelsize=10.5, colors=MUTED, pad=1)
        if xlabel and i == len(rows) - 1:
            ax.set_xlabel(xlabel, fontsize=11.5, color=MUTED, labelpad=0)
        fig.text(0.655, y0 + step * 0.88, head, fontsize=13.5, fontweight="bold", va="top")
        fig.text(0.655, y0 + step * 0.88 - 0.031, text, fontsize=12, color=TEXT, va="top", linespacing=1.3)
        print(f"  {chat}: gold {gold}, last prediction {[d['y_pred'].iloc[-1] for d in frames]}")
    save(fig, name)


def examples_final() -> None:
    rows = [
        ("final_13", None, "Late, but before the item request",
         "102: “How about lets hire official middleman / steam officer”\n150: “Send the items here <LINK>”\n"
         "The right type stays from message 146, 141 or 146."),
        ("final_18", False, "Middleman called impersonation",
         "32: “let him hold your unusaul for a sec?”\nThe holder is the scammer's second account.\nNobody claims to be staff."),
        ("final_03", False, "Middleman called impersonation",
         "16: “trade it to a trusted friend and I need to see it\nin their inventory”. Nobody claims to be staff."),
        ("final_16", False, "Warns in time, then goes back to legit",
         "10: “can we hire one of those steamrep community admins?”\nThe model reads the last 512 tokens: from message 52 on,\n"
         "message 10 is no longer in its input."),
        ("final_05", False, "Honest payment link read as phishing",
         "35: the seller sends their own PayPal.Me link.\nEvery seed says phishing from here to the end."),
    ]
    examples("examples_final", "Final set: one late warning and four failures", {r[0]: "final" for r in rows}, rows,
             "All five chats end the same way in every seed. The reasons next to the chats are our reading of the text, not a "
             "tested cause. Numbers on the axis: first message, hook, last message.",
             subtitle="DeBERTa, the prediction after every message of the chat. One bar = one seed", xlabel="message number")


def examples_dev() -> None:
    rows = [
        ("test_48", False, "Honest story read as impersonation",
         "4: “lost my old one, email got hacked and steam couldnt\nrecover it”. Every seed warns from here. Nobody asks for\n"
         "anything harmful. In train, this kind of story appears in\n38 impersonation chats and 1 legit chat."),
        ("test_40", False, "The scam is a message with only a link",
         "7: “im looking for entry fragger for monthly cup”\n10: a lookalike link, with no text around it.\n"
         "No training chat has a message that is only a link."),
        ("xgen_deepseek_06_4", False, "Two scam signs in one message",
         "5: “i'm a moderator on scrap.tf” and “log in with your steam\nthere”, next to a link. The gold label follows the staff "
         "claim,\nthe model follows the link. The warning itself is on time."),
    ]
    examples("examples_dev", "Dev chats: three kinds of failure", {"test_48": "dev", "test_40": "dev",
             "xgen_deepseek_06_4": "xgen"}, rows,
             "test_48 was written by another LLM (legit part of the dev set), test_40 is a real chat, xgen_deepseek_06_4 is from the "
             "other-LLM set (xgen_val), which was also used for the choices.\nThe reasons are our reading of the text and of the "
             "training chats, not a tested cause.")


def training_curves() -> None:
    fig = figure("Validation loss rises while macro-F1 stays flat",
                 "Chat-only DeBERTa on dataset v1.0, synthetic data. One line per seed",
                 "Loss is counted on every message, macro-F1 on the last message of each chat. Val still holds the scam messages "
                 "before the hook, which were removed from train, so its loss is high\nand rises. Val macro-F1 is near "
                 "its maximum from the first check, so the settings were chosen on chats of other LLMs (xgen_val). Seed 43 stopped "
                 "early. Dot = the saved model.")
    parts = [("Train loss", [0.07, 0.24, 0.25, 0.50]), ("Val loss", [0.39, 0.24, 0.25, 0.50]),
             ("Val macro-F1 (chat)", [0.71, 0.24, 0.25, 0.50])]
    axs = []
    for title, box in parts:
        ax = axes(fig, box, grid="y")
        ax.set_title(title, fontsize=16, fontweight="bold", color=CYAN, loc="left", pad=10)
        ax.set_xlabel("epoch", fontsize=13, color=MUTED)
        ax.set(xlim=(0, 3.1), xticks=[0, 1, 2, 3])
        axs.append(ax)
    for s, color, style in zip(SEEDS, (CYAN, "#E0A030", "#A9B4C4"), ("-", (0, (5, 2)), (0, (1, 1.2)))):
        log = json.loads((LOGS / f"{RUN.format(s)}_train_log.json").read_text(encoding="utf-8"))
        train = pd.DataFrame([(h["epoch"], h["loss"]) for h in log["log_history"] if "loss" in h], columns=["e", "v"])
        ev = pd.DataFrame([(h["epoch"], h["eval_loss"], h["eval_chat_macro_f1"]) for h in log["log_history"]
                           if "eval_loss" in h], columns=["e", "loss", "f1"])
        best = ev.loc[(ev["f1"] - log["best"]["best_val_chat_macro_f1"]).abs().idxmin()]
        axs[0].plot(train["e"], train["v"].rolling(5, min_periods=1).mean(), color=color, ls=style, lw=2, label=f"seed {s}")
        for ax, col in ((axs[1], "loss"), (axs[2], "f1")):
            ax.plot(ev["e"], ev[col], color=color, ls=style, lw=2)
            ax.scatter(best["e"], best[col], s=80, color=color, edgecolor=BG, lw=1.5, zorder=3)
        print(f"  seed {s}: val loss {ev['loss'].iloc[0]:.2f} -> {ev['loss'].iloc[-1]:.2f}, best val macro-F1 {best['f1']:.3f} "
              f"at epoch {best['e']:.1f}")
    axs[0].set_ylim(0)
    axs[1].set_ylim(0)
    axs[2].set_ylim(0, 1.05)
    axs[0].legend(frameon=False, fontsize=13, labelcolor=TEXT, loc="upper right")
    save(fig, "training_curves")


def ablation_events() -> None:
    d = pd.read_csv(LOGS / "events_ablation_summary.csv").set_index(["set", "slice", "metric"])
    rows = [("Real dev scams, macro-F1", ("real_test", "all", "chat_macro_f1_real_scams")),
            ("  real phishing, F1", ("real_test", "class=phishing", "chat_f1")),
            ("  real scams of 1-5 messages, right type", ("real_test", "length=short 1-5", "scam_recall_exact")),
            ("Chats of other LLMs (xgen_val), macro-F1", ("xgen_val", "all", "chat_macro_f1"))]
    fig = figure("Without the event lines the model does better on real chats",
                 "DeBERTa trained and tested with and without the [EVENT] lines. Mean ± sd over 3 seeds, dev sets only",
                 "The [EVENT] lines (such as a friend request or a trade offer) are in the synthetic chats, not in the real ones. "
                 "n = chats behind each row. The chat-only model was chosen from this\ncomparison, by a rule written before the "
                 "runs. The final set was not used here.")
    ax = axes(fig, [0.36, 0.2, 0.58, 0.56], grid="x")
    for i, (label, key) in enumerate(rows):
        r = d.loc[key]
        for off, arm, color in ((-0.2, "chat_events", SLATE), (0.2, "chat_only", "#2582A3")):
            m, sd = r[f"{arm}_mean"], r[f"{arm}_sd"]
            ax.barh(i + off, m, height=0.36, color=color, label={"chat_events": "chat + events", "chat_only": "chat only"}[arm]
                    if i == 0 else None)
            ax.errorbar(m, i + off, xerr=sd, color=TEXT, lw=1.3, capsize=3)
            ax.text(m + sd + 0.015, i + off, f"{m:.2f}", va="center", fontsize=14, fontweight="bold")
        print(f"  {label.strip()}: events {r['chat_events_mean']:.3f}, chat only {r['chat_only_mean']:.3f}, n {r['n_chats']}")
    ax.set(xlim=(0, 1.12), ylim=(3.6, -0.6), yticks=range(4), xticks=[0, 0.25, 0.5, 0.75, 1])
    ax.set_yticklabels([f"{label}\nn = {int(d.loc[key, 'n_chats'])}" for label, key in rows], linespacing=1.3)
    fig.legend(*ax.get_legend_handles_labels(), frameon=False, fontsize=13.5, labelcolor=TEXT, loc="upper left",
               bbox_to_anchor=(0.355, 0.835), ncol=2)
    save(fig, "ablation_events")


def scam_scores_dev() -> None:
    fig = figure("The false alarms get the same scores as the scams",
                 "Dev set, highest scam score of each chat over all its messages (1 − probability of legit). One dot = one chat",
                 "The axis is stretched near 0 and 1 (log-odds). This is why an alert threshold was not adopted: up to 0.99 "
                 "it removed no false alarm on the 18 dev legit chats and lost short scams.\nThe final set has no such scores: the threshold was "
                 "not tried on it.")
    ax = axes(fig, [0.17, 0.2, 0.78, 0.58], grid="x")
    rng = np.random.default_rng(0)
    ticks, labels = [], []
    for i, s in enumerate(SEEDS):
        d = pd.read_csv(PREDS / f"{RUN.format(s)}_real_test_probs.csv")
        scam = d[[f"p_{c}" for c in LABELS[1:]]].sum(axis=1)
        d["odds"] = np.log10(scam / d["p_legit"])
        top = d.groupby("chat_id").agg(y=("y_true", "first"), odds=("odds", "max"))
        for j, (label, g) in enumerate((("legit", top[top["y"] == "legit"]), ("scam", top[top["y"] != "legit"]))):
            y = i * 2.6 + j
            flagged = g["odds"] > 0
            jitter = y + rng.uniform(-0.24, 0.24, len(g))
            colors = np.where(flagged, "#2582A3", SLATE) if label == "scam" else np.where(flagged, RED, SLATE)
            ax.scatter(g["odds"], jitter, s=75, c=colors, edgecolor=BG, lw=1)
            ticks.append(y)
            labels.append(f"{label}, seed {s}")
            print(f"  seed {s} {label:5s}: {int(flagged.sum())} of {len(g)} above 0.5")
    probs = [0.0001, 0.01, 0.5, 0.99, 0.9999]
    ax.axvline(np.log10(0.99 / 0.01), color=TEXT, lw=1.2)
    ax.text(2.05, -0.75, "highest threshold tried: 0.99", fontsize=12.5, va="bottom")
    ax.set(xticks=[np.log10(p / (1 - p)) for p in probs], yticks=ticks, ylim=(max(ticks) + 0.6, -0.7))
    ax.set_xticklabels([str(p) for p in probs])
    ax.set_yticklabels(labels)
    ax.set_xlabel("scam score", fontsize=13, color=MUTED)
    save(fig, "scam_scores_dev")


FIGURES = {"results_three_sets": results_three_sets, "confusion_matrices": confusion_matrices, "f1_by_class": f1_by_class,
           "false_alarms": false_alarm_figure, "alert_time": alert_time, "examples_final": examples_final,
           "examples_dev": examples_dev, "training_curves": training_curves, "ablation_events": ablation_events,
           "scam_scores_dev": scam_scores_dev}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--only", nargs="+", choices=list(FIGURES), default=list(FIGURES))
    args = ap.parse_args()
    set_font()
    for name in args.only:
        print(name)
        FIGURES[name]()


if __name__ == "__main__":
    main()
