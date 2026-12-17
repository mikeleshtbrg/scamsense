"""Prompt for a config whose hook is message 1. Run: python -m pytest"""

from src.data.generate import (HOOK_AT_FIRST_MSG, OPENER_AT_FIRST_MSG, build_prompt,
                               load_prompt_file)

CFG = {"label": "phishing", "legit_subtype": None, "impersonated": None, "game": "cs2",
       "tactic": "friendly", "victim_reaction": "trusting", "item_value": "mid",
       "style": "casual", "length": 1, "hook_msg": 1, "scam_word": False, "image": "none",
       "pretext": "vote", "account_story": None, "opener": "warn_writes_first", "events": []}


def test_hook_at_message_one_prompt():
    template, tables = load_prompt_file()
    prompt = build_prompt(CFG, template, tables)
    assert HOOK_AT_FIRST_MSG in prompt and OPENER_AT_FIRST_MSG in prompt
    assert "Messages 1 to 0" not in prompt
    assert tables["OPENER"]["warn_writes_first"] not in prompt


def test_later_hook_keeps_the_opener():
    template, tables = load_prompt_file()
    prompt = build_prompt({**CFG, "length": 8, "hook_msg": 4}, template, tables)
    assert HOOK_AT_FIRST_MSG not in prompt
    assert tables["OPENER"]["warn_writes_first"] in prompt
