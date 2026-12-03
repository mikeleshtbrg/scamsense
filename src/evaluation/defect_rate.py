"""Share of defective chats among chats kept by the LLM judge, from a blind double reading.

Step 1 (after both annotators are done):
    python src/evaluation/defect_rate.py
  - per annotator: defective count, rate and 95% Wilson interval, mean realism
  - agreement on defect yes/no (observed and Cohen's kappa)
  - "either" (one of the two said yes) and "both" rates: the range the true rate is in
  - config check, possible only now that the labels are open: chats where both
    annotators agree on a label that differs from the generator's label, or where
    both give the generator's label but neither gives its hook message
  - writes defects_to_settle.csv: every chat flagged by someone, with an empty
    final_defect column to fill together (yes / no) by the labeling guide.

Step 2 (after filling final_defect):
    python src/evaluation/defect_rate.py --settled
  - final rate with a 95% Wilson interval, per class and by reason, against the
    target (fewer than 10% defective chats after the judge).

Usage (from the repo root), defaults match make_label_check_sample.py.
"""

from __future__ import annotations

import argparse
import json
import math
from collections import Counter
from datetime import date
from pathlib import Path

import pandas as pd

DIR = "data/processed/label_check_batch1"
TARGET = 0.10


def wilson(k: int, n: int, z: float = 1.96) -> list[float]:
    if n == 0:
        return [0.0, 0.0]
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(max(0.0, c - h), 3), round(min(1.0, c + h), 3)]


def kappa_binary(a: list[bool], b: list[bool]) -> float | None:
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return None if pe == 1 else round((po - pe) / (1 - pe), 3)


def clean(v):
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return None
    s = str(v).strip()
    return s or None


