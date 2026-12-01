"""
Turn generated chats (e.g. batch 1 from B-16) into the input file of the judge notebook (B-19).

Each output line has what notebooks/04_judge_b19.ipynb needs, so the notebook does not need the repo:
config_id, run_id, source, game, game_line, label, hook_msg, chat (messages with [EVENT] lines).
The game comes from the config file; game_line is the game's line from the GAME table of the
generation prompt (rough prices, what items exist).

Run from the repo root:
    python -X utf8 src/data/make_judge_input.py --chats data/raw/synthetic/<batch file>.jsonl --source batch1
Then upload the output file to the Kaggle dataset and set INPUT / SOURCES / TAG in cell 2 of the notebook.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src.data.events import render_chat  # noqa: E402

PROMPT = "configs/prompts/generation_prompt.md"
CONFIGS = "configs/sampled/configs_seed42_n6000.jsonl"


def game_lines(prompt_path: str = PROMPT) -> dict[str, str]:
    """The '- game: ...' lines under '### GAME' in the generation prompt."""
    text = Path(prompt_path).read_text(encoding="utf-8")
    block = text.split("### GAME", 1)[1].split("\n### ", 1)[0]
    return {m.group(1): m.group(2).strip() for m in re.finditer(r"^- (\w+): (.+)$", block, re.M)}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--chats", required=True, help="generated chats, one JSON object per line")
    ap.add_argument("--source", required=True, help="name for this set, e.g. batch1 (the notebook's SOURCES)")
    ap.add_argument("--configs", default=CONFIGS)
    ap.add_argument("--out", default=None, help="default: data/processed/judge_input_<source>.jsonl")
    args = ap.parse_args()

    games = game_lines()
    game_of = {}
    with open(args.configs, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                c = json.loads(line)
                game_of[c["config_id"]] = c["game"]

    out_path = args.out or f"data/processed/judge_input_{args.source}.jsonl"
    n = missing = 0
    with open(args.chats, encoding="utf-8") as fin, open(out_path, "w", encoding="utf-8", newline="\n") as fout:
        for line in fin:
            if not line.strip():
                continue
            c = json.loads(line)
            game = game_of.get(c["config_id"])
            if game is None:
                missing += 1
                continue
            fout.write(json.dumps({
                "config_id": c["config_id"], "run_id": c.get("run_id", ""), "source": args.source,
                "game": game, "game_line": games[game], "label": c["label"], "hook_msg": c.get("hook_msg"),
                "chat": render_chat(c["messages"], c.get("events", [])),
            }, ensure_ascii=False) + "\n")
            n += 1
    print(f"{n} chats -> {out_path}" + (f" (skipped {missing}: config_id not in {args.configs})" if missing else ""))


if __name__ == "__main__":
    main()
