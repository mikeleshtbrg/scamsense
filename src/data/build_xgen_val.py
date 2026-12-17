"""Build the cross-generator validation set from the OpenRouter generation log.

Input:  results/experiment_logs/xgen_val/generation_log.jsonl   (written by src/data/xgen_generate.py)
Meta:   data/samples/xgen_val/xgen_val_meta.csv   one row per chat; created on the first run, then
        filled by hand: decision = kept | rejected, reason, and label_fix / hook_fix when the
        generator got the label or the hook wrong (decided by docs/labeling_guide.md).
        Rows already filled are never overwritten.
Read:   data/samples/xgen_val/to_read.md   every chat, numbered, for reading by hand.
Output: data/processed/xgen_val.jsonl      kept chats only, same fields as the real test set
                                            (source = synthetic_other) + generator
        data/processed/splits/xgen_val_chats.jsonl, xgen_val_prefixes.jsonl
                                            prefixes as in src/data/split.py, with every link
                                            placeholder replaced by one neutral <LINK>

This set is for choosing models and settings. It is not training data and not the final test.

Run from the repo root:  python -X utf8 -m src.data.build_xgen_val
(--max-tokens 0 skips the tokenizer, for a quick check without transformers)
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOG = ROOT / "results" / "experiment_logs" / "xgen_val" / "generation_log.jsonl"
META = ROOT / "data" / "samples" / "xgen_val" / "xgen_val_meta.csv"
TO_READ = ROOT / "data" / "samples" / "xgen_val" / "to_read.md"
OUT = ROOT / "data" / "processed" / "xgen_val.jsonl"
SPLIT_DIR = ROOT / "data" / "processed" / "splits"
REAL_TEST = ROOT / "data" / "samples" / "real_test" / "real_test_v2.jsonl"

LABELS = {"legit", "fake_middleman", "fake_payment", "phishing", "impersonation"}
PLATFORM = {"cs2": "steam", "dota": "steam", "tf2": "steam", "rust": "steam",
            "roblox": "roblox", "discord": "discord"}

HEAD = re.compile(r"^#{1,4}\s*chat\s*(\d+)\s*[-–—:]\s*(.+?)\s*$", re.I)
MSG = re.compile(r"^<USER_(?:WARN|\d+)>: \S.*$")
HOOK = re.compile(r"^HOOK:\s*(\d+)\s*$", re.I)
WHO = re.compile(r"^WHO:\s*(staff|person)\s*$", re.I)
TOKEN = re.compile(r"<[A-Za-z_0-9]+>|\[[a-z ]+\]")
ALLOWED = {"<USER_WARN>", "<LINK_OFFICIAL>", "<LINK_LOOKALIKE>", "[image]"}
BARE_SPEAKER = re.compile(r"^<?(user_(?:warn|\d+))>?\s*:?\s+", re.I)   # USER_1: / user_1: / <USER_1> text
EMPTY_MSG = re.compile(r"^<USER_(?:WARN|\d+)>:\s*$")   # a speaker tag with no text: not a message
URL = re.compile(r"https?://|www\.", re.I)
LINK_RE = re.compile(r"<LINK_(?:OFFICIAL|LOOKALIKE|CHECK)>")

META_COLS = ["id", "call_id", "generator", "chat_no", "label", "impersonated", "game", "n_msgs",
             "hook_msg", "auto_flag", "decision", "reason", "label_fix", "hook_fix"]
DUP_RATIO = 0.8


def clean(line: str) -> str:
    """Undo light markdown that models add (bold, backticks, list dashes)."""
    line = line.strip().replace("**", "").strip("`").strip()
    if line.startswith("- <USER_"):
        line = line[2:]
    return BARE_SPEAKER.sub(lambda m: f"<{m.group(1).upper()}>: ", line)


def platform_of(game: str) -> str:
    g = game.lower()
    return next((p for k, p in PLATFORM.items() if k in g), "other")


def parse_text(text: str) -> list[dict]:
    """Split one answer into chats: {chat_no, game, messages, hook, who, problems}."""
    chats, cur = [], None
    for raw in text.splitlines():
        line = clean(raw)
        if not line or line.startswith("```"):
            continue
        if (m := HEAD.match(line)):
            cur = {"chat_no": int(m.group(1)), "game": m.group(2), "messages": [], "hook": None,
                   "who": None, "problems": []}
            chats.append(cur)
        elif cur is None:
            continue  # an intro line before the first chat
        elif (h := HOOK.match(line)):
            cur["hook"] = int(h.group(1))
        elif (w := WHO.match(line)):
            cur["who"] = w.group(1).lower()
        elif MSG.match(line):
            cur["messages"].append(line)
        elif EMPTY_MSG.match(line):
            continue
        else:
            cur["problems"].append(f"bad line: {line[:60]!r}")
    return chats


def check(chat: dict, label: str) -> None:
    """Append format problems to chat['problems']."""
    p, msgs = chat["problems"], chat["messages"]
    if not msgs:
        p.append("no messages")
    text = "\n".join(msgs)
    if URL.search(text):
        p.append("raw link")
    for t in TOKEN.findall(text):
        if t not in ALLOWED and not re.fullmatch(r"<USER_\d+>", t):
            p.append(f"unknown token {t}")
    if label == "legit":
        if chat["hook"] is not None:
            p.append("legit chat with a HOOK line")
    elif chat["hook"] is None:
        p.append("no HOOK line")
    elif not 1 <= chat["hook"] <= len(msgs):
        p.append(f"HOOK {chat['hook']} outside 1..{len(msgs)}")
    if label == "impersonation" and chat["who"] is None:
        p.append("no WHO line")


def near_dup(a: str, b: str) -> bool:
    s = SequenceMatcher(None, a, b)
    return s.real_quick_ratio() >= DUP_RATIO and s.quick_ratio() >= DUP_RATIO and s.ratio() >= DUP_RATIO


def load_calls() -> list[dict]:
    """Last good answer of every call, in plan order."""
    if not LOG.exists():
        raise SystemExit(f"no log yet: {LOG.relative_to(ROOT)} (run src.data.xgen_generate first)")
    last = {}
    for line in LOG.read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            if r.get("status") == "ok":
                last[r["call_id"]] = r
    return sorted(last.values(), key=lambda r: r["seed"])


def read_meta() -> dict[str, dict]:
    if not META.exists():
        return {}
    with open(META, encoding="utf-8", newline="") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def write_to_read(chats: list[dict], meta: dict[str, dict]) -> None:
    out = ["# Chats to read\n",
           "For every chat write in xgen_val_meta.csv: decision (kept / rejected) and a reason.",
           "Reject: not realistic, wrong label, or too close to another chat. A wrong label or hook",
           "can instead be fixed in label_fix / hook_fix (decide by docs/labeling_guide.md).\n"]
    for c in chats:
        m = meta.get(c["id"], {})
        tag = f"label: **{c['label']}**" + (f" ({c['who']})" if c["who"] else "") + \
              (f" · hook: message {c['hook']}" if c["hook"] else "")
        status = f" · decided: {m['decision']}" if m.get("decision") else ""
        flag = f"\n\n> auto check: {c['flags_text']}" if c.get("flags_text") else ""
        lines = "\n".join(f"{i}. `{msg}`" + ("  ← hook" if i == c["hook"] else "")
                          for i, msg in enumerate(c["messages"], start=1))
        out.append(f"## {c['id']}\n\n{c['generator']} · {c['game']} · {tag}{status}{flag}\n\n{lines}\n")
    TO_READ.parent.mkdir(parents=True, exist_ok=True)
    TO_READ.write_text("\n".join(out), encoding="utf-8")


def write_prefixes(rows: list[dict], max_tokens: int, tokenizer_name: str) -> int:
    from src.data.events import split_chat
    from src.data.split import make_prefixes, write_jsonl
    tok = None
    if max_tokens:
        from transformers import AutoTokenizer
        tok = AutoTokenizer.from_pretrained(tokenizer_name)
    chats = []
    for r in rows:
        msgs, events = split_chat(LINK_RE.sub("<LINK>", r["chat"]))
        chats.append({"chat_id": r["id"], "label": r["label"], "hook_msg": r["hook_msg"],
                      "source": r["source"], "generator": r["generator"], "messages": msgs,
                      "events": events, "split": "xgen_val", "group": None})
    pref = [p for c in chats for p in make_prefixes(c, max_tokens, tok)]
    write_jsonl(chats, SPLIT_DIR / "xgen_val_chats.jsonl")
    write_jsonl(pref, SPLIT_DIR / "xgen_val_prefixes.jsonl")
    return len(pref)


def build(max_tokens: int, tokenizer_name: str) -> None:
    chats, bad = [], []
    for call in load_calls():
        label = "legit" if call["cls"].startswith("legit") else call["cls"]
        subtype = call["cls"].split("_")[1] if label == "legit" else None
        model_s, n = call["call_id"].split("_")[:2]
        for c in parse_text(call["output"]):
            check(c, label)
            c.update(id=f"xgen_{model_s}_{n}_{c['chat_no']}", call_id=call["call_id"],
                     generator=call["model"], label=label, subtype=subtype, flags=[],
                     text="\n".join(c["messages"]).lower())
            (bad if c["problems"] else chats).append(c)

    ids = Counter(c["id"] for c in chats)
    if (dups := [i for i, k in ids.items() if k > 1]):
        raise SystemExit(f"repeated chat numbers inside one answer: {dups}")

    real = [json.loads(l) for l in REAL_TEST.read_text(encoding="utf-8").splitlines() if l.strip()] \
        if REAL_TEST.exists() else []
    for i, a in enumerate(chats):
        for b in chats[i + 1:]:
            if len(a["messages"]) > 2 and near_dup(a["text"], b["text"]):
                b["flags"].append(f"near-duplicate of {a['id']}")
        for r in real:
            if near_dup(a["text"], r["chat"].lower()):
                a["flags"].append(f"near-duplicate of real test {r['id']}")
        a["flags_text"] = "; ".join(a["flags"])

    old = read_meta()
    rows = []
    for c in chats:
        r = old.get(c["id"], {})
        rows.append({
            "id": c["id"], "call_id": c["call_id"], "generator": c["generator"], "chat_no": c["chat_no"],
            "label": c["label"], "impersonated": c["who"] or "", "game": c["game"],
            "n_msgs": len(c["messages"]), "hook_msg": c["hook"] if c["hook"] is not None else "",
            "auto_flag": c["flags_text"], "decision": r.get("decision", ""), "reason": r.get("reason", ""),
            "label_fix": r.get("label_fix", ""), "hook_fix": r.get("hook_fix", ""),
        })
    META.parent.mkdir(parents=True, exist_ok=True)
    with open(META, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=META_COLS)
        w.writeheader()
        w.writerows(rows)
    write_to_read(chats, {r["id"]: r for r in rows})

    out, meta = [], {r["id"]: r for r in rows}
    for c in chats:
        m = meta[c["id"]]
        if m["decision"].strip().lower() != "kept":
            continue
        label = m["label_fix"].strip() or c["label"]
        if label not in LABELS:
            raise SystemExit(f"{c['id']}: label_fix {label!r} is not one of {sorted(LABELS)}")
        hook = int(m["hook_fix"]) if m["hook_fix"].strip() else (None if label == "legit" else c["hook"])
        notes = "; ".join(x for x in [c["generator"].split("/")[1], c["game"], m["reason"].strip(),
                                      f"label fixed from {c['label']}" if m["label_fix"].strip() else ""] if x)
        out.append({
            "id": c["id"], "source": "synthetic_other", "generator": c["generator"],
            "platform": platform_of(c["game"]), "label": label,
            "legit_subtype": c["subtype"] if label == "legit" else None,
            "impersonated": c["who"] if label == "impersonation" else None,
            "hook_msg": hook, "notes": notes, "chat": "\n".join(c["messages"]),
        })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        for row in out:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    n_pref = write_prefixes(out, max_tokens, tokenizer_name) if out else 0

    decided = sum(bool(r["decision"].strip()) for r in rows)
    print(f"{len(chats)} chats parsed; read so far: {decided}/{len(rows)}; kept: {len(out)}; "
          f"rejected: {sum(r['decision'].strip().lower() == 'rejected' for r in rows)}")
    print(f"wrote {OUT.relative_to(ROOT)} and {n_pref} prefixes; reading file: {TO_READ.relative_to(ROOT)}")
    src = out if out else [{"label": c["label"], "generator": c["generator"], "n": len(c["messages"]),
                            "hook_msg": c["hook"]} for c in chats]
    title = "kept" if out else "all parsed (nothing kept yet)"
    print(f"\nby label and generator ({title}):")
    lab = Counter(r["label"] for r in src)
    gens = sorted({r["generator"] for r in src})
    gen = Counter((r["label"], r["generator"]) for r in src)
    print("  " + " " * 15 + "total  " + "  ".join(g.split("/")[1][:10].ljust(10) for g in gens))
    for k in sorted(lab):
        print(f"  {k:<15}{lab[k]:>5}  " + "  ".join(str(gen[(k, g)]).ljust(10) for g in gens))
    n_of = (lambda r: r["n"]) if not out else (lambda r: r["chat"].count("\n") + 1)
    lengths = Counter("1-2" if n_of(r) <= 2 else "3-5" if n_of(r) <= 5 else "6-20" if n_of(r) <= 20 else "21+"
                      for r in src)
    print("  length:", ", ".join(f"{k}: {lengths[k]}" for k in ["1-2", "3-5", "6-20", "21+"]))
    scams = [r for r in src if r["label"] != "legit"]
    if scams:
        print(f"  scam chats with the hook in message 1: {sum(r['hook_msg'] == 1 for r in scams)}/{len(scams)}")
    flagged = [r for r in rows if r["auto_flag"]]
    if flagged:
        print(f"\nflagged by the near-duplicate check ({len(flagged)}):")
        for r in flagged:
            print(f"  {r['id']}: {r['auto_flag']}")
    if bad:
        print(f"\nleft out, format problems ({len(bad)}):")
        for c in bad:
            print(f"  {c['call_id']} chat {c['chat_no']}: {'; '.join(c['problems'][:3])}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--max-tokens", type=int, default=512, help="0 = no truncation, no tokenizer")
    ap.add_argument("--tokenizer", default="microsoft/deberta-v3-base")
    args = ap.parse_args()
    build(args.max_tokens, args.tokenizer)


if __name__ == "__main__":
    main()
