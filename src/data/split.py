"""
Group split (train/val/test) + prefixes for early detection.

1. Every config gets a group key. Chats of the same group always land in the
   same split, so one scenario never appears in two splits.
2. Groups are assigned to splits once, from all sampled configs, and the
   mapping is saved. Later batches use the same mapping, so a chat's split
   never changes when more data is generated.
3. Each chat becomes prefixes: messages 1..k plus the [EVENT] lines that
   happened up to message k. k counts messages only (same as hook_msg).
4. A prefix longer than the token budget loses its oldest lines, so the last
   tokens are kept.
5. Link placeholders become one neutral <LINK> in the prefixes (train and
   evaluation): the link type is kept only in the chats files, as an oracle.
   In real chats the transcriber chose the type, so <LINK_LOOKALIKE> would tell
   a model the answer. --keep-link-types writes the typed placeholders instead.

Run from the repo root:
    python -m src.data.split --chats data/processed/batch1_f4_dedup.jsonl
or, without the dedup output file:
    python -m src.data.split --chats data/processed/batch1_filtered_f3.jsonl \
        --exclude-csv results/experiment_logs/batch1/dedup/dedup_pairs.csv
"""
from __future__ import annotations

import argparse
import json
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

from src.data.events import render_chat, split_chat

SPLITS = ("train", "val", "test")
RATIOS = {"train": 0.70, "val": 0.15, "test": 0.15}
CONFIGS = "configs/sampled/configs_seed42_n6000.jsonl"
FEWSHOT_FILES = ("configs/fewshots_v1.json", "configs/fewshots_v2.json")
EARLY_LOG = "results/experiment_logs/generation_log.jsonl"   # few-shot rounds + pilot chats
GROUP_MAP = "configs/splits/group_split_seed42.json"
OUT_DIR = "data/processed/splits"
SIZES_MD = "results/experiment_logs/splits/split_sizes.md"
REAL_TEST = "data/samples/real_test/real_test_v2.jsonl"
LINK_TYPED = re.compile(r"<LINK_(?:OFFICIAL|LOOKALIKE|CHECK)>")
NEUTRAL_LINK = "<LINK>"


# ---------- groups ----------

def group_key(cfg: dict) -> str:
    """label + game + tactic, + impersonated for impersonation,
    + legit_subtype for legit (legit has no tactic, so without it legit
    would have only 6 groups, one per game)."""
    parts = [cfg["label"], cfg["game"], str(cfg.get("tactic"))]
    if cfg["label"] == "impersonation":
        parts.append(str(cfg.get("impersonated")))
    if cfg["label"] == "legit":
        parts.append(str(cfg.get("legit_subtype")))
    return "|".join(parts)


