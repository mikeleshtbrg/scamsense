"""The generator comparison cuts both sides to the same size in every split and class."""
from collections import Counter

from src.data.split import group_key
from src.evaluation.generator_gate import match


def _cfg(cid, label, game):
    return {"config_id": cid, "label": label, "game": game, "tactic": None if label == "legit" else "urgent",
            "impersonated": None, "legit_subtype": "plain" if label == "legit" else None}


def test_match_same_counts_per_split_and_class():
    a_cfg = {f"a{i}": _cfg(f"a{i}", lab, g) for i, (lab, g) in enumerate(
        [("legit", "cs2")] * 6 + [("phishing", "cs2")] * 5 + [("legit", "tf2")] * 4)}
    b_cfg = {f"b{i}": _cfg(f"b{i}", lab, g) for i, (lab, g) in enumerate(
        [("legit", "cs2")] * 2 + [("phishing", "cs2")] * 7 + [("legit", "tf2")] * 1)}
    mapping = {group_key(a_cfg["a0"]): "train", group_key(a_cfg["a6"]): "train",
               group_key(a_cfg["a11"]): "val"}
    a = [{"config_id": k, "label": v["label"]} for k, v in a_cfg.items()]
    b = [{"config_id": k, "label": v["label"]} for k, v in b_cfg.items()]
    out_a, out_b, _ = match(a, b, a_cfg, b_cfg, mapping, seed=1)

    def cells(rows, cfg):
        return Counter((mapping[group_key(cfg[r["config_id"]])], r["label"]) for r in rows)

    assert cells(out_a, a_cfg) == cells(out_b, b_cfg) == Counter(
        {("train", "legit"): 2, ("train", "phishing"): 5, ("val", "legit"): 1})
    # file order is kept and nothing is invented
    assert [r["config_id"] for r in out_a] == sorted((r["config_id"] for r in out_a), key=lambda x: int(x[1:]))


def test_match_skips_early_ids():
    cfg = {"a0": _cfg("a0", "legit", "cs2"), "a1": _cfg("a1", "legit", "cs2")}
    mapping = {group_key(cfg["a0"]): "train"}
    rows = [{"config_id": "a0", "label": "legit"}, {"config_id": "a1", "label": "legit"}]
    out_a, out_b, _ = match(rows, rows, cfg, cfg, mapping, skip={"a0"})
    assert [r["config_id"] for r in out_a] == [r["config_id"] for r in out_b] == ["a1"]
