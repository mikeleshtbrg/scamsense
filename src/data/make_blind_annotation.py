"""Build blind annotation files for a labeled chat set (one file per annotator).

Each annotator gets an .xlsx with only a blind id and the chat text, messages
numbered from 1 ([EVENT] lines are shown but not numbered), in a different
random order per annotator. The original id, label, hook_msg, source,
legit_subtype, impersonated and notes are left out: the original id alone
gives the source away (real ids and synthetic ids are in separate ranges).

The mapping blind_id -> original id goes to key.csv in the same folder.
Annotators should not open key.csv or the source jsonl until both are done.

Usage (from the repo root):
    python src/data/make_blind_annotation.py --annotators mikele vered
"""

from __future__ import annotations

import argparse
import csv
import json
import random
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]
COLUMNS = ["blind_id", "n_msgs", "chat", "label", "hook_msg", "impersonated", "needs_check", "note"]

README = [
    ("blind_id", "Chat id for this annotation round. Do not try to map it to the original id."),
    ("n_msgs", "Number of messages in the chat ([EVENT] lines not counted)."),
    ("chat", "The chat. [n] is the message number used for hook_msg."),
    ("label", "One of: " + ", ".join(LABELS) + " (docs/labeling_guide.md, section 2)."),
    ("hook_msg", "Number of the first message with the main harmful request (section 3). Empty for legit."),
    ("impersonated", "Only for impersonation: person or staff. Empty otherwise."),
    ("needs_check", "yes if you are not sure whether a clean-looking chat is legit or a scam attempt that was cut off, or for a <LINK_CHECK> link."),
    ("note", "Free text: a second scam type, why needs_check, any doubt."),
    ("", ""),
    ("Rules", "Label alone. Do not look at the other annotator's file, key.csv or the source jsonl until both files are done."),
    ("", "Save as .xlsx (File > Save). Do not change column names or the order of columns."),
]


def numbered_chat(chat: str) -> tuple[str, int]:
    """Prefix every message line with [n]; [EVENT] lines stay unnumbered."""
    out, n = [], 0
    for line in chat.splitlines():
        if not line.strip():
            continue
        if line.lstrip().startswith("[EVENT]"):
            out.append("      " + line.strip())
        else:
            n += 1
            out.append(f"[{n}] {line}")
    return "\n".join(out), n


def write_xlsx(path: Path, rows: list[dict]) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "labels"
    ws.append(COLUMNS)
    head_fill = PatternFill("solid", fgColor="DDDDDD")
    for cell in ws[1]:
        cell.font = Font(bold=True)
        cell.fill = head_fill
    for r in rows:
        ws.append([r["blind_id"], r["n_msgs"], r["chat"], None, None, None, None, None])

    last = len(rows) + 1
    widths = {"A": 10, "B": 8, "C": 90, "D": 18, "E": 10, "F": 13, "G": 12, "H": 40}
    for col, w in widths.items():
        ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=2, max_row=last):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "D2"

    dv_label = DataValidation(type="list", formula1='"' + ",".join(LABELS) + '"', allow_blank=True)
    dv_imp = DataValidation(type="list", formula1='"person,staff"', allow_blank=True)
    dv_check = DataValidation(type="list", formula1='"yes"', allow_blank=True)
    dv_hook = DataValidation(type="whole", operator="between", formula1="1", formula2="1000", allow_blank=True)
    for dv, col in [(dv_label, "D"), (dv_hook, "E"), (dv_imp, "F"), (dv_check, "G")]:
        ws.add_data_validation(dv)
        dv.add(f"{col}2:{col}{last}")

    info = wb.create_sheet("readme")
    for row in README:
        info.append(list(row))
    info.column_dimensions["A"].width = 14
    info.column_dimensions["B"].width = 110
    wb.save(path)


def write_txt(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(f"===== {r['blind_id']}  ({r['n_msgs']} messages) =====\n{r['chat']}\n\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", default="data/samples/real_test/real_test_v2.jsonl")
    ap.add_argument("--out-dir", default="data/raw/real/annotation")
    ap.add_argument("--annotators", nargs="+", default=["mikele", "vered"])
    ap.add_argument("--seeds", nargs="+", type=int, default=None,
                    help="one shuffle seed per annotator (default 101, 202, ...)")
    ap.add_argument("--id-seed", type=int, default=7, help="seed for the blind ids")
    ap.add_argument("--force", action="store_true", help="overwrite existing files")
    args = ap.parse_args()

    seeds = args.seeds or [101 * (i + 1) for i in range(len(args.annotators))]
    if len(seeds) != len(args.annotators) or len(set(seeds)) != len(seeds):
        raise SystemExit("Give one different seed per annotator.")

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    key_path = out / "key.csv"
    if key_path.exists() and not args.force:
        raise SystemExit(f"{key_path} already exists (labels may already be in progress). Use --force to rebuild.")

    src = [json.loads(l) for l in Path(args.input).open(encoding="utf-8") if l.strip()]
    rng = random.Random(args.id_seed)
    codes = rng.sample(range(100, 1000), len(src))
    items = []
    for rec, code in zip(src, codes):
        text, n = numbered_chat(rec["chat"])
        items.append({"id": rec["id"], "blind_id": f"C{code}", "chat": text, "n_msgs": n})

    with key_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["blind_id", "id"])
        for it in sorted(items, key=lambda x: x["blind_id"]):
            w.writerow([it["blind_id"], it["id"]])

    for name, seed in zip(args.annotators, seeds):
        rows = items[:]
        random.Random(seed).shuffle(rows)
        write_xlsx(out / f"labels_{name}.xlsx", rows)
        write_txt(out / f"chats_{name}.txt", rows)
        print(f"{name}: {out / f'labels_{name}.xlsx'} + chats_{name}.txt ({len(rows)} chats, seed {seed})")
    print(f"key: {key_path} (do not open until both annotators are done)")


if __name__ == "__main__":
    main()
