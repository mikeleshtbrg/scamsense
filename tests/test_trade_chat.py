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


def test_raw_links_are_rejected():
    for link in ["paypal.me/username", "https://steamcommunity.com/id/x", "www.site.gg", "backpack.tf"]:
        msgs = list(MSGS)
        msgs[2] = f"<USER_1>: check {link}"
        assert any("raw link" in p for p in text_problems(msgs, CFG)), link


def test_normal_text_is_not_a_raw_link():
    msgs = list(MSGS)
    msgs[2] = "<USER_1>: ok. ty.. 5 keys? gg wp"
    assert text_problems(msgs, CFG) == []


def test_length_one_off_passes_two_off_fails():
    assert text_problems(MSGS[:3], CFG) == []          # 3 for 4
    assert text_problems(MSGS + ["<USER_1>: ok"], CFG) == []  # 5 for 4
    assert any("length" in p for p in text_problems(MSGS[:2], CFG))


def test_one_message_chat_has_one_speaker():
    """A one-message chat (the scammer's request alone) is fine; from two messages
    on, both sides must speak."""
    cfg = {**CFG, "length": 1}
    assert text_problems(["<USER_1>: 5 keys for ur knife?"], cfg) == []
    assert any("missing speakers" in p
               for p in text_problems(["<USER_1>: hi", "<USER_1>: 5 keys?"], {**CFG, "length": 2}))
