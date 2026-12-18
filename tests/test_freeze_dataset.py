"""Freezing a dataset version from several judged batches. Run: python -m pytest"""

import json

import pytest

from src.data.freeze_dataset import freeze


def write(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")


def test_freeze_joins_batches_and_counts(tmp_path):
    write(tmp_path / "c42.jsonl", [{"config_id": "s42_00001"}])
    write(tmp_path / "c44.jsonl", [{"config_id": "s44_00001", "length_band": "short"},
                                   {"config_id": "s44_00002", "length_band": "long"}])
    write(tmp_path / "data/processed/b1_judged.jsonl", [{"config_id": "s42_00001", "label": "legit"}])
    write(tmp_path / "data/processed/b2_judged.jsonl", [{"config_id": "s44_00001", "label": "phishing"},
                                                        {"config_id": "s44_00002", "label": "legit"}])
    m = freeze("vt", ["b1:v8:c42.jsonl", "b2:v9:c44.jsonl"], root=tmp_path)
    assert m["n_chats"] == 3 and m["per_class"]["legit"] == 2
    assert m["per_prompt_version"] == {"v8": 1, "v9": 2}
    assert m["per_length_band"] == {"6-20 (one range)": 1, "long": 1, "short": 1}
    assert (tmp_path / "data/processed/vt/chats.jsonl").read_text(encoding="utf-8").count("\n") == 3
    assert (tmp_path / "results/experiment_logs/datasets/manifest_vt.json").exists()


def test_freeze_rejects_a_chat_in_two_batches(tmp_path):
    write(tmp_path / "c.jsonl", [{"config_id": "s44_00001"}])
    write(tmp_path / "data/processed/a_judged.jsonl", [{"config_id": "s44_00001", "label": "legit"}])
    write(tmp_path / "data/processed/b_judged.jsonl", [{"config_id": "s44_00001", "label": "legit"}])
    with pytest.raises(SystemExit):
        freeze("vt", ["a:v9:c.jsonl", "b:v9:c.jsonl"], root=tmp_path)
