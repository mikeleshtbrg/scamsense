"""
Build a dedup test file from the chats the model really generated so far
(pilot and bootstrapping runs), taken from the generation log.

One chat per config: the latest accepted one, from the runs of 01.12 (the configs
were resampled on 30.11). Different prompt versions are mixed, so give this file
straight to dedup.py, not to filters.py: the config file changed during 01.12 and
older chats no longer match it.

Use it to read near-duplicate pairs by hand and check the 0.9 threshold before
batch 1 (B-16) exists.

Run from the repo root:
    python src/data/make_dedup_pilot.py
"""
import json
from collections import Counter

LOG = "results/experiment_logs/generation_log.jsonl"
OUT = "data/samples/dedup_pilot.jsonl"
FIRST_RUN = "20261201"  # run_id starts with the date

latest = {}
with open(LOG, encoding="utf-8") as f:
    for line in f:
        if not line.strip():
            continue
        r = json.loads(line)
        if not r.get("parsed") or r.get("run_id", "") < FIRST_RUN:
            continue
        old = latest.get(r["config_id"])
        if old is None or r["run_id"] >= old["run_id"]:
            latest[r["config_id"]] = r

chats = [{"config_id": cid, "run_id": r["run_id"], **r["parsed"]}
         for cid, r in sorted(latest.items())]
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    for c in chats:
        f.write(json.dumps(c, ensure_ascii=False) + "\n")

print(f"{len(chats)} chats (one per config) -> {OUT}")
print(dict(Counter(c["label"] for c in chats)))
