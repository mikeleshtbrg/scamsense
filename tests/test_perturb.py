"""Perturbations for the robustness checks: deterministic, never touch tags, placeholders or (except noev) events."""

import json

import pytest

from src.evaluation.perturb import VARIANTS, perturb_text, write_variant

CHAT = ("[EVENT] friend_request sender=partner account_age=new\n"
        "<USER_1>: hey you are going to love this deal, please check <LINK> [image]\n"
        "<USER_WARN>: thanks but are you a scammer? i dont want to get scammed\n"
        "[EVENT] trade_offer sender=partner value=high")


def lines(t):
    return t.split("\n")


@pytest.mark.parametrize("variant", VARIANTS)
def test_deterministic_and_tags_kept(variant):
    a, b = perturb_text(CHAT, variant, "c1"), perturb_text(CHAT, variant, "c1")
    assert a == b
    for token in ("<USER_1>:", "<USER_WARN>:", "<LINK>", "[image]"):
        assert token in a


def test_noev_only_drops_event_lines():
    out = perturb_text(CHAT, "noev", "c1")
    assert "[EVENT]" not in out
    assert lines(out) == lines(CHAT)[1:3]


@pytest.mark.parametrize("variant", ["typo10", "typo20", "slang", "noscam"])
def test_events_untouched(variant):
    out = lines(perturb_text(CHAT, variant, "c1"))
    assert out[0] == lines(CHAT)[0] and out[-1] == lines(CHAT)[-1]


def test_same_message_same_typos_in_every_prefix():
    msgs = lines(CHAT)[:3]
    p2, p3 = "\n".join(msgs[:2]), "\n".join(msgs)
    t2, t3 = perturb_text(p2, "typo20", "c1"), perturb_text(p3, "typo20", "c1")
    assert lines(t3)[:2] == lines(t2)


def test_typo_rate_roughly_right():
    text = "\n".join(f"<USER_1>: {'please send the items to my account right now ' * 5}" + str(i) for i in range(40))
    out = perturb_text(text, "typo20", "c9")
    words = [w for l in lines(text) for w in l.split()[1:]]
    new = [w for l in lines(out) for w in l.split()[1:]]
    changed = sum(a != b for a, b in zip(words, new)) / len(words)
    assert 0.10 < changed < 0.30


def test_slang_and_noscam():
    s = perturb_text(CHAT, "slang", "c1")
    assert "u r gonna" in s and "pls" in s and "thx" in s and "dont" in s
    n = perturb_text(CHAT, "noscam", "c1")
    assert "scam" not in n.lower()
    assert "<USER_WARN>: thanks but are you a ? i dont want to get" in n


def test_write_variant(tmp_path):
    rows = [{"chat_id": "c1", "k": k, "text": "\n".join(lines(CHAT)[:k + 1]), "y_true": "phishing", "hook_msg": 1,
             "source": "synthetic"} for k in (1, 2)]
    st = write_variant(rows, "noev", "val", tmp_path)
    out = [json.loads(l) for l in open(tmp_path / "noev" / "val_prefixes.jsonl", encoding="utf-8")]
    assert [r["k"] for r in out] == [1, 2] and all("[EVENT]" not in r["text"] for r in out)
    assert st["prefixes_changed"] == 2 and st["chats_changed"] == 1 and st["word_change_rate_last_prefix"] == 0.0
    assert st["event_lines_removed_last_prefix"] == 1
