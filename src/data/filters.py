"""Filters 1-3 of the data chain: schema, consistency, text.

Runs on a file of generated chats (the output of src/data/generate.py). Every chat
goes through the filters in order and stops at the first one that rejects it:

    f1_schema       the chat has the TradeChat shape (Pydantic): '<USER_x>: text'
                    lines, hook_msg inside the chat, hook_msg null only for legit.
    f2_consistency  the chat matches the config it was made from: label, hook_msg
                    and events are the config's, the length is right (+-1; +-20% for 21+ messages), there is
                    no trade_offer_changed, the impersonation friend request is on
                    the right side, [image] comes from the right side, the hook
                    message is not written by <USER_WARN>.
    f3_text         what the players wrote: only allowed placeholders, no masks
                    from real chats (<REDACTED>, <LINK_CHECK>, ***), no raw links,
                    no class name or 'Scenario:' (label leak), the scam-word rule.

generate.py already runs most of these checks when a chat comes back from the API.
This script runs them again on the saved file, so every removal is written down
with the filter that made it (the filter funnel table counts them), and it adds
the checks that only make sense on the whole chat (config match, impersonation).

Outputs:
    data/processed/filtered_f3.jsonl                      chats that passed (input of dedup.py)
    results/experiment_logs/filters/removed_f1_f3.jsonl   one line per removed chat
    results/experiment_logs/filters/summary_f1_f3.json    counts per class and filter

Usage (from the repo root):
    python -X utf8 -m src.data.filters --chats data/raw/synthetic/chats_seed42_<run>.jsonl
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from pydantic import ValidationError

from src.data.sample_configs import GEN_CFG, ROOT, load_yaml
from src.data.trade_chat import TradeChat, text_problems

FILTERS = ["f1_schema", "f2_consistency", "f3_text"]
LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]

OUT_CHATS = ROOT / "data" / "processed" / "filtered_f3.jsonl"
OUT_DIR = ROOT / "results" / "experiment_logs" / "filters"

# Masks that exist only in the anonymized real chats. A synthetic chat with one of
# them copies the look of real data and would teach the model a shortcut.
REAL_MASKS = re.compile(r"<REDACTED>|<LINK_CHECK>|\*{3,}")

# text_problems() from trade_chat.py returns plain sentences. These are the ones
# about the chat matching its config; every other one is about the text itself.
CONSISTENCY_PREFIXES = ("length", "image", "missing speakers", "hook message")


# ---------------------------------------------------------------- the filters

def f1_schema(chat: dict) -> list[str]:
    """The TradeChat schema. Empty list = passed."""
    try:
        TradeChat.model_validate(
            {k: chat.get(k) for k in ("messages", "events", "label", "hook_msg")})
    except ValidationError as e:
        return [f"schema: {err['msg']}" for err in e.errors()]
    return []


def f2_consistency(chat: dict, cfg: dict) -> list[str]:
    """The chat fits the config it was generated from."""
    problems = []
    for key in ("label", "hook_msg"):
        if chat[key] != cfg[key]:
            problems.append(f"{key}={chat[key]!r} but config has {cfg[key]!r}")
    if chat["events"] != cfg["events"]:
        problems.append("events differ from the config")
    events = chat["events"]
    if any(ev["type"] == "trade_offer_changed" for ev in events):
        problems.append("trade_offer_changed (not sampled since 30.11)")

    if chat["label"] == "impersonation":
        requests = [ev for ev in events if ev["type"] == "friend_request"]
        if cfg.get("impersonated") == "person":
            # the copied profile adds the victim before the chat starts
            if not any(ev["after_msg"] == 0 and ev["attrs"]["sender"] == "partner"
                       for ev in requests):
                problems.append("impersonation/person needs a friend_request from "
                                "partner before message 1")
        elif cfg.get("impersonated") == "staff":
            # the hook says "add the rep", and the rep's request follows it
            if not any(ev["after_msg"] == chat["hook_msg"] and ev["attrs"]["sender"] == "other"
                       for ev in requests):
                problems.append("impersonation/staff needs a friend_request from "
                                "other right after the hook")

    problems += [p for p in text_problems(chat["messages"], cfg)
                 if p.startswith(CONSISTENCY_PREFIXES)]
    return problems


def f3_text(chat: dict, cfg: dict) -> list[str]:
    """Placeholders, raw links, label leak and the scam-word rule."""
    problems = [p for p in text_problems(chat["messages"], cfg)
                if not p.startswith(CONSISTENCY_PREFIXES)]
    masks = sorted(set(REAL_MASKS.findall("\n".join(chat["messages"]))))
    if masks:
        problems.append(f"mask from real chats: {masks}")
    return problems


def check(chat: dict, cfg: dict | None) -> tuple[str | None, list[str]]:
    """(name of the first filter that rejects the chat, its reasons) or (None, [])."""
    reasons = f1_schema(chat)
    if reasons:
        return "f1_schema", reasons
    if cfg is None:
        return "f2_consistency", [f"no config with id {chat.get('config_id')!r}"]
    reasons = f2_consistency(chat, cfg)
    if reasons:
        return "f2_consistency", reasons
    reasons = f3_text(chat, cfg)
    if reasons:
        return "f3_text", reasons
    return None, []


# ---------------------------------------------------------------- run on a file

def read_jsonl(path: Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def run(chats: list[dict], configs: dict[str, dict]) -> tuple[list[dict], list[dict], dict]:
    """(kept chats, removal records, summary)."""
    kept, removed = [], []
    funnel = {label: Counter() for label in LABELS}
    for chat in chats:
        cfg = configs.get(chat.get("config_id"))
        label = chat.get("label") if chat.get("label") in LABELS else "unknown"
        funnel.setdefault(label, Counter())["in"] += 1
        name, reasons = check(chat, cfg)
        if name is None:
            kept.append(chat)
            funnel[label]["kept"] += 1
        else:
            removed.append({"config_id": chat.get("config_id"), "label": chat.get("label"),
                            "filter": name, "reasons": reasons})
            funnel[label][name] += 1
    summary = {
        "n_in": len(chats),
        "n_kept": len(kept),
        "removed_by_filter": dict(Counter(r["filter"] for r in removed)),
        "per_class": {label: {"in": c["in"], **{f: c[f] for f in FILTERS}, "kept": c["kept"]}
                      for label, c in funnel.items() if c["in"]},
    }
    return kept, removed, summary


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Filters 1-3: schema, consistency, text")
    ap.add_argument("--chats", required=True, nargs="+",
                    help="one or more chats files from generate.py")
    ap.add_argument("--out", default=str(OUT_CHATS), help="file for the chats that pass")
    args = ap.parse_args(argv)

    gen = load_yaml(GEN_CFG)
    cfg_path = (ROOT / gen["paths"]["configs_sampled"]
                / f"configs_seed{gen['seed']}_n{gen['n_configs']}.jsonl")
    configs = {c["config_id"]: c for c in read_jsonl(cfg_path)}
    chats = [chat for path in args.chats for chat in read_jsonl(Path(path))]

    kept, removed, summary = run(chats, configs)
    summary["inputs"] = args.chats
    summary["run_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    write_jsonl(Path(args.out), kept)
    write_jsonl(OUT_DIR / "removed_f1_f3.jsonl", removed)
    (OUT_DIR / "summary_f1_f3.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"in: {summary['n_in']}  kept: {summary['n_kept']}  "
          f"removed: {summary['removed_by_filter'] or 'none'}")
    print(f"{'class':<15} {'in':>5} {'f1':>5} {'f2':>5} {'f3':>5} {'kept':>5}")
    for label, c in summary["per_class"].items():
        print(f"{label:<15} {c['in']:>5} {c['f1_schema']:>5} {c['f2_consistency']:>5} "
              f"{c['f3_text']:>5} {c['kept']:>5}")
    for r in removed[:10]:
        print(f"  removed {r['config_id']} ({r['filter']}): {'; '.join(r['reasons'])}")
    print(f"-> {args.out}\n-> {OUT_DIR / 'removed_f1_f3.jsonl'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
