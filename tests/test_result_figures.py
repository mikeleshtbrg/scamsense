"""The numbers in the result figures are the ones of the final run write-up (results/experiment_logs/final/)."""

import numpy as np
import pytest

from src.evaluation import plot_result_figures as f


@pytest.mark.parametrize("run, dev, final, test", [
    ("llama_zs_v2", (11, 21), (3, 15), (221, 509)),
    ("llama_fs2_v2", (14, 21), (9, 15), (435, 509)),
])
def test_llama_right_type(run, dev, final, test):
    assert [f.found(run, w) for w in ("dev", "final", "test")] == [dev, final, test]


def test_deberta_right_type():
    mean = {w: np.mean([f.found(f.RUN.format(s), w)[0] for s in f.SEEDS]) for w in ("dev", "final", "test")}
    assert {w: round(v, 1) for w, v in mean.items()} == {"dev": 14.3, "final": 5.3, "test": 506.7}


def test_confusion_final():
    cm = f.confusion("final").round(1)
    assert cm.loc["fake_middleman"].tolist() == [2.7, 2.7, 0, 0, 5.7]
    assert cm.loc["phishing"].sum() == 0            # no such chats: drawn as text, not as 0%
    assert round(f.confusion("dev").to_numpy().sum()) == 39


def test_false_alarms():
    cut = f.longest_legit("dev")
    dev, final = f.false_alarms("dev", cut), f.false_alarms("final", cut)
    assert (dev["any"], dev["last"], dev["n"]) == ([3, 5, 3], [3, 1, 3], 18)
    assert (final["any"], final["first"], final["last"], final["n"]) == ([6, 6, 5], [4, 2, 3], [4, 3, 3], 6)


def test_alert_time():
    assert [s.median() for s in f.alert_times("dev")] == [0, 0, 0]
    assert [s.median() for s in f.alert_times("final")] == [25, 30, 20]


def test_runs_of():
    assert f.runs_of(["a", "a", "b", "a"]) == [(1, 2, "a"), (3, 3, "b"), (4, 4, "a")]
