"""Qwen + LoRA training: prompt masking, the answer-only loss, and unreadable answers scored as errors."""

import pytest

torch = pytest.importorskip("torch")
transformers = pytest.importorskip("transformers")

from src.evaluation.evaluate import LABELS  # noqa: E402
from src.training.train_qwen_lora import (IGNORE, LeftPadCollator, SFTDataset, answer_loss, load_prompt,  # noqa: E402
                                          parse_answer, wrong_label)


def test_parse_answer_exact_labels_only():
    for lab in LABELS:
        assert parse_answer(lab) == lab
    assert parse_answer(' "Phishing".\n') == "phishing"
    for bad in ("", "scam", "phish", "legit or phishing", "fake middleman", "I think it is legit"):
        assert parse_answer(bad) is None


def test_unreadable_is_always_an_error():
    for lab in LABELS:
        assert wrong_label(lab) in LABELS and wrong_label(lab) != lab


def test_prompt_file():
    system, user = load_prompt("configs/prompts/qwen_sft_prompt.md")
    assert all(f"{lab}:" in system for lab in LABELS)
    assert user == "{CHAT}"


def test_prompt_is_masked():
    import pandas as pd
    df = pd.DataFrame({"text": ["abc"], "y_true": ["phishing"]})
    ds = SFTDataset(df, lambda t: [5, 6, 7], {"phishing": [8, 9]})
    assert ds[0] == {"input_ids": [5, 6, 7, 8, 9], "labels": [IGNORE, IGNORE, IGNORE, 8, 9]}


def test_answer_loss_equals_masked_loss():
    """Logits for the last positions only must give the same loss as the full sequence with a masked prompt."""
    torch.manual_seed(0)
    cfg = transformers.Qwen2Config(vocab_size=60, hidden_size=32, intermediate_size=48, num_hidden_layers=2,
                                   num_attention_heads=4, num_key_value_heads=2)
    model = transformers.Qwen2ForCausalLM(cfg).eval()
    rows = [{"input_ids": [5, 6, 7, 8, 9], "labels": [IGNORE] * 3 + [8, 9]},
            {"input_ids": [11, 12, 13, 14, 15, 16, 17, 18], "labels": [IGNORE] * 4 + [15, 16, 17, 18]}]
    loss, _ = answer_loss(model, LeftPadCollator(0)(rows))
    total, n = 0.0, 0
    for r in rows:                       # reference: one row at a time, no padding, full logits
        logits = model(torch.tensor([r["input_ids"]])).logits[0, :-1]
        target = torch.tensor(r["labels"][1:])
        total += torch.nn.functional.cross_entropy(logits, target, ignore_index=IGNORE, reduction="sum").item()
        n += int((target != IGNORE).sum())
    assert loss.item() == pytest.approx(total / n, abs=1e-5)
