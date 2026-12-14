"""Events shortcut check: evaluate the baselines on synthetic val with every [EVENT] line removed.

Synthetic chats carry platform event lines ([EVENT] friend_request ..., [EVENT] trade_offer ...);
real chats have none. If a model leans on the events, its val score should drop once they are gone.
Training is unchanged (same config, same seed). The evaluation input also has the neutral <LINK>
placeholder (as in neutral_link_eval.py), so the only difference from the *_nolookalike_val runs is
the removed event lines.

The keyword rules already ignore [EVENT] lines (baselines.message_text), so their two numbers must
be equal; they are run anyway as a check.

Writes new files only (nothing existing is touched):
    results/predictions/<name>_noevents_val.csv
    results/metrics/<name>_noevents_val.json, _per_chat.csv, _report.txt

Usage (repo root, .venv):
    python -X utf8 -m src.evaluation.noevents_eval --model rules
    python -X utf8 -m src.evaluation.noevents_eval --model tfidf
    python -X utf8 -m src.evaluation.noevents_eval --model tfidf --config configs/baselines_drop_prehook.yaml --name tfidf_drop_prehook
    python -X utf8 -m src.evaluation.noevents_eval --model sbert
"""

from __future__ import annotations

import argparse
import json

import yaml

from src.evaluation.evaluate import evaluate_all, save_metrics
from src.evaluation.neutral_link_eval import neutralise
from src.models.baselines import (METRIC_DIR, PRED_DIR, RULES, fit_sbert, fit_tfidf, load_split,
                                  predict_rules, write_report)
from src.utils.seed import set_seed


def drop_events(texts: list[str]) -> list[str]:
    return ["\n".join(l for l in t.splitlines() if not l.startswith("[EVENT]")) for t in texts]


def summary(m: dict) -> dict:
    a = m["all"]
    return {"chat_macro_f1": round(a["chat_level"]["macro_f1"], 4),
            "false_alarm_chats": round(a["false_alarms"]["chat_rate"] * a["false_alarms"]["n_legit_chats"]),
            "n_legit_chats": a["false_alarms"]["n_legit_chats"],
            "right_type": f'{a["alert_time"]["exact"]["detected"]}/{a["alert_time"]["exact"]["n_chats"]}',
            "alert_median_right_type": a["alert_time"]["exact"]["median"],
            "warned": f'{a["alert_time"]["any_scam"]["detected"]}/{a["alert_time"]["any_scam"]["n_chats"]}'}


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

    df = load_split(cfg["splits_dir"], "val")
    texts = neutralise(df["text"].tolist())
    cols = ["chat_id", "k", "y_true", "y_pred", "hook_msg", "source"]

    # with events (neutral link): same input as the *_nolookalike_val run; kept in memory only
    df["y_pred"] = predict(texts)
    with_ev = evaluate_all(df[cols].copy())

    no_ev_texts = drop_events(texts)
    n_changed = sum(a != b for a, b in zip(texts, no_ev_texts))
    df["y_pred"] = predict(no_ev_texts)
    preds = df[cols]
    run = f"{name}_noevents_val"
    preds.to_csv(PRED_DIR / f"{run}.csv", index=False)
    config = {"model": args.model, "eval_set": "val", "seed": seed,
              "eval_input": "[EVENT] lines removed; link placeholders -> <LINK> (evaluation only)",
              "prefixes_changed_by_event_removal": int(n_changed),
              "with_events_same_code": summary(with_ev),
              "drop_pre_hook_scam_from_train": cfg["drop_pre_hook_scam_from_train"], **train_info}
    save_metrics(preds, run, METRIC_DIR, config)
    write_report(preds, METRIC_DIR / f"{run}_report.txt")
    no_ev = json.load(open(METRIC_DIR / f"{run}.json", encoding="utf-8"))["metrics"]
    print(f"[{name}] {n_changed} prefixes changed")
    print("  with events:   ", summary(with_ev))
    print("  without events:", summary(no_ev))


if __name__ == "__main__":
    main()
