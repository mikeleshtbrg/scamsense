"""Numbers and automatic flags for one generation run (the pilot, or any batch).

Reads the generation log (results/experiment_logs/generation_log.jsonl) for the
run of a chats file, and the accepted chats themselves. Prints a Markdown report:
- rejections on the first attempt and their reasons (the code checks),
- attempts needed, accepted chats, token usage (for the cost estimate),
- flags for the problems seen in the bootstrapping rounds, with the config ids
  to look at while reading. A flag is a hint for the reader, not a verdict.

Usage (from the repo root):
    python -X utf8 -m src.data.pilot_report --chats data/raw/synthetic/chats_seed42_pilot_<run_id>.jsonl
    python -X utf8 -m src.data.pilot_report --chats <file> --out results/experiment_logs/pilot/auto_report.md
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from src.data.sample_configs import GEN_CFG, ROOT, load_yaml
from src.utils.log import read_log

LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]

# Problems seen in the bootstrapping rounds (results/experiment_logs/fewshots/README.md).
FLAGS = {
    "AK skin mentioned": (re.compile(r"\bak\b|\bak-?47\b", re.I), None),
    "copied middleman line": (re.compile(r"hold the item and the money", re.I), None),
    "staff named Alex/Anna": (re.compile(r"\b(alex|anna)\b", re.I), None),
    "'new acc' opener (impersonation person)": (re.compile(r"new acc", re.I), "person"),
    "raw URL instead of a link placeholder": (
        re.compile(r"https?://|www\.|\b[\w-]+\.(com|net|org|gg|io|ru|xyz|trade)\b", re.I), None),
    "CS2 terms outside CS2": (
        re.compile(r"\bfloat\b|field[- ]tested|factory new|minimal wear|well[- ]worn"
                   r"|battle[- ]scarred|stat ?trak", re.I), "not_cs2"),
    "money inside a trade offer (check)": (
        re.compile(r"(trade offer|in the trade).*(wallet|\$)|(wallet|\$).*(trade offer|in the trade)",
                   re.I), None),
    "masked token from real chats": (re.compile(r"<REDACTED>|<LINK_CHECK>|\*\*\*"), None),
}


def reason_kind(reason: str) -> str:
    """'length 15 != 16' -> 'length'; 'bad output: ...' -> 'bad output'."""
    for kind in ("length", "bad output", "unknown placeholders", "label leak",
                 "scam_word=true", "scam_word=false", "missing speakers", "schema", "image"):
        if reason.startswith(kind):
            return kind
    return reason.split(":")[0][:40]


def read_chats(path: Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def read_configs(gen: dict) -> dict[str, dict]:
    path = (ROOT / gen["paths"]["configs_sampled"]
            / f"configs_seed{gen['seed']}_n{gen['n_configs']}.jsonl")
    with open(path, encoding="utf-8") as f:
        return {c["config_id"]: c for c in map(json.loads, filter(str.strip, f))}


def pct(a: int, b: int) -> str:
    return f"{a}/{b} ({100 * a / b:.0f}%)" if b else f"{a}/0"


def report(chats_path: Path, log_path: Path | None = None) -> str:
    gen = load_yaml(GEN_CFG)
    run_id = chats_path.stem.split("_")[-1]
    log_path = log_path or ROOT / gen["paths"]["log"]
    records = [r for r in read_log(log_path) if r.get("run_id") == run_id]
    if not records:
        raise SystemExit(f"no log records with run_id={run_id} (taken from the file name)")
    chats = read_chats(chats_path)
    configs = read_configs(gen)
    ids = sorted({r["config_id"] for r in records})

    out = [f"## Automatic report · run {run_id}", "",
           f"- chats file: `{chats_path.name}`",
           f"- configs in the run: {len(ids)}",
           f"- accepted chats: {pct(len(chats), len(ids))}"]

    # ---- first-attempt rejections
    first = [r for r in records if r.get("attempt") == 1]
    rejected = [r for r in first if not r.get("parsed")]
    out.append(f"- rejected on the first attempt: {pct(len(rejected), len(first))}")
    by_label = defaultdict(lambda: [0, 0])
    for r in first:
        by_label[r["label"]][1] += 1
        by_label[r["label"]][0] += not r.get("parsed")
    out += ["", "| class | rejected on attempt 1 |", "|---|---|"]
    out += [f"| {lab} | {pct(*by_label[lab])} |" for lab in LABELS if lab in by_label]

    kinds = Counter(reason_kind(x) for r in rejected for x in r.get("reject_reasons") or [])
    out += ["", "| reason (attempt 1; a chat can have several) | count |", "|---|---|"]
    out += [f"| {k} | {v} |" for k, v in kinds.most_common()] or ["| none | 0 |"]

    attempts = Counter()
    for cid in ids:
        ok = [r["attempt"] for r in records if r["config_id"] == cid and r.get("parsed")]
        attempts[min(ok) if ok else "never"] += 1
    out += ["", "- attempt that produced the accepted chat: "
            + ", ".join(f"{k}: {v}" for k, v in sorted(attempts.items(), key=str))]

    # ---- tokens (B-06 cost estimate)
    tin = sum((r.get("usage") or {}).get("input_tokens") or 0 for r in records)
    tout = sum((r.get("usage") or {}).get("output_tokens") or 0 for r in records)
    n_ok = max(len(chats), 1)
    out += ["", f"- tokens: input {tin:,}, output {tout:,} (output includes reasoning), "
            f"requests {len(records)}",
            f"- per accepted chat, retries included: input {tin / n_ok:,.0f}, output {tout / n_ok:,.0f}"]

    # ---- images
    out += ["", "| class | chats with [image] / config asked | legit check |", "|---|---|---|"]
    for lab in LABELS:
        group = [c for c in chats if c["label"] == lab]
        if not group:
            continue
        has = sum(any("[image]" in m for m in c["messages"]) for c in group)
        asked = sum(configs[c["config_id"]]["image"] != "none" for c in group)
        note = "[image] also in legit" if lab == "legit" and has else ""
        out.append(f"| {lab} | {has} / {asked} | {note} |")

    # ---- flags
    out += ["", "| flag (look at these while reading) | chats | config ids |", "|---|---|---|"]
    for name, (rx, scope) in FLAGS.items():
        hits = []
        for c in chats:
            cfg = configs[c["config_id"]]
            if scope == "person" and cfg.get("impersonated") != "person":
                continue
            if scope == "not_cs2" and cfg["game"] == "cs2":
                continue
            if any(rx.search(m.split(":", 1)[1]) for m in c["messages"]):
                hits.append(c["config_id"])
        out.append(f"| {name} | {len(hits)}/{len(chats)} | {' '.join(hits)} |")
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--chats", required=True, help="chats_seed42_<tag>_<run_id>.jsonl")
    ap.add_argument("--out", help="also write the report to this .md file")
    args = ap.parse_args(argv)
    text = report(Path(args.chats))
    print(text)
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(text, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
