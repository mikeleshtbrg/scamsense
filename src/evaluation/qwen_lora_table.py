"""Qwen2.5-0.5B + LoRA next to the chosen DeBERTa (3 seeds) and Llama zero-shot, from the saved metrics files.

The verdict per number follows results/experiment_logs/qwen_lora/qwen_lora_rule.md: Qwen (one seed) differs from
DeBERTa only outside mean ± 2 sd of the three DeBERTa seeds. As in the DeBERTa rules, a gap of up to two chats is
never called a difference (the sd over 3 seeds can be 0 on a count).

Reads results/metrics/<run>_<set>.json, writes results/experiment_logs/qwen_lora/comparison.md.

Usage (repo root):
    python -m src.evaluation.qwen_lora_table
"""

from __future__ import annotations

import json
from pathlib import Path
from statistics import mean, stdev

METRICS = Path("results/metrics")
OUT = Path("results/experiment_logs/qwen_lora/comparison.md")
QWEN = "qwen25_05b_lora_noev_s42"
DEBERTA = [f"deberta_v1_lr2e5_noev_s{s}" for s in (42, 43, 44)]
LLAMA = "llama_zs_v2"
LLAMA_VAL = "llama_zs_v2_v1_noev"          # val of dataset v1.0 without [EVENT] lines; the other sets have none


def load(run: str, set_name: str) -> dict:
    return json.loads((METRICS / f"{run}_{set_name}.json").read_text(encoding="utf-8"))["metrics"]


def alarms(m: dict) -> int:
    f = m["false_alarms"]
    return round(f["chat_rate"] * f["n_legit_chats"])


def numbers(run: str, val_run: str | None = None) -> dict[str, float]:
    val, xgen, real = load(val_run or run, "val")["all"], load(run, "xgen_val")["all"], load(run, "real_test")
    scams, legit = real["real"], real["synthetic_other"]
    return {
        "val: chat macro-F1": val["chat_level"]["macro_f1"],
        "val: legit chats flagged /259": alarms(val),
        "xgen_val: chat macro-F1": xgen["chat_level"]["macro_f1"],
        "xgen_val: legit chats flagged /55": alarms(xgen),
        "real scams: chat macro-F1": scams["chat_level"]["macro_f1"],
        "real scams: right type /21": scams["alert_time"]["exact"]["detected"],
        "real scams: warned (any scam type) /21": scams["alert_time"]["any_scam"]["detected"],
        "real_test: legit chats flagged /18": alarms(legit),
    }


def main() -> None:
    q, l = numbers(QWEN), numbers(LLAMA, LLAMA_VAL)
    seeds = [numbers(r) for r in DEBERTA]
    lines = ["# Qwen2.5-0.5B + LoRA vs DeBERTa (chat only) and Llama zero-shot", "",
             "Written by `python -m src.evaluation.qwen_lora_table`. DeBERTa: mean ± sd over 3 seeds. Qwen: one seed.",
             "Same prefixes, no `[EVENT]` lines, same evaluation module.", "",
             "| number | Qwen 0.5B + LoRA | DeBERTa chat only | Llama-3.1-8B zero-shot | Qwen vs DeBERTa |",
             "|---|---:|---:|---:|---|"]
    for key, v in q.items():
        d = [s[key] for s in seeds]
        m, sd = mean(d), stdev(d)
        f1 = "F1" in key
        same = abs(v - m) <= 2 * sd or (not f1 and abs(v - m) <= 2)
        diff = "no clear difference" if same else ("higher" if v > m else "lower")
        lines.append(f"| {key} | {v:.3f} | {m:.3f} ± {sd:.3f} | {l[key]:.3f} | {diff} |" if f1 else
                     f"| {key} | {v} | {m:.1f} ± {sd:.1f} | {l[key]} | {diff} |")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
