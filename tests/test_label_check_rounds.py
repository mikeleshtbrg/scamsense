"""Sampling per length band and pooling of label-check rounds."""

import random

from sklearn.metrics import cohen_kappa_score

from src.data.make_label_check_sample import LABELS as SAMPLE_LABELS, parse_bands, pick
from src.evaluation.annotation_agreement import LABELS, matrix
from src.evaluation.combine_kappa import combine, pairs_from_matrix, pooled_hook


def _round(ya, yb, dataset):
    return {"dataset": dataset, "n_chats": len(ya), "annotators": {"a": "x", "b": "y"},
            "inter_annotator": {"overall": {"kappa": None, "observed_agreement": None},
                                "disagreement_matrix": {"rows": "x", "cols": "y", "overall": matrix(ya, yb)}},
            "hook_msg": {"between_annotators_same_class": {"n": len(ya), "exact": 1.0, "within_1": 1.0,
                                                           "mean_abs_diff": 0.0}},
            "vs_file_label": {"note": "none"}}


def test_pairs_from_matrix_round_trip():
    rng = random.Random(0)
    ya = [rng.choice(LABELS) for _ in range(40)]
    yb = [y if rng.random() < 0.8 else rng.choice(LABELS) for y in ya]
    ra, rb = pairs_from_matrix(matrix(ya, yb))
    assert sorted(zip(ra, rb)) == sorted(zip(ya, yb))


def test_combine_equals_kappa_on_all_chats():
    rng = random.Random(1)
    ya1 = [rng.choice(LABELS) for _ in range(70)]
    yb1 = list(ya1)
    ya2 = [rng.choice(LABELS) for _ in range(80)]
    yb2 = [y if rng.random() < 0.85 else rng.choice(LABELS) for y in ya2]
    rep = combine([_round(ya1, yb1, "r1"), _round(ya2, yb2, "r2")], ["r1", "r2"])
    want = cohen_kappa_score(ya1 + ya2, yb1 + yb2, labels=LABELS)
    assert rep["n_chats"] == 150
    assert abs(rep["inter_annotator"]["overall"]["kappa"] - round(want, 3)) < 1e-9


def test_pooled_hook_is_weighted():
    out = pooled_hook([{"n": 10, "exact": 1.0, "within_1": 1.0, "mean_abs_diff": 0.0},
                       {"n": 30, "exact": 0.5, "within_1": 0.9, "mean_abs_diff": 1.0}])
    assert out == {"n": 40, "exact": 0.625, "within_1": 0.925, "mean_abs_diff": 0.75}


def test_pick_per_band_and_skip():
    configs, chats = {}, []
    for i, (label, band) in enumerate((l, b) for l in SAMPLE_LABELS for b in ("short", "long") for _ in range(5)):
        cid = f"s44_{i:05d}"
        configs[cid] = {"length_band": band}
        chats.append({"config_id": cid, "label": label})
    skip = {"s44_00000"}
    got = pick(chats, configs, 0, parse_bands(["short:3", "long:2"]), skip, random.Random(3))
    assert len(got) == 25
    assert "s44_00000" not in {c["config_id"] for c in got}
    for label in SAMPLE_LABELS:
        mine = [configs[c["config_id"]]["length_band"] for c in got if c["label"] == label]
        assert mine.count("short") == 3 and mine.count("long") == 2
