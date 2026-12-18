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


def test_short_chats_may_have_one_speaker():
    """A chat of 1-2 messages may have one speaker (only the scammer writes, as in
    real chats); from three messages on, both sides must speak."""
    assert text_problems(["<USER_1>: 5 keys for ur knife?"], {**CFG, "length": 1}) == []
    assert text_problems(["<USER_1>: hey bro", "<USER_1>: vote for my team <LINK_LOOKALIKE>"],
                         {**CFG, "length": 2}) == []
    assert any("missing speakers" in p
               for p in text_problems(["<USER_1>: hi", "<USER_1>: u there", "<USER_1>: 5 keys?"],
                                      {**CFG, "length": 3}))


def test_long_chats_get_a_relative_tolerance():
    """From 21 messages on, +-20% (30 asked -> 24..36); shorter chats keep +-1."""
    msgs = [MSGS[i % 4] for i in range(40)]
    cfg = {**CFG, "length": 30}
    assert not any("length" in p for p in text_problems(msgs[:36], cfg))
    assert not any("length" in p for p in text_problems(msgs[:24], cfg))
    assert any("length" in p for p in text_problems(msgs[:37], cfg))
    assert any("length" in p for p in text_problems(msgs[:23], cfg))
    assert any("length" in p for p in text_problems(msgs[:22], {**CFG, "length": 20}))


def test_extra_output_keys_are_ignored():
    """Only 'messages' is used; notes or counts the model adds do not reject the chat."""
    for extra in ({"note": "After message 17: trade"}, {"count": 34}, {"error": None}):
        chat, problems = build_chat(json.dumps({"messages": MSGS, **extra}), CFG)
        assert chat is not None and problems == [], extra
    chat, problems = build_chat(json.dumps({"note": "no messages"}), CFG)
    assert chat is None and "bad output" in problems[0]


def test_star_mask_is_rejected():
    msgs = list(MSGS)
    msgs[2] = "<USER_1>: add me, my steam is ***"
    assert any("'***'" in p for p in text_problems(msgs, CFG))


def test_hook_message_must_be_written_by_the_other_side():
    cfg = {**CFG, "label": "phishing", "hook_msg": 3}
    msgs = ["<USER_1>: hey", "<USER_WARN>: yo", "<USER_1>: vote for my team <LINK_LOOKALIKE>",
            "<USER_WARN>: ok"]
    assert not any("hook message" in p for p in text_problems(msgs, cfg))
    assert any("hook message" in p for p in text_problems(msgs, {**cfg, "hook_msg": 4}))
    assert not any("hook message" in p for p in text_problems(msgs, CFG))   # legit: no hook

