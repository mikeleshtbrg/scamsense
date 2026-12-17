"""Evaluate the zero-shot / few-shot LLM baseline from the CSV that notebooks/05_zero_shot_llama.ipynb
writes on Kaggle, or that src/models/llm_api_eval.py writes through OpenRouter (same columns).

The notebook or the API script runs the model; this script splits its output per evaluation set and
runs the same evaluation as the other baselines (src/evaluation/evaluate.py + the classification report).

Writes, for each set in the CSV (val, real_test):
    results/predictions/<name>_<set>.csv       chat_id, k, y_true, y_pred, hook_msg, source
    results/predictions/<name>_<set>_raw.csv   the same + the raw model answer and whether it was readable
    results/metrics/<name>_<set>.json          metrics + config (model, prompt, unreadable answers, speed)
    results/metrics/<name>_<set>_per_chat.csv
    results/metrics/<name>_<set>_report.txt

Usage (from the repo root, in .venv):
    python -m src.models.zero_shot_eval --kaggle-csv ~/Downloads/zs_llama31_8b_zs_v1.csv
    python -m src.models.zero_shot_eval --kaggle-csv results/experiment_logs/llm_api/llama_zs_v2/llama_zs_v2.csv \
        --name llama_zs_v2 --run-json results/experiment_logs/llm_api/llama_zs_v2/llama_zs_v2_run.json
--run-json copies the API run's settings (provider, precision, prompt, examples, cost) into the
config; its "quantization" replaces the Kaggle default.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from src.evaluation.evaluate import save_metrics
from src.models.baselines import METRIC_DIR, PRED_DIR, write_report

COLS = ["chat_id", "k", "y_true", "y_pred", "hook_msg", "source"]


def main() -> None:
    ap = argparse.ArgumentParser(description="Evaluate the zero-shot LLM baseline.")
    ap.add_argument("--kaggle-csv", required=True, help="zs_<TAG>.csv downloaded from the Kaggle notebook")
    ap.add_argument("--name", default="llama_zs", help="run name prefix")
    ap.add_argument("--model", default="meta-llama/Llama-3.1-8B-Instruct")
    ap.add_argument("--prompt", default="configs/prompts/zero_shot_prompt_v1.md")
    ap.add_argument("--quantization", default="4-bit NF4 (bitsandbytes)")
    ap.add_argument("--run-json", default=None, help="the _run.json that src/models/llm_api_eval.py wrote")
    args = ap.parse_args()
    run_info = json.loads(Path(args.run_json).read_text(encoding="utf-8")) if args.run_json else {}

    df = pd.read_csv(args.kaggle_csv)
    if "test" in set(df["set"]):
        raise SystemExit("the synthetic test split is kept for the final run")
    df["hook_msg"] = df["hook_msg"].astype("Int64")
    PRED_DIR.mkdir(parents=True, exist_ok=True)

    for set_name, d in df.groupby("set"):
        d = d.drop(columns="set").sort_values(["chat_id", "k"])
        run = f"{args.name}_{set_name}"
        d[COLS].to_csv(PRED_DIR / f"{run}.csv", index=False)
        d.to_csv(PRED_DIR / f"{run}_raw.csv", index=False)
        unreadable = int((~d["parsed"].astype(bool)).sum())
        config = {
            "model": args.model, "quantization": args.quantization, "decoding": "greedy",
            "prompt": args.prompt, "eval_set": set_name,
            "unreadable_answers": unreadable, "unreadable_rate": unreadable / len(d),
            "unreadable_mapped_to": "legit",
            "sec_per_prefix_gpu": float(d["sec"].mean()), "mean_prompt_tokens": float(d["prompt_tokens"].mean()),
        }
        if run_info:                                   # API run: its settings replace the Kaggle ones
            config.pop("sec_per_prefix_gpu")
            config.update({k: v for k, v in run_info.items() if k not in ("n_prefixes", "cost_usd",
                                                                          "mean_prompt_tokens", "sec_per_prefix_api")})
            config["sec_per_prefix_api"] = float(d["sec"].mean())
            if "cost" in d:
                config["cost_usd"] = round(float(d["cost"].fillna(0).sum()), 6)
        path = save_metrics(d[COLS], run, METRIC_DIR, config)
        write_report(d[COLS], METRIC_DIR / f"{run}_report.txt")

        m = json.loads(path.read_text(encoding="utf-8"))["metrics"]
        print(f"\n== {run} ({d['chat_id'].nunique()} chats, {len(d)} prefixes) | "
              f"unreadable {unreadable} ({unreadable / len(d):.1%}) | {d['sec'].mean():.2f} s/prefix")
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