def load(path: Path, key: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    df = pd.read_excel(path, sheet_name="labels", dtype=object).merge(key, on="blind_id", how="left")
    problems, rows = [], []
    for _, r in df.iterrows():
        bid = r["blind_id"]
        defect = (clean(r.get("defect")) or "").lower()
        realism = clean(r.get("realism"))
        reason = clean(r.get("defect_reason"))
        if defect not in ("yes", "no"):
            problems.append(f"{path.name} {bid}: defect must be yes or no")
        if realism is None:
            problems.append(f"{path.name} {bid}: realism is empty")
        if defect == "yes" and not reason:
            problems.append(f"{path.name} {bid}: defect = yes without defect_reason")
        hook = clean(r.get("hook_msg"))
        rows.append({
            "id": r["id"], "blind_id": bid, "label": clean(r.get("label")),
            "hook": int(float(hook)) if hook else None,
            "realism": int(float(realism)) if realism else None,
            "defect": defect == "yes", "reason": reason or "",
            "dnote": clean(r.get("defect_note")) or "",
        })
    return pd.DataFrame(rows), problems


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--a", default=f"{DIR}/labels_mikele.xlsx")
    ap.add_argument("--b", default=f"{DIR}/labels_vered.xlsx")
    ap.add_argument("--key", default=f"{DIR}/key.csv")
    ap.add_argument("--input", default=f"{DIR}/sample.jsonl")
    ap.add_argument("--settle", default=f"{DIR}/defects_to_settle.csv")
    ap.add_argument("--out", default="results/metrics/defect_rate_batch1.json")
    ap.add_argument("--settled", action="store_true", help="read final_defect from the settle file")
    args = ap.parse_args()

    name_a = Path(args.a).stem.replace("labels_", "")
    name_b = Path(args.b).stem.replace("labels_", "")
    key = pd.read_csv(args.key, dtype=str)
    A, pa = load(Path(args.a), key)
    B, pb = load(Path(args.b), key)
    if pa + pb:
        print("Fix these first:")
        for p in pa + pb:
            print("  -", p)
        raise SystemExit(1)

    src = pd.DataFrame([json.loads(l) for l in Path(args.input).open(encoding="utf-8") if l.strip()])
    src = src[["id", "label", "hook_msg", "game"]].rename(columns={"label": "file_label", "hook_msg": "file_hook"})
    df = (A.add_suffix("_a").rename(columns={"id_a": "id"})
          .merge(B.add_suffix("_b").rename(columns={"id_b": "id"}), on="id").merge(src, on="id"))
    n = len(df)

    same = df["label_a"] == df["label_b"]
    df["cfg_label"] = same & (df["label_a"] != df["file_label"])
    both_file = (df["label_a"] == df["file_label"]) & (df["label_b"] == df["file_label"]) & (df["file_label"] != "legit")
    df["cfg_hook"] = both_file & (df["hook_a"] != df["file_hook"]) & (df["hook_b"] != df["file_hook"])
    df["flag"] = df["defect_a"] | df["defect_b"] | df["cfg_label"] | df["cfg_hook"]

    report = {"dataset": args.input, "date": date.today().isoformat(), "n_chats": n,
              "target": f"fewer than {int(TARGET * 100)}% defective after the judge"}
    for tag, name in (("a", name_a), ("b", name_b)):
        k = int(df[f"defect_{tag}"].sum())
        report[name] = {"defective": k, "rate": round(k / n, 3), "ci95": wilson(k, n),
                        "mean_realism": round(float(df[f"realism_{tag}"].mean()), 2),
                        "reasons": dict(Counter(df.loc[df[f"defect_{tag}"], f"reason_{tag}"]))}
    either = int((df["defect_a"] | df["defect_b"]).sum())
    both = int((df["defect_a"] & df["defect_b"]).sum())
    report["defect_agreement"] = {
        "observed": round(float((df["defect_a"] == df["defect_b"]).mean()), 3),
        "kappa": kappa_binary(df["defect_a"].tolist(), df["defect_b"].tolist()),
        "either": {"k": either, "rate": round(either / n, 3), "ci95": wilson(either, n)},
        "both": {"k": both, "rate": round(both / n, 3), "ci95": wilson(both, n)},
    }
    report["config_check"] = {
        "label_differs": df.loc[df["cfg_label"], "id"].tolist(),
        "hook_differs": df.loc[df["cfg_hook"], "id"].tolist(),
    }

    settle = Path(args.settle)
    if not args.settled:
        cols = ["id", "file_label", "file_hook", "game",
                "label_a", "hook_a", "realism_a", "defect_a", "reason_a", "dnote_a",
                "label_b", "hook_b", "realism_b", "defect_b", "reason_b", "dnote_b",
                "cfg_label", "cfg_hook"]
        out = df.loc[df["flag"], cols].rename(columns=lambda c: c.replace("_a", f"_{name_a}").replace("_b", f"_{name_b}"))
        out["final_defect"] = ""
        out["final_reason"] = ""
        if settle.exists():
            raise SystemExit(f"{settle} exists; delete or rename it to rebuild, or run with --settled.")
        out.to_csv(settle, index=False, encoding="utf-8-sig")
        print(f"{len(out)} flagged chats -> {settle}: fill final_defect (yes/no) and final_reason together, "
              f"then run again with --settled")
    else:
        s = pd.read_csv(settle, dtype=str).fillna("")
        bad = s[~s["final_defect"].str.lower().isin(["yes", "no"])]
        if len(bad):
            raise SystemExit(f"final_defect is empty or not yes/no for: {bad['id'].tolist()}")
        final_ids = set(s.loc[s["final_defect"].str.lower() == "yes", "id"])
        df["final"] = df["id"].isin(final_ids)
        k = len(final_ids)
        ci = wilson(k, n)
        per_class = {}
        for lab, g in df.groupby("file_label"):
            kk = int(g["final"].sum())
            per_class[lab] = {"k": kk, "n": int(len(g)), "rate": round(kk / len(g), 3)}
        reasons = Counter(s.loc[s["final_defect"].str.lower() == "yes", "final_reason"].replace("", "not given"))
        report["final"] = {
            "defective": k, "rate": round(k / n, 3), "ci95": ci,
            "meets_target": "yes" if ci[1] < TARGET else ("no" if ci[0] >= TARGET else "point estimate only: interval crosses the target"),
            "point_below_target": k / n < TARGET,
            "per_class": per_class, "reasons": dict(reasons),
        }

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
