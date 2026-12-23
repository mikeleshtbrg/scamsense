# Final run: results

Rule: `final_run_rule.md`. DeBERTa: mean ± sd over 3 seeds. Alert time: messages after the hook, over the scams found with the right type.

## Final real test set

Real chats, opened once. No phishing and only one impersonation chat. Macro-F1 over 4 classes.

| model | scams, right type | scams warned (any type) | legit with a false alarm | legit wrong at the last message | alert time, median | chat macro-F1 |
|---|---|---|---|---|---|---|
| Keyword rules | 1 / 15 | 8 / 15 | 4 / 6 | 3 / 6 | 0.0 | 0.194 |
| TF-IDF + LR | 2 / 15 | 5 / 15 | 6 / 6 | 2 / 6 | 58.5 | 0.177 |
| TF-IDF + LR, no pre-hook prefixes in train | 1 / 15 | 2 / 15 | 1 / 6 | 1 / 6 | 48.0 | 0.146 |
| SBERT + LR | 3 / 15 | 11 / 15 | 6 / 6 | 5 / 6 | 20.0 | 0.233 |
| **DeBERTa-v3-base chat only (chosen, 3 seeds)** | 5.3 ± 1.2 / 15 | 11.7 ± 2.5 / 15 | 5.7 ± 0.6 / 6 | 3.3 ± 0.6 / 6 | 25.0 ± 5.0 | 0.432 ± 0.091 |
| Qwen2.5-0.5B + LoRA | 2 / 15 | 13 / 15 | 5 / 6 | 2 / 6 | 1.5 | 0.354 |
| Llama-3.1-8B zero-shot | 3 / 15 | 3 / 15 | 3 / 6 | 0 / 6 | 52.0 | 0.232 |
| Llama-3.1-8B few-shot (2 per class) | 9 / 15 | 14 / 15 | 6 / 6 | 4 / 6 | 11.0 | 0.438 |

## Dev set, for comparison

Used for the choices. Its 18 legit chats were written by other LLMs. Macro-F1 over 4 classes, legit included (the F1 of the real scams alone, reported in the README, is lower).

| model | scams, right type | scams warned (any type) | legit with a false alarm | legit wrong at the last message | alert time, median | chat macro-F1 |
|---|---|---|---|---|---|---|
| Keyword rules | 8 / 21 | 11 / 21 | 4 / 18 | 4 / 18 | 0.0 | 0.333 |
| TF-IDF + LR | 11 / 21 | 13 / 21 | 8 / 18 | 3 / 18 | 0.0 | 0.464 |
| TF-IDF + LR, no pre-hook prefixes in train | 6 / 21 | 6 / 21 | 0 / 18 | 0 / 18 | 2.5 | 0.364 |
| SBERT + LR | 12 / 21 | 19 / 21 | 13 / 18 | 10 / 18 | 0.0 | 0.448 |
| **DeBERTa-v3-base chat only (chosen, 3 seeds)** | 14.3 ± 1.5 / 21 | 17.0 ± 0.0 / 21 | 3.7 ± 1.2 / 18 | 2.3 ± 1.2 / 18 | 0.0 ± 0.0 | 0.600 ± 0.055 |
| Qwen2.5-0.5B + LoRA | 15 / 21 | 18 / 21 | 3 / 18 | 2 / 18 | 0.0 | 0.599 |
| Llama-3.1-8B zero-shot | 11 / 21 | 15 / 21 | 1 / 18 | 0 / 18 | 0.0 | 0.549 |
| Llama-3.1-8B few-shot (2 per class) | 14 / 21 | 20 / 21 | 8 / 18 | 1 / 18 | 0.0 | 0.718 |

## Synthetic test split

Same generator as the training data, opened once.

| model | scams, right type | scams warned (any type) | legit with a false alarm | legit wrong at the last message | alert time, median | chat macro-F1 |
|---|---|---|---|---|---|---|
| Keyword rules | 318 / 509 | 368 / 509 | 110 / 351 | 109 / 351 | 0.0 | 0.642 |
| TF-IDF + LR | 503 / 509 | 505 / 509 | 52 / 351 | 1 / 351 | -1.0 | 0.991 |
| TF-IDF + LR, no pre-hook prefixes in train | 501 / 509 | 501 / 509 | 0 / 351 | 0 / 351 | 0.0 | 0.991 |
| SBERT + LR | 463 / 509 | 486 / 509 | 120 / 351 | 8 / 351 | -1.0 | 0.929 |
| **DeBERTa-v3-base chat only (chosen, 3 seeds)** | 506.7 ± 1.5 / 509 | 508.0 ± 1.0 / 509 | 4.0 ± 4.4 / 351 | 0.3 ± 0.6 / 351 | 0.0 ± 0.0 | 0.996 ± 0.002 |
| Qwen2.5-0.5B + LoRA | 507 / 509 | 509 / 509 | 1 / 351 | 0 / 351 | 0.0 | 0.997 |
| Llama-3.1-8B zero-shot | 221 / 509 | 266 / 509 | 51 / 351 | 24 / 351 | 1.0 | 0.575 |
| Llama-3.1-8B few-shot (2 per class) | 435 / 509 | 495 / 509 | 213 / 351 | 71 / 351 | 0.0 | 0.825 |

## Final real test set, typos in about 10% of the words

Robustness, descriptive only.

