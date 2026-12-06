"""Toy example for the shared evaluation: every number below is worked out by hand."""

import json

import pandas as pd
import pytest

from src.evaluation.evaluate import evaluate, evaluate_all, per_chat_table, save_metrics


def rows(chat_id, y_true, hook, preds, source="synthetic"):
    return [
        {"chat_id": chat_id, "k": k, "y_true": y_true, "y_pred": p, "hook_msg": hook, "source": source}
        for k, p in enumerate(preds, start=1)
    ]


@pytest.fixture
def toy():
    data = (
        rows("A", "phishing", 3, ["legit", "legit", "phishing", "phishing", "phishing"])          # stable from k=3 -> 0
        + rows("B", "fake_payment", 4, ["legit", "fake_payment", "fake_payment", "legit", "fake_payment"])  # k=5 -> +1
        + rows("C", "fake_middleman", 2, ["fake_payment", "fake_payment", "fake_middleman"])     # exact +1, any_scam -1
        + rows("D", "impersonation", 2, ["legit", "impersonation", "legit"], source="real")      # missed
        + rows("E", "legit", None, ["legit", "phishing", "legit"], source="real")                # false alarm
        + rows("F", "legit", None, ["legit", "legit", "legit"])
    )
    return pd.DataFrame(data)


def test_alert_time(toy):
    t = per_chat_table(toy).set_index("chat_id")
    assert t.loc["A", "alert_exact"] == 0
    assert t.loc["B", "alert_exact"] == 1
    assert t.loc["C", "alert_exact"] == 1
    assert t.loc["C", "alert_any_scam"] == -1
    assert pd.isna(t.loc["D", "alert_exact"])

    a = evaluate(toy)["alert_time"]
    assert a["exact"]["detected"] == 3 and a["exact"]["n_chats"] == 4
    assert a["exact"]["median"] == 1
    assert a["exact"]["mean"] == pytest.approx(2 / 3)
    assert a["exact"]["share_at_or_before_hook"] == pytest.approx(1 / 3)
    assert a["any_scam"]["median"] == 0
    assert a["exact_per_class"]["impersonation"]["detected"] == 0


def test_false_alarms(toy):
    fa = evaluate(toy)["false_alarms"]
    assert fa["n_legit_chats"] == 2
    assert fa["chat_rate"] == 0.5
    assert fa["prefix_rate"] == pytest.approx(1 / 6)


def test_f1(toy):
    chat = evaluate(toy)["chat_level"]
    # last prefixes: A,B,C right; D says legit (is impersonation); E,F legit right
    assert chat["per_class_f1"]["legit"] == pytest.approx(0.8)
    assert chat["per_class_f1"]["impersonation"] == 0
    assert chat["macro_f1"] == pytest.approx(0.76)
    assert evaluate(toy)["prefix_level"]["n"] == len(toy)


def test_by_source(toy):
    out = evaluate_all(toy)
    assert set(out) == {"all", "real", "synthetic"}
    real = out["real"]
    assert real["false_alarms"]["chat_rate"] == 1.0
    # real = D (impersonation, last pred legit) + E (legit, last pred legit)
    assert real["chat_level"]["classes_in_macro"] == ["legit", "impersonation"]
    assert real["chat_level"]["per_class_f1"]["phishing"] is None
    assert real["chat_level"]["macro_f1"] == pytest.approx((2 / 3 + 0) / 2)


def test_bad_input(toy):
    with pytest.raises(ValueError):
        evaluate(toy.assign(y_pred="scam"))
    with pytest.raises(ValueError):
        evaluate(pd.concat([toy, toy.head(1)]))
    bad = toy.copy()
    bad.loc[bad["chat_id"] == "F", "hook_msg"] = 2
    with pytest.raises(ValueError):
        evaluate(bad)


def test_missing_prefix(toy):
    """A chat with a missing prefix row (here k = 2 of chat A) is refused."""
    gap = toy[~((toy["chat_id"] == "A") & (toy["k"] == 2))]
    with pytest.raises(ValueError, match="missing prediction rows"):
        evaluate(gap)
    first_missing = toy[~((toy["chat_id"] == "F") & (toy["k"] == 1))]
    with pytest.raises(ValueError, match="missing prediction rows"):
        evaluate(first_missing)


def test_save(toy, tmp_path):
    path = save_metrics(toy, "toy", tmp_path, {"model": "toy"})
    saved = json.loads(path.read_text(encoding="utf-8"))
    assert saved["config"] == {"model": "toy"}
    assert saved["metrics"]["all"]["chat_level"]["macro_f1"] == pytest.approx(0.76)
    assert (tmp_path / "toy_per_chat.csv").exists()