def load_jsonl(path: str | Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_configs(paths: list[str]) -> list[dict]:
    """Configs of several files (a dataset can mix batches sampled with different
    seeds). Config ids must be unique across the files."""
    configs = [c for p in paths for c in load_jsonl(p)]
    dup = [i for i, n in Counter(c["config_id"] for c in configs).items() if n > 1]
    if dup:
        raise SystemExit(f"config ids in more than one configs file, e.g. {dup[:3]}")
    return configs


def write_jsonl(rows: list[dict], path: str | Path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def fewshot_ids(files=FEWSHOT_FILES) -> set[str]:
    ids = set()
    for f in files:
        ids |= {e["id"] for e in json.loads(Path(f).read_text(encoding="utf-8"))["examples"]}
    return ids


def early_ids(log=EARLY_LOG) -> set[str]:
    """Config ids used before the batches (few-shot rounds, pilot runs)."""
    if not Path(log).exists():
        return set()
    return {r["config_id"] for r in load_jsonl(log)}


def assign_groups(configs: list[dict], forced_train: set[str], seed: int = 42) -> dict[str, str]:
    """Per label: groups with a forced id go to train; the rest go, largest
    first, to the split that is furthest below its target share of configs."""
    rng = random.Random(seed)
    size = Counter(group_key(c) for c in configs)
    forced_groups = {group_key(c) for c in configs if c["config_id"] in forced_train}
    mapping: dict[str, str] = {}
    by_label = defaultdict(list)
    for g in size:
        by_label[g.split("|")[0]].append(g)
    for label in sorted(by_label):
        groups = sorted(by_label[label])
        rng.shuffle(groups)                                  # random tie-break
        groups.sort(key=lambda g: -size[g])                  # largest first
        total = sum(size[g] for g in groups)
        filled = {s: 0 for s in SPLITS}
        for g in groups:
            if g in forced_groups:
                split = "train"
            else:
                split = max(SPLITS, key=lambda s: RATIOS[s] * total - filled[s])
            mapping[g] = split
            filled[split] += size[g]
    return mapping


# ---------- prefixes ----------

def neutral_links(text: str) -> str:
    """<LINK_OFFICIAL>, <LINK_LOOKALIKE> and <LINK_CHECK> -> <LINK>."""
    return LINK_TYPED.sub(NEUTRAL_LINK, text)


def make_prefixes(chat: dict, max_tokens: int = 0, tokenizer=None,
                  neutral_link: bool = True) -> list[dict]:
    msgs, events = chat["messages"], chat.get("events", [])
    if neutral_link:
        msgs = [neutral_links(m) for m in msgs]
    hook = chat.get("hook_msg")
    rows, cache = [], {}

    def n_tokens(line: str) -> int:                       # each line is tokenized once
        if line not in cache:
            cache[line] = len(tokenizer(line, add_special_tokens=False)["input_ids"]) + 1
        return cache[line]

    for k in range(1, len(msgs) + 1):
        lines = render_chat(msgs[:k], [e for e in events if e["after_msg"] <= k]).split("\n")
        n_tok, truncated = None, False
        if tokenizer is not None and max_tokens:
            budget = max_tokens - 2                          # room for [CLS] and [SEP]
            lens = [n_tokens(l) for l in lines]
            while len(lines) > 1 and sum(lens) > budget:    # drop the oldest line
                lines.pop(0)
                lens.pop(0)
                truncated = True
            n_tok = sum(lens)
        rows.append({
            "chat_id": chat["chat_id"], "k": k, "text": "\n".join(lines),
            "y_true": chat["label"], "hook_msg": hook, "source": chat.get("source", "synthetic"),
            "pre_hook": hook is not None and k < hook,
            "n_tokens": n_tok, "truncated": truncated,
            "split": chat["split"], "group": chat["group"],
        })
    return rows


def load_real_test(path: str | Path) -> list[dict]:
    """Hand-checked test set (real scams + legit written outside our generator).
    Kept apart from the synthetic splits: it gets prefixes but no group."""
    chats = []
    for r in load_jsonl(path):
        msgs, events = split_chat(r["chat"])
        chats.append({"chat_id": r["id"], "label": r["label"], "hook_msg": r.get("hook_msg"),
                      "source": r["source"], "messages": msgs, "events": events,
                      "split": "real_test", "group": None})
    return chats


# ---------- sizes table ----------

def sizes_table(chats: list[dict], prefixes: list[dict]) -> str:
    labels = sorted({c["label"] for c in chats})
    out = ["| split | " + " | ".join(labels) + " | total |",
           "|---|" + "---:|" * (len(labels) + 1)]
    for name, rows, key in (("chats", chats, "label"), ("prefixes", prefixes, "y_true")):
        cnt = Counter((r["split"], r[key]) for r in rows)
        for s in SPLITS:
            vals = [cnt[(s, l)] for l in labels]
            out.append(f"| {s} ({name}) | " + " | ".join(map(str, vals)) + f" | {sum(vals)} |")
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--chats", required=True, help="chats jsonl after the filters")
    ap.add_argument("--exclude-csv", default=None,
                    help="csv with a removed_id column (e.g. the dedup pairs): those chats are dropped")
    ap.add_argument("--configs", nargs="+", default=[CONFIGS],
                    help="configs files of every batch in --chats (one or more); "
                         "the group mapping is fixed, so do not combine several files with --rebuild-map")
    ap.add_argument("--group-map", default=GROUP_MAP)
    ap.add_argument("--rebuild-map", action="store_true", help="recompute the group mapping")
    ap.add_argument("--out-dir", default=OUT_DIR)
    ap.add_argument("--sizes-md", default=SIZES_MD)
    ap.add_argument("--real-test", default=REAL_TEST, help="'' to skip the real test set")
    ap.add_argument("--max-tokens", type=int, default=512, help="0 = no truncation")
    ap.add_argument("--tokenizer", default="microsoft/deberta-v3-base")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--keep-link-types", action="store_true",
                    help="keep <LINK_OFFICIAL|LOOKALIKE|CHECK> in the prefixes (oracle runs only)")
    args = ap.parse_args()
    neutral = not args.keep_link_types

    if args.rebuild_map and len(args.configs) > 1:
        raise SystemExit("--rebuild-map takes one configs file: the mapping is built from one sampling")
    configs = load_configs(args.configs)
    cfg = {c["config_id"]: c for c in configs}
    fs, early = fewshot_ids(), early_ids()

    map_path = Path(args.group_map)
    if map_path.exists() and not args.rebuild_map:
        mapping = json.loads(map_path.read_text(encoding="utf-8"))["groups"]
        print(f"Using the saved group mapping {map_path}")
    else:
        mapping = assign_groups(configs, forced_train=fs, seed=args.seed)
        map_path.parent.mkdir(parents=True, exist_ok=True)
        map_path.write_text(json.dumps({
            "note": "group -> split; groups of few-shot configs are forced into train",
            "key": "label|game|tactic (+impersonated for impersonation, +legit_subtype for legit)",
            "seed": args.seed, "ratios": RATIOS, "groups": dict(sorted(mapping.items())),
        }, indent=2), encoding="utf-8")
        print(f"Wrote a new group mapping to {map_path}")

    removed = set()
    if args.exclude_csv:
        import csv
        with open(args.exclude_csv, encoding="utf-8") as f:
            removed = {r["removed_id"] for r in csv.DictReader(f)}
        print(f"{len(removed)} chat ids excluded by {args.exclude_csv}")

    chats, skipped = [], 0
    for c in load_jsonl(args.chats):
        cid = c["config_id"]
        if cid in removed:
            continue
        if cid in early:                   # few-shot / pilot chats: never in the splits
            skipped += 1
            continue
        g = group_key(cfg[cid])
        chats.append({**c, "chat_id": cid, "source": "synthetic", "group": g, "split": mapping[g]})
    print(f"{len(chats)} chats, {skipped} skipped (used before the batches)")

    tok = None
    if args.max_tokens:
        from transformers import AutoTokenizer
        tok = AutoTokenizer.from_pretrained(args.tokenizer)

    out = Path(args.out_dir)
    all_prefixes = []
    for s in SPLITS:
        part = [c for c in chats if c["split"] == s]
        pref = [p for c in part for p in make_prefixes(c, args.max_tokens, tok, neutral)]
        write_jsonl(part, out / f"{s}_chats.jsonl")
        write_jsonl(pref, out / f"{s}_prefixes.jsonl")
        all_prefixes += pref
        print(f"{s}: {len(part)} chats, {len(pref)} prefixes")

    table = sizes_table(chats, all_prefixes)
    real_md = ""
    if args.real_test and Path(args.real_test).exists():
        real = load_real_test(args.real_test)
        rpref = [p for c in real for p in make_prefixes(c, args.max_tokens, tok, neutral)]
        write_jsonl(real, out / "real_test_chats.jsonl")
        write_jsonl(rpref, out / "real_test_prefixes.jsonl")
        all_prefixes += rpref
        cnt = Counter((c["source"], c["label"]) for c in real)
        real_md = (f"\n## Real test set (`{args.real_test}`)\n\n{len(real)} chats, {len(rpref)} prefixes. "
                   "Not part of the group split.\n\n| source | label | chats |\n|---|---|---:|\n"
                   + "\n".join(f"| {s} | {l} | {n} |" for (s, l), n in sorted(cnt.items())) + "\n")
        print(f"real_test: {len(real)} chats, {len(rpref)} prefixes")
    n_trunc = sum(p["truncated"] for p in all_prefixes)
    excl = f" minus `{args.exclude_csv}`" if args.exclude_csv else ""
    md = (f"# Split sizes\n\n- Input: `{args.chats}`{excl}\n- Group mapping: `{args.group_map}`\n"
          f"- Prefixes cut to the last {args.max_tokens} tokens ({args.tokenizer}): {n_trunc}\n"
          f"- Links in the prefixes: {'neutral <LINK>' if neutral else 'typed (oracle run)'}\n\n"
          f"{table}\n{real_md}")
    Path(args.sizes_md).parent.mkdir(parents=True, exist_ok=True)
    Path(args.sizes_md).write_text(md, encoding="utf-8")
    print("\n" + table)


if __name__ == "__main__":
    main()
