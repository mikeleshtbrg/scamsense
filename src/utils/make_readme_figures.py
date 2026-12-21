"""Draw the two README figures: the visual abstract and the pipeline diagram.

Usage (from the repo root):
    python -m src.utils.make_readme_figures
    python -m src.utils.make_readme_figures --out-dir visuals

Writes visuals/visual_abstract.png and visuals/pipeline.png in the style of the
slides (dark background, cyan labels, Calibri-like font). The font is Carlito
(metric-compatible with Calibri, SIL Open Font License), kept in visuals/fonts/
so the figures look the same on every computer.

Every number in the figures is a constant at the top of this file, taken from
the frozen dataset manifest (results/experiment_logs/datasets/manifest_v1.0.json)
and the split sizes (results/experiment_logs/splits/). To change a number, edit
it here and run the script again; do not edit the PNG files by hand.
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

# ---------------------------------------------------------------- numbers
N_CHATS = "5,081"          # dataset v1.0, manifest_v1.0.json
N_TRAIN, N_VAL, N_TEST = "3,464", "757", "860"   # group split, chats
N_XGEN = "167"             # chats from 4 other LLMs (xgen_val)
N_REAL_DEV, N_REAL_FINAL = "39", "21"            # real dev set, final real test set
N_SEEDS = "3"

# ---------------------------------------------------------------- slide style
BG = "#0F131A"        # slide background
CARD = "#171D27"      # card fill
PANEL = "#141922"     # lane / panel fill
BORDER = "#283141"    # card border
TEXT = "#E8ECF2"      # main text
MUTED = "#8C96A8"     # secondary text, arrows
CYAN = "#3FD0FF"      # labels and key numbers
PURPLE = "#B9A1FF"    # second accent
RED = "#FF5A5F"       # scam / hook
TEAL_FILL = "#12202B"  # highlighted card fill

FONT_DIR = Path(__file__).resolve().parents[2] / "visuals" / "fonts"


def set_font():
    for f in sorted(FONT_DIR.glob("*.ttf")):
        font_manager.fontManager.addfont(str(f))
    plt.rcParams.update({
        "font.family": ["Carlito", "DejaVu Sans"],
        "text.color": TEXT,
    })


def new_fig(w, h):
    fig = plt.figure(figsize=(w, h), facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_axis_off()
    return fig, ax


def rect(ax, x, y, w, h, fill=CARD, edge=BORDER, lw=1.3, r=0.008, z=2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                facecolor=fill, edgecolor=edge, linewidth=lw, zorder=z))


def card(ax, x, y, w, h, kicker=None, title=None, body=None, *, kick_size=11,
         title_size=15, body_size=12, fill=CARD, edge=BORDER, lw=1.3, line_h=0.032,
         pad=0.014, top=0.022, kick_color=CYAN):
    """A slide card: CYAN CAPS KICKER, white bold title, grey body text."""
    rect(ax, x, y, w, h, fill, edge, lw)
    ty = y + h - top
    if kicker:
        ax.text(x + pad, ty, kicker.upper(), fontsize=kick_size, fontweight="bold",
                color=kick_color, va="top", zorder=3)
        ty -= line_h * kick_size / 11 * 1.25
    if title:
        ax.text(x + pad, ty, title, fontsize=title_size, fontweight="bold", color=TEXT,
                va="top", zorder=3, linespacing=1.15)
        ty -= line_h * title_size / 12 * (title.count("\n") + 1) * 1.05 + line_h * 0.25
    if body:
        ax.text(x + pad, ty, body, fontsize=body_size, color=TEXT, va="top", zorder=3,
                linespacing=1.35)
    return ty


def arrow(ax, x0, y0, x1, y1, color=MUTED, lw=1.8):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=14,
                                 color=color, linewidth=lw, zorder=4, shrinkA=0, shrinkB=0))


def heading(ax, title, subtitle, y=0.95):
    ax.text(0.035, y, title, fontsize=34, fontweight="bold", color=TEXT, va="top")
    ax.text(0.035, y - 0.075, subtitle, fontsize=15, color=MUTED, va="top")


# ================================================================ visual abstract
def visual_abstract(path):
    fig, ax = new_fig(16, 9)
    heading(ax, "ScamSense in one picture",
            "Early warning for scams in in-game trading chats: read the chat message by message, "
            "name the scam type at or before the harmful request")

    # top row: input -> model -> output -> use
    y0, h = 0.40, 0.42
    xs = [0.035, 0.29, 0.545, 0.785]
    ws = [0.225, 0.225, 0.21, 0.18]

    card(ax, xs[0], y0, ws[0], h, "Input", None,
         "Messages 1..k of a trading chat on\nSteam, Roblox or Discord, plus\n"
         "[EVENT] lines in time order", body_size=12.5)
    # example chat
    cx, cy = xs[0] + 0.012, y0 + 0.02
    rect(ax, cx, cy, ws[0] - 0.024, 0.2, fill=BG, edge=BORDER, lw=1, z=3)
    lines = [
        ("<USER_1>: ", "still selling the hat?", TEXT),
        ("<USER_WARN>: ", "yeah, 150 keys", TEXT),
        ("<USER_1>: ", "add <USER_2> and send", RED),
        ("", "  the hat to them first", RED),
        ("[EVENT] ", "friend_request, new acc", MUTED),
    ]
    for i, (who, msg, col) in enumerate(lines):
        yy = cy + 0.175 - i * 0.034
        ax.text(cx + 0.008, yy, who + msg, fontsize=10.5, color=col, va="top", zorder=4,
                family="DejaVu Sans Mono")
    ax.text(xs[0] + 0.014, cy + 0.215, "Red = the hook: the first harmful request",
            fontsize=11, color=RED, va="bottom", zorder=4)

    card(ax, xs[1], y0, ws[1], h, "Model", "DeBERTa-v3-base",
         "Fine-tuned to classify every prefix,\ntrained only on synthetic chats\n"
         "(no public dataset exists)\n\n"
         "Compared with keyword rules,\nTF-IDF + LR, MiniLM + LR,\n"
         "Llama-3.1-8B zero / few-shot\nand Qwen2.5-0.5B + LoRA",
         fill=TEAL_FILL, edge=CYAN, lw=1.6, body_size=12.5)

    ty = card(ax, xs[2], y0, ws[2], h, "Output", None, "One of 5 classes for every prefix",
              body_size=12.5)
    classes = [("legit", TEXT), ("fake_middleman", RED), ("fake_payment", RED),
               ("phishing", RED), ("impersonation", RED)]
    for i, (c, col) in enumerate(classes):
        ax.text(xs[2] + 0.022, ty - 0.055 - i * 0.04, "\u25cf  " + c, color=col, fontsize=13,
                va="top", zorder=3)
    ax.text(xs[2] + 0.014, y0 + 0.07, "Alert only when the scam probability\n"
            "passes a threshold set on validation", fontsize=11, color=MUTED, va="top",
            zorder=3, linespacing=1.35)

    card(ax, xs[3], y0, ws[3], h, "Use", None,
         "Warn the player during\nthe chat, before the item\nis sent or the link opened,\n"
         "and say which trick it is", body_size=12.5)
    ax.text(xs[3] + 0.014, y0 + 0.165, "ALERT TIME", fontsize=11, fontweight="bold",
            color=CYAN, va="top", zorder=3)
    ax.text(xs[3] + 0.014, y0 + 0.12, "alert message \u2212 hook\n0 = at the hook\n"
            "< 0 = before it", fontsize=12, color=TEXT, va="top", zorder=3, linespacing=1.35)

    for i in range(3):
        arrow(ax, xs[i] + ws[i] + 0.005, y0 + h / 2, xs[i + 1] - 0.005, y0 + h / 2, lw=2.2)

    # bottom row
    by, bh = 0.06, 0.27
    card(ax, 0.035, by, 0.48, bh, "Training data \u00b7 synthetic, made from the label",
         f"{N_CHATS} chats",
         "Sample a config (label, game, tactic, length, hook position)\n"
         "\u2192 GPT-5-mini writes the chat, trade events are built in code\n"
         "\u2192 code checks, near-duplicate removal, LLM judge (Gemma 4 12B)\n"
         "\u2192 dataset v1.0, 41% legit, split by scenario group",
         title_size=22, body_size=12.5)
    card(ax, 0.535, by, 0.43, bh, "Evaluation \u00b7 synthetic and real", "Same code for every model",
         f"Synthetic val / test: {N_VAL} / {N_TEST} chats from unseen scenarios\n"
         f"Chats from 4 other LLMs: {N_XGEN}, used to choose the model\n"
         f"Real chats from public scam reports, labeled blind:\n"
         f"dev {N_REAL_DEV} (with other-LLM legit), final test {N_REAL_FINAL}\n",
         title_size=16, body_size=12.5)
    ax.text(0.535 + 0.014, by + 0.03, "macro-F1  \u00b7  false alarms on legit  \u00b7  alert time",
            fontsize=12.5, color=CYAN, fontweight="bold", va="center", zorder=3)

    arrow(ax, 0.2, by + bh + 0.006, xs[1] + 0.05, y0 - 0.006, color=CYAN, lw=1.8)
    arrow(ax, xs[2] + ws[2] / 2, y0 - 0.006, xs[2] + ws[2] / 2, by + bh + 0.006, color=CYAN,
          lw=1.8)

    fig.savefig(path, dpi=160, facecolor=BG)
    plt.close(fig)


# ================================================================ pipeline
def pipeline(path):
    fig, ax = new_fig(16, 11)
    heading(ax, "Pipeline: data, models and evaluation",
            "Every step is a script in src/ with a config in configs/; every request, answer "
            "and result is logged", y=0.965)

    def lane(y, h, label):
        rect(ax, 0.02, y, 0.96, h, fill=PANEL, edge=BORDER, lw=1, r=0.006, z=0)
        ax.text(0.032, y + h - 0.014, label.upper(), fontsize=12, fontweight="bold",
                color=CYAN, va="top")

    kw = dict(title_size=12.5, body_size=10.5, kick_size=10, line_h=0.022, top=0.016, pad=0.009)

    # ---- A: synthetic data
    lane(0.62, 0.235, "A \u00b7 Synthetic data (training)")
    ay, ah, aw = 0.627, 0.195, 0.108
    steps = [
        ("Sample\nconfigs", "label, game,\ntactic, length,\nhook position\n(seeds 42-44)"),
        ("Trade events\nin code", "friend request,\ntrade offer,\naccount age"),
        ("Generate\nchat", "GPT-5-mini\n(Azure OpenAI),\nprompt v8 / v9\n+ few-shot chats"),
        ("Code\nchecks", "schema, place-\nholders, events,\nlength;\nup to 3 retries"),
        ("Filters +\ndedup", "rule filters,\nnear-duplicate\nremoval"),
        ("LLM\njudge", "Gemma 4 12B,\n4-bit, Kaggle;\nlabel not shown;\nkeep if label\nand hook agree"),
        ("Dataset\nv1.0", f"{N_CHATS} chats,\nfrozen with a\nmanifest\n(counts, hashes)"),
        ("Split +\nprefixes", f"by scenario group:\ntrain {N_TRAIN}\nval {N_VAL}\n"
                          f"test {N_TEST};\nneutral <LINK>"),
    ]
    gap = (0.95 - 0.035 - len(steps) * aw) / (len(steps) - 1)
    x = 0.035
    for i, (t, b) in enumerate(steps):
        hi = t.startswith("Dataset")
        card(ax, x, ay, aw, ah, f"{i + 1:02d}", t, b, fill=TEAL_FILL if hi else CARD,
             edge=CYAN if hi else BORDER, **kw)
        if i < len(steps) - 1:
            arrow(ax, x + aw + 0.002, ay + ah / 2, x + aw + gap - 0.002, ay + ah / 2)
        x += aw + gap
    split_x = x - gap - aw / 2

    # ---- C: models
    lane(0.395, 0.195, "C \u00b7 Models: each one classifies every prefix into the 5 classes")
    my, mh, mw = 0.405, 0.14, 0.143
    models = [
        ("Baseline", "Keyword rules", "one regex per class;\nis a filter enough?"),
        ("Baseline", "TF-IDF + LR", "word 1-2-grams; do\nwords alone separate\nthe classes?"),
        ("Baseline", "MiniLM + LR", "frozen sentence\nembeddings"),
        ("No training", "Llama-3.1-8B", "zero-shot and few-shot\nprompts (OpenRouter)"),
        ("Ours \u00b7 fine-tuned", "DeBERTa-v3-base", f"{N_SEEDS} seeds, mean \u00b1 sd;\n"
                                                     "alert threshold \u03c4"),
        ("Fine-tuned \u00b7 LoRA", "Qwen2.5-0.5B", "generative; answers\nwith the class name"),
    ]
    gap = (0.95 - 0.035 - len(models) * mw) / (len(models) - 1)
    x = 0.035
    for k, t, b in models:
        hi = t.startswith("DeBERTa")
        card(ax, x, my, mw, mh, k, t, b, fill=TEAL_FILL if hi else CARD,
             edge=CYAN if hi else BORDER, lw=1.8 if hi else 1.3,
             kick_color=CYAN if hi or "tuned" in k else MUTED, **kw)
        x += mw + gap

    # ---- D: evaluation
    lane(0.185, 0.19, "D \u00b7 Evaluation: same code for every model (src/evaluation/evaluate.py)")
    ey, eh = 0.195, 0.14
    card(ax, 0.035, ey, 0.2, eh, "Predictions", "One row per prefix",
         "chat_id, k, y_true, y_pred,\nhook_msg", **kw)
    card(ax, 0.265, ey, 0.33, eh, "Metrics", "Macro-F1, false alarms, alert time",
         "chat- and prefix-level macro-F1, per-class F1\nfalse alarms = legit chats with any prefix flagged\n"
         "alert time = first correct-and-stable k \u2212 hook", **kw)
    card(ax, 0.625, ey, 0.325, eh, "Sets and analyses", "Synthetic, other LLMs, real",
         f"val / test, {N_XGEN} chats from 4 other LLMs, real dev / test\n"
         "ablation: chat only vs chat + trade events\nrobustness checks, error analysis", **kw)
    arrow(ax, 0.235 + 0.003, ey + eh / 2, 0.265 - 0.003, ey + eh / 2)
    arrow(ax, 0.595 + 0.003, ey + eh / 2, 0.625 - 0.003, ey + eh / 2)

    # ---- B: real data
    lane(0.01, 0.155, "B \u00b7 Real chats (testing only, never used for training)")
    by, bh = 0.02, 0.11
    real = [
        ("Collect", "public scam reports\n(Reddit, forums, screenshots)"),
        ("Anonymize", "placeholders <USER_1>,\n<LINK>, <REDACTED>"),
        ("Label blind", "two annotators, Cohen's \u03ba,\nthen adjudication"),
        ("Real test sets", f"dev {N_REAL_DEV} chats (+ other-LLM legit),\n"
                           f"final test {N_REAL_FINAL}, used once"),
    ]
    xs = [0.035, 0.25, 0.465, 0.68]
    ws = [0.185, 0.185, 0.185, 0.27]
    for i, (t, b) in enumerate(real):
        card(ax, xs[i], by, ws[i], bh, None, t, b, **kw)
        if i < 3:
            arrow(ax, xs[i] + ws[i] + 0.003, by + bh / 2, xs[i + 1] - 0.003, by + bh / 2)

    # lane connections
    arrow(ax, split_x, ay - 0.002, split_x, 0.59 + 0.002, color=CYAN, lw=2)
    ax.text(split_x - 0.008, 0.605, "train prefixes (scam prefixes from the hook on) "
            "for the trained models", fontsize=11, color=CYAN, ha="right", va="center")
    arrow(ax, 0.53, my - 0.002, 0.53, ey + eh + 0.002, color=CYAN, lw=2)
    ax.text(0.538, 0.37, "predictions", fontsize=11, color=CYAN, va="center")
    arrow(ax, 0.815, by + bh + 0.002, 0.815, ey - 0.002, color=PURPLE, lw=2)
    ax.text(0.823, 0.175, "real test chats", fontsize=11, color=PURPLE, va="center")

    fig.savefig(path, dpi=160, facecolor=BG)
    plt.close(fig)


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--out-dir", default="visuals")
    a = p.parse_args()
    set_font()
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    visual_abstract(out / "visual_abstract.png")
    pipeline(out / "pipeline.png")
    print("wrote", out / "visual_abstract.png", "and", out / "pipeline.png")


if __name__ == "__main__":
    main()
