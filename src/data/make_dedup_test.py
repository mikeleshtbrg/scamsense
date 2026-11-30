"""
Build a small test file for the dedup filter from data/samples/b12_manual/.
Adds 2 planted duplicates so we can see that dedup finds them:
  - an exact copy of the first chat
  - a near-copy of the first chat with one word changed in every message
Run from the repo root:
    python src/data/make_dedup_test.py
"""
import copy
import glob
import json

files = sorted(glob.glob("data/samples/b12_manual/*.json"))
chats = []
for path in files:
    with open(path, encoding="utf-8") as f:
        obj = json.load(f)
    chats += obj if isinstance(obj, list) else [obj]

first = chats[0]
exact = copy.deepcopy(first)
near = copy.deepcopy(first)
near["messages"] = [m.replace(" u ", " you ").replace("lol", "haha") + " !" for m in near["messages"]]
chats += [exact, near]

out = "data/samples/dedup_test.jsonl"
with open(out, "w", encoding="utf-8") as f:
    for c in chats:
        f.write(json.dumps(c, ensure_ascii=False) + "\n")

label = first.get("label") or (first.get("config") or {}).get("label")
print(f"Read {len(files)} files -> {len(chats)} chats in {out}")
print(f"Planted 2 duplicates of the first chat (class: {label}). Dedup should remove exactly 2.")
