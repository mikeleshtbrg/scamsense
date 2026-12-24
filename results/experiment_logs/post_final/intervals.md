# 95% intervals, final set and dev set

Descriptive, added after the final run. Script: `src/evaluation/final_intervals.py`. Bootstrap over chats (10,000 draws, seed 42), each chat is the mean over the seeds. Counts of chats; [low, high].

## final: 15 scams, 6 legit chats

| model | right type /15 | any warning /15 | false alarm /6 | flagged at the last message /6 | macro-F1 |
|---|---|---|---|---|---|
| Keyword rules | 1.0 [0.0, 3.0] | 8.0 [4.0, 12.0] | 4.0 [2.0, 6.0] | 3.0 [1.0, 5.0] | 0.194 [0.038, 0.422] |
| TF-IDF + LR | 2.0 [0.0, 5.0] | 5.0 [2.0, 9.0] | 6.0 [6.0, 6.0] | 2.0 [0.0, 4.0] | 0.177 [0.075, 0.339] |
| TF-IDF + LR, no pre-hook | 1.0 [0.0, 3.0] | 2.0 [0.0, 5.0] | 1.0 [0.0, 3.0] | 1.0 [0.0, 3.0] | 0.146 [0.082, 0.284] |
| MiniLM + LR | 3.0 [0.0, 6.0] | 11.0 [7.0, 14.0] | 6.0 [6.0, 6.0] | 5.0 [3.0, 6.0] | 0.233 [0.036, 0.484] |
| Llama zero-shot | 3.0 [0.0, 6.0] | 3.0 [0.0, 6.0] | 3.0 [1.0, 5.0] | 0.0 [0.0, 0.0] | 0.232 [0.148, 0.413] |
| Llama few-shot | 9.0 [5.0, 13.0] | 14.0 [12.0, 15.0] | 6.0 [6.0, 6.0] | 4.0 [2.0, 6.0] | 0.438 [0.252, 0.741] |
| Qwen + LoRA | 2.0 [0.0, 5.0] | 13.0 [10.0, 15.0] | 5.0 [3.0, 6.0] | 2.0 [0.0, 4.0] | 0.354 [0.156, 0.576] |
| DeBERTa (3 seeds) | 5.3 [2.0, 9.0] | 11.7 [9.7, 13.3] | 5.7 [5.0, 6.0] | 3.3 [1.3, 5.3] | 0.432 [0.217, 0.643] |

| paired difference, chats | value | 95% interval | draws above 0 |
|---|---|---|---|
| DeBERTa - Llama few-shot, right type | -3.7 | [-8.3, +1.0] | 6% |
| DeBERTa - Llama few-shot, false alarm | -0.3 | [-1.0, +0.0] | 0% |
| DeBERTa - Llama zero-shot, right type | +2.3 | [-3.0, +7.7] | 78% |
| DeBERTa - Llama zero-shot, false alarm | +2.7 | [+0.7, +5.0] | 98% |

## dev: 21 scams, 18 legit chats

| model | right type /21 | any warning /21 | false alarm /18 | flagged at the last message /18 | macro-F1 |
|---|---|---|---|---|---|
| Keyword rules | 8.0 [4.0, 12.0] | 11.0 [7.0, 15.0] | 4.0 [1.0, 8.0] | 4.0 [1.0, 8.0] | 0.333 [0.246, 0.499] |
| TF-IDF + LR | 11.0 [6.0, 15.0] | 13.0 [9.0, 17.0] | 8.0 [4.0, 12.0] | 3.0 [0.0, 6.0] | 0.464 [0.346, 0.700] |
| TF-IDF + LR, no pre-hook | 6.0 [2.0, 10.0] | 6.0 [2.0, 10.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.364 [0.282, 0.526] |
| MiniLM + LR | 12.0 [7.0, 16.0] | 19.0 [16.0, 21.0] | 13.0 [9.0, 16.0] | 10.0 [6.0, 14.0] | 0.448 [0.302, 0.616] |
| Llama zero-shot | 11.0 [7.0, 15.0] | 15.0 [11.0, 19.0] | 1.0 [0.0, 3.0] | 0.0 [0.0, 0.0] | 0.549 [0.424, 0.803] |
| Llama few-shot | 14.0 [10.0, 18.0] | 20.0 [18.0, 21.0] | 8.0 [4.0, 12.0] | 1.0 [0.0, 3.0] | 0.718 [0.521, 0.906] |
| Qwen + LoRA | 15.0 [11.0, 19.0] | 18.0 [15.0, 21.0] | 3.0 [0.0, 6.0] | 2.0 [0.0, 5.0] | 0.599 [0.486, 0.879] |
| DeBERTa (3 seeds) | 14.3 [10.7, 17.7] | 17.0 [14.0, 19.7] | 3.7 [1.0, 7.0] | 2.3 [0.0, 5.0] | 0.600 [0.513, 0.855] |

| paired difference, chats | value | 95% interval | draws above 0 |
|---|---|---|---|
| DeBERTa - Llama few-shot, right type | +0.3 | [-4.3, +5.0] | 51% |
| DeBERTa - Llama few-shot, false alarm | -4.3 | [-7.7, -1.3] | 0% |
| DeBERTa - Llama zero-shot, right type | +3.3 | [+0.3, +6.7] | 98% |
| DeBERTa - Llama zero-shot, false alarm | +2.7 | [+0.3, +5.7] | 99% |

6 of 6 has no bootstrap width. Exact (Clopper-Pearson) 95% interval for 6 of 6: 54% to 100%.
