"""Agreement between two annotators on a blind-labeled chat set.

Reads the two filled label files made by src/data/make_blind_annotation.py,
maps them back to the original ids with key.csv, and reports:
  - Cohen's kappa between the annotators: overall, per source, per class (one vs rest)
  - the disagreement matrix (rows = annotator A, columns = annotator B)
  - agreement of each annotator with the label in the source file (skipped when
    the source file has no labels yet, e.g. new chats left unlabeled on purpose
    so that both annotators stay blind)
  - hook_msg agreement (exact and within +-1) and impersonated (person/staff) agreement
  - which annotator was blind to what (kappa is optimistic if someone was not)
  - with --by FIELD ...: the same kappa, agreement with the file label and hook
    agreement per value of extra fields of the source records (e.g. length_band,
    batch), to see where the labels or hooks of a generator go wrong

Writes the metrics JSON and a disagreements CSV to settle together afterwards.

Usage (from the repo root):
    python src/evaluation/annotation_agreement.py \
        --a data/raw/real/annotation/labels_mikele.xlsx \
        --b data/raw/real/annotation/labels_vered.xlsx \
        --blind-a "..." --blind-b "..."
"""

from __future__ import annotations

import argparse
import json
import math
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import cohen_kappa_score

LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]


def _clean(v):
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return None
    s = str(v).strip()
    return s or None


