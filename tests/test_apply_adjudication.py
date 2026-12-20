"""End-to-end check of a blind labeling round on toy chats:
make_blind_annotation -> fill both files -> annotation_agreement -> adjudicate -> apply_adjudication.

Also covers a source file whose new chats have no labels yet (left empty so both
annotators stay blind): annotation_agreement must still run.
"""
import csv
import json
import subprocess
import sys
from pathlib import Path

import pandas as pd
import pytest

openpyxl = pytest.importorskip("openpyxl")
pytest.importorskip("sklearn")

ROOT = Path(__file__).resolve().parents[1]
TRUTH = {
    "n1": ("legit", None, None),
    "n2": ("phishing", 2, None),
    "n3": ("impersonation", 1, "staff"),
    "n4": ("legit", None, None),
    "n5": ("fake_middleman", 3, None),
}


def run(script, *args):
    res = subprocess.run([sys.executable, str(ROOT / script), *map(str, args)],
                         cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    assert res.returncode == 0, res.stdout + res.stderr
    return res.stdout


def fill(path: Path, key: dict, vered: bool):
    wb = openpyxl.load_workbook(path)
    ws = wb["labels"]
    head = [c.value for c in ws[1]]
    for row in ws.iter_rows(min_row=2):
        cells = dict(zip(head, row))
        label, hook, imp = TRUTH[key[cells["blind_id"].value]]
        if vered and label == "impersonation":
            label, imp = "phishing", None          # one label disagreement
        if vered and label == "fake_middleman":
            hook = 4                               # one hook disagreement
        cells["label"].value, cells["hook_msg"].value, cells["impersonated"].value = label, hook, imp
    wb.save(path)


@pytest.mark.parametrize("with_file_labels", [True, False])
def test_round(tmp_path, with_file_labels):
    src = tmp_path / "new.jsonl"
    with src.open("w", encoding="utf-8") as f:
        for i, (cid, (label, hook, imp)) in enumerate(TRUTH.items()):
            chat = "\n".join(f"<USER_{1 + j % 2}>: message {j}" for j in range(5))
            rec = {"id": cid, "source": "real" if i % 2 else "synthetic_other", "platform": "steam",
                   "label": label if with_file_labels else None, "legit_subtype": None,
                   "impersonated": imp if with_file_labels else None,
                   "hook_msg": hook if with_file_labels else None, "notes": "", "chat": chat}
            f.write(json.dumps(rec) + "\n")
    out = tmp_path / "ann"
    run("src/data/make_blind_annotation.py", "--input", src, "--out-dir", out, "--annotators", "mikele", "vered")
    key = {r["blind_id"]: r["id"] for r in csv.DictReader((out / "key.csv").open(encoding="utf-8"))}
    fill(out / "labels_mikele.xlsx", key, vered=False)
    fill(out / "labels_vered.xlsx", key, vered=True)

    common = ["--a", out / "labels_mikele.xlsx", "--b", out / "labels_vered.xlsx", "--key", out / "key.csv",
              "--input", src]
    assert "complete and valid" in run("src/evaluation/annotation_agreement.py", *common, "--check-only")
    dis = tmp_path / "dis.csv"
    run("src/evaluation/annotation_agreement.py", *common, "--out", tmp_path / "k.json",
        "--disagreements", dis, "--blind-a", "x", "--blind-b", "y")
    report = json.loads((tmp_path / "k.json").read_text(encoding="utf-8"))
    assert report["n_chats"] == 5
    assert ("note" in report["vs_file_label"]) == (not with_file_labels)

    adj = pd.read_csv(dis, dtype=object, encoding="utf-8-sig")
    assert sorted(adj["id"]) == ["n3", "n5"]
    for cid in adj["id"]:
        label, hook, imp = TRUTH[cid]
        i = adj.index[adj["id"] == cid][0]
        adj.loc[i, ["final_label", "final_hook_msg", "final_impersonated"]] = [label, hook, imp]
    adj.to_csv(tmp_path / "adj.csv", index=False, encoding="utf-8-sig")

    base = tmp_path / "base.jsonl"
    base.write_text(json.dumps({"id": "old1", "label": "legit", "chat": "x"}) + "\n", encoding="utf-8")
    run("src/data/apply_adjudication.py", "--input", src, "--a", out / "labels_mikele.xlsx",
        "--b", out / "labels_vered.xlsx", "--key", out / "key.csv", "--adjudication", tmp_path / "adj.csv",
        "--out", tmp_path / "final.jsonl", "--base", base, "--merged-out", tmp_path / "merged.jsonl")
    final = {json.loads(l)["id"]: json.loads(l) for l in (tmp_path / "final.jsonl").open(encoding="utf-8")}
    for cid, (label, hook, imp) in TRUTH.items():
        assert (final[cid]["label"], final[cid]["hook_msg"], final[cid]["impersonated"]) == (label, hook, imp)
    merged = [json.loads(l)["id"] for l in (tmp_path / "merged.jsonl").open(encoding="utf-8")]
    assert merged == ["old1", *TRUTH]


def test_missing_final_label_stops(tmp_path):
    src = tmp_path / "new.jsonl"
    src.write_text(json.dumps({"id": "n1", "source": "real", "label": None, "hook_msg": None,
                               "impersonated": None, "chat": "<USER_1>: hi\n<USER_2>: hey"}) + "\n",
                   encoding="utf-8")
    out = tmp_path / "ann"
    run("src/data/make_blind_annotation.py", "--input", src, "--out-dir", out, "--annotators", "a", "b")
    adj = tmp_path / "adj.csv"
    adj.write_text("id,final_label,final_hook_msg,final_impersonated\nn1,,,\n", encoding="utf-8")
    res = subprocess.run([sys.executable, str(ROOT / "src/data/apply_adjudication.py"), "--input", str(src),
                          "--a", str(out / "labels_a.xlsx"), "--b", str(out / "labels_b.xlsx"),
                          "--key", str(out / "key.csv"), "--adjudication", str(adj),
                          "--out", str(tmp_path / "final.jsonl")],
                         cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    assert res.returncode == 1 and "final_label" in res.stdout
