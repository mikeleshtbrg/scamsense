# Qwen2.5-0.5B-Instruct + LoRA: a generator that writes the class name

One run, seed 42, 22.12.2026, Kaggle (one T4 of a T4 x2 machine). Config: `configs/qwen_lora/qwen25_05b_lora_noev_s42.yaml`;
code: `src/training/train_qwen_lora.py`; notebook: `notebooks/12_qwen_lora.ipynb`. The rule for reading the numbers was
written before the run: `qwen_lora_rule.md`. Full table: `comparison.md`.

## Result

| number | Qwen 0.5B + LoRA | DeBERTa chat only (3 seeds) | Llama-3.1-8B zero-shot |
|---|---:|---:|---:|
| val chat macro-F1 | 0.994 | 0.996 ± 0.003 | 0.528 |
| xgen_val chat macro-F1 | 0.820 | 0.824 ± 0.017 | 0.732 |
| real scams chat macro-F1 | 0.536 | 0.553 ± 0.052 | 0.446 |
| real scams, right type | 15/21 | 14.3/21 | 11/21 |
| legit chats flagged: val / xgen_val / real_test | 7/259, 9/55, 3/18 | 4.0, 8.7, 3.7 | 6, 2, 1 |

1. **No clear difference from DeBERTa on any set.** Every F1 is inside mean ± 2 sd of the DeBERTa seeds, and every count
   is within two chats or inside that range. Writing the class name works as well as a classification head here.
2. **Above the false-alarm cap, like DeBERTa.** 3 of the 18 legit chats are flagged (cap: 2); val is under it (2.7%, cap 10%).
   So the higher F1 than Llama comes with more alarms: 9 vs 2 of the 55 legit chats of xgen_val, 3 vs 1 of 18.
3. **Every answer is readable.** 0 unreadable answers in 10,541 prefixes: the model always wrote exactly one of the 5 labels.
4. **The same gap to real chats.** 0.994 on val, 0.536 on real scams (DeBERTa: 0.996 -> 0.553). The gap comes from the
   data, not from the model family.
5. **Mostly the same errors.** Both fake_middleman chats are missed as a type, and two phishing chats end as legit;
   most DeBERTa seeds miss the same four.

## Run

| | |
|---|---|
| trained parameters | 2,162,688 of 496,195,456 (0.44%) |
| train prefixes | 20,000 of 27,736 usable, one epoch, 1,250 steps |
| loss on 500 val prefixes | 0.053 -> 0.013 -> 0.020 -> 0.002 (every quarter of the epoch) |
| speed test before the run | 11.6 train prefixes/s, 32.9 predictions/s: estimate 34 minutes |
| real time | training 24.5 minutes, prediction 5.7 minutes (31 prefixes/s, batch 32), peak memory 10.4 GB |

## Limits

- One seed: the spread of Qwen itself is not known.
- Not the same training budget: DeBERTa saw all 27,736 prefixes for up to 3 epochs.
- The real dev set is small: 21 scams and 18 legit chats from other models; one chat moves F1 by several points.
- The adapter weights (8.7 MB) are not in the repo; they are in the Output of the Kaggle notebook version.
