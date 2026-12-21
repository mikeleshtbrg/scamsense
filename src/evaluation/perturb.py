"""Input perturbations for the robustness checks (evaluation only, training data is never changed).

Variants (one name per variant, used in file and run names):
    noev     every [EVENT] line removed. Synthetic chats carry platform events, real chats have none,
             so this gives the synthetic sets the same kind of input as the real set.
    typo10   about 10% of the words of every message get one keyboard typo
    typo20   about 20% of the words of every message get one keyboard typo
    slang    chat spelling: common words in their short form (you -> u, please -> pls, ...),
             apostrophes dropped (don't -> dont). Real chats already write like this.
    noscam   every word that starts with "scam" (scam, scammer, scammed, ...) removed. Checks whether a
             model relies on the word itself, which is more frequent in real chats than in synthetic ones.

What is never changed: [EVENT] lines (except in noev), the speaker tag (<USER_1>:), placeholders such as
<LINK>, <USER_WARN> or [image], numbers. Only the message text after the speaker tag changes.

Every change is deterministic: the random generator of a line is seeded from the chat id, the variant
and the line itself. The same message therefore gets the same typos in every prefix of the chat
(prefix k and prefix k+1 differ only by the new message), and a rerun on another machine
(Kaggle, laptop, desktop) gives the same files.

Usage (repo root):
    python -m src.evaluation.perturb --sets val xgen_val real_test
        writes data/processed/robustness/<variant>/<set>_prefixes.jsonl for every variant
        and results/experiment_logs/robustness/perturb_stats.csv (prefixes and words changed, file hashes)
"""

from __future__ import annotations

import argparse
import csv
import difflib
import hashlib
import json
import random
import re
from pathlib import Path

from src.data.events import is_event_line

VARIANTS = ["noev", "typo10", "typo20", "slang", "noscam"]
TYPO_RATE = {"typo10": 0.10, "typo20": 0.20}
SPLITS = Path("data/processed/splits")
OUT = Path("data/processed/robustness")
STATS = Path("results/experiment_logs/robustness/perturb_stats.csv")

SPEAKER = re.compile(r"^(\s*<[A-Z_0-9]+>:\s?)(.*)$")
PROTECTED = re.compile(r"<[A-Za-z_0-9]+>|\[[a-z_]+\]|https?://\S+")   # placeholders, [image], raw links
WORD = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")
SCAM_WORD = re.compile(r"\b[Ss][Cc][Aa][Mm]\w*")

# US keyboard neighbours (lower case); a substitution typo picks one of them
KEYBOARD = {
    "q": "wa", "w": "qes", "e": "wrd", "r": "etf", "t": "ryg", "y": "tuh", "u": "yij", "i": "uok", "o": "ipl",
    "p": "ol", "a": "qsz", "s": "awdz", "d": "sefx", "f": "drgc", "g": "fthv", "h": "gyjb", "j": "hukn",
    "k": "jilm", "l": "kop", "z": "asx", "x": "zsdc", "c": "xdfv", "v": "cfgb", "b": "vghn", "n": "bhjm",
    "m": "njk",
}

SLANG = {
    "you": "u", "your": "ur", "you're": "ur", "youre": "ur", "are": "r", "please": "pls", "thanks": "thx",
    "thank": "ty", "because": "cuz", "okay": "ok", "ok": "k", "right now": "rn", "be right back": "brb",
    "to be honest": "tbh", "i don't know": "idk", "by the way": "btw", "people": "ppl", "really": "rly",
    "though": "tho", "with": "w/", "what": "wut", "probably": "prob", "message": "msg", "account": "acc",
    "trade": "trd", "want to": "wanna", "going to": "gonna", "got to": "gotta", "for real": "fr",
    "never mind": "nvm", "no problem": "np", "oh my god": "omg", "let me": "lemme", "give me": "gimme",
    "yes": "ye", "yeah": "ye", "something": "smth", "someone": "sm1", "before": "b4", "minutes": "mins",
    "second": "sec", "seconds": "secs", "about": "abt",
}
# longest phrases first, whole words only
_SLANG_RE = re.compile(r"\b(" + "|".join(re.escape(k) for k in sorted(SLANG, key=len, reverse=True)) + r")\b",
                       re.IGNORECASE)


def line_rng(chat_id: str, variant: str, line: str) -> random.Random:
    h = hashlib.sha256(f"{chat_id}\x1f{variant}\x1f{line}".encode("utf-8")).hexdigest()
    return random.Random(int(h[:16], 16))


def typo(word: str, rng: random.Random) -> str:
    """One keyboard typo: swap two neighbouring letters, drop a letter, double a letter or hit a neighbour key."""
    i = rng.randrange(len(word))
    op = rng.choice(["swap", "drop", "double", "neighbour"])
    if op == "swap" and len(word) >= 2:
        i = min(i, len(word) - 2)
        return word[:i] + word[i + 1] + word[i] + word[i + 2:]
    if op == "drop" and len(word) >= 4:
        return word[:i] + word[i + 1:]
    if op == "double":
        return word[:i + 1] + word[i] + word[i + 1:]
    c = word[i]
    near = KEYBOARD.get(c.lower())
    if not near:
        return word[:i + 1] + word[i] + word[i + 1:]
    new = rng.choice(near)
    return word[:i] + (new.upper() if c.isupper() else new) + word[i + 1:]