def load_labels(path: Path, key: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    df = pd.read_excel(path, sheet_name="labels", dtype=object)
    df = df.merge(key, on="blind_id", how="left")
    problems = []
    if df["id"].isna().any():
        problems.append(f"{path.name}: blind ids not in key.csv: {df.loc[df['id'].isna(), 'blind_id'].tolist()}")
    out = []
    for _, r in df.iterrows():
        label = _clean(r["label"])
        hook = _clean(r["hook_msg"])
        imp = _clean(r["impersonated"])
        n = int(r["n_msgs"])
        bid = r["blind_id"]
        if label not in LABELS:
            problems.append(f"{path.name} {bid}: label '{label}' is empty or not one of the 5 classes")
        if hook is not None:
            try:
                hook = int(float(hook))
            except ValueError:
                problems.append(f"{path.name} {bid}: hook_msg '{hook}' is not a number")
                hook = None
        if label and label != "legit":
            if hook is None:
                problems.append(f"{path.name} {bid}: {label} without hook_msg")
            elif not 1 <= hook <= n:
                problems.append(f"{path.name} {bid}: hook_msg {hook} outside 1..{n}")
        if label == "legit" and hook is not None:
            problems.append(f"{path.name} {bid}: legit with hook_msg {hook} (leave it empty)")
        if label == "impersonation" and imp not in ("person", "staff"):
            problems.append(f"{path.name} {bid}: impersonation needs impersonated = person or staff")
        out.append({
            "id": r["id"], "blind_id": bid, "label": label, "hook_msg": hook,
            "impersonated": imp if label == "impersonation" else None,
            "needs_check": (_clean(r["needs_check"]) or "").lower() == "yes",
            "note": _clean(r["note"]) or "",
        })
    return pd.DataFrame(out), problems


def kappa(y1, y2) -> dict:
    """Cohen's kappa plus observed agreement. kappa is None when it is undefined
    (for example when both annotators used a single class on this subset)."""
    y1, y2 = list(y1), list(y2)
    n = len(y1)
    po = float(np.mean([a == b for a, b in zip(y1, y2)])) if n else None
    k = None
    if n and len(set(y1) | set(y2)) > 1:
        val = cohen_kappa_score(y1, y2, labels=LABELS)
        k = None if math.isnan(val) else round(float(val), 3)
    note = None
    if k is None and n:
        note = "kappa undefined: only one class used on this subset; see observed_agreement"
    return {"n": n, "kappa": k, "observed_agreement": None if po is None else round(po, 3), "note": note}


def bootstrap_ci(y1, y2, n_boot=2000, seed=0) -> list | None:
    y1, y2 = np.array(y1), np.array(y2)
    rng = np.random.default_rng(seed)
    vals = []
    for _ in range(n_boot):
        idx = rng.integers(0, len(y1), len(y1))
        a, b = y1[idx], y2[idx]
        if len(set(a) | set(b)) < 2:
            continue
        v = cohen_kappa_score(a, b, labels=LABELS)
        if not math.isnan(v):
            vals.append(v)
    if len(vals) < 100:
        return None
    return [round(float(np.percentile(vals, 2.5)), 3), round(float(np.percentile(vals, 97.5)), 3)]


def per_class(y1, y2) -> dict:
    res = {}
    for c in LABELS:
        a = [int(x == c) for x in y1]
        b = [int(x == c) for x in y2]
        if sum(a) + sum(b) == 0:
            res[c] = {"kappa": None, "note": "class not used by either side"}
            continue
        k = cohen_kappa_score(a, b) if len(set(a) | set(b)) > 1 else float("nan")
        res[c] = {"kappa": None if math.isnan(k) else round(float(k), 3),
                  "count_a": sum(a), "count_b": sum(b)}
    return res


def matrix(y1, y2) -> dict:
    m = pd.crosstab(pd.Categorical(y1, LABELS), pd.Categorical(y2, LABELS), dropna=False)
    return {str(r): {str(c): int(m.loc[r, c]) for c in LABELS} for r in LABELS}


def hook_agreement(h1, h2) -> dict:
    pairs = [(a, b) for a, b in zip(h1, h2) if a is not None and b is not None and not pd.isna(a) and not pd.isna(b)]
    if not pairs:
        return {"n": 0}
    d = [abs(int(a) - int(b)) for a, b in pairs]
    return {"n": len(pairs),
            "exact": round(float(np.mean([x == 0 for x in d])), 3),
            "within_1": round(float(np.mean([x <= 1 for x in d])), 3),
            "mean_abs_diff": round(float(np.mean(d)), 2)}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--a", required=True, help="filled label file of annotator A (.xlsx)")
    ap.add_argument("--b", required=True, help="filled label file of annotator B (.xlsx)")
    ap.add_argument("--name-a", default=None)
    ap.add_argument("--name-b", default=None)
    ap.add_argument("--key", default="data/raw/real/annotation/key.csv")
    ap.add_argument("--input", default="data/samples/real_test/real_test_v2.jsonl")
    ap.add_argument("--out", default="results/metrics/real_kappa.json")
    ap.add_argument("--disagreements", default="data/raw/real/annotation/disagreements.csv")
    ap.add_argument("--blind-a", default="", help="what annotator A already knew before labeling")
    ap.add_argument("--blind-b", default="", help="what annotator B already knew before labeling")
    ap.add_argument("--check-only", action="store_true", help="only validate the two files")
    ap.add_argument("--by", nargs="*", default=[],
                    help="extra fields of the source records to report per value, e.g. length_band batch")
    args = ap.parse_args()

    name_a = args.name_a or Path(args.a).stem.replace("labels_", "")
    name_b = args.name_b or Path(args.b).stem.replace("labels_", "")
    key = pd.read_csv(args.key, dtype=str)
    A, pa = load_labels(Path(args.a), key)
    B, pb = load_labels(Path(args.b), key)
    problems = pa + pb
    if problems:
        print("Fix these first:")
        for p in problems:
            print("  -", p)
        raise SystemExit(1)
    if args.check_only:
        print("Both files are complete and valid.")
        return

    src = pd.DataFrame([json.loads(l) for l in Path(args.input).open(encoding="utf-8") if l.strip()])
    missing = [f for f in args.by if f not in src.columns]
    if missing:
        raise SystemExit(f"--by fields not in {args.input}: {missing}")
    src = src[["id", "source", "label", "hook_msg", "impersonated", *args.by]].rename(
        columns={"label": "file_label", "hook_msg": "file_hook", "impersonated": "file_imp"})
    df = (A.add_suffix("_a").rename(columns={"id_a": "id"})
          .merge(B.add_suffix("_b").rename(columns={"id_b": "id"}), on="id")
          .merge(src, on="id"))
    if len(df) != len(src):
        raise SystemExit(f"Matched {len(df)} chats, source has {len(src)}.")

    report = {
        "dataset": args.input,
        "date": date.today().isoformat(),
        "annotators": {"a": name_a, "b": name_b},
        "n_chats": int(len(df)),
        "n_per_source": {k: int(v) for k, v in df["source"].value_counts().items()},
        "blindness": {
            name_a: args.blind_a or "not stated",
            name_b: args.blind_b or "not stated",
            "setup": "blind files: chat text only, new ids, different order per annotator; "
                     "no label, hook_msg, source, legit_subtype, impersonated or notes shown",
            "caveat": "if an annotator built the set or transcribed chats, kappa and agreement "
                      "with the file label are optimistic",
        },
    }

    ya, yb = df["label_a"].tolist(), df["label_b"].tolist()
    overall = kappa(ya, yb)
    overall["ci95_bootstrap"] = bootstrap_ci(ya, yb)
    report["inter_annotator"] = {
        "overall": overall,
        "per_source": {s: kappa(g["label_a"], g["label_b"]) for s, g in df.groupby("source")},
        "per_class_one_vs_rest": per_class(ya, yb),
        "disagreement_matrix": {"rows": name_a, "cols": name_b, "overall": matrix(ya, yb),
                                "per_source": {s: matrix(g["label_a"], g["label_b"]) for s, g in df.groupby("source")}},
    }

    pi = df[df[["label_a", "label_b"]].apply(set, axis=1) == {"phishing", "impersonation"}]
    staff = df[(df["label_a"] == "impersonation") & (df["impersonated_a"] == "staff")
               | (df["label_b"] == "impersonation") & (df["impersonated_b"] == "staff")]
    report["phishing_vs_impersonation"] = {
        "n_disagreements": int(len(pi)),
        "n_with_staff_claim": int(len(pi[pi.index.isin(staff.index)])),
        "ids": pi["id"].tolist(),
    }

    both_imp = df[(df["label_a"] == "impersonation") & (df["label_b"] == "impersonation")]
    report["impersonated_agreement"] = {
        "n_both_impersonation": int(len(both_imp)),
        "same": int((both_imp["impersonated_a"] == both_imp["impersonated_b"]).sum()),
    }

    both_scam = df[(df["label_a"] != "legit") & (df["label_b"] != "legit")]
    same_scam = both_scam[both_scam["label_a"] == both_scam["label_b"]]
    report["hook_msg"] = {
        "between_annotators_both_scam": hook_agreement(both_scam["hook_msg_a"], both_scam["hook_msg_b"]),
        "between_annotators_same_class": hook_agreement(same_scam["hook_msg_a"], same_scam["hook_msg_b"]),
    }

    has_file_labels = bool(df["file_label"].notna().all())
    vs_file = {}
    for tag, name in (("a", name_a), ("b", name_b)) if has_file_labels else ():
        y = df[f"label_{tag}"]
        entry = {"overall": kappa(df["file_label"], y),
                 "per_source": {s: kappa(g["file_label"], g[f"label_{tag}"]) for s, g in df.groupby("source")},
                 "confusion_file_rows": matrix(df["file_label"], y)}
        scam = df[(df["file_label"] != "legit") & (y != "legit")]
        entry["hook_msg"] = hook_agreement(scam["file_hook"], scam[f"hook_msg_{tag}"])
        entry["needs_check"] = int(df[f"needs_check_{tag}"].sum())
        vs_file[name] = entry
    report["vs_file_label"] = vs_file if has_file_labels else {
        "note": "source file has no labels for these chats (left empty until after blind labeling)"}

    if has_file_labels:
        both_differ = df[(df["label_a"] == df["label_b"]) & (df["label_a"] != df["file_label"])]
        report["both_agree_but_differ_from_file"] = both_differ[["id", "file_label", "label_a"]].rename(
            columns={"label_a": "both"}).to_dict("records")

    if args.by:
        report["per_field"] = {}
        for field in args.by:
            groups = {}
            for val, g in df.groupby(field):
                entry = {"between_annotators": kappa(g["label_a"], g["label_b"])}
                if has_file_labels:
                    for tag, name in (("a", name_a), ("b", name_b)):
                        y = g[f"label_{tag}"]
                        scam = g[(g["file_label"] != "legit") & (y != "legit")]
                        entry[f"vs_file_{name}"] = kappa(g["file_label"], y)
                        entry[f"hook_vs_file_{name}"] = hook_agreement(scam["file_hook"], scam[f"hook_msg_{tag}"])
                groups[str(val)] = entry
            report["per_field"][field] = groups

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    hook_diff = (df["label_a"] == df["label_b"]) & (df["label_a"] != "legit") & \
                ((df["hook_msg_a"].astype("Int64") - df["hook_msg_b"].astype("Int64")).abs() > 0)
    imp_diff = (df["label_a"] == "impersonation") & (df["label_b"] == "impersonation") & \
               (df["impersonated_a"] != df["impersonated_b"])
    rows = df[(df["label_a"] != df["label_b"]) | hook_diff | imp_diff
              | df["needs_check_a"] | df["needs_check_b"]
              | (has_file_labels & ((df["label_a"] != df["file_label"]) | (df["label_b"] != df["file_label"])))].copy()
    rows["reason"] = np.select(
        [rows["label_a"] != rows["label_b"], hook_diff[rows.index], imp_diff[rows.index],
         rows["needs_check_a"] | rows["needs_check_b"]],
        ["label", "hook_msg", "impersonated", "needs_check"], default="differs_from_file")
    cols = ["id", "blind_id_a", "source", "reason", "label_a", "label_b", "file_label",
            "hook_msg_a", "hook_msg_b", "file_hook", "impersonated_a", "impersonated_b", "file_imp",
            "needs_check_a", "needs_check_b", "note_a", "note_b"]
    rows = rows[cols].rename(columns={"blind_id_a": "blind_id"})
    for c in ["final_label", "final_hook_msg", "final_impersonated", "guide_rule", "comment"]:
        rows[c] = ""
    Path(args.disagreements).parent.mkdir(parents=True, exist_ok=True)
    rows.to_csv(args.disagreements, index=False, encoding="utf-8-sig")

    print(f"kappa overall: {overall['kappa']} (observed {overall['observed_agreement']}, CI95 {overall['ci95_bootstrap']})")
    for s, v in report["inter_annotator"]["per_source"].items():
        print(f"  {s}: kappa {v['kappa']} observed {v['observed_agreement']} (n={v['n']})")
    for field, groups in report.get("per_field", {}).items():
        for val, e in groups.items():
            ia = e["between_annotators"]
            print(f"  {field}={val}: kappa {ia['kappa']} observed {ia['observed_agreement']} (n={ia['n']})")
    print(f"phishing vs impersonation disagreements: {len(pi)}")
    print(f"rows to settle: {len(rows)} -> {args.disagreements}")
    print(f"saved: {out}")


if __name__ == "__main__":
    main()
