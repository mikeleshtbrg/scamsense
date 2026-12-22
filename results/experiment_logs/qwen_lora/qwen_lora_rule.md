# Qwen2.5-0.5B + LoRA: how the result is read, written before the run

Written on 21.12.2026, before the model was trained.

## What runs

One run, seed 42: Qwen2.5-0.5B-Instruct, LoRA r = 16 on the attention layers, one epoch on 20,000 random prefixes of
the v1.0 train split (scam prefixes before the hook removed, `[EVENT]` lines removed), loss on the answer tokens only.
The question: does a small generative model that writes the class name reach the encoder with a classification head?

## Compared with

- `deberta_v1_lr2e5_noev`, seeds 42 / 43 / 44: the chosen DeBERTa, same chat-only input. xgen_val 0.824 ± 0.017,
  real scams 0.553 ± 0.052, real legit chats flagged 3.7 / 18. It saw more data: 27,736 prefixes, up to 3 epochs.
- Llama-3.1-8B zero-shot v2, no training: xgen_val 0.732, real scams 0.446, 1 / 18.

The prefixes and `src/evaluation/evaluate.py` are the same for every model.

## Reporting

- val, xgen_val and real_test (the dev set, 21 real scams and 18 legit chats from other models) separately.
- Legit chats flagged on val, xgen_val and real_test. The cap is the one of the DeBERTa runs: at most 10% of the val
  legit chats and at most 2 of the 18.
- An answer that is not exactly one of the 5 labels is an error: a miss on a scam chat, a false alarm on a legit chat.
  The number of such answers is reported.

## Rule

1. Qwen is better or worse than DeBERTa on a set only if its number is outside mean ± 2 sd of the three DeBERTa seeds.
   Inside that range the result is "no clear difference": Qwen has one seed, so its own spread is not known.
2. A higher F1 above the false-alarm cap is reported together with the alarms, not as a win.
3. No setting is changed after looking at real_test, and the final test set is not used here.
