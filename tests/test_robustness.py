"""Numbers of the robustness table on a toy real test set (worked out by hand)."""

import pandas as pd

from src.evaluation.robustness import summarize


def rows(chat_id, y_true, hook, preds, source):
    return [{"chat_id": chat_id, "k": k, "y_true": y_true, "y_pred": p, "hook_msg": hook, "source": source}
            for k, p in enumerate(preds, start=1)]


def toy():
    d = pd.DataFrame(
        rows("r1", "phishing", 2, ["legit", "phishing", "phishing"], "real")              # right type, alert 0
        + rows("r2", "impersonation", 1, ["legit", "fake_payment"], "real")              # warned, wrong type
        + rows("r3", "fake_middleman", 1, ["legit", "legit"], "real")                    # missed
        + rows("o1", "legit", None, ["legit", "phishing", "legit"], "synthetic_other")   # false alarm
        + rows("o2", "legit", None, ["legit", "legit"], "synthetic_other"))
    d["hook_msg"] = d["hook_msg"].astype("Int64")
    return d


def test_real_column_and_other_false_alarms():
    s = summarize(toy(), "real_test")
    assert (s["warned"], s["right"], s["n_scam"]) == (2, 1, 3)
    assert s["alert_median"] == 0.0
    assert s["classes"] == 3 and abs(s["f1"] - 1 / 3) < 1e-9          # phishing 1, impersonation 0, fake_middleman 0
    assert (s["other_fa_n"], s["n_other"]) == (1, 2)
    assert s["n_real_legit"] == 0 and "real_fa_n" not in s


def test_synthetic_set():
    d = toy().assign(source="synthetic")
    s = summarize(d, "val")
    assert (s["fa_n"], s["n_legit"], s["warned"], s["n_scam"]) == (1, 2, 2, 3)
