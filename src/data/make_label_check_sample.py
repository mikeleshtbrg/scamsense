"""Sample synthetic chats kept by the LLM judge for a blind label check.

Takes N chats per class (default 14 x 5 classes = 70) from the judged batch and
writes them in the format the blind annotation tools expect:
  id, source, label, hook_msg, impersonated, chat (messages with [EVENT] lines),
plus game / game_line (rough prices, shown to annotators) and the scenario
config (kept for the check against the config after the labels are opened).

Chats already in an earlier sample (--exclude) are skipped, so a later round
can take new chats from the same batch. --exclude-ids skips every chat id
(s42_00001 style) written anywhere in the given files, e.g. chats someone
already read by hand, so that the annotators stay blind.

For a dataset that joins several batches (data/processed/<version>/chats.jsonl),
--configs takes all the configs files, --batches keeps only chats of these
batches (by results/experiment_logs/<batch>/config_ids.txt), and --bands takes
a fixed number of chats per length band inside every class, e.g.
"short:6 normal:6 long:4" = 16 per class. Each record then also has batch and
length_band, to report agreement per batch and per band.

Usage (from the repo root):
    python src/data/make_label_check_sample.py
    python src/data/make_label_check_sample.py \
        --chats data/processed/v1.0/chats.jsonl \
        --configs configs/sampled/configs_seed43_n6000.jsonl configs/sampled/configs_seed44_n6000.jsonl \
        --batches gate_v9 batch2 batch3 --bands short:6 normal:6 long:4 --seed 2027 \
        --exclude-ids results/experiment_logs/batch2/manual_review_he.md \
        --out data/processed/label_check_v1/sample.jsonl
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src.data.events import render_chat  # noqa: E402
from src.data.make_judge_input import game_lines  # noqa: E402

LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]
CONFIG_KEEP = ["legit_subtype", "impersonated", "tactic", "victim_reaction", "item_value", "style",
               "length", "hook_position", "hook_msg", "scam_word", "image", "pretext", "account_story"]
ID_RE = re.compile(r"\bs\d{2}_\d{5}\b")


def parse_bands(items: list[str]) -> dict[str, int]:
    """["short:6", "normal:6", "long:4"] -> {"short": 6, "normal": 6, "long": 4}"""
    bands = {}
    for it in items:
        name, _, n = it.partition(":")
        if not name or not n.isdigit():
            raise SystemExit(f"--bands takes name:count, got {it!r}")
        bands[name] = int(n)
    return bands


def batch_of(batches: list[str], root: Path = Path(".")) -> dict[str, str]:
    """config_id -> batch name, from results/experiment_logs/<batch>/config_ids.txt"""
    out = {}
    for b in batches:
        path = root / "results" / "experiment_logs" / b / "config_ids.txt"
        for line in path.open(encoding="utf-8"):
            if line.strip():
                out[line.strip()] = b
    return out


def pick(chats: list[dict], configs: dict, per_class: int, bands: dict[str, int] | None,
         skip: set[str], rng: random.Random) -> list[dict]:
    """Sample per class (and per length band when bands is given), sorted pools so
    the same seed gives the same sample on every machine."""
    picked = []
    for label in LABELS:
        pool = sorted((c for c in chats if c["label"] == label and c["config_id"] not in skip),
                      key=lambda c: c["config_id"])
        if not bands:
            if len(pool) < per_class:
                raise SystemExit(f"{label}: only {len(pool)} chats left, need {per_class}")
            picked += rng.sample(pool, per_class)
            continue
        for band, n in bands.items():
            sub = [c for c in pool if configs[c["config_id"]].get("length_band") == band]
            if len(sub) < n:
                raise SystemExit(f"{label}/{band}: only {len(sub)} chats left, need {n}")
            picked += rng.sample(sub, n)
    return picked


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chats", default="data/processed/batch1_judged.jsonl", help="chats kept by the judge")
    ap.add_argument("--configs", nargs="+", default=["configs/sampled/configs_seed42_n6000.jsonl"],
                    help="one or more configs files (all the batches the chats come from)")
    ap.add_argument("--per-class", type=int, default=14, help="ignored when --bands is given")
    ap.add_argument("--bands", nargs="*", default=None,
                    help='chats per length band inside every class, e.g. short:6 normal:6 long:4')
    ap.add_argument("--batches", nargs="*", default=None,
                    help="keep only chats of these batches (results/experiment_logs/<batch>/config_ids.txt)")
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--exclude", nargs="*", default=[], help="earlier sample files whose ids are skipped")
    ap.add_argument("--exclude-ids", nargs="*", default=[],
                    help="files of any kind; every chat id written in them is skipped")
    ap.add_argument("--out", default="data/processed/label_check_batch1/sample.jsonl")
    args = ap.parse_args()

    configs = {}
    for cpath in args.configs:
        for line in Path(cpath).open(encoding="utf-8"):
            if line.strip():
                c = json.loads(line)
                configs[c["config_id"]] = c
    games = game_lines()
    skip = set()
    for p in args.exclude:
        skip |= {json.loads(l)["id"] for l in Path(p).open(encoding="utf-8") if l.strip()}
    for p in args.exclude_ids:
        skip |= set(ID_RE.findall(Path(p).read_text(encoding="utf-8")))

    chats = [json.loads(l) for l in Path(args.chats).open(encoding="utf-8") if l.strip()]
    batch = batch_of(args.batches) if args.batches else {}
    if args.batches:
        chats = [c for c in chats if c["config_id"] in batch]
    missing = [c["config_id"] for c in chats if c["config_id"] not in configs]
    if missing:
        raise SystemExit(f"{len(missing)} chats have no config in --configs, e.g. {missing[:3]}")
    bands = parse_bands(args.bands) if args.bands else None
    picked = pick(chats, configs, args.per_class, bands, skip, random.Random(args.seed))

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
            if batch:
                rec["batch"] = batch[c["config_id"]]
            if bands:
                rec["length_band"] = cfg.get("length_band")
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"{len(picked)} chats -> {out}")
    print(dict(Counter(c["label"] for c in picked)))
    if bands:
        print("per length band:", dict(Counter(configs[c["config_id"]].get("length_band") for c in picked)))
    if batch:
        print("per batch:", dict(Counter(batch[c["config_id"]] for c in picked)))
    if skip:
        print(f"skipped ids given by --exclude / --exclude-ids: {len(skip)}")


if __name__ == "__main__":
    main()
