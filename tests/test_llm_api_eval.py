"""OpenRouter LLM baseline: prompt files, few-shot examples, parsing, resume, CSV. No API calls.
Run: python -m pytest tests/test_llm_api_eval.py"""

import json
from types import SimpleNamespace

import pandas as pd
import pytest

from src.models import llm_api_eval as m

V1 = "configs/prompts/zero_shot_prompt_v1.md"
V2 = "configs/prompts/zero_shot_prompt_v2.md"


def chat(cid, label, split="train", n=3, link="<LINK_LOOKALIKE>"):
    msgs = [f"<USER_1>: message {i} {link}" for i in range(n)]
    return {"chat_id": cid, "label": label, "split": split, "messages": msgs, "events": []}


def test_v2_has_no_link_types_and_one_marker_each():
    text = (m.ROOT / V2).read_text(encoding="utf-8")
    assert text.count("===SYSTEM===") == 1 and text.count("===USER===") == 1
    system, user = m.read_prompt(m.ROOT / V2)
    assert system.startswith("You are a safety assistant")
    assert "LINK_" not in system + user
    assert "{EXAMPLES}" in user and "{CHAT}" in user


def test_kaggle_parse_reproduces_the_notebook_split():
    system, _ = m.read_prompt(m.ROOT / V1, kaggle_parse=True)
    assert "safety assistant" not in system        # what the Kaggle run really sent as system
    system, _ = m.read_prompt(m.ROOT / V1)
    assert system.startswith("You are a safety assistant")


def test_zero_shot_removes_the_examples_line():
    _, user = m.read_prompt(m.ROOT / V2)
    out = m.fill_user(user, "<USER_1>: hi", [])
    assert "{EXAMPLES}" not in out and "## Examples" not in out
    assert "<USER_1>: hi" in out and "\n\n\n" not in out


def test_few_shot_needs_the_examples_line():
    _, user = m.read_prompt(m.ROOT / V1)
    with pytest.raises(ValueError):
        m.fill_user(user, "x", [{"chat_id": "a", "label": "legit", "text": "t"}])


def test_examples_come_only_from_train_and_are_fixed():
    chats = [chat(f"{lab}_{i}", lab) for lab in m.LABELS for i in range(5)]
    chats += [chat(f"val_{lab}", lab, split="val") for lab in m.LABELS]
    a = m.pick_examples(chats, 2, seed=42)
    b = m.pick_examples(list(reversed(chats)), 2, seed=42)
    assert [e["chat_id"] for e in a] == [e["chat_id"] for e in b]      # input order does not matter
    assert len(a) == 10 and not any(e["chat_id"].startswith("val_") for e in a)
    assert sorted(e["label"] for e in a) == sorted(m.LABELS * 2)
    assert all("<LINK>" in e["text"] and "LINK_" not in e["text"] for e in a)
    assert [e["chat_id"] for e in m.pick_examples(chats, 2, seed=1)] != [e["chat_id"] for e in a]


def test_long_chats_are_not_examples():
    chats = [chat(f"{lab}_short", lab) for lab in m.LABELS] + [chat("legit_long", "legit", n=400)]
    ids = {e["chat_id"] for e in m.pick_examples(chats, 1, max_tokens=200)}
    assert "legit_long" not in ids


@pytest.mark.parametrize("raw,expected", [
    ('phishing"}', ("phishing", True)),
    (' impersonation"}', ("impersonation", True)),
    ('{"label": "fake_payment"}', ("fake_payment", True)),
    ('```json\n{"label":"legit"}', ("legit", True)),
    ("fake_middle", ("fake_middleman", True)),
    ("scam", ("legit", False)),
    ("", ("legit", False)),
])
def test_parse(raw, expected):
    assert m.parse(raw) == expected


def test_build_messages_prefill():
    msgs = m.build_messages("S", "U {CHAT}", "c", [], prefill=True)
    assert msgs[-1] == {"role": "assistant", "content": m.PREFILL}
    assert len(m.build_messages("S", "U {CHAT}", "c", [], prefill=False)) == 2


def test_provider_block_pins_one_provider():
    p = m.provider_block("deepinfra", "fp8")
    assert p == {"order": ["deepinfra"], "allow_fallbacks": False, "quantizations": ["fp8"]}
    assert "quantizations" not in m.provider_block("groq", "")


def test_test_split_is_refused(tmp_path):
    with pytest.raises(SystemExit):
        m.load_rows(tmp_path, ["val", "test"])


def write_prefixes(d, set_name, chats):
    with open(d / f"{set_name}_prefixes.jsonl", "w", encoding="utf-8") as f:
        for cid, label, n in chats:
            for k in range(1, n + 1):
                f.write(json.dumps({"chat_id": cid, "k": k, "y_true": label, "text": f"line {k}",
                                    "hook_msg": None if label == "legit" else 1,
                                    "source": "synthetic"}) + "\n")


def test_run_resumes_and_writes_the_notebook_columns(tmp_path, monkeypatch):
    pref = tmp_path / "splits"
    pref.mkdir()
    write_prefixes(pref, "val", [("c1", "legit", 3), ("c2", "phishing", 2)])
    monkeypatch.setattr(m, "ROOT", tmp_path)
    monkeypatch.setattr(m, "LOG_DIR", tmp_path / "logs")
    (tmp_path / "p.md").write_text((m.Path(__file__).parents[1] / V2).read_text(encoding="utf-8"),
                                   encoding="utf-8")
    monkeypatch.setattr(m, "client", lambda: None)
    calls = []

    def fake_ask(cl, model, messages, provider, max_tokens=12, tries=6):
        calls.append(messages)
        if len(calls) == 2:
            raise RuntimeError("provider down")
        return {"raw": 'phishing"}', "finish_reason": "stop", "provider": "DeepInfra",
                "prompt_tokens": 1000, "completion_tokens": 3, "cost": 0.00002, "sec": 0.3, "attempts": 1}

    monkeypatch.setattr(m, "ask", fake_ask)
    args = SimpleNamespace(final_run=False, examples_json=None, name="t", prompt="p.md", kaggle_parse=False, shots=0, prefix_dir="splits",
                           sets=["val"], val_chats=None, limit=None, provider="deepinfra",
                           quantization="fp8", no_prefill=False, workers=1, model=m.MODEL,
                           train_chats="", example_seed=42, max_example_tokens=450)
    m.run(args)
    assert len(calls) == 5 and not (tmp_path / "logs" / "t" / "t.csv").exists()   # one failed -> no CSV yet
    m.run(args)
    assert len(calls) == 6                                                        # only the failed one again
    df = pd.read_csv(tmp_path / "logs" / "t" / "t.csv")
    assert list(df.columns) == m.CSV_COLS and len(df) == 5
    assert set(df["y_pred"]) == {"phishing"} and df["parsed"].all()
    info = json.loads((tmp_path / "logs" / "t" / "t_run.json").read_text(encoding="utf-8"))
    assert info["providers_answered"] == ["DeepInfra"] and info["quantization"] == "fp8"
    assert info["cost_usd"] == pytest.approx(0.0001)
