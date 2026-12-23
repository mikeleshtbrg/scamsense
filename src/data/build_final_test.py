"""Build the prefixes of the final real test set, as a set of its own.

Input:  data/samples/real_test/final_test_v1.jsonl   (21 real chats, collected after the dev set was frozen)
Output: data/processed/splits/final_test_chats.jsonl, final_test_prefixes.jsonl
        results/experiment_logs/final/final_test_sizes.md   counts and a hash of the input

The prefixes are made by the same function as every other set (src/data/split.py): neutral <LINK>,
cut to the last 512 tokens. The dev set (real_test_*) and the train / val / test files are not touched.
No model is run here.

Run from the repo root:  python -m src.data.build_final_test
(--max-tokens 0 skips the tokenizer, for a quick check without transformers; use it with --out-dir only)
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from src.data.split import LINK_TYPED, OUT_DIR, load_real_test, make_prefixes, write_jsonl

SOURCE = "data/samples/real_test/final_test_v1.jsonl"
SIZES_MD = "results/experiment_logs/final/final_test_sizes.md"
SET_NAME = "final_test"


def content_hash(path: str | Path) -> str:
    """Hash of the text with \\n line ends, so Windows and Mac copies give the same value."""
    return hashlib.sha256(Path(path).read_text(encoding="utf-8").encode("utf-8")).hexdigest()[:16]


def build(source: str | Path, max_tokens: int, tokenizer=None) -> tuple[list[dict], list[dict]]:
    chats = [{**c, "split": SET_NAME} for c in load_real_test(source)]
    return chats, [p for c in chats for p in make_prefixes(c, max_tokens, tokenizer)]


def check(chats: list[dict], prefixes: list[dict], dev_ids: set[str], max_tokens: int) -> None:
    """Stop if the set is not what the final run expects."""
    ids = [c["chat_id"] for c in chats]
    assert len(ids) == len(set(ids)), "a chat id appears twice"
    assert not set(ids) & dev_ids, "a final chat is also in the dev set"
    assert all(c["source"] == "real" for c in chats), "a chat is not a real one"
    for c in chats:
        n, hook = len(c["messages"]), c["hook_msg"]
        ks = [p["k"] for p in prefixes if p["chat_id"] == c["chat_id"]]
        assert ks == list(range(1, n + 1)), f"{c['chat_id']}: missing prefixes"
        assert (hook is None) if c["label"] == "legit" else (hook is not None and 1 <= hook <= n), \
            f"{c['chat_id']}: hook {hook} does not fit the label or the length"
    assert not any(LINK_TYPED.search(p["text"]) for p in prefixes), "a link type is left in the text"
    if max_tokens:
        # one line can be longer than the budget by itself; then the model's tokenizer cuts it
        long = [p for p in prefixes if p["n_tokens"] > max_tokens - 2 and "\n" in p["text"]]
        assert not long, f"{len(long)} prefixes are above the token limit"


def sizes_md(source: str | Path, chats: list[dict], prefixes: list[dict], max_tokens: int, tokenizer: str) -> str:
    n_chats, n_pref = Counter(c["label"] for c in chats), Counter(p["y_true"] for p in prefixes)
    lengths = sorted(len(c["messages"]) for c in chats)
    rows = "\n".join(f"| {l} | {n_chats[l]} | {n_pref[l]} |" for l in sorted(n_chats))
    return (f"# Final real test set: sizes\n\n- Input: `{source}` (sha256 {content_hash(source)})\n"
            f"- {len(chats)} chats, {len(prefixes)} prefixes; {lengths[0]}-{lengths[-1]} messages per chat, "
            f"median {lengths[len(lengths) // 2]}\n"
            f"- Prefixes cut to the last {max_tokens} tokens ({tokenizer}): {sum(p['truncated'] for p in prefixes)}\n"
            f"- Links in the prefixes: neutral <LINK>\n- Kept apart from the dev set (`real_test`)\n\n"
            f"| label | chats | prefixes |\n|---|---:|---:|\n{rows}\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--source", default=SOURCE)
    ap.add_argument("--out-dir", default=OUT_DIR)
    ap.add_argument("--sizes-md", default=SIZES_MD)
    ap.add_argument("--max-tokens", type=int, default=512, help="0 = no truncation, no tokenizer")
    ap.add_argument("--tokenizer", default="microsoft/deberta-v3-base")
    args = ap.parse_args()
    if not args.max_tokens and Path(args.out_dir) == Path(OUT_DIR):
        raise SystemExit("--max-tokens 0 is for a quick check only: give another --out-dir")

    tok = None
    if args.max_tokens:
        from transformers import AutoTokenizer
        tok = AutoTokenizer.from_pretrained(args.tokenizer)
    chats, prefixes = build(args.source, args.max_tokens, tok)
    dev = Path(OUT_DIR) / "real_test_chats.jsonl"
    dev_ids = {json.loads(l)["chat_id"] for l in open(dev, encoding="utf-8")} if dev.exists() else set()
    check(chats, prefixes, dev_ids, args.max_tokens)

    out = Path(args.out_dir)
    write_jsonl(chats, out / f"{SET_NAME}_chats.jsonl")
    write_jsonl(prefixes, out / f"{SET_NAME}_prefixes.jsonl")
    md = sizes_md(args.source, chats, prefixes, args.max_tokens, args.tokenizer)
    Path(args.sizes_md).parent.mkdir(parents=True, exist_ok=True)
    Path(args.sizes_md).write_text(md, encoding="utf-8")
    print(md)
    print(f"all checks passed; wrote {out / (SET_NAME + '_prefixes.jsonl')}")


if __name__ == "__main__":
    main()