| model | scams, right type | scams warned (any type) | legit with a false alarm | legit wrong at the last message | alert time, median | chat macro-F1 |
|---|---|---|---|---|---|---|
| Keyword rules | 1 / 15 | 8 / 15 | 4 / 6 | 3 / 6 | 0.0 | 0.194 |
| TF-IDF + LR | 3 / 15 | 6 / 15 | 6 / 6 | 2 / 6 | 39.0 | 0.307 |
| TF-IDF + LR, no pre-hook prefixes in train | 1 / 15 | 2 / 15 | 3 / 6 | 1 / 6 | 44.0 | 0.146 |
| SBERT + LR | 3 / 15 | 12 / 15 | 6 / 6 | 6 / 6 | 32.0 | 0.088 |
| **DeBERTa-v3-base chat only (chosen, 3 seeds)** | 4.7 ± 1.2 / 15 | 11.3 ± 3.1 / 15 | 5.3 ± 0.6 / 6 | 3.7 ± 0.6 / 6 | 25.8 ± 3.3 | 0.390 ± 0.061 |
| Qwen2.5-0.5B + LoRA | 2 / 15 | 14 / 15 | 6 / 6 | 2 / 6 | 3.0 | 0.369 |
| Llama-3.1-8B zero-shot | not run | | | | | |
| Llama-3.1-8B few-shot (2 per class) | not run | | | | | |

## Final real test set, typos in about 20% of the words

Robustness, descriptive only.

| model | scams, right type | scams warned (any type) | legit with a false alarm | legit wrong at the last message | alert time, median | chat macro-F1 |
|---|---|---|---|---|---|---|
| Keyword rules | 1 / 15 | 6 / 15 | 3 / 6 | 2 / 6 | 0.0 | 0.205 |
| TF-IDF + LR | 2 / 15 | 5 / 15 | 6 / 6 | 2 / 6 | 62.0 | 0.177 |
| TF-IDF + LR, no pre-hook prefixes in train | 1 / 15 | 2 / 15 | 2 / 6 | 1 / 6 | 48.0 | 0.146 |
| SBERT + LR | 2 / 15 | 13 / 15 | 6 / 6 | 6 / 6 | 51.0 | 0.067 |
| **DeBERTa-v3-base chat only (chosen, 3 seeds)** | 3.7 ± 0.6 / 15 | 9.7 ± 3.5 / 15 | 5.0 ± 1.0 / 6 | 3.0 ± 1.0 / 6 | 31.7 ± 6.3 | 0.355 ± 0.064 |
| Qwen2.5-0.5B + LoRA | 2 / 15 | 12 / 15 | 5 / 6 | 2 / 6 | 18.0 | 0.258 |
| Llama-3.1-8B zero-shot | not run | | | | | |
| Llama-3.1-8B few-shot (2 per class) | not run | | | | | |

## Final real test set, chat slang

Robustness, descriptive only.

| model | scams, right type | scams warned (any type) | legit with a false alarm | legit wrong at the last message | alert time, median | chat macro-F1 |
|---|---|---|---|---|---|---|
| Keyword rules | 1 / 15 | 8 / 15 | 4 / 6 | 3 / 6 | 0.0 | 0.194 |
| TF-IDF + LR | 3 / 15 | 13 / 15 | 6 / 6 | 3 / 6 | 39.0 | 0.244 |
| TF-IDF + LR, no pre-hook prefixes in train | 3 / 15 | 4 / 15 | 4 / 6 | 2 / 6 | 44.0 | 0.202 |
| SBERT + LR | 3 / 15 | 13 / 15 | 6 / 6 | 5 / 6 | 24.0 | 0.252 |
| **DeBERTa-v3-base chat only (chosen, 3 seeds)** | 5.3 ± 1.2 / 15 | 12.0 ± 2.6 / 15 | 5.7 ± 0.6 / 6 | 3.3 ± 0.6 / 6 | 26.3 ± 6.6 | 0.429 ± 0.077 |
| Qwen2.5-0.5B + LoRA | 2 / 15 | 12 / 15 | 6 / 6 | 2 / 6 | 1.5 | 0.350 |
| Llama-3.1-8B zero-shot | not run | | | | | |
| Llama-3.1-8B few-shot (2 per class) | not run | | | | | |

## Final real test set, without the word scam

Robustness, descriptive only.

| model | scams, right type | scams warned (any type) | legit with a false alarm | legit wrong at the last message | alert time, median | chat macro-F1 |
|---|---|---|---|---|---|---|
| Keyword rules | 1 / 15 | 8 / 15 | 4 / 6 | 3 / 6 | 0.0 | 0.194 |
| TF-IDF + LR | 2 / 15 | 5 / 15 | 6 / 6 | 2 / 6 | 58.5 | 0.177 |
| TF-IDF + LR, no pre-hook prefixes in train | 1 / 15 | 2 / 15 | 2 / 6 | 1 / 6 | 48.0 | 0.146 |
| SBERT + LR | 3 / 15 | 11 / 15 | 6 / 6 | 5 / 6 | 20.0 | 0.233 |
| **DeBERTa-v3-base chat only (chosen, 3 seeds)** | 5.3 ± 1.2 / 15 | 12.0 ± 2.6 / 15 | 5.7 ± 0.6 / 6 | 3.0 ± 1.0 / 6 | 25.0 ± 5.0 | 0.443 ± 0.095 |
| Qwen2.5-0.5B + LoRA | 2 / 15 | 13 / 15 | 5 / 6 | 2 / 6 | 1.5 | 0.354 |
| Llama-3.1-8B zero-shot | not run | | | | | |
| Llama-3.1-8B few-shot (2 per class) | not run | | | | | |
