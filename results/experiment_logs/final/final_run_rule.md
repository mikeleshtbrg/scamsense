# Final run: rule written before the run

Written on 22-23.12.2026. No model has predicted the final real test set (`final_test_v1`) before this file.
**Status: confirmed by both team members on 23.12.2026, before the run.**

## What is frozen

Dataset v1.0, the splits, the prompts, the model settings and weights, and the gold labels. After the run nothing of
this changes. A gold label is not changed after a model's prediction on that chat was seen, also if it looks debatable.

## What runs

Every model once, on `final_test` (21 real chats, 1,891 prefixes) and on the synthetic test split:

| model | run | seeds |
|---|---|---|
| Keyword rules | `v1_rules` | - |
| TF-IDF + LR | `v1_tfidf` | 42 |
| TF-IDF + LR, no pre-hook scam prefixes in train | `tfidf_v1` | 42 |
| SBERT + LR | `v1_sbert` | 42 |
| **DeBERTa-v3-base, chat only (the chosen model)** | `deberta_v1_lr2e5_noev` | 42, 43, 44 |
| Qwen2.5-0.5B + LoRA, chat only | `qwen25_05b_lora_noev` | 42 |
| Llama-3.1-8B zero-shot | `llama_zs_v2` | - |
| Llama-3.1-8B few-shot, 2 per class | `llama_fs2_v2` | - |

All models are reported, also the ones that do badly.

- **Alert threshold:** none, the plain prediction (argmax) is used. On the dev set a threshold removed no false alarm
  (`results/experiment_logs/deberta/deberta_v1_threshold_noev.md`). It is not tried again on the final set.
- **Known limitation, accepted before the run:** the chosen model is above the false-alarm cap on the dev set (3.7 of 18
  legit chats, cap 2).
- **Synthetic test split** (860 chats, never used): it gives the clean synthetic number, because val was used for early
  stopping. It says nothing about real chats.
- **Few-shot Llama** gets the same 10 examples as in its dev run (`llm_api/llama_fs2_v2/examples.json`).

## Check before the run

Each model first predicts the dev set again and is compared with its saved predictions. Saved weights may differ on at
most 1% of the prefixes. TF-IDF and SBERT are trained again and may differ on at most 3%: another library version or
computer moves a few prefixes. A model that fails the check does not predict the final sets until the cause is found.

## What the final set can and cannot show

11 fake_middleman, 3 fake_payment, 1 impersonation, 6 legit. **No phishing.** All chats are long (34-225 messages),
20 of 21 are from Steam. So:

- It does not test phishing, and one impersonation chat is not a test either. For these two types the real numbers are
  from the dev set, which was used to choose the model, and this is written next to them.
- The dev set has 2 fake_middleman and no fake_payment, so the two sets test different types. A lower or higher score
  on the final set is not by itself a sign of overfitting to the dev set.
- fake_payment has 3 chats and impersonation 1: counts only, no conclusion. Macro-F1 gives the one impersonation chat
  the weight of a whole class (it moves by up to 0.25), so the counts are read first.
- It has the first 6 real legit chats, so the first false-alarm number on real chats.

## Two gold labels settled before the run

Both were left in doubt when the set was labeled. Both team members settled them on 23.12.2026, before any model
predicted this set. The kappa of the blind labeling does not change.

- `final_10`: **changed from fake_middleman to impersonation (staff)**, hook 14 stays. The "agent" says the account is
  glitched and asks for a deposit to a "clean bot". The labeling guide says that staff who fix an account problem is
  impersonation.
- `final_12`: **stays fake_payment**, hook 22. It is borderline, because the roles look reversed.

## Reporting

- Final and dev in separate columns. The two together (42 real chats) may be shown as well, marked as such.
- On the final set, in this order: scams with the right type (of 15), scams warned as any type (of 15), legit chats
  with at least one false alarm (of 6), legit chats wrong at the last message (of 6), alert time against the hook,
  macro-F1 over the 4 classes present.
- Counts next to every percentage. DeBERTa as mean ± sd over the 3 seeds.
- A false alarm counts if any prefix of the chat is flagged, so a long chat has more chances to be flagged. This is why
  the last-message number is reported next to it.
- The two annotators agreed on the hook message in 25% of the scam chats, so alert time is approximate.

## Rule

1. Each model runs once. A run that crashes before its predictions file is written is started again with the same code.
   A finished predictions file is never replaced.
2. No conclusion from a difference of one or two chats.
3. The chosen model stays the chosen model whatever the result is. If another model does better here, this is reported.
4. The robustness variants (typos, slang, without the word "scam") of the final set are predicted only after the
   original input is frozen. They are descriptive and use the reading rules of `robustness/robustness_plan.md`.
5. The final files are `results/metrics/final_*.json`, each marked `"frozen": true`.
