"""Code checks on generated chats. Run: python -m pytest"""

import json

from src.data.trade_chat import build_chat, text_problems

CFG = {"label": "legit", "length": 4, "scam_word": False, "image": "none",
       "events": [], "hook_msg": None}
MSGS = ["<USER_1>: hey", "<USER_WARN>: yo", "<USER_1>: 5 keys?", "<USER_WARN>: ok"]


def with_image(i: int, sender: str) -> list[str]:
    msgs = list(MSGS)
    msgs[i] = f"{sender}: [image] my inventory"
    return msgs


def test_no_image_passes():
    assert text_problems(MSGS, CFG) == []


def test_image_when_none_is_rejected():
    assert any("image=none" in p for p in text_problems(with_image(1, "<USER_WARN>"), CFG))


def test_image_from_the_right_side_passes():
    assert text_problems(with_image(1, "<USER_WARN>"), {**CFG, "image": "warn"}) == []
    assert text_problems(with_image(2, "<USER_1>"), {**CFG, "image": "partner_fake"}) == []


def test_missing_or_wrong_side_image_is_rejected():
    assert text_problems(MSGS, {**CFG, "image": "warn"})
    assert text_problems(with_image(2, "<USER_1>"), {**CFG, "image": "warn"})


def test_masks_from_real_chats_are_rejected():
    msgs = list(MSGS)
    msgs[2] = "<USER_1>: my name is <REDACTED>, check <LINK_CHECK>"
    assert any("unknown placeholders" in p for p in text_problems(msgs, CFG))


def test_build_chat_accepts_valid_output():
    chat, reasons = build_chat(json.dumps({"messages": MSGS}), CFG)
    assert chat is not None and reasons == []
