"""Events ablation helpers: [EVENT] removal in training and the trade-offer / length detection in the table."""

import json

import pandas as pd
import pytest

from src.evaluation.events_ablation_table import band, chat_info


def _write(tmp_path, rows):
    p = tmp_path / "val_prefixes.jsonl"
    p.write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")
    return str(tmp_path)


def test_chat_info_offer_and_length(tmp_path):
    rows = [
        {"chat_id": "a", "k": 1, "text": "<USER_1>: hi", "y_true": "legit", "source": "synthetic"},
        {"chat_id": "a", "k": 2, "text": "<USER_1>: hi\n[EVENT] trade_offer sender=partner value=low\n<USER_WARN>: ok",
         "y_true": "legit", "source": "synthetic"},
        {"chat_id": "b", "k": 1, "text": "[EVENT] trade_offer_changed old_value=low new_value=high\n<USER_1>: x",
         "y_true": "fake_payment", "source": "synthetic"},
    ]
    info = chat_info(_write(tmp_path, rows), "val")
    assert bool(info.loc["a", "has_offer"]) and bool(info.loc["a", "has_event"])
    assert not bool(info.loc["b", "has_offer"]) and bool(info.loc["b", "has_event"])   # _changed is not an offer
    assert info.loc["a", "n_messages"] == 2


def test_bands():
    assert band(1) == band(5) == "short 1-5"
    assert band(6) == band(20) == "normal 6-20"
    assert band(21) == band(40) == "long 21+"


def test_strip_events_keeps_rows():
    pytest.importorskip("torch")
    pytest.importorskip("transformers")
    from src.training.train_deberta import strip_events
    df = pd.DataFrame({"chat_id": ["a", "a"], "k": [1, 2],
                       "text": ["[EVENT] friend_request sender=partner account_age=new\n<USER_1>: hi",
                                "<USER_1>: hi\n<USER_WARN>: yo"]})
    out, changed = strip_events(df)
    assert changed == 1
    assert out["text"].tolist() == ["<USER_1>: hi", "<USER_1>: hi\n<USER_WARN>: yo"]
    assert out[["chat_id", "k"]].equals(df[["chat_id", "k"]])
