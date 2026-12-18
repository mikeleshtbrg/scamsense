"""Leakage checks for the train/val/test split.

Part 1 runs on toy data and always runs.
Part 2 runs on the real split files in data/processed/splits/ and is skipped
when they are missing (they are not in git): run src.data.split first.
"""
import json
from collections import defaultdict
from pathlib import Path

import pytest

from src.data.split import (EARLY_LOG, GROUP_MAP, OUT_DIR, SPLITS, assign_groups, load_configs,
                            early_ids, fewshot_ids, group_key, load_jsonl, make_prefixes)

NEAR_DUP = 0.8   # TF-IDF cosine between two chats in different splits


# ---------- part 1: toy data ----------

def cfg(i, label="phishing", game="cs2", tactic="urgent", **kw):
    return {"config_id": f"c{i}", "label": label, "game": game, "tactic": tactic,
            "impersonated": kw.get("impersonated"), "legit_subtype": kw.get("legit_subtype")}


def test_group_key_extra_parts():
    assert group_key(cfg(1)) == "phishing|cs2|urgent"
    assert group_key(cfg(2, "impersonation", impersonated="staff")) == "impersonation|cs2|urgent|staff"
    assert group_key(cfg(3, "legit", tactic=None, legit_subtype="normal_trade")) == "legit|cs2|None|normal_trade"


def test_assign_groups_ratios_and_forced():
    games = ["g%d" % i for i in range(20)]
    configs = [cfg(i * 10 + j, game=g) for i, g in enumerate(games) for j in range(10)]
    m = assign_groups(configs, forced_train={"c0"}, seed=1)
    assert m["phishing|g0|urgent"] == "train"
    share = {s: sum(v == s for v in m.values()) / len(m) for s in SPLITS}
    assert 0.6 <= share["train"] <= 0.8 and share["val"] >= 0.1 and share["test"] >= 0.1


def test_prefixes_count_messages_not_events():
    chat = {"chat_id": "x", "label": "fake_middleman", "hook_msg": 2, "split": "test", "group": "g",
            "messages": ["<USER_1>: hi", "<USER_1>: add my mm", "<USER_WARN>: ok"],
            "events": [{"after_msg": 0, "type": "friend_request", "attrs": {"sender": "partner", "account_age": "new"}},
                       {"after_msg": 2, "type": "friend_request", "attrs": {"sender": "other", "account_age": "new"}}]}
    rows = make_prefixes(chat)
    assert [r["k"] for r in rows] == [1, 2, 3]
    assert rows[0]["text"].startswith("[EVENT]") and rows[0]["text"].count("\n") == 1
    assert rows[1]["text"].endswith("account_age=new") and rows[2]["text"].endswith("<USER_WARN>: ok")
    assert [r["pre_hook"] for r in rows] == [True, False, False]


def test_truncation_keeps_last_lines():
    class Tok:                                   # 1 token per word
        def __call__(self, text, add_special_tokens=False):
            return {"input_ids": text.split()}
    chat = {"chat_id": "x", "label": "legit", "hook_msg": None, "split": "train", "group": "g",
            "messages": [f"<USER_1>: {'w ' * 5}{i}" for i in range(10)], "events": []}
    last = make_prefixes(chat, max_tokens=20, tokenizer=Tok())[-1]
    assert last["truncated"] and last["n_tokens"] <= 18
    assert last["text"].endswith("9") and "w 0" not in last["text"]


# ---------- part 2: the real split files ----------

def _load():
    out = Path(OUT_DIR)
    if not all((out / f"{s}_chats.jsonl").exists() for s in SPLITS):
        pytest.skip("no split files: run python -m src.data.split first")
    chats = {s: load_jsonl(out / f"{s}_chats.jsonl") for s in SPLITS}
    prefixes = {s: load_jsonl(out / f"{s}_prefixes.jsonl") for s in SPLITS}
    return chats, prefixes


@pytest.fixture(scope="module")
def data():
    return _load()


def test_no_group_in_two_splits(data):
    chats, _ = data
    where = defaultdict(set)
    for s in SPLITS:
        for c in chats[s]:
            where[c["group"]].add(s)
    assert not [g for g, ss in where.items() if len(ss) > 1]


def test_no_chat_in_two_splits(data):
    chats, _ = data
    seen = {}
    for s in SPLITS:
        for c in chats[s]:
            assert c["chat_id"] not in seen, f"{c['chat_id']} in {seen[c['chat_id']]} and {s}"
            seen[c["chat_id"]] = s


def test_split_matches_saved_mapping(data):
    chats, _ = data
    mapping = json.loads(Path(GROUP_MAP).read_text(encoding="utf-8"))["groups"]
    for s in SPLITS:
        for c in chats[s]:
            assert mapping[c["group"]] == s


