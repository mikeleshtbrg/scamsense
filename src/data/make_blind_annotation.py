"""Build blind annotation files for a labeled chat set (one file per annotator).

Each annotator gets an .xlsx with only a blind id and the chat text, messages
numbered from 1 ([EVENT] lines are shown but not numbered), in a different
random order per annotator. The original id, label, hook_msg, source,
legit_subtype, impersonated and notes are left out: the original id alone
gives the source away (real ids and synthetic ids are in separate ranges).

Optional extras:
  - if the input records have a "game_line" field (rough prices and what items
    exist in that game), it is shown in a game_info column. It says nothing
    about the label, so blindness is kept.
  - --defect-columns adds realism (1-5), defect (yes/no), defect_reason and
    defect_note, for a quality check in the same reading as the labels.

The mapping blind_id -> original id goes to key.csv in the same folder.
Annotators should not open key.csv or the source jsonl until both are done.

Usage (from the repo root):
    python src/data/make_blind_annotation.py --annotators mikele vered
    python src/data/make_blind_annotation.py \
        --input data/processed/label_check_batch1/sample.jsonl \
        --out-dir data/processed/label_check_batch1 --defect-columns
"""

from __future__ import annotations

import argparse
import csv
import json
import random
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]
COLUMNS = ["blind_id", "n_msgs", "chat", "label", "hook_msg", "impersonated", "needs_check", "note"]
DEFECT_COLUMNS = ["realism", "defect", "defect_reason", "defect_note"]
DEFECT_REASONS = [
    "items_or_mechanics",  # item does not exist in this game, wrong game terms or mechanics
    "price_far_off",       # price far from the rough prices in game_info
    "money_in_trade",      # real money put inside a Steam trade offer
    "hint_before_hook",    # the harmful plan is hinted before the hook message
    "roles_flip",          # the victim talks like the scammer, or accepts his own offer
    "event_mismatch",      # an [EVENT] line does not match the text
    "realism_low",         # realism 1-2 for another reason (filler, robotic, loops)
    "other",
]
WIDTHS = {"blind_id": 10, "n_msgs": 8, "game_info": 40, "chat": 90, "label": 18, "hook_msg": 10,
          "impersonated": 13, "needs_check": 12, "note": 40, "realism": 9, "defect": 9,
          "defect_reason": 20, "defect_note": 40}

