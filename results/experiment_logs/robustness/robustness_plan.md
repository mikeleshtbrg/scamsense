# Robustness checks: what is measured and how it is read (written before the runs, 2026-12-21)

## Question

How much of each model's score on the synthetic validation set survives (a) chats written by other LLMs,
(b) real scam chats, (c) input noise (typos, chat slang), and on which kinds of chats does it break?
And which earlier result do we look like: Topcuoglu et al. (2026), where a fine-tuned BERT fell from 0.59 to 0.393
micro-F1 on a new distribution while a zero-shot LLM stayed near its level (0.596), or the opposite?

## Sets (no new data; the synthetic test split is not read)

| set | what it is | what it measures |
|---|---|---|
| val | 757 chats of dataset v1.0 (GPT-5-mini), same generator as train | in-distribution score, false alarms on 259 legit chats |
| val without `[EVENT]` | the same prefixes with every `[EVENT]` line removed | the fair synthetic number: real chats have no platform events |
| xgen_val | 167 chats by 4 other LLMs (DeepSeek, Gemma, Mistral, Qwen) | another generator; false alarms on 55 legit chats |
| real_test, source real | 21 real scam chats (dev set) | detection, F1 between scam types, alert time |
| real_test, source synthetic_other | 18 legit chats written with other LLMs | false alarms out of distribution |

False alarms on real legit chats are **not measured** here: the dev real set has no real legit chat. The 6 real
legit chats of the new real chats enter only in the final run, together with the 21 new real chats.

[image] is not a gap: it appears in 41% of val chats, 46% of xgen_val chats and 36% of the real test chats.
`[EVENT]` lines are: 87% of val chats have one, xgen_val and real_test have none.

## Perturbations (src/evaluation/perturb.py; evaluation only, deterministic, same files on every machine)

- `noev`: every `[EVENT]` line removed (val only).
- `typo10` / `typo20`: about 10% / 20% of the words of 3+ letters get one keyboard typo (swap, drop, double, neighbour key).
- `slang`: common words in their chat form (you -> u, please -> pls, going to -> gonna, ...), apostrophes dropped.
- `noscam`: every word starting with "scam" removed (real_test only; 7 of the 21 real scams contain it).

Speaker tags, placeholders (`<LINK>`, `<USER_WARN>`, `[image]`) and `[EVENT]` lines (except in `noev`) never change.

## Subgroups (original input)

val by generator version (v8 batch 1 / v9 30-60-10 / v9 45-40-15) and by length band (1-5, 6-20, 21+ messages);
xgen_val by generator and length band; real scams by length band, by whether the chat says "scam"/"scammer",
and by platform.

## Models

Keyword rules, TF-IDF + LR, SBERT + LR (configs/baselines.yaml, v1.0 split), DeBERTa-v3-base lr 2e-5 without class
weights (seeds 42/43/44, mean ± sd), Llama-3.1-8B zero-shot v2 and few-shot v2 (2 per class) through the API.
The Llama zero-shot val number is rerun on the v1.0 val (the earlier run had batch 1 only).

## How the numbers are read (fixed now)

- With 21 real scams, one chat moves the warned count by 1/21 and can move F1 between types by 0.05 to 0.3
  (fake_middleman has 2 chats). On real_test we read **counts** (warned, right type), and call a change real only if
  it is at least 3 of 21 chats for one model, or the same direction for every seed of DeBERTa.
- A perturbation "hurts" a model if chat macro-F1 on val or xgen_val drops by more than 0.05, or the warned count on
  real drops by 3 or more, or false alarms rise by more than 5 points on val or 3 chats on xgen_val / synthetic_other.
- Events: if DeBERTa or TF-IDF lose more than 0.05 on val once `[EVENT]` lines are removed, the val score leans on
  the events, and "val without `[EVENT]`" is the synthetic number to compare with real.
- "scam" word: if removing it loses 2 or more of the 7 real scams that contain it, the model relies on the word.
- Topcuoglu: our result matches theirs if DeBERTa's drop from val (without `[EVENT]`) to real is at least 0.10
  larger than Llama zero-shot's drop from val (v1.0) to real. If the drops are within 0.10 of each other, neither
  model is more stable, and we say so. The xgen_val -> real drop is reported next to it for both.

## Addendum (2026-12-21, after the events ablation and before any DeBERTa robustness run)

The DeBERTa that continues is the chat-only one (`deberta_v1_lr2e5_noev_s42/43/44`: trained and evaluated without
`[EVENT]` lines). Both DeBERTa variants are in the tables; the chat-only one is the main row and the one the Topcuoglu
comparison uses. A chat-only run never sees an `[EVENT]` line: every input is stripped before the model, so its val
number is already "val without `[EVENT]`" and the `noev` variant equals its saved run.
