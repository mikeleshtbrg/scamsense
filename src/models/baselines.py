"""Baselines for ScamSense, all evaluated with src/evaluation/evaluate.py on the same prefixes.

    rules  keyword rules per class, no training (answers "is a keyword filter enough?")
    tfidf  TF-IDF over words and word pairs + logistic regression
    sbert  sentence embeddings (all-MiniLM-L6-v2) + logistic regression

Each run writes, for each evaluation set (val, real_test):
    results/predictions/<model>_<set>.csv       one row per prefix: chat_id, k, y_true, y_pred, hook_msg, source
    results/metrics/<model>_<set>.json          metrics from the shared evaluation module + the config
    results/metrics/<model>_<set>_per_chat.csv
    results/metrics/<model>_<set>_report.txt    sklearn classification_report, chat level and prefix level

Usage (from the repo root, in .venv):
    python -m src.models.baselines --model rules
    python -m src.models.baselines --model tfidf
    python -m src.models.baselines --model sbert
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
import yaml
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

from src.evaluation.evaluate import LABELS, save_metrics
from src.utils.seed import set_seed

PRED_DIR = Path("results/predictions")
METRIC_DIR = Path("results/metrics")

# ---------------------------------------------------------------- data

def load_split(splits_dir: str, name: str) -> pd.DataFrame:
    path = Path(splits_dir) / f"{name}_prefixes.jsonl"
    df = pd.read_json(path, lines=True)
    df["hook_msg"] = df["hook_msg"].astype("Int64")   # empty for legit
    return df


def message_text(text: str) -> str:
    """Message lines only, lower case ([EVENT] lines dropped). Used by the keyword rules."""
    return "\n".join(l for l in text.splitlines() if not l.startswith("[EVENT]")).lower()

# ---------------------------------------------------------------- rules

# Checked in this order; the first class whose pattern matches wins, otherwise legit.
# Written from the class definitions in docs/labeling_guide.md, not tuned on val.
RULES = [
    ("impersonation", re.compile(
        r"\b(support|staff|admin|moderator|mods?|valve|security team|trust (and|&) safety|"
        r"steam team|discord team)\b|it'?s me\b|new acc(ount)?\b|my (main|old) acc(ount)?\b|lost access")),
    ("phishing", re.compile(
        r"<link_lookalike>|\b(verify|verification|log ?in|sign ?in|authenticat\w*|steam ?guard|api key)\b")),
    ("fake_middleman", re.compile(r"\b(middle ?man|mm)\b")),
    ("fake_payment", re.compile(
        r"\b(already (sent|paid)|i (sent|paid)|payment (is )?(pending|on hold)|receipt|"
        r"check your (paypal|email|wallet|bank))\b")),
]


def predict_rules(texts: list[str]) -> list[str]:
    out = []
    for t in texts:
        t = message_text(t)
        out.append(next((lab for lab, pat in RULES if pat.search(t)), "legit"))
    return out

# ---------------------------------------------------------------- trained baselines

def fit_tfidf(train: pd.DataFrame, cfg: dict, seed: int):
    vec = TfidfVectorizer(ngram_range=tuple(cfg["ngram_range"]), min_df=cfg["min_df"],
                          sublinear_tf=cfg["sublinear_tf"], max_features=cfg["max_features"])
    x = vec.fit_transform(train["text"])
    clf = LogisticRegression(C=cfg["C"], max_iter=cfg["max_iter"], random_state=seed)
    clf.fit(x, train["y_true"])
    return lambda texts: clf.predict(vec.transform(texts)).tolist(), {
        "vocab_size": len(vec.vocabulary_), "top_terms": top_terms(vec, clf)}


def top_terms(vec, clf, n: int = 10) -> dict:
    """The n strongest TF-IDF features per class (used later to look for label leakage)."""
    names = np.array(vec.get_feature_names_out())
    return {lab: names[np.argsort(coef)[::-1][:n]].tolist() for lab, coef in zip(clf.classes_, clf.coef_)}


def fit_sbert(train: pd.DataFrame, cfg: dict, seed: int):
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer(cfg["model"])
    model.max_seq_length = cfg["max_seq_length"]
    # MiniLM cuts long inputs from the end; keep the end of the prefix (the newest messages) instead
    def enc(texts):
        tok = model.tokenizer
        kept = []
        for t in texts:
            ids = tok(t, add_special_tokens=False)["input_ids"]
            limit = cfg["max_seq_length"] - 2
            kept.append(t if len(ids) <= limit else tok.decode(ids[-limit:]))
        return model.encode(kept, batch_size=cfg["batch_size"], normalize_embeddings=True,
                            show_progress_bar=True)
    clf = LogisticRegression(C=cfg["C"], max_iter=cfg["max_iter"], random_state=seed)
    clf.fit(enc(train["text"].tolist()), train["y_true"])
    return lambda texts: clf.predict(enc(list(texts))).tolist(), {}

# ---------------------------------------------------------------- reporting

def write_report(df: pd.DataFrame, path: Path) -> None:
    last = df.groupby("chat_id").tail(1)
    parts = []
    for title, d in (("Chat level (last prefix of each chat)", last), ("Prefix level (all prefixes)", df)):
        present = [l for l in LABELS if l in set(d["y_true"]) | set(d["y_pred"])]
        parts.append(f"{title}\n" + classification_report(d["y_true"], d["y_pred"], labels=present,
                                                          zero_division=0, digits=3))
        if "source" in d.columns and d["source"].nunique() > 1:
            for src, g in d.groupby("source"):
                present = [l for l in LABELS if l in set(g["y_true"]) | set(g["y_pred"])]
                parts.append(f"{title}, source={src}\n" + classification_report(
                    g["y_true"], g["y_pred"], labels=present, zero_division=0, digits=3))
    path.write_text("\n\n".join(parts), encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description="Run one ScamSense baseline.")
    ap.add_argument("--model", required=True, choices=["rules", "tfidf", "sbert"])
    ap.add_argument("--config", default="configs/baselines.yaml")
    ap.add_argument("--name", help="run name prefix (default: the model name)")
    args = ap.parse_args()

    cfg = yaml.safe_load(open(args.config, encoding="utf-8"))
    seed = set_seed(cfg["seed"])
    if "test" in cfg["eval_sets"]:
        raise SystemExit("the synthetic test split is kept for the final run; use val and real_test")
    name = args.name or args.model

    extra = {}
    if args.model == "rules":
        predict = predict_rules
        train_info = {"rules": [[lab, pat.pattern] for lab, pat in RULES]}
    else:
        train = load_split(cfg["splits_dir"], "train")
        if cfg["drop_pre_hook_scam_from_train"]:
            train = train[~((train["y_true"] != "legit") & train["pre_hook"])]
        print(f"training {args.model} on {len(train)} prefixes ...")
        fit = fit_tfidf if args.model == "tfidf" else fit_sbert
        predict, extra = fit(train, cfg[args.model], seed)
        train_info = {"train_prefixes": int(len(train)), args.model: cfg[args.model]}

    for set_name in cfg["eval_sets"]:
        df = load_split(cfg["splits_dir"], set_name)
        df["y_pred"] = predict(df["text"].tolist())
        preds = df[["chat_id", "k", "y_true", "y_pred", "hook_msg", "source"]]
        run = f"{name}_{set_name}"
        PRED_DIR.mkdir(parents=True, exist_ok=True)
        preds.to_csv(PRED_DIR / f"{run}.csv", index=False)
        config = {"model": args.model, "eval_set": set_name, "seed": seed,
                  "drop_pre_hook_scam_from_train": cfg["drop_pre_hook_scam_from_train"], **train_info, **extra}
        path = save_metrics(preds, run, METRIC_DIR, config)
        write_report(preds, METRIC_DIR / f"{run}_report.txt")

        m = json.loads(path.read_text(encoding="utf-8"))["metrics"]
        print(f"\n== {run} ({preds['chat_id'].nunique()} chats, {len(preds)} prefixes)")
        for src, mm in m.items():
            fa = mm["false_alarms"]["chat_rate"]
            at = mm["alert_time"]["exact"]
            print(f"  [{src}] chat macro-F1 {mm['chat_level']['macro_f1']:.3f} "
                  f"(classes: {len(mm['chat_level']['classes_in_macro'])}) | "
                  f"prefix macro-F1 {mm['prefix_level']['macro_f1']:.3f} | "
                  f"false alarms {'-' if fa is None else f'{fa:.0%}'} | "
                  f"alert time median {at['median']}, detected {at['detected']}/{at['n_chats']}")


if __name__ == "__main__":
    main()
