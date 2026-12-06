"""Few-shot files and the prompt they fill. Run: python -m pytest"""

import csv
import json

import pytest

from src.data import fewshots as fs
from src.data.generate import build_prompt, load_prompt_file, pick_round, read_configs
from src.data.sample_configs import GEN_CFG, load_yaml
from src.data.trade_chat import LABEL_LEAK

LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]


@pytest.fixture(scope="module")
def configs():
    return read_configs(load_yaml(GEN_CFG))


@pytest.fixture(scope="module")
def round1(tmp_path_factory):
    path = tmp_path_factory.mktemp("fs") / "round1.json"
    fs.main(["seed", "--out", str(path)])
    return fs.load_fewshots(path)


def first(configs, **want):
    return next(c for c in configs if all(c[k] == v for k, v in want.items()))


def test_round1_examples(round1):
    assert {ex["source"] for ex in round1} == {"real", "manual"}
    assert all("<REDACTED>" not in m for ex in round1 for m in ex["messages"])
    real = [ex for ex in round1 if ex["source"] == "real"]
    assert all(ex["events"] is None for ex in real)


def test_prompt_per_class(configs, round1):
    template, tables = load_prompt_file()
    for label in LABELS:
        cfg = first(configs, label=label)
        examples = fs.examples_for(cfg, round1)
        assert len(examples) <= fs.PER_CLASS
        assert all(ex["label"] == label for ex in examples)
        prompt = build_prompt(cfg, template, tables, examples)
        assert "{" + "FEW_SHOTS}" not in prompt and "{hook_msg}" not in prompt
        # the examples never show a class name (rule 4 itself quotes "Scenario:")
        assert not LABEL_LEAK.search(fs.render_examples(examples))
        if examples:
            assert "### Example 1" in prompt
        else:
            assert "## Example chats" not in prompt


def test_real_example_says_events_not_recorded(configs, round1):
    cfg = first(configs, label="phishing")
    prompt = build_prompt(cfg, *load_prompt_file(), fs.examples_for(cfg, round1))
    assert "not recorded (a real chat" in prompt


def test_impersonation_keeps_its_target(configs, round1):
    person = first(configs, label="impersonation", impersonated="person")
    staff = first(configs, label="impersonation", impersonated="staff")
    assert fs.examples_for(person, round1) == []  # the real seeds are staff only
    assert {ex["impersonated"] for ex in fs.examples_for(staff, round1)} == {"staff"}


def test_no_examples_removes_section(configs):
    prompt = build_prompt(first(configs, label="legit"), *load_prompt_file())
    assert "## Example chats" not in prompt and "## This chat" in prompt


def test_fake_middleman_hook_in_situation(configs):
    cfg = first(configs, label="fake_middleman")
    prompt = build_prompt(cfg, *load_prompt_file())
    assert f"middleman before message {cfg['hook_msg']}." in prompt


def test_rounds_use_new_configs(configs):
    ids = [{c["config_id"] for c in pick_round(configs, r, 10)} for r in (1, 2, 3)]
    assert all(len(s) == 50 for s in ids)
    assert not (ids[0] & ids[1] or ids[1] & ids[2] or ids[0] & ids[2])


def test_review_and_pick(tmp_path, configs):
    chosen = pick_round(configs, 1, 2)
    chats = tmp_path / "chats.jsonl"
    with open(chats, "w", encoding="utf-8") as f:
        for c in chosen:
            msgs = [f"<USER_{'WARN' if i % 2 else '1'}>: msg {i} [image]" for i in range(c["length"])]
            row = {"config_id": c["config_id"], "messages": msgs, "events": c["events"],
                   "label": c["label"], "hook_msg": c["hook_msg"]}
            f.write(json.dumps(row) + "\n")
    out = tmp_path / "review"
    fs.main(["review", "--chats", str(chats), "--out-dir", str(out)])
    assert (out / "review.md").read_text(encoding="utf-8").count("```") == 2 * len(chosen)

    with open(out / "scores.csv", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["keep"] = "1"
    with open(out / "scores.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fs.SCORE_COLUMNS)
        w.writeheader()
        w.writerows(rows)

    nxt = tmp_path / "round2.json"
    code = fs.main(["pick", "--chats", str(chats), "--scores", str(out / "scores.csv"),
                    "--out", str(nxt)])
    examples = fs.load_fewshots(nxt)
    assert len(examples) == len(chosen) and code == 0
    assert all(ex["source"] == "generated" for ex in examples)


def test_prompt_says_who_sends_the_picture(configs):
    for value, words in [("none", "do not write [image]"), ("partner_fake", "faked or edited"),
                         ("warn", "<USER_WARN> sends one picture")]:
        cfg = {**first(configs, label="fake_payment"), "image": value}
        assert words in build_prompt(cfg, *load_prompt_file())


def test_pilot_is_fixed_and_apart_from_rounds(configs):
    from src.data.generate import pick_pilot
    pilot = pick_pilot(configs, 42)
    assert pilot == pick_pilot(configs, 42)
    assert len(pilot) == 50 and len({c["config_id"] for c in pilot}) == 50
    rounds = {c["config_id"] for r in (1, 2, 3) for c in pick_round(configs, r, 10)}
    assert not rounds & {c["config_id"] for c in pilot}


def test_phishing_prompt_names_the_pretext(configs):
    cfg = {**first(configs, label="phishing"), "pretext": "vote"}
    assert "contest or tournament" in build_prompt(cfg, *load_prompt_file())


def test_person_prompt_names_the_account_story(configs):
    cfg = {**first(configs, label="impersonation", impersonated="person"), "account_story": "lost_2fa_phone"}
    assert "authenticator" in build_prompt(cfg, *load_prompt_file())


def test_prompt_names_the_opener(configs):
    cfg = {**first(configs, label="legit"), "opener": "bare"}
    assert "one to three words" in build_prompt(cfg, *load_prompt_file())


def test_fewshots_v3_avoid_worn_out_openers_and_phrases():
    """The prompt-v9 examples must not show the openers and template lines the prompt forbids."""
    import re

    from src.evaluation.style_check import OPENERS, PHRASES, as_text, words

    for ex in fs.load_fewshots("configs/fewshots_v3.json"):
        w = words(ex["messages"])
        first_msg = " ".join(w[0])
        for name, rx in OPENERS.items():
            assert not re.search(rx, first_msg), (ex["id"], name)
        text = as_text(w)
        for lab, phrase in PHRASES:
            if lab == ex["label"] and " " in phrase:
                assert f" {phrase} " not in f" {text} ", (ex["id"], phrase)
