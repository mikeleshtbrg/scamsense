"""Join several blind label-check rounds into one agreement report.

Each round was scored on its own by src/evaluation/annotation_agreement.py, with the
same two annotators in the same order (a, b). Cohen's kappa depends only on the
table of label pairs, so the rounds are joined through their disagreement matrices:
the label pairs of every round are rebuilt from its matrix and pooled. This gives
kappa, observed agreement, a bootstrap CI and per-class (one vs rest) kappa on all
chats together, also when the label files of an earlier round are not at hand.
The same is done for each annotator against the generator's label
(confusion_file_rows). Hook agreement cannot be rebuilt chat by chat, so it is
pooled as an n-weighted mean of the rounds.

Usage (from the repo root):
    python src/evaluation/combine_kappa.py \
        --rounds results/metrics/label_check_batch1_kappa.json results/metrics/label_check_v1_kappa.json \
        --out results/metrics/label_check_150_kappa.json
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src.evaluation.annotation_agreement import (  # noqa: E402
    LABELS, bootstrap_ci, kappa, matrix, per_class)


def pairs_from_matrix(m: dict) -> tuple[list[str], list[str]]:
    """{row_label: {col_label: count}} -> two label lists (rows, cols)."""
    ya, yb = [], []
    for r in LABELS:
        for c in LABELS:
            n = int(m.get(r, {}).get(c, 0))
            ya += [r] * n
            yb += [c] * n
    return ya, yb


def pooled_hook(entries: list[dict]) -> dict:
    """n-weighted mean of hook agreement dicts from annotation_agreement.hook_agreement."""
    entries = [e for e in entries if e and e.get("n")]
    n = sum(e["n"] for e in entries)
    if not n:
        return {"n": 0}
    out = {"n": n}
    for k, nd in (("exact", 3), ("within_1", 3), ("mean_abs_diff", 2)):
        out[k] = round(sum(e[k] * e["n"] for e in entries) / n, nd)
    return out


def agreement(ya: list[str], yb: list[str]) -> dict:
    res = kappa(ya, yb)
    res["ci95_bootstrap"] = bootstrap_ci(ya, yb)
    return res


def combine(rounds: list[dict], names: list[str]) -> dict:
    who = rounds[0]["annotators"]
    for r, name in zip(rounds, names):
        if r["annotators"] != who:
            raise SystemExit(f"{name}: annotators {r['annotators']} differ from {who} (same order needed)")
        if r["inter_annotator"]["disagreement_matrix"]["rows"] != who["a"]:
            raise SystemExit(f"{name}: matrix rows are not annotator a")
    a, b = who["a"], who["b"]

    ya, yb, parts = [], [], {}
    for r, name in zip(rounds, names):
        ra, rb = pairs_from_matrix(r["inter_annotator"]["disagreement_matrix"]["overall"])
        if len(ra) != r["n_chats"]:
            raise SystemExit(f"{name}: matrix has {len(ra)} chats, n_chats says {r['n_chats']}")
        ya += ra
        yb += rb
        parts[name] = {"dataset": r["dataset"], "n": r["n_chats"],
                       "kappa": r["inter_annotator"]["overall"]["kappa"],
                       "observed_agreement": r["inter_annotator"]["overall"]["observed_agreement"]}

    report = {
        "date": date.today().isoformat(),
        "annotators": who,
        "rounds": parts,
        "n_chats": len(ya),
        "method": "label pairs rebuilt from each round's disagreement matrix and pooled; "
                  "hook agreement = n-weighted mean of the rounds",
        "inter_annotator": {
            "overall": agreement(ya, yb),
            "per_class_one_vs_rest": per_class(ya, yb),
            "disagreement_matrix": {"rows": a, "cols": b, "overall": matrix(ya, yb)},
        },
        "hook_msg_between_annotators_same_class": pooled_hook(
            [r.get("hook_msg", {}).get("between_annotators_same_class") for r in rounds]),
    }

    vs_file = {}
    if all("confusion_file_rows" in r.get("vs_file_label", {}).get(a, {}) for r in rounds):
        for name in (a, b):
            yf, yn = [], []
            for r in rounds:
                f, x = pairs_from_matrix(r["vs_file_label"][name]["confusion_file_rows"])
                yf += f
                yn += x
            entry = agreement(yf, yn)
            entry["per_class_one_vs_rest"] = per_class(yf, yn)
            entry["confusion_file_rows"] = matrix(yf, yn)
            entry["hook_msg"] = pooled_hook([r["vs_file_label"][name].get("hook_msg") for r in rounds])
            vs_file[name] = entry
    report["vs_file_label"] = vs_file or {"note": "a round has no file labels"}
    return report


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rounds", nargs="+", required=True, help="metrics JSON files of annotation_agreement.py")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    rounds = [json.loads(Path(p).read_text(encoding="utf-8")) for p in args.rounds]
    names = [Path(p).stem for p in args.rounds]
    report = combine(rounds, names)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    o = report["inter_annotator"]["overall"]
    print(f"{report['n_chats']} chats: kappa {o['kappa']} (observed {o['observed_agreement']}, CI95 {o['ci95_bootstrap']})")
    for c, v in report["inter_annotator"]["per_class_one_vs_rest"].items():
        print(f"  {c}: kappa {v.get('kappa')}")
    for name, v in report["vs_file_label"].items():
        if isinstance(v, dict) and "kappa" in v:
            print(f"  {name} vs generator label: kappa {v['kappa']} (observed {v['observed_agreement']})")
    print(f"saved: {out}")


if __name__ == "__main__":
    main()
