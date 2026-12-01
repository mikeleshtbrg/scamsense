"""
Build the judge test file (B-19) from chats the team already scored by hand.

Every accepted chat of bootstrapping rounds 2-3 and pilot runs 1-4 is joined
with its hand scores (realism 1-5, label/events/hook/items ok). The judge is run on
this file first, and its answers are compared with the hand scores before it runs
on batch 1 (B-16).

Each line holds what the Kaggle notebook needs, so the notebook does not need the repo:
config_id, run_id, source, game, game_line, label, hook_msg, chat (rendered with
[EVENT] lines) and human (the hand scores, plus "defective" as defined in pilot.md).

Run from the repo root:
    python -X utf8 src/data/make_judge_eval.py
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src.data.events import render_chat  # noqa: E402
from src.data.make_judge_input import game_lines  # noqa: E402

LOG = "results/experiment_logs/generation_log.jsonl"
OUT = "data/samples/judge_eval.jsonl"
# Round 1 is left out: many of its check columns were left blank when it was scored.
RUNS = {  # run_id -> (source, scores.csv)
    "20261201T095532Z": ("round2", "results/experiment_logs/fewshots/round2/scores.csv"),
    "20261201T101356Z": ("round3", "results/experiment_logs/fewshots/round3/scores.csv"),
    "20261201T111602Z": ("pilot1", "results/experiment_logs/pilot/run1/scores.csv"),
    "20261201T125526Z": ("pilot2", "results/experiment_logs/pilot/run2/scores.csv"),
    "20261201T130726Z": ("pilot3", "results/experiment_logs/pilot/run3/scores.csv"),
    "20261201T132244Z": ("pilot4", "results/experiment_logs/pilot/run4/scores.csv"),
}
CHECKS = ["label_ok", "events_ok", "hook_ok", "items_ok"]


def main() -> None:
    games = game_lines()
    chats = {}  # (run_id, config_id) -> last accepted parsed chat
    with open(LOG, encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("run_id") in RUNS and r.get("parsed") and not r.get("reject_reasons"):
                chats[(r["run_id"], r["config_id"])] = r["parsed"]

    out, missing = [], 0
    for run_id, (source, scores_path) in RUNS.items():
        with open(scores_path, encoding="utf-8-sig") as f:
            for s in csv.DictReader(f):
                chat = chats.get((run_id, s["config_id"]))
                if chat is None or not s["realism_1_5"].strip():
                    missing += 1
                    continue
                human = {"realism": int(s["realism_1_5"]), "why": s["why"]}
                human.update({k: int(s[k]) for k in CHECKS})
                human["defective"] = int(human["realism"] <= 2 or any(human[k] == 0 for k in CHECKS))
                out.append({
                    "config_id": s["config_id"], "run_id": run_id, "source": source,
                    "game": s["game"], "game_line": games[s["game"]],
                    "label": chat["label"], "hook_msg": chat.get("hook_msg"),
                    "chat": render_chat(chat["messages"], chat.get("events", [])),
                    "human": human,
                })

    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        for c in out:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")
    by = Counter(c["source"] for c in out)
    bad = Counter(c["source"] for c in out if c["human"]["defective"])
    print(f"{len(out)} chats -> {OUT} (skipped {missing} without a chat or a score)")
    for src in by:
        print(f"  {src}: {by[src]} chats, {bad[src]} defective")


if __name__ == "__main__":
    main()
