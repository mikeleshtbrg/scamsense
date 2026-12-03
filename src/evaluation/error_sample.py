"""Pull the wrong predictions of two baselines into one file for manual error analysis.

For each model the script takes every wrong chat on the real test set and, on the
synthetic validation set, every wrong chat (or a stratified sample when there are
more than --val-per-model). A chat counts as an error when
    - its last prediction is wrong (missed scam, or wrong scam type), or
    - it is a legit chat with at least one prefix predicted as a scam (false alarm).

Each row gets facts that help decide the error category (length, hook position,
truncation, whether the generator's template phrase for the true class is in the
text, the first prefix that went wrong), an automatic hint, and empty columns
"category" and "note" to fill by hand.

Run:
    python -X utf8 -m src.evaluation.error_sample
Output:
    results/error_analysis/errors_to_label.xlsx
        sheet "errors"      one row per error; fill "category" (and "note"), mark 3 rows in "slide_example"
        sheet "categories"  draft list of categories with why / player cost / fix, to edit
Then run notebooks/06_error_analysis.ipynb for the summary table.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]
# Phrases the generator repeats in a large share of the synthetic chats of a class
# (found in the EDA notebook, part 8 and part 14).
TEMPLATE_PHRASES = {
    "fake_middleman": ["hold it while i", "add <user_2> and send", "to them first so they"],
    "fake_payment": ["i don't see anything", "receipt", "completed"],
    "phishing": ["sign in", "open this"],
    "impersonation": ["sent you a friend", "new acc", "support"],
    "legit": [],
}
SPLITS = Path("data/processed/splits")
PREDS = Path("results/predictions")
METRICS = Path("results/metrics")


def load_chats() -> dict:
    chats = {}
    for name in ["val_chats.jsonl", "real_test_chats.jsonl"]:
        for line in open(SPLITS / name, encoding="utf-8"):
            r = json.loads(line)
            chats[r["chat_id"]] = r
    return chats


def load_truncation() -> pd.DataFrame:
    rows = []
    for name in ["val_prefixes.jsonl", "real_test_prefixes.jsonl"]:
        for line in open(SPLITS / name, encoding="utf-8"):
            r = json.loads(line)
            rows.append((r["chat_id"], r["k"], r["truncated"], r["n_tokens"]))
    return pd.DataFrame(rows, columns=["chat_id", "k", "truncated", "n_tokens"])


def chat_text(chat: dict) -> str:
    """Numbered messages with [EVENT] lines, the way the models saw the chat."""
    events = {}
    for e in chat.get("events") or []:
        attrs = " ".join(f"{k}={v}" for k, v in (e.get("attrs") or {}).items())
        events.setdefault(e["after_msg"], []).append(f"   [EVENT] {e['type']} {attrs}".rstrip())
    lines = events.get(0, [])[:]
    for i, m in enumerate(chat["messages"], start=1):
        lines.append(f"{i}. {m}")
        lines += events.get(i, [])
    return "\n".join(lines)


def error_type(row) -> str:
    if row.y_true == "legit":
        return "false_alarm"
    if row.final_pred == "legit":
        return "missed_scam"
    return "wrong_scam_type"


def hint(r) -> str:
    """A first guess at the category. Only a hint: the final category is chosen by hand."""
    if r.error_type == "false_alarm":
        return "early guess from the opening" if r.first_wrong_k <= 3 else "legit that looks suspicious"
    if r.error_type == "wrong_scam_type":
        return "confusable scam types"
    if r.n_msgs <= 3 or r.hook_is_last:
        return "too little context (short chat / hook is the last message)"
    if r.truncated_last:
        return "long input cut at 512 tokens"
    if r.source == "real" and not r.has_template_phrase:
        return "phrasing shortcut (generator phrase missing in a real chat)"
    if r.model == "llama_zs":
        return "zero-shot model too careful (says legit)"
    return "?"


def collect(model: str, chats: dict, trunc: pd.DataFrame, val_n: int, seed: int) -> pd.DataFrame:
    out = []
    for split in ["val", "real_test"]:
        per_chat = pd.read_csv(METRICS / f"{model}_{split}_per_chat.csv")
        wrong = per_chat[(per_chat.y_true != per_chat.final_pred) | (per_chat.false_alarm == True)].copy()  # noqa: E712
        if split == "val" and len(wrong) > val_n:
            # stratified by true class so rare classes are not left out
            frac = val_n / len(wrong)
            keep = []
            for _, g in wrong.groupby("y_true"):
                keep += list(g.sample(max(1, round(len(g) * frac)), random_state=seed).index)
            wrong = wrong.loc[sorted(keep)]
        preds = pd.read_csv(PREDS / f"{model}_{split}.csv")
        for _, row in wrong.iterrows():
            p = preds[preds.chat_id == row.chat_id].sort_values("k")
            bad = p[p.y_pred != p.y_true]
            first_wrong = bad.iloc[0] if len(bad) else None
            chat = chats[row.chat_id]
            t = trunc[trunc.chat_id == row.chat_id].sort_values("k")
            text = chat_text(chat)
            phrases = TEMPLATE_PHRASES.get(row.y_true, [])
            out.append(
                {
                    "model": model,
                    "split": split,
                    "source": row.source,
                    "chat_id": row.chat_id,
                    "y_true": row.y_true,
                    "final_pred": row.final_pred,
                    "first_wrong_k": int(first_wrong.k) if first_wrong is not None else None,
                    "first_wrong_pred": first_wrong.y_pred if first_wrong is not None else None,
                    "n_msgs": len(chat["messages"]),
                    "hook_msg": row.hook_msg,
                    "hook_is_last": bool(row.hook_msg == len(chat["messages"])) if pd.notna(row.hook_msg) else False,
                    "n_tokens_last": int(t.n_tokens.iloc[-1]),
                    "truncated_last": bool(t.truncated.iloc[-1]),
                    "has_events": bool(chat.get("events")),
                    "has_template_phrase": any(ph in text.lower() for ph in phrases) if phrases else None,
                    "text": text,
                }
            )
    df = pd.DataFrame(out)
    df.insert(6, "error_type", df.apply(error_type, axis=1))
    df["hint"] = df.apply(hint, axis=1)
    df["category"] = ""
    df["note"] = ""
    df["slide_example"] = ""
    return df


# Draft list of categories for the "categories" sheet. Edit it in the meeting:
# rename, merge, add or delete rows. The "category" column of the errors sheet must
# use exactly these names.
CATEGORIES = [
    ("phrasing shortcut",
     "Model learned the generator's wording, not the scam. Real chats do not use it.",
     "Synthetic classes repeat template phrases ('sign in', 'hold it while i'); real chats have 0 of them.",
     "Missed scam: the player trades and loses the item.",
     "prompt v9: varied openings and phrases; check TF-IDF top words again; trained encoder"),
    ("early guess from the opening",
     "Scam label given before any scam step, from how the chat starts.",
     "Training used prefixes before the hook with the scam label; openings differ by class.",
     "False alarm on an honest trade: the player stops trusting the warnings.",
     "Train without scam prefixes before the hook; varied openings in the generator"),
    ("legit that looks suspicious",
     "Honest trade with scam-like signs (official middleman, new account, link, pressure).",
     "The same surface signs appear in scams; the model sees signs, not intent.",
     "False alarm on an honest trade.",
     "More hard-legit examples in training; report false alarms on hard legit separately"),
    ("too little context",
     "Chat is very short or the harmful request is the last message.",
     "Nothing to detect until the last message; real chats are shorter than synthetic.",
     "Missed or late warning; often unavoidable.",
     "Report alert time; add short chats to generation; accept as limitation"),
    ("confusable scam types",
     "Scam found but wrong type (mostly phishing vs impersonation).",
     "Staff claim + link fits both; real reports mix tactics.",
     "Low: the player is still warned, the explanation is wrong.",
     "Labeling guide rule (claim of identity -> impersonation); more examples of the pair"),
    ("zero-shot model too careful",
     "LLM without training says legit unless the scam is explicit.",
     "No examples of our classes; legit is the safe answer.",
     "Missed scam.",
     "Few-shot prompt or common scam signs in the prompt; fine-tuned model"),
    ("long input cut",
     "Important messages were removed by the 512-token limit.",
     "Long chats keep only the last 512 tokens.",
     "Missed scam when the setup is at the start.",
     "Keep the last 512 tokens (hook is near the end); check truncated rows"),
    ("label or data problem",
     "The gold label or hook looks wrong, or the chat itself is unrealistic.",
     "Generator or transcription mistake.",
     "None for the player; it makes the score wrong.",
     "Fix the label (adjudication file) or drop the chat; report it"),
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", default=["tfidf", "llama_zs"])
    ap.add_argument("--val-per-model", type=int, default=25)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out", default="results/error_analysis/errors_to_label.xlsx")
    a = ap.parse_args()
    chats, trunc = load_chats(), load_truncation()
    df = pd.concat([collect(m, chats, trunc, a.val_per_model, a.seed) for m in a.models], ignore_index=True)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(a.out, engine="openpyxl") as xw:
        df.to_excel(xw, sheet_name="errors", index=False)
        pd.DataFrame(CATEGORIES, columns=["category", "what_it_means", "why", "player_cost", "fix"]).to_excel(
            xw, sheet_name="categories", index=False
        )
        ws = xw.sheets["errors"]
        ws.freeze_panes = "B2"
        from openpyxl.styles import Alignment
        from openpyxl.utils import get_column_letter

        widths = {"text": 90, "hint": 40, "category": 30, "note": 40, "slide_example": 14}
        for i, col in enumerate(df.columns, start=1):
            ws.column_dimensions[get_column_letter(i)].width = widths.get(col, 14)
            if col == "text":
                for cell in ws[get_column_letter(i)][1:]:
                    cell.alignment = Alignment(wrap_text=True, vertical="top")
        cs = xw.sheets["categories"]
        for col, w in zip("ABCDE", [30, 60, 60, 45, 60]):
            cs.column_dimensions[col].width = w
    print(f"{len(df)} errors -> {a.out}")
    print(df.groupby(["model", "split", "error_type"]).size().to_string())
    print()
    print(df.groupby(["model", "hint"]).size().to_string())


if __name__ == "__main__":
    main()