def test_fewshot_and_early_configs_not_in_val_test(data):
    chats, _ = data
    fs = fewshot_ids()
    early = early_ids(EARLY_LOG) | fs
    mapping = json.loads(Path(GROUP_MAP).read_text(encoding="utf-8"))["groups"]
    configs = {c["config_id"]: c for c in load_jsonl("configs/sampled/configs_seed42_n6000.jsonl")}
    for cid in fs:                                       # their whole group stays in train
        assert mapping[group_key(configs[cid])] == "train", cid
    for s in ("val", "test"):
        bad = [c["chat_id"] for c in chats[s] if c["chat_id"] in early]
        assert not bad, f"{s} has few-shot / pilot configs: {bad[:5]}"


def test_no_near_duplicates_across_splits(data):
    from sklearn.feature_extraction.text import TfidfVectorizer
    chats, _ = data
    text = lambda c: "\n".join(m.split(":", 1)[-1].strip() for m in c["messages"]).lower()
    exact = defaultdict(set)
    for s in SPLITS:
        for c in chats[s]:
            exact[text(c)].add(s)
    assert not [t for t, ss in exact.items() if len(ss) > 1], "identical chat text in two splits"
    vec = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)
    vec.fit([text(c) for s in SPLITS for c in chats[s]])
    X = {s: vec.transform([text(c) for c in chats[s]]) for s in SPLITS}
    for a, b in (("train", "val"), ("train", "test"), ("val", "test")):
        sim = (X[a] @ X[b].T).max()
        assert sim < NEAR_DUP, f"{a}/{b}: a pair with cosine {sim:.3f}"


def test_prefix_rows_for_evaluation(data):
    chats, prefixes = data
    need = {"chat_id", "k", "y_true", "hook_msg", "source", "text"}
    for s in SPLITS:
        n_msgs = {c["chat_id"]: len(c["messages"]) for c in chats[s]}
        ks = defaultdict(list)
        for p in prefixes[s]:
            assert need <= p.keys()
            assert p["split"] == s
            assert (p["y_true"] == "legit") == (p["hook_msg"] is None)
            ks[p["chat_id"]].append(p["k"])
        if s in ("val", "test"):                         # every prefix kept, for alert time
            for cid, n in n_msgs.items():
                assert sorted(ks[cid]) == list(range(1, n + 1)), cid


def test_real_test_kept_apart(data):
    from sklearn.feature_extraction.text import TfidfVectorizer
    path = Path(OUT_DIR) / "real_test_chats.jsonl"
    if not path.exists():
        pytest.skip("no real test set file")
    chats, _ = data
    real = load_jsonl(path)
    synth_ids = {c["chat_id"] for s in SPLITS for c in chats[s]}
    assert not synth_ids & {c["chat_id"] for c in real}
    text = lambda c: "\n".join(m.split(":", 1)[-1].strip() for m in c["messages"]).lower()
    vec = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)
    vec.fit([text(c) for c in real + chats["train"]])
    sim = (vec.transform([text(c) for c in real]) @ vec.transform([text(c) for c in chats["train"]]).T).max()
    assert sim < NEAR_DUP, f"real test / train: a pair with cosine {sim:.3f}"
    pref = load_jsonl(Path(OUT_DIR) / "real_test_prefixes.jsonl")
    ks = defaultdict(list)
    for p in pref:
        ks[p["chat_id"]].append(p["k"])
    for c in real:
        assert sorted(ks[c["chat_id"]]) == list(range(1, len(c["messages"]) + 1)), c["chat_id"]


def test_prefixes_have_a_neutral_link():
    """The link type stays in the chat (oracle) but the prefixes show one <LINK>."""
    chat = {"chat_id": "x", "label": "phishing", "hook_msg": 1, "split": "test", "group": "g",
            "messages": ["<USER_1>: vote for my team <LINK_LOOKALIKE>", "<USER_WARN>: ok <LINK_OFFICIAL>"],
            "events": []}
    rows = make_prefixes(chat)
    assert rows[-1]["text"] == "<USER_1>: vote for my team <LINK>\n<USER_WARN>: ok <LINK>"
    assert chat["messages"][0].endswith("<LINK_LOOKALIKE>")
    typed = make_prefixes(chat, neutral_link=False)
    assert "<LINK_LOOKALIKE>" in typed[-1]["text"]


def test_load_configs_joins_files_and_rejects_duplicates(tmp_path):
    a, b = tmp_path / "a.jsonl", tmp_path / "b.jsonl"
    a.write_text('{"config_id": "s42_00001"}\n', encoding="utf-8")
    b.write_text('{"config_id": "s44_00001"}\n', encoding="utf-8")
    assert [c["config_id"] for c in load_configs([str(a), str(b)])] == ["s42_00001", "s44_00001"]
    with pytest.raises(SystemExit):
        load_configs([str(a), str(a)])
