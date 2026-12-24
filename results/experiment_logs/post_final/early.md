# How early, one relabeled chat, and the events ablation

Descriptive, added after the final run. No model was run and no label or prediction was changed.
Script: `src/evaluation/post_final_early.py`.

## Right type at or before the hook, and kept to the last message

| model | set | scams | right type at or before the hook | per seed |
|---|---|---|---|---|
| Keyword rules | synthetic test | 509 | 274.0 | 274 |
| Keyword rules | dev | 21 | 6.0 | 6 |
| Keyword rules | final | 15 | 1.0 | 1 |
| TF-IDF + LR | synthetic test | 509 | 497.0 | 497 |
| TF-IDF + LR | dev | 21 | 9.0 | 9 |
| TF-IDF + LR | final | 15 | 0.0 | 0 |
| TF-IDF + LR, no pre-hook | synthetic test | 509 | 483.0 | 483 |
| TF-IDF + LR, no pre-hook | dev | 21 | 3.0 | 3 |
| TF-IDF + LR, no pre-hook | final | 15 | 0.0 | 0 |
| MiniLM + LR | synthetic test | 509 | 432.0 | 432 |
| MiniLM + LR | dev | 21 | 9.0 | 9 |
| MiniLM + LR | final | 15 | 0.0 | 0 |
| Llama zero-shot | synthetic test | 509 | 109.0 | 109 |
| Llama zero-shot | dev | 21 | 9.0 | 9 |
| Llama zero-shot | final | 15 | 0.0 | 0 |
| Llama few-shot | synthetic test | 509 | 380.0 | 380 |
| Llama few-shot | dev | 21 | 12.0 | 12 |
| Llama few-shot | final | 15 | 2.0 | 2 |
| Qwen + LoRA | synthetic test | 509 | 505.0 | 505 |
| Qwen + LoRA | dev | 21 | 12.0 | 12 |
| Qwen + LoRA | final | 15 | 1.0 | 1 |
| DeBERTa (3 seeds) | synthetic test | 509 | 504.3 | 507, 499, 507 |
| DeBERTa (3 seeds) | dev | 21 | 12.3 | 11, 14, 12 |
| DeBERTa (3 seeds) | final | 15 | 1.0 | 1, 1, 1 |

The one final scam that DeBERTa names in time, in every seed, is `final_10`. With its earlier label it is 0 of 15.

## Final set and `final_10`

`final_10` is the only impersonation chat, so it is one quarter of the 4-class macro-F1. Both of us changed its label from fake_middleman to impersonation in commit b0b1da4, before any model predicted this set.

| model | right type /15 | per seed | right type /15, old label | macro-F1 | macro-F1 without final_10 | macro-F1, old label |
|---|---|---|---|---|---|---|
| Keyword rules | 1.0 | 1 | 1.0 | 0.194 | 0.267 | 0.258 |
| TF-IDF + LR | 2.0 | 2 | 2.0 | 0.177 | 0.243 | 0.229 |
| TF-IDF + LR, no pre-hook | 1.0 | 1 | 1.0 | 0.146 | 0.2 | 0.19 |
| MiniLM + LR | 3.0 | 3 | 3.0 | 0.233 | 0.311 | 0.306 |
| Llama zero-shot | 3.0 | 3 | 3.0 | 0.232 | 0.317 | 0.3 |
| Llama few-shot | 9.0 | 9 | 9.0 | 0.438 | 0.584 | 0.572 |
| Qwen + LoRA | 2.0 | 2 | 1.0 | 0.354 | 0.389 | 0.389 |
| DeBERTa (3 seeds) | 5.3 | 4, 6, 6 | 4.3 | 0.432 | 0.492 | 0.484 |

## Hook against the first request for the item

The hook of a fake middleman chat is the first proposal of the middleman (`docs/labeling_guide.md`). In 6 of the 11 chats the request to send the item comes much later. The request messages were read by hand after the run.

| chat | messages | hook | item request | gap | right type stays from (seeds 42, 43, 44) | seeds in time for the request |
|---|---|---|---|---|---|---|
| final_04 | 80 | 19 | 77 | 58 | -, -, - | 0 |
| final_06 | 117 | 28 | 67 | 39 | 112, 106, 62 | 1 |
| final_13 | 155 | 102 | 150 | 48 | 146, 141, 146 | 3 |
| final_16 | 75 | 10 | 58 | 48 | -, -, - | 0 |
| final_17 | 99 | 50 | 99 | 49 | -, 83, 97 | 2 |
| final_20 | 121 | 34 | 114 | 80 | -, -, - | 0 |

## Events ablation on the dev set

Paired bootstrap over chats (10,000 draws, seed 42), each chat is the mean over the seeds. The 21 scams are real, the 18 legit chats were written by LLMs. The dev set was used to choose the chat-only model.

| dev set | of | with events, seeds 42, 43, 44 | chat only, seeds 42, 43, 44 | mean difference | 95% interval |
|---|---|---|---|---|---|
| right type | 21 | 11, 12, 10 | 14, 16, 13 | +3.3 | [+1.3, +5.3] |
| false alarm | 18 | 3, 3, 3 | 3, 5, 3 | +0.7 | [+0.0, +1.7] |
