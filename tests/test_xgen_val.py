"""Cross-generator validation set: plan, prompt and parsing. Run: python -m pytest"""

from collections import Counter

from src.data.build_xgen_val import check, parse_text, platform_of
from src.data.xgen_generate import MODELS, build_prompt, load_blocks, plan

RAW = """Here are the chats:

### chat 1 - CS2
<USER_1>: vote for my team pls <LINK_LOOKALIKE>
HOOK: 1

**### chat 2 - Roblox**
<USER_1>: hey its me from the clan, new acc
<USER_WARN>: oh hi
<USER_1>: can u send the code from ur email real quick
HOOK: 3
WHO: person

### chat 3 - Rust
USER_1: bare speaker line is fixed
user_warn: lower case too
<USER_1> no colon
<USER_WARN>: 
<USER_1>: selling ak <LINK_FAKE>
this line is narration
"""


def test_plan_matches_target_mix():
    calls = plan()
    assert len(calls) == 45 and len({c["call_id"] for c in calls}) == 45
    base = calls[:40]                                                         # the planned mix
    per_cls = Counter(c["cls"] for c in base)
    assert per_cls["legit_regular"] == 8 and per_cls["legit_hard"] == 8      # 40% legit, half hard
    assert all(per_cls[s] == 6 for s in ["fake_middleman", "fake_payment", "phishing", "impersonation"])
    assert sum(c["short"] for c in base) == 12                                # about a third
    for m in MODELS:
        mine = [c for c in base if c["model"] == m]
        assert len(mine) == 10 and len({c["cls"] for c in mine}) == 6
    assert all(c["cls"] == "fake_payment" for c in calls[40:])                # extra calls
    assert len({c["seed"] for c in calls}) == 45
    assert all(len(set(c["games"])) == 5 for c in calls)


def test_prompt_is_filled():
    blocks = load_blocks()
    for c in plan():
        p = build_prompt(c, blocks)
        assert "{" not in p and "Write 5 different chat logs" in p
        assert ("HOOK:" in p) == (not c["cls"].startswith("legit"))
        assert ("WHO:" in p) == (c["cls"] == "impersonation")
        assert ("1 to 5 messages" in p) == c["short"]
        assert ("no fake links" in p) == c["cls"].startswith("legit")


def test_parse_and_check():
    chats = parse_text(RAW)
    assert [c["chat_no"] for c in chats] == [1, 2, 3]
    assert chats[0]["hook"] == 1 and len(chats[0]["messages"]) == 1
    assert chats[1]["who"] == "person" and chats[1]["hook"] == 3
    assert chats[2]["messages"][:3] == ["<USER_1>: bare speaker line is fixed",
                                        "<USER_WARN>: lower case too", "<USER_1>: no colon"]
    check(chats[0], "phishing")
    assert chats[0]["problems"] == []
    check(chats[2], "phishing")
    probs = " ".join(chats[2]["problems"])
    assert "bad line" in probs and "<LINK_FAKE>" in probs and "no HOOK" in probs


def test_label_rules():
    legit = {"messages": ["<USER_1>: sold sry"], "hook": 1, "who": None, "problems": []}
    check(legit, "legit")
    assert "legit chat with a HOOK line" in legit["problems"]
    imp = {"messages": ["<USER_1>: steam support here, send ur code"], "hook": 1, "who": None, "problems": []}
    check(imp, "impersonation")
    assert imp["problems"] == ["no WHO line"]


def test_platform():
    assert platform_of("Dota 2") == "steam"
    assert platform_of("a Discord trading server") == "discord"
    assert platform_of("Roblox") == "roblox"
