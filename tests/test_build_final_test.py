"""The final real test set is built as its own set and keeps every prefix."""
import json

import pytest

from src.data.build_final_test import build, check

ROWS = [
    {"id": "final_a", "source": "real", "label": "phishing", "hook_msg": 2,
     "chat": "<USER_1>: hi\n<USER_1>: vote here <LINK_LOOKALIKE>\n<USER_WARN>: ok"},
    {"id": "final_b", "source": "real", "label": "legit", "hook_msg": None, "chat": "<USER_1>: hi\n<USER_WARN>: hey"},
]


def make(tmp_path, rows=ROWS):
    p = tmp_path / "final.jsonl"
    p.write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")
    return build(p, 0)


def test_prefixes(tmp_path):
    chats, pref = make(tmp_path)
    check(chats, pref, {"test_01"}, 0)
    assert len(pref) == 5 and {p["split"] for p in pref} == {"final_test"}
    assert pref[1]["text"].endswith("vote here <LINK>")


def test_overlap_with_dev_stops(tmp_path):
    chats, pref = make(tmp_path)
    with pytest.raises(AssertionError, match="dev set"):
        check(chats, pref, {"final_a"}, 0)


def test_bad_hook_stops(tmp_path):
    chats, pref = make(tmp_path, [{**ROWS[0], "hook_msg": 9}])
    with pytest.raises(AssertionError, match="hook"):
        check(chats, pref, set(), 0)
