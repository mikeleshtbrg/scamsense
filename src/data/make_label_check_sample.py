"""Sample synthetic chats kept by the LLM judge for a blind label check.

Takes N chats per class (default 14 x 5 classes = 70) from the judged batch and
writes them in the format the blind annotation tools expect:
  id, source, label, hook_msg, impersonated, chat (messages with [EVENT] lines),
plus game / game_line (rough prices, shown to annotators) and the scenario
config (kept for the check against the config after the labels are opened).

Chats already in an earlier sample (--exclude) are skipped, so a later round
can take new chats from the same batch.

Usage (from the repo root):
    python src/data/make_label_check_sample.py
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src.data.events import render_chat  # noqa: E402
from src.data.make_judge_input import game_lines  # noqa: E402

LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]
CONFIG_KEEP = ["legit_subtype", "impersonated", "tactic", "victim_reaction", "item_value", "style",
               "length", "hook_position", "hook_msg", "scam_word", "image", "pretext", "account_story"]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chats", default="data/processed/batch1_judged.jsonl", help="chats kept by the judge")
    ap.add_argument("--configs", default="configs/sampled/configs_seed42_n6000.jsonl")
    ap.add_argument("--per-class", type=int, default=14)
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--exclude", nargs="*", default=[], help="earlier sample files whose ids are skipped")
    ap.add_argument("--out", default="data/processed/label_check_batch1/sample.jsonl")
    args = ap.parse_args()

    configs = {}
    for line in Path(args.configs).open(encoding="utf-8"):
        if line.strip():
            c = json.loads(line)
            configs[c["config_id"]] = c
    games = game_lines()
    skip = set()
    for p in args.exclude:
        skip |= {json.loads(l)["id"] for l in Path(p).open(encoding="utf-8") if l.strip()}

    chats = [json.loads(l) for l in Path(args.chats).open(encoding="utf-8") if l.strip()]
    rng = random.Random(args.seed)
    picked = []
    for label in LABELS:
        pool = sorted((c for c in chats if c["label"] == label and c["config_id"] not in skip),
                      key=lambda c: c["config_id"])
        if len(pool) < args.per_class:
            raise SystemExit(f"{label}: only {len(pool)} chats left, need {args.per_class}")
        picked += rng.sample(pool, args.per_class)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="\n") as f:
        for c in picked:
            cfg = configs[c["config_id"]]
            rec = {
                "id": c["config_id"],
                "source": "synthetic",
                "label": c["label"],
                "hook_msg": c["hook_msg"] or None,
                "impersonated": cfg.get("impersonated"),
                "game": cfg["game"],
                "game_line": f"{cfg['game']}: {games.get(cfg['game'], '')}",
                "config": {k: cfg.get(k) for k in CONFIG_KEEP},
                "chat": render_chat(c["messages"], c["events"]),
            }
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"{len(picked)} chats -> {out}")
    print(dict(Counter(c["label"] for c in picked)))


if __name__ == "__main__":
    main()
