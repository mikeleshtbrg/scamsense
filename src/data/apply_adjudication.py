"""Write the final labels of a blind-labeled chat set back into its jsonl.

After two annotators labeled a set blind (src/data/make_blind_annotation.py) and
src/evaluation/annotation_agreement.py wrote the disagreements CSV, the two of
you fill final_label / final_hook_msg / final_impersonated for every row of that
CSV and save it as the adjudication file. This script then sets, for each chat:

  - a chat with a row in the adjudication file -> the final_* values of that row
  - any other chat -> the labels both annotators gave (they agreed on label,
    hook_msg and impersonated, otherwise the chat would be in the CSV)

and writes the updated records (all other fields are kept as they are). With
--base, the updated records are appended to a base set (e.g. the 39 chats of
real_test_v2.jsonl) to build the next version of the full test set.

It stops with a list of problems if a final value is missing or invalid, if a
non-adjudicated chat has no agreed label, or if an id appears twice.

Usage (from the repo root):
    python src/data/apply_adjudication.py \
        --input data/samples/real_test/final_test_v1_unlabeled.jsonl \
        --a data/raw/real/annotation_final_test/labels_mikele.xlsx \
        --b data/raw/real/annotation_final_test/labels_vered.xlsx \
        --key data/raw/real/annotation_final_test/key.csv \
        --adjudication data/samples/real_test/final_test_v1_adjudication.csv \
        --out data/samples/real_test/final_test_v1.jsonl \
        --base data/samples/real_test/real_test_v2.jsonl \
        --merged-out data/samples/real_test/real_test_v3.jsonl
"""

from __future__ import annotations

import argparse
import json
import math
from collections import Counter
from pathlib import Path

import pandas as pd

LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]


def _clean(v):
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return None
    s = str(v).strip()
    return s or None


def _int(v):
    v = _clean(v)
    return None if v is None else int(float(v))


def n_messages(chat: str) -> int:
    """Message count as in the blind files: non-empty lines that are not [EVENT] lines."""
    return sum(1 for line in chat.splitlines() if line.strip() and not line.lstrip().startswith("[EVENT]"))


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.open(encoding="utf-8") if l.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def annotator_labels(path: Path, key: pd.DataFrame) -> dict[str, dict]:
    df = pd.read_excel(path, sheet_name="labels", dtype=object).merge(key, on="blind_id", how="left")
    out = {}
    for _, r in df.iterrows():
        label = _clean(r["label"])
        out[r["id"]] = {"label": label,
                        "hook_msg": None if label == "legit" else _int(r["hook_msg"]),
                        "impersonated": _clean(r["impersonated"]) if label == "impersonation" else None}
    return out


def check_final(cid: str, label, hook, imp, n: int) -> list[str]:
    p = []
    if label not in LABELS:
        p.append(f"{cid}: final_label '{label}' is empty or not one of the 5 classes")
    elif label == "legit":
        if hook is not None:
            p.append(f"{cid}: legit with final_hook_msg {hook} (leave it empty)")
    else:
        if hook is None:
            p.append(f"{cid}: {label} without final_hook_msg")
        elif not 1 <= hook <= n:
            p.append(f"{cid}: final_hook_msg {hook} outside 1..{n}")
    if label == "impersonation" and imp not in ("person", "staff"):
        p.append(f"{cid}: impersonation needs final_impersonated = person or staff")
    return p


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", required=True, help="jsonl of the chats that were labeled blind")
    ap.add_argument("--a", required=True, help="filled label file of annotator A (.xlsx)")
    ap.add_argument("--b", required=True, help="filled label file of annotator B (.xlsx)")
    ap.add_argument("--key", required=True, help="key.csv of this annotation round")
    ap.add_argument("--adjudication", required=True, help="disagreements CSV with final_* filled")
    ap.add_argument("--out", required=True, help="where to write the updated input records")
    ap.add_argument("--base", default=None, help="optional jsonl to put before the updated records")
    ap.add_argument("--merged-out", default=None, help="where to write base + updated records")
    args = ap.parse_args()
    if bool(args.base) != bool(args.merged_out):
        raise SystemExit("Give --base and --merged-out together.")

    recs = read_jsonl(Path(args.input))
    key = pd.read_csv(args.key, dtype=str)
    A = annotator_labels(Path(args.a), key)
    B = annotator_labels(Path(args.b), key)
    adj = pd.read_csv(args.adjudication, dtype=object, encoding="utf-8-sig")
    problems = []
    ids = [r["id"] for r in recs]
    if len(set(ids)) != len(ids):
        problems.append(f"duplicate ids in {args.input}: {[i for i, c in Counter(ids).items() if c > 1]}")
    unknown = sorted(set(adj["id"]) - set(ids))
    if unknown:
        problems.append(f"adjudication ids not in {args.input}: {unknown}")
    if adj["id"].duplicated().any():
        problems.append(f"ids twice in the adjudication file: {adj.loc[adj['id'].duplicated(), 'id'].tolist()}")
    adj = adj.drop_duplicates("id").set_index("id")

    changes, out = [], []
    for r in recs:
        cid, n = r["id"], n_messages(r["chat"])
        if cid in adj.index:
            row = adj.loc[cid]
            label = _clean(row.get("final_label"))
            hook = _int(row.get("final_hook_msg"))
            imp = _clean(row.get("final_impersonated"))
            imp = imp if label == "impersonation" else None
            why = "adjudicated"
        else:
            a, b = A.get(cid), B.get(cid)
            if a is None or b is None:
                problems.append(f"{cid}: missing from one of the label files")
                continue
            if a != b:
                problems.append(f"{cid}: annotators differ ({a} vs {b}) but the chat is not in the adjudication file")
                continue
            label, hook, imp = a["label"], a["hook_msg"], a["impersonated"]
            why = "agreed"
        problems += check_final(cid, label, hook, imp, n)
        new = dict(r)
        new.update({"label": label, "hook_msg": hook, "impersonated": imp})
        if label != "legit":
            new["legit_subtype"] = None
        diff = {f: (r.get(f), new[f]) for f in ("label", "hook_msg", "impersonated") if r.get(f) != new[f]}
        if diff:
            changes.append((cid, why, diff))
        out.append(new)

    if problems:
        print("Fix these first:")
        for p in problems:
            print("  -", p)
        raise SystemExit(1)

    write_jsonl(Path(args.out), out)
    print(f"wrote {len(out)} chats -> {args.out}")
    print(f"  adjudicated: {sum(1 for r in recs if r['id'] in adj.index)}, agreed: {len(out) - sum(1 for r in recs if r['id'] in adj.index)}")
    print(f"  changed vs the input file: {len(changes)}")
    for cid, why, diff in changes:
        print(f"    {cid} ({why}): " + ", ".join(f"{f} {o} -> {nv}" for f, (o, nv) in diff.items()))
    by = Counter((r.get("source"), r["label"]) for r in out)
    for (src, lab), c in sorted(by.items(), key=lambda x: (str(x[0][0]), str(x[0][1]))):
        print(f"  {src} / {lab}: {c}")

    if args.base:
        base = read_jsonl(Path(args.base))
        clash = sorted({r["id"] for r in base} & set(ids))
        if clash:
            raise SystemExit(f"ids already in {args.base}: {clash}")
        write_jsonl(Path(args.merged_out), base + out)
        print(f"wrote {len(base)} + {len(out)} = {len(base) + len(out)} chats -> {args.merged_out}")


if __name__ == "__main__":
    main()