def _outside_protected(text: str, fn) -> str:
    """Apply fn to the pieces of text between protected tokens (placeholders, [image], links)."""
    out, last = [], 0
    for m in PROTECTED.finditer(text):
        out.append(fn(text[last:m.start()]))
        out.append(m.group(0))
        last = m.end()
    out.append(fn(text[last:]))
    return "".join(out)


def typos_in(text: str, rate: float, rng: random.Random) -> str:
    def fn(piece: str) -> str:
        return WORD.sub(lambda m: typo(m.group(0), rng) if len(m.group(0)) >= 3 and rng.random() < rate
                        else m.group(0), piece)
    return _outside_protected(text, fn)


def slang_in(text: str) -> str:
    def fn(piece: str) -> str:
        piece = _SLANG_RE.sub(lambda m: SLANG[m.group(0).lower()], piece)
        return re.sub(r"(?<=[A-Za-z])'(?=[A-Za-z])", "", piece)
    return _outside_protected(text, fn)


def noscam_in(text: str) -> str:
    def fn(piece: str) -> str:
        return re.sub(r"  +", " ", SCAM_WORD.sub("", piece))
    return _outside_protected(text, fn)


def perturb_line(line: str, variant: str, chat_id: str) -> str | None:
    """The changed line, or None if the line is dropped (an [EVENT] line in noev)."""
    if is_event_line(line):
        return None if variant == "noev" else line
    if variant == "noev":
        return line
    m = SPEAKER.match(line)
    head, body = (m.group(1), m.group(2)) if m else ("", line)
    if variant in TYPO_RATE:
        body = typos_in(body, TYPO_RATE[variant], line_rng(chat_id, variant, line))
    elif variant == "slang":
        body = slang_in(body)
    elif variant == "noscam":
        body = noscam_in(body)
    else:
        raise ValueError(f"unknown variant {variant}")
    return head + body


def perturb_text(text: str, variant: str, chat_id: str) -> str:
    lines = (perturb_line(l, variant, chat_id) for l in text.split("\n"))
    return "\n".join(l for l in lines if l is not None)


def word_change_rate(a: str, b: str) -> tuple[int, int]:
    """(words of the original message lines that are not kept as they were, words of the message lines)."""
    def words(t: str) -> list[str]:
        return WORD.findall("\n".join(l for l in t.split("\n") if not is_event_line(l)))
    wa, wb = words(a), words(b)
    kept = sum(m.size for m in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_matching_blocks())
    return len(wa) - kept, len(wa)


def write_variant(rows: list[dict], variant: str, set_name: str, out_root: Path) -> dict:
    out = out_root / variant / f"{set_name}_prefixes.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    max_k: dict[str, int] = {}
    for r in rows:
        max_k[r["chat_id"]] = max(max_k.get(r["chat_id"], 0), int(r["k"]))
    n_changed = w_changed = w_all = ev_lines = 0
    chats_changed = set()
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            new = perturb_text(r["text"], variant, r["chat_id"])
            if new != r["text"]:
                n_changed += 1
                chats_changed.add(r["chat_id"])
            if r["k"] == max_k[r["chat_id"]]:                      # word counts on the last prefix only
                c, n = word_change_rate(r["text"], new)
                w_changed, w_all = w_changed + c, w_all + n
                ev_lines += sum(is_event_line(l) for l in r["text"].split("\n")) - sum(
                    is_event_line(l) for l in new.split("\n"))
            f.write(json.dumps({**r, "text": new, "variant": variant}, ensure_ascii=False) + "\n")
    sha = hashlib.sha256(out.read_bytes()).hexdigest()
    return {"variant": variant, "set": set_name, "prefixes": len(rows), "prefixes_changed": n_changed,
            "chats": len(max_k), "chats_changed": len(chats_changed),
            "word_change_rate_last_prefix": round(w_changed / w_all, 4) if w_all else 0.0,
            "event_lines_removed_last_prefix": ev_lines,
            "file": out.as_posix(), "sha256": sha[:16]}


def load_prefixes(splits_dir: Path, set_name: str) -> list[dict]:
    path = splits_dir / f"{set_name}_prefixes.jsonl"
    rows = [json.loads(l) for l in open(path, encoding="utf-8")]
    if set_name == "test" or any(r.get("split") == "test" for r in rows):
        raise SystemExit("the synthetic test split is kept for the final run")
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(description="Write perturbed copies of the evaluation prefixes.")
    ap.add_argument("--sets", nargs="+", default=["val", "xgen_val", "real_test"])
    ap.add_argument("--variants", nargs="+", default=VARIANTS, choices=VARIANTS)
    ap.add_argument("--splits-dir", default=str(SPLITS))
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--stats", default=str(STATS))
    args = ap.parse_args()

    stats = []
    for s in args.sets:
        rows = load_prefixes(Path(args.splits_dir), s)
        for v in args.variants:
            st = write_variant(rows, v, s, Path(args.out))
            stats.append(st)
            print(f"{v:7s} {s:9s} {st['prefixes_changed']:5d}/{st['prefixes']} prefixes changed, "
                  f"{st['chats_changed']}/{st['chats']} chats, words changed {st['word_change_rate_last_prefix']:.1%} "
                  f"| sha256 {st['sha256']}")
    Path(args.stats).parent.mkdir(parents=True, exist_ok=True)
    with open(args.stats, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(stats[0]))
        w.writeheader()
        w.writerows(stats)
    print(f"saved {args.stats}")


if __name__ == "__main__":
    main()
