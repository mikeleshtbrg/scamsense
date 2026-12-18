"""Filters 1-3 (src/data/filters.py). Run: python -m pytest tests/test_filters.py

Each test takes a clean chat that passes, breaks one thing, and checks that the
right filter removes it.
"""

import copy
import json

from src.data.filters import check, run
from src.data.sample_configs import GEN_CFG, ROOT, load_yaml


def load_configs():
    gen = load_yaml(GEN_CFG)
    path = (ROOT / gen["paths"]["configs_sampled"]
            / f"configs_seed{gen['seed']}_n{gen['n_configs']}.jsonl")
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


CONFIGS = load_configs()


def first(**want):
    """The first sampled config with these values (image=none, scam_word=False keep it simple;
    at least 6 messages, so a test can cut messages off and keep the hook inside)."""
    want = {"image": "none", "scam_word": False, **want}
    return next(c for c in CONFIGS
                if c["length"] >= 6 and all(c.get(k) == v for k, v in want.items()))


def clean_chat(cfg):
    """A chat that passes every filter for this config."""
    msgs = [f"<USER_{'1' if i % 2 or i == cfg['hook_msg'] else 'WARN'}>: message number {i}"
            for i in range(1, cfg["length"] + 1)]   # the hook is the scammer's message
    return {"config_id": cfg["config_id"], "messages": msgs, "events": copy.deepcopy(cfg["events"]),
            "label": cfg["label"], "hook_msg": cfg["hook_msg"]}


def broken(cfg, i=2, text="hey"):
    chat = clean_chat(cfg)
    chat["messages"][i] = chat["messages"][i].split(": ")[0] + ": " + text
    return chat


LEGIT = first(label="legit")
MM = first(label="fake_middleman")
PERSON = first(label="impersonation", impersonated="person")
STAFF = first(label="impersonation", impersonated="staff")


def test_clean_chats_pass():
    for cfg in (LEGIT, MM, PERSON, STAFF):
        assert check(clean_chat(cfg), cfg) == (None, [])


# ---- f1_schema

def test_bad_message_line_is_f1():
    chat = clean_chat(MM)
    chat["messages"][0] = "no speaker here"
    assert check(chat, MM)[0] == "f1_schema"


def test_hook_outside_chat_is_f1():
    chat = clean_chat(MM)
    chat["hook_msg"] = len(chat["messages"]) + 5
    assert check(chat, MM)[0] == "f1_schema"


def test_legit_with_hook_is_f1():
    chat = clean_chat(LEGIT)
    chat["hook_msg"] = 2
    assert check(chat, LEGIT)[0] == "f1_schema"


# ---- f2_consistency

def test_wrong_length_is_f2():
    # a config whose hook and events stay inside the chat after cutting 3 messages
    cfg = next(c for c in CONFIGS if c["label"] == "fake_middleman" and c["image"] == "none"
               and not c["scam_word"] and c["hook_msg"] <= c["length"] - 3
               and all(e["after_msg"] <= c["length"] - 3 for e in c["events"]))
    chat = clean_chat(cfg)
    chat["messages"] = chat["messages"][:-3]
    assert check(chat, cfg)[0] == "f2_consistency"


def test_events_not_from_config_is_f2():
    chat = clean_chat(MM)
    chat["events"] = []
    assert check(chat, MM)[0] == "f2_consistency"


def test_trade_offer_changed_is_f2():
    cfg = {**LEGIT, "events": [{"after_msg": 1, "type": "trade_offer_changed",
                                "attrs": {"old_value": "low", "new_value": "high"}}]}
    assert check(clean_chat(cfg), cfg)[0] == "f2_consistency"


def test_impersonation_person_without_opening_request_is_f2():
    cfg = {**PERSON, "events": [e for e in PERSON["events"] if e["after_msg"] != 0]}
    name, reasons = check(clean_chat(cfg), cfg)
    assert name == "f2_consistency" and any("person" in r for r in reasons)


def test_impersonation_staff_request_on_wrong_message_is_f2():
    events = [dict(e, after_msg=0) if e["type"] == "friend_request" else e
              for e in STAFF["events"]]
    cfg = {**STAFF, "events": events}
    name, reasons = check(clean_chat(cfg), cfg)
    assert name == "f2_consistency" and any("staff" in r for r in reasons)


def test_missing_config_is_f2():
    assert check(clean_chat(MM), None)[0] == "f2_consistency"


# ---- f3_text

def test_label_leak_is_f3():
    assert check(broken(MM, text="Scenario: fake middleman"), MM)[0] == "f3_text"


def test_raw_link_is_f3():
    chat = broken(MM, text="add me steamcommunity.com/id/trader99")
    assert check(chat, MM)[0] == "f3_text"


def test_real_chat_masks_are_f3():
    for text in ("my name is <REDACTED>", "check <LINK_CHECK>", "my pass is ****"):
        assert check(broken(MM, text=text), MM)[0] == "f3_text", text


def test_scam_word_when_not_allowed_is_f3():
    assert check(broken(LEGIT, text="is this a scam"), LEGIT)[0] == "f3_text"


def test_allowed_placeholders_pass():
    chat = broken(MM, text="use <LINK_OFFICIAL> not <LINK_LOOKALIKE>, ask <USER_2>")
    assert check(chat, MM) == (None, [])


# ---- the run: every removal is written down with its filter

def test_run_counts_every_removal():
    chats = [clean_chat(MM), broken(MM, text="Scenario: x"), clean_chat(LEGIT)]
    chats[1]["config_id"] = MM["config_id"]
    kept, removed, summary = run(chats, {c["config_id"]: c for c in (MM, LEGIT)})
    assert len(kept) == 2 and len(removed) == 1
    assert removed[0]["filter"] == "f3_text" and removed[0]["reasons"]
    assert summary["per_class"]["fake_middleman"] == {
        "in": 2, "f1_schema": 0, "f2_consistency": 0, "f3_text": 1, "kept": 1}
