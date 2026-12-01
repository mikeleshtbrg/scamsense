"""Few-shot examples for the generation prompt, chosen by bootstrapping.

A few-shot file (configs/fewshots/*.json) holds the example chats one round of
generation shows the model. For a config of class X the prompt gets the examples
of class X only (at most 2).

Bootstrapping, 3 rounds:
    round 1  examples = real seed chats (scam classes) + the manual legit chat
    round r  generate 10 chats per class with the round-r file
             -> read them, score them in scores.csv
             -> the best 2 per class become the round-(r+1) file
    final    the best 2 per class over all rounds -> configs/fewshots_v1.json

Usage (from the repo root):
    python -m src.data.fewshots seed --out configs/fewshots/round1.json
    python -m src.data.fewshots review --chats data/raw/synthetic/chats_seed42_round1_<run>.jsonl
    python -m src.data.fewshots pick --chats <chats files> --scores <scores.csv files> \
        --out configs/fewshots/round2.json
    python -m src.data.fewshots pick --chats <all rounds> --scores <all scores> \
        --column final --final --out configs/fewshots_v1.json
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from src.data.events import render_chat
from src.data.sample_configs import GEN_CFG, ROOT, load_yaml
from src.data.trade_chat import ALLOWED_TOKENS, MESSAGE_LINE, TOKEN, Label

SEEDS_FILE = ROOT / "data" / "samples" / "seeds" / "seeds_v1.jsonl"
MANUAL_DIR = ROOT / "data" / "samples" / "b12_manual"
PER_CLASS = 2

# Round 1 defaults: two examples per class where the data has them.
# fake_middleman: one long and one short real chat; fake_payment has one real
# seed, so the manual chat is the second; legit has no real seed at all.
DEFAULT_SEEDS = ["seed_01", "seed_03", "seed_04", "seed_05", "seed_06", "seed_07", "seed_08"]
# legit starts with no example (the bootstrapping start: best examples = none):
# the manual legit chat comments on the middleman's old account, which prompt
# rule 8 now forbids. Add it with --manual fake_payment legit if wanted.
DEFAULT_MANUAL = ["fake_payment"]

# Real chats mask personal data as <REDACTED>. The generator must never write
# that token, so the examples show masked text the way players see it.
MASK = "***"

SCORE_COLUMNS = ["config_id", "label", "variant", "game", "n_msgs", "has_image",
                 "realism_1_5", "label_ok", "events_ok", "hook_ok", "items_ok",
                 "keep", "final", "why"]


class FewShot(BaseModel):
    """One example chat in a few-shot file."""

    model_config = ConfigDict(extra="forbid")

    id: str = Field(min_length=1)
    source: Literal["real", "manual", "generated"]
    label: Label
    legit_subtype: str | None = None
    impersonated: Literal["person", "staff"] | None = None
    hook_msg: int | None = None
    events: list[dict] | None = None  # None = not recorded (real chats)
    messages: list[str] = Field(min_length=1)
    why: str = ""


# ---------------------------------------------------------------- read / write

def load_fewshots(path: str | Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        doc = json.load(f)
    return [FewShot(**ex).model_dump() for ex in doc["examples"]]


def save_fewshots(path: str | Path, examples: list[dict], note: str) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    doc = {"note": note, "examples": [FewShot(**ex).model_dump() for ex in examples]}
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")


# ---------------------------------------------------------------- prompt

def examples_for(cfg: dict, pool: list[dict], k: int = PER_CLASS) -> list[dict]:
    """The examples of the config's class. Same variant first, then file order.
    Impersonation only gets examples of the same target (person / staff): a staff
    story would pull a 'friend' chat away from its variant."""
    same = [ex for ex in pool if ex["label"] == cfg["label"]]
    if cfg["label"] == "impersonation":
        same = [ex for ex in same if ex["impersonated"] == cfg["impersonated"]]
    variant = cfg.get("impersonated") or cfg.get("legit_subtype")
    same.sort(key=lambda ex: (ex["impersonated"] or ex["legit_subtype"]) != variant)
    return same[:k]


def events_line(ex: dict) -> str:
    if ex["events"] is None:
        return ("not recorded (a real chat; events were not visible). "
                "The chat you write must still fit the trade events listed under \"This chat\".")
    if not ex["events"]:
        return "none."
    from src.data.generate import event_sentence  # one wording for examples and configs

    cfg = {"label": ex["label"], "legit_subtype": ex["legit_subtype"],
           "impersonated": ex["impersonated"]}
    return " ".join(event_sentence(e, cfg) for e in ex["events"])


def render_examples(examples: list[dict]) -> str:
    """The {FEW_SHOTS} text: messages in the output format, events in words."""
    blocks = []
    for i, ex in enumerate(examples, start=1):
        kind = "a real chat" if ex["source"] == "real" else "a good earlier chat"
        lines = [f"### Example {i} ({kind}, {len(ex['messages'])} messages)",
                 f"Trade events: {events_line(ex)}",
                 json.dumps({"messages": ex["messages"]}, ensure_ascii=False, indent=0)]
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks)


# ---------------------------------------------------------------- round 1

def from_seed(row: dict) -> dict:
    messages = [line.replace("<REDACTED>", MASK) for line in row["chat"].split("\n") if line.strip()]
    return {"id": row["id"], "source": "real", "label": row["label"],
            "legit_subtype": row["legit_subtype"], "impersonated": row["impersonated"],
            "hook_msg": row["hook_msg"], "events": None, "messages": messages,
            "why": "real seed chat"}


def from_manual(label: str) -> dict:
    with open(MANUAL_DIR / f"{label}.json", encoding="utf-8") as f:
        doc = json.load(f)
    cfg = doc["config"] if "config" in doc else None
    return {"id": f"manual_{label}", "source": "manual", "label": label,
            "legit_subtype": cfg["legit_subtype"] if cfg else None,
            "impersonated": cfg.get("impersonated") if cfg else None,
            "hook_msg": cfg["hook_msg"] if cfg else None,
            "events": cfg["events"] if cfg else None,
            "messages": doc["messages"], "why": "manual prompt-test chat"}


def cmd_seed(args) -> int:
    with open(SEEDS_FILE, encoding="utf-8") as f:
        seeds = {r["id"]: r for r in map(json.loads, filter(str.strip, f))}
    unknown = [s for s in args.seeds if s not in seeds]
    if unknown:
        raise SystemExit(f"unknown seed ids: {unknown}")
    examples = [from_seed(seeds[s]) for s in args.seeds] + [from_manual(m) for m in args.manual]
    save_fewshots(args.out, examples, "round 1: real seed chats + manual chats")
    report(examples)
    print(f"-> {args.out}")
    return 0


# ---------------------------------------------------------------- review

def read_chats(paths: list[str]) -> dict[str, dict]:
    chats = {}
    for p in paths:
        with open(p, encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    row = json.loads(line)
                    chats[row["config_id"]] = row
    return chats


def read_configs() -> dict[str, dict]:
    gen = load_yaml(GEN_CFG)
    path = (ROOT / gen["paths"]["configs_sampled"]
            / f"configs_seed{gen['seed']}_n{gen['n_configs']}.jsonl")
    with open(path, encoding="utf-8") as f:
        return {c["config_id"]: c for c in map(json.loads, filter(str.strip, f))}


def variant_of(cfg: dict) -> str:
    return cfg["legit_subtype"] or cfg["impersonated"] or ""


def cmd_review(args) -> int:
    chats = read_chats(args.chats)
    configs = read_configs()
    out_dir = Path(args.out_dir or Path(args.chats[0]).with_suffix(""))
    out_dir.mkdir(parents=True, exist_ok=True)
    order = sorted(chats, key=lambda i: (configs[i]["label"], i))

    md = [f"# Review: {', '.join(Path(p).name for p in args.chats)}", "",
          "For each chat: is it realistic (1-5), is the label right, do the messages fit the",
          "[EVENT] lines, is the hook the first harmful request, do the items fit the game?",
          "Fill the answers in scores.csv; keep=1 for the chats to use as examples in the",
          "next round, final=1 (after round 3) for the 10 chats of the final selection.", ""]
    rows = []
    for cid in order:
        cfg, chat = configs[cid], chats[cid]
        lines = render_chat(chat["messages"], chat["events"]).split("\n")
        n, out = 0, []
        for line in lines:
            if line.startswith("[EVENT]"):
                out.append(f"    {line}")
                continue
            n += 1
            mark = "   <-- hook_msg" if n == chat["hook_msg"] else ""
            out.append(f"{n:>2}. {line}{mark}")
        md += [f"## {cid} · {cfg['label']} {variant_of(cfg)}".rstrip(), "",
               f"game={cfg['game']} · tactic={cfg['tactic']} · reaction={cfg['victim_reaction']} · "
               f"value={cfg['item_value']} · style={cfg['style']} · scam_word={cfg['scam_word']}", "",
               "```", *out, "```", ""]
        rows.append({"config_id": cid, "label": cfg["label"], "variant": variant_of(cfg),
                     "game": cfg["game"], "n_msgs": len(chat["messages"]),
                     "has_image": int(any("[image]" in m for m in chat["messages"]))})

    (out_dir / "review.md").write_text("\n".join(md), encoding="utf-8")
    scores = out_dir / "scores.csv"
    if scores.exists() and not args.force:
        print(f"{scores} exists, not overwritten (use --force)")
    else:
        # utf-8-sig so Excel opens it with the right encoding
        with open(scores, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=SCORE_COLUMNS)
            w.writeheader()
            w.writerows(rows)
    print(f"{len(rows)} chats -> {out_dir / 'review.md'} and {scores}")
    return 0


# ---------------------------------------------------------------- pick

def cmd_pick(args) -> int:
    chats = read_chats(args.chats)
    configs = read_configs()
    examples = []
    for path in args.scores:
        with open(path, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                if str(row.get(args.column, "")).strip() != "1":
                    continue
                cid = row["config_id"]
                if cid not in chats:
                    raise SystemExit(f"{cid} is in {path} but in none of the --chats files")
                cfg, chat = configs[cid], chats[cid]
                examples.append({
                    "id": cid, "source": "generated", "label": cfg["label"],
                    "legit_subtype": cfg["legit_subtype"], "impersonated": cfg["impersonated"],
                    "hook_msg": chat["hook_msg"], "events": chat["events"],
                    "messages": chat["messages"],
                    "why": (row.get("why") or "").strip()
                           or f"realism {row.get('realism_1_5', '?')}/5, checks passed",
                })
    examples.sort(key=lambda ex: ex["label"])
    save_fewshots(args.out, examples, args.note)
    ok = report(examples, final=args.final)
    print(f"-> {args.out}")
    return 0 if ok else 1


# ---------------------------------------------------------------- checks

def report(examples: list[dict], final: bool = False) -> bool:
    """Print per-class counts and warnings. False if a final selection is not valid."""
    labels = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]
    counts = Counter(ex["label"] for ex in examples)
    ok = True
    for lab in labels:
        flag = "" if counts[lab] == PER_CLASS else f"   <- expected {PER_CLASS}"
        print(f"{lab:<15} {counts[lab]}{flag}")
        ok &= counts[lab] == PER_CLASS
    targets = {ex["impersonated"] for ex in examples if ex["label"] == "impersonation"}
    if targets != {"person", "staff"}:
        print(f"impersonation targets: {sorted(t for t in targets if t)} (need person and staff)")
        ok = False
    images = [ex["id"] for ex in examples if any("[image]" in m for m in ex["messages"])]
    print(f"examples with [image]: {len(images)} {images}")
    ok &= bool(images)
    for ex in examples:
        bad = [m for m in ex["messages"] if not MESSAGE_LINE.match(m)]
        toks = {t for m in ex["messages"] for t in TOKEN.findall(m)} - ALLOWED_TOKENS - {MASK}
        if bad or toks:
            print(f"note {ex['id']}: {len(bad)} lines off-format, other tokens {sorted(toks)}")
    if final and not ok:
        print("NOT VALID as the final selection (2 per class, person + staff, an [image])")
    return ok or not final


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("seed", help="build the round-1 file from seeds and manual chats")
    s.add_argument("--seeds", nargs="+", default=DEFAULT_SEEDS)
    s.add_argument("--manual", nargs="*", default=DEFAULT_MANUAL)
    s.add_argument("--out", default="configs/fewshots/round1.json")

    r = sub.add_parser("review", help="review.md + scores.csv for one round of chats")
    r.add_argument("--chats", nargs="+", required=True)
    r.add_argument("--out-dir", help="default: next to the chats file")
    r.add_argument("--force", action="store_true", help="overwrite an existing scores.csv")

    p = sub.add_parser("pick", help="build a few-shot file from the rows with keep=1")
    p.add_argument("--chats", nargs="+", required=True)
    p.add_argument("--scores", nargs="+", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--note", default="chosen by bootstrapping")
    p.add_argument("--column", default="keep", help="the 0/1 column to read: keep or final")
    p.add_argument("--final", action="store_true", help="fail unless the selection is complete")

    args = ap.parse_args(argv)
    return {"seed": cmd_seed, "review": cmd_review, "pick": cmd_pick}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
