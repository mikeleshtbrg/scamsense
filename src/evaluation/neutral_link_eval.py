"""Evaluate the baselines with neutral link placeholders (evaluation input only).

The link placeholders encode a judgement made when the chat was written or transcribed:
<LINK_OFFICIAL> (real official link), <LINK_LOOKALIKE> (imitation), <LINK_CHECK> (could not tell).
In real chats the transcriber chose them, so <LINK_LOOKALIKE> tells a model that the link is fake,
which a deployed detector would not know. Here every link placeholder in the evaluation text is
replaced by one neutral <LINK>; training is unchanged (same config, same seed).

Writes, next to the existing runs (which are not touched):
    results/predictions/<model>_nolookalike_<set>.csv
    results/metrics/<model>_nolookalike_<set>.json, _per_chat.csv, _report.txt

It also re-checks that the original-input predictions reproduce the saved ones.

Usage (repo root, .venv):
    python -X utf8 -m src.evaluation.neutral_link_eval --model rules
    python -X utf8 -m src.evaluation.neutral_link_eval --model tfidf
    python -X utf8 -m src.evaluation.neutral_link_eval --model tfidf --config configs/baselines_drop_prehook.yaml --name tfidf_drop_prehook
    python -X utf8 -m src.evaluation.neutral_link_eval --model sbert
"""

from __future__ import annotations

import argparse
import re

import pandas as pd
import yaml

from src.evaluation.evaluate import save_metrics
from src.models.baselines import (METRIC_DIR, PRED_DIR, RULES, fit_sbert, fit_tfidf, load_split,
                                  predict_rules, write_report)
from src.utils.seed import set_seed

LINK_RE = re.compile(r"<LINK_(?:OFFICIAL|LOOKALIKE|CHECK)>")
NEUTRAL = "<LINK>"


def neutralise(texts: list[str]) -> list[str]:
    return [LINK_RE.sub(NEUTRAL, t) for t in texts]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True, choices=["rules", "tfidf", "sbert"])
    ap.add_argument("--config", default="configs/baselines.yaml")
    ap.add_argument("--name")
    args = ap.parse_args()

    cfg = yaml.safe_load(open(args.config, encoding="utf-8"))
    seed = set_seed(cfg["seed"])
    name = args.name or args.model

    if args.model == "rules":
        predict = predict_rules
        train_info = {"rules": [[lab, pat.pattern] for lab, pat in RULES]}
    else:
        train = load_split(cfg["splits_dir"], "train")
        if cfg["drop_pre_hook_scam_from_train"]:
            train = train[~((train["y_true"] != "legit") & train["pre_hook"])]
        print(f"training {args.model} on {len(train)} prefixes ...")
        fit = fit_tfidf if args.model == "tfidf" else fit_sbert
        predict, _ = fit(train, cfg[args.model], seed)
        train_info = {"train_prefixes": int(len(train)), args.model: cfg[args.model]}

    for set_name in cfg["eval_sets"]:
        df = load_split(cfg["splits_dir"], set_name)
        texts = df["text"].tolist()

        # reproducibility check against the saved run (original input)
        saved = pd.read_csv(PRED_DIR / f"{name}_{set_name}.csv")
        orig = predict(texts)
        same = (pd.Series(orig).values == saved.sort_values(["chat_id", "k"]).set_index(["chat_id", "k"])
                .loc[list(zip(df["chat_id"], df["k"])), "y_pred"].values).mean()
        print(f"[{name}/{set_name}] original-input predictions equal to the saved run: {same:.4f}")

        n_changed = sum(t != n for t, n in zip(texts, neutralise(texts)))
        df["y_pred"] = predict(neutralise(texts))
        preds = df[["chat_id", "k", "y_true", "y_pred", "hook_msg", "source"]]
        run = f"{name}_nolookalike_{set_name}"
        preds.to_csv(PRED_DIR / f"{run}.csv", index=False)
        config = {"model": args.model, "eval_set": set_name, "seed": seed,
                  "eval_input": "link placeholders <LINK_OFFICIAL|LOOKALIKE|CHECK> -> <LINK> (evaluation only)",
                  "prefixes_changed": int(n_changed), "original_run_reproduced": float(same),
                  "drop_pre_hook_scam_from_train": cfg["drop_pre_hook_scam_from_train"], **train_info}
        save_metrics(preds, run, METRIC_DIR, config)
        write_report(preds, METRIC_DIR / f"{run}_report.txt")
        print(f"  wrote {run} ({n_changed} prefixes changed)")


if __name__ == "__main__":
    main()