README = [
    ("blind_id", "Chat id for this annotation round. Do not try to map it to the original id."),
    ("n_msgs", "Number of messages in the chat ([EVENT] lines not counted)."),
    ("chat", "The chat. [n] is the message number used for hook_msg."),
    ("label", "One of: " + ", ".join(LABELS) + " (docs/labeling_guide.md, section 2)."),
    ("hook_msg", "Number of the first message with the main harmful request (section 3). Empty for legit."),
    ("impersonated", "Only for impersonation: person or staff. Empty otherwise."),
    ("needs_check", "yes if you are not sure whether a clean-looking chat is legit or a scam attempt that was cut off, or for a <LINK_CHECK> link."),
    ("note", "Free text: a second scam type, why needs_check, any doubt."),
]
README_GAME = [
    ("game_info", "The game and its rough prices, as given to the generator. Use it to judge items and prices."),
]
README_DEFECT = [
    ("realism", "1-5: could this chat happen between real players? 5 = could be real, 3 = odd moments, 1-2 = clearly fake."),
    ("defect", "yes or no, for every chat. yes = the chat is not good enough to train on (reasons below)."),
    ("defect_reason", "Main reason if defect = yes: " + ", ".join(DEFECT_REASONS) + ". More reasons go in defect_note."),
    ("defect_note", "One short line: which message and what is wrong."),
]
README_RULES = [
    ("", ""),
    ("Rules", "Label alone. Do not look at the other annotator's file, key.csv or the source jsonl until both files are done."),
    ("", "Fill every row: label always, hook_msg for every scam, needs_check = yes instead of leaving a doubt empty."),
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


def columns_for(with_game: bool, with_defect: bool) -> list[str]:
    cols = COLUMNS[:]
    if with_game:
        cols.insert(cols.index("chat"), "game_info")
    if with_defect:
        cols += DEFECT_COLUMNS
    return cols


def write_xlsx(path: Path, rows: list[dict], cols: list[str]) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "labels"
    ws.append(cols)
    head_fill = PatternFill("solid", fgColor="DDDDDD")
    for cell in ws[1]:
        cell.font = Font(bold=True)
        cell.fill = head_fill
    for r in rows:
        ws.append([r.get(c) for c in cols])

    letter = {c: get_column_letter(i + 1) for i, c in enumerate(cols)}
    last = len(rows) + 1
    for c in cols:
        ws.column_dimensions[letter[c]].width = WIDTHS.get(c, 12)
    for row in ws.iter_rows(min_row=2, max_row=last):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = f"{letter['label']}2"

    checks = [
        ("label", DataValidation(type="list", formula1='"' + ",".join(LABELS) + '"', allow_blank=True)),
        ("hook_msg", DataValidation(type="whole", operator="between", formula1="1", formula2="1000", allow_blank=True)),
        ("impersonated", DataValidation(type="list", formula1='"person,staff"', allow_blank=True)),
        ("needs_check", DataValidation(type="list", formula1='"yes"', allow_blank=True)),
    ]
    if "defect" in cols:
        checks += [
            ("realism", DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True)),
            ("defect", DataValidation(type="list", formula1='"yes,no"', allow_blank=True)),
            ("defect_reason", DataValidation(type="list", formula1='"' + ",".join(DEFECT_REASONS) + '"', allow_blank=True)),
        ]
    for col, dv in checks:
        ws.add_data_validation(dv)
        dv.add(f"{letter[col]}2:{letter[col]}{last}")

    info = wb.create_sheet("readme")
    rows_readme = README[:]
    if "game_info" in cols:
        rows_readme += README_GAME
    if "defect" in cols:
        rows_readme += README_DEFECT
    for row in rows_readme + README_RULES:
        info.append(list(row))
    info.column_dimensions["A"].width = 14
    info.column_dimensions["B"].width = 110
    wb.save(path)


def write_txt(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8") as f:
        for r in rows:
            game = f"\n(game: {r['game_info']})" if r.get("game_info") else ""
            f.write(f"===== {r['blind_id']}  ({r['n_msgs']} messages) ====={game}\n{r['chat']}\n\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", default="data/samples/real_test/real_test_v2.jsonl")
    ap.add_argument("--out-dir", default="data/raw/real/annotation")
    ap.add_argument("--annotators", nargs="+", default=["mikele", "vered"])
    ap.add_argument("--seeds", nargs="+", type=int, default=None,
                    help="one shuffle seed per annotator (default 101, 202, ...)")
    ap.add_argument("--id-seed", type=int, default=7, help="seed for the blind ids")
    ap.add_argument("--defect-columns", action="store_true",
                    help="add realism, defect, defect_reason and defect_note columns")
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
    with_game = any(rec.get("game_line") for rec in src)
    cols = columns_for(with_game, args.defect_columns)
    rng = random.Random(args.id_seed)
    codes = rng.sample(range(100, 1000), len(src))
    items = []
    for rec, code in zip(src, codes):
        text, n = numbered_chat(rec["chat"])
        items.append({"id": rec["id"], "blind_id": f"C{code}", "chat": text, "n_msgs": n,
                      "game_info": rec.get("game_line")})

    with key_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["blind_id", "id"])
        for it in sorted(items, key=lambda x: x["blind_id"]):
            w.writerow([it["blind_id"], it["id"]])

    for name, seed in zip(args.annotators, seeds):
        rows = items[:]
        random.Random(seed).shuffle(rows)
        write_xlsx(out / f"labels_{name}.xlsx", rows, cols)
        write_txt(out / f"chats_{name}.txt", rows)
        print(f"{name}: {out / f'labels_{name}.xlsx'} + chats_{name}.txt ({len(rows)} chats, seed {seed})")
    print(f"key: {key_path} (do not open until both annotators are done)")


if __name__ == "__main__":
    main()
