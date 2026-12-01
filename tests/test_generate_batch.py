"""Batch mode of src/data/generate.py without the API: a fake Curator.

Checks: range selection skips configs used by earlier runs and few-shot configs,
chats are saved after every chunk, a second run after a crash calls the API only
for the configs that have no accepted chat, a changed prompt version stops the
batch, and a mass failure stops the run.
"""

from __future__ import annotations

import json
import sys
import types

import pytest

pytest.importorskip("dotenv")
if not sys.flags.utf8_mode:
    pytest.skip("run pytest as: python -X utf8 -m pytest", allow_module_level=True)

from src.data import generate as g  # noqa: E402
from src.utils.log import log_sample, read_log  # noqa: E402


class Crash(RuntimeError):
    pass


def fake_curator(calls: list, *, crash_after: int | None = None, reject: set | None = None):
    """A stand-in for bespokelabs.curator: LLM subclasses get prompt()/parse() called
    with a fake response. A config in `reject` gets an unparsable answer."""
    reject = reject or set()

    class LLM:
        def __init__(self, **kwargs):
            pass

        def __call__(self, rows):
            if crash_after is not None and len(calls) >= crash_after:
                raise Crash("simulated crash")
            calls.append([r["config_id"] for r in rows])
            out = []
            for n, row in enumerate(rows):
                cfg = json.loads(row["config_json"])
                self.prompt(row)
                text = "not json" if cfg["config_id"] in reject else "{}"
                resp = {"id": f"r{len(calls)}_{n}", "model": "fake",
                        "choices": [{"message": {"content": text}, "finish_reason": "stop"}],
                        "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15}}
                out.append(self.parse(row, resp))
            return types.SimpleNamespace(dataset=out)

    return types.SimpleNamespace(LLM=LLM)


@pytest.fixture
def env(tmp_path, monkeypatch):
    configs = []
    labels = ["legit", "legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]
    for i in range(1, 31):
        configs.append({"config_id": f"s42_{i:05d}", "label": labels[i % len(labels)], "hook_msg": 3})
    monkeypatch.setattr(g, "ROOT", tmp_path)
    monkeypatch.setattr(g, "read_configs", lambda gen: configs)
    monkeypatch.setattr(g, "file_sha256", lambda path: "88a0779b" + "0" * 56)
    monkeypatch.setattr(g, "prompt_version", lambda path=None: "v8")
    monkeypatch.setattr(g, "load_prompt_file", lambda path=None: ("PROMPT", {}))
    monkeypatch.setattr(g, "build_prompt", lambda cfg, t, tab, ex=None: f"prompt {cfg['config_id']}")
    monkeypatch.setattr(g, "load_yaml", lambda path: {
        "seed": 42, "n_configs": 30, "temperature": 1.0,
        "paths": {"configs_sampled": "configs/sampled/", "out_raw": "data/raw/synthetic/",
                  "log": "logs/generation_log.jsonl"}})

    def fake_build(raw, cfg):
        if raw != "{}":
            return None, ["bad json"]
        chat = g.TradeChat.model_construct(label=cfg["label"])
        return chat, []

    monkeypatch.setattr(g, "build_chat", fake_build)
    monkeypatch.setattr(g.TradeChat, "model_validate", classmethod(
        lambda cls, d: cls.model_construct(**d)))
    monkeypatch.setattr(g.TradeChat, "model_dump_json",
                        lambda self: json.dumps({"label": self.label}))
    monkeypatch.setattr(g.TradeChat, "model_dump", lambda self, **kw: {"label": self.label})
    for name in ["AZURE_OPENAI_ENDPOINT", "AZURE_OPENAI_API_KEY", "AZURE_OPENAI_DEPLOYMENT"]:
        monkeypatch.setenv(name, "x")
    # an earlier run (pilot) used s42_00002 and s42_00003
    log = tmp_path / "logs" / "generation_log.jsonl"
    for cid in ["s42_00002", "s42_00003"]:
        log_sample(log, config_id=cid, prompt="p", model="m", raw_output="", seed=42,
                   parsed={"label": "legit"}, run_id="pilot")
    return tmp_path, configs, log


def run(argv, curator, monkeypatch):
    monkeypatch.setattr(g, "import_curator", lambda: curator)
    return g.main(argv)


BATCH = ["--batch", "b1", "--count", "10", "--chunk-size", "4",
         "--log", "logs/batch.jsonl", "--expect-prompt", "v8", "--expect-configs-sha", "88a0779b"]


def chats(root):
    path = root / "data" / "raw" / "synthetic" / "chats_seed42_b1.jsonl"
    return [json.loads(line) for line in path.read_text().splitlines()]


def test_range_skips_used_and_saves_per_chunk(env, monkeypatch):
    root, configs, _ = env
    calls = []
    assert run(BATCH, fake_curator(calls), monkeypatch) == 0
    ids = (root / "results/experiment_logs/b1/config_ids.txt").read_text().split()
    assert len(ids) == 10 and "s42_00002" not in ids and "s42_00003" not in ids
    assert ids[0] == "s42_00001" and ids[-1] == "s42_00012"
    assert [len(c) for c in calls] == [4, 4, 2]          # three chunks
    assert [c["config_id"] for c in chats(root)] == ids  # file order
    rec = read_log(root / "logs/batch.jsonl")[0]
    assert rec["batch"] == "b1" and rec["prompt_version"] == "v8"
    assert (root / "results/experiment_logs/b1/counts_raw.md").exists()


def test_resume_after_crash_only_calls_missing(env, monkeypatch):
    root, _, _ = env
    calls = []
    with pytest.raises(Crash):
        run(BATCH, fake_curator(calls, crash_after=1), monkeypatch)
    assert len(chats(root)) == 4                         # chunk 1 already saved
    calls2 = []
    assert run(BATCH, fake_curator(calls2), monkeypatch) == 0
    done_first = set(calls[0])
    assert not done_first & {i for c in calls2 for i in c}
    assert len(chats(root)) == 10


def test_changed_prompt_version_stops(env, monkeypatch):
    with pytest.raises(Crash):
        run(BATCH, fake_curator([], crash_after=1), monkeypatch)
    monkeypatch.setattr(g, "prompt_version", lambda path=None: "v9")
    no_expect = [a for a in BATCH if a not in ("--expect-prompt", "v8")]
    with pytest.raises(SystemExit, match="other settings"):
        run(no_expect, fake_curator([]), monkeypatch)


def test_mass_failure_stops(env, monkeypatch):
    root, configs, _ = env
    bad = {c["config_id"] for c in configs}
    monkeypatch.setattr(g, "MIN_CHUNK_CHECK", 1)
    assert run(BATCH, fake_curator([], reject=bad), monkeypatch) == 2


def test_small_chunk_is_not_a_mass_failure(env, monkeypatch):
    root, configs, _ = env
    bad = {"s42_00001"}
    assert run(BATCH, fake_curator([], reject=bad), monkeypatch) == 1  # NOT DONE, not stopped
    assert (root / "results/experiment_logs/b1/counts_raw.md").exists()


def test_expect_checks(env, monkeypatch):
    with pytest.raises(SystemExit, match="expected v7"):
        run(["--batch", "b1", "--count", "3", "--expect-prompt", "v7"], fake_curator([]), monkeypatch)
    with pytest.raises(SystemExit, match="expected deadbeef"):
        run(["--batch", "b1", "--count", "3", "--expect-configs-sha", "deadbeef"],
            fake_curator([]), monkeypatch)
