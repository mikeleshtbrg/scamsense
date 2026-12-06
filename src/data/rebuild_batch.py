"""Rebuild the chats of a generation batch from committed files, with no API call.

The chats files in data/raw/ and data/processed/ are not committed. Every accepted
chat is in the generation log (the log is the source of truth), and the filter,
near-duplicate and LLM-judge decisions are committed as id lists. This script
joins them and writes the chats file of one stage of the filtering funnel:

    generated  every accepted chat of the batch in the log
    filtered   after filters 1-3   (judge input + the near-duplicates that were removed)
    dedup      after near-duplicate removal (= the judge input)
    judged     only the chats the LLM judge kept (the input of src/data/split.py)

For batch 1 this gives 2,000 / 1,998 / 1,940 / 1,581 chats, and split.py on the
judged file reproduces results/experiment_logs/splits/split_sizes.md exactly.

Rows have the same fields as the generator's export: config_id, messages, events,
label, hook_msg.

Usage (from the repo root):
    python -m src.data.rebuild_batch                       # batch1, stage judged
    python -m src.data.rebuild_batch --stage dedup
Then:
    python -m src.data.split --chats data/processed/batch1_judged.jsonl
"""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

from src.data.trade_chat import TradeChat

STAGES = ("generated", "filtered", "dedup", "judged")
CONFIGS = "configs/sampled/configs_seed42_n6000.jsonl"


def read_ids(path: Path, column: str, where: dict | None = None) -> set[str]:
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if where:
        rows = [r for r in rows if all(r.get(k) == v for k, v in where.items())]
    return {r[column] for r in rows}


def accepted_chats(log_path: Path, batch: str) -> dict[str, dict]:
    """config_id -> the last log record of the batch with a parsed chat and no rejection."""
    out = {}
    with open(log_path, encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("batch") == batch and r.get("parsed") and not r.get("reject_reasons"):
                out[r["config_id"]] = r
    return out


def stage_ids(stage: str, all_ids: set[str], batch_dir: Path, batch: str) -> set[str]:
    if stage == "generated":
        return all_ids
    after_dedup = read_ids(batch_dir / f"judge_12b_{batch}.csv", "config_id", {"source": batch})
    if stage == "dedup":
        return after_dedup
    if stage == "filtered":
        return after_dedup | read_ids(batch_dir / "dedup" / "dedup_pairs.csv", "removed_id")
    return read_ids(batch_dir / f"kept_12b_{batch}.csv", "config_id")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--batch", default="batch1")
    ap.add_argument("--stage", default="judged", choices=STAGES)
    ap.add_argument("--log", default=None, help="default: results/experiment_logs/generation_log_<batch>.jsonl")
    ap.add_argument("--configs", default=CONFIGS)
    ap.add_argument("--out", default=None, help="default: data/processed/<batch>_<stage>.jsonl")
    args = ap.parse_args()

    log = Path(args.log or f"results/experiment_logs/generation_log_{args.batch}.jsonl")
    batch_dir = Path("results/experiment_logs") / args.batch
    out = Path(args.out or f"data/processed/{args.batch}_{args.stage}.jsonl")

    accepted = accepted_chats(log, args.batch)
    keep = stage_ids(args.stage, set(accepted), batch_dir, args.batch)
    missing = keep - set(accepted)
    if missing:
        raise SystemExit(f"{len(missing)} ids of stage '{args.stage}' have no accepted chat in {log}, "
                         f"e.g. {sorted(missing)[:3]}")

    with open(args.configs, encoding="utf-8") as f:
        order = [json.loads(l)["config_id"] for l in f if l.strip()]

    out.parent.mkdir(parents=True, exist_ok=True)
    n, labels = 0, Counter()
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for cid in order:                                   # config order, like the generator's export
            if cid not in keep:
                continue
            chat = TradeChat.model_validate(accepted[cid]["parsed"])
            row = {"config_id": cid, **json.loads(chat.model_dump_json())}
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            n += 1
            labels[row["label"]] += 1
    print(f"wrote {n} chats to {out}")
    print("per class:", dict(sorted(labels.items())))


if __name__ == "__main__":
    main()
