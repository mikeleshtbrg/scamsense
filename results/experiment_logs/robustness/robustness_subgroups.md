# Robustness: subgroups (original input)

### val by generator

| model | v8 (batch 1) (231 chats) | v9 30-60-10 (gate_v9) (54 chats) | v9 45-40-15 (batches 2-3) (472 chats) |
|---|---|---|---|
| Keyword rules | F1 0.757; FA 18.0/81 | F1 0.599; FA 2.0/17 | F1 0.625; FA 30.0/161 |
| TF-IDF + LR | F1 0.991; FA 16.0/81 | F1 1.000; FA 4.0/17 | F1 0.991; FA 25.0/161 |
| SBERT + LR | F1 0.914; FA 41.0/81 | F1 0.927; FA 9.0/17 | F1 0.935; FA 70.0/161 |
| DeBERTa-v3-base chat + events (lr 2e-5, 3 seeds) | F1 1.000 ± 0.000; FA 0.0/81 | F1 1.000 ± 0.000; FA 0.3/17 | F1 0.999 ± 0.002; FA 1.0/161 |
| DeBERTa-v3-base chat only, chosen (lr 2e-5, 3 seeds) | F1 0.998 ± 0.004; FA 0.7/81 | F1 0.984 ± 0.016; FA 0.3/17 | F1 0.996 ± 0.003; FA 3.0/161 |
| Llama-3.1-8B zero-shot v2 | F1 0.504; FA 0.0/81 | F1 0.598; FA 1.0/17 | F1 0.480; FA 4.0/161 |
| Llama-3.1-8B few-shot v2 (2 per class) | F1 0.819; FA 49.0/81 | — | — |

### val by length band (messages)

| model | 1-5 (239 chats) | 6-20 (459 chats) | 21+ (59 chats) |
|---|---|---|---|
| Keyword rules | F1 0.649; FA 5.0/81 | F1 0.685; FA 31.0/151 | F1 0.541; FA 14.0/27 |
| TF-IDF + LR | F1 1.000; FA 10.0/81 | F1 0.988; FA 29.0/151 | F1 0.989; FA 6.0/27 |
| SBERT + LR | F1 0.921; FA 26.0/81 | F1 0.938; FA 78.0/151 | F1 0.826; FA 16.0/27 |
| DeBERTa-v3-base chat + events (lr 2e-5, 3 seeds) | F1 1.000 ± 0.000; FA 0.3/81 | F1 0.999 ± 0.002; FA 0.3/151 | F1 1.000 ± 0.000; FA 0.7/27 |
| DeBERTa-v3-base chat only, chosen (lr 2e-5, 3 seeds) | F1 0.999 ± 0.002; FA 0.7/81 | F1 0.997 ± 0.003; FA 2.0/151 | F1 0.969 ± 0.037; FA 1.3/27 |
| Llama-3.1-8B zero-shot v2 | F1 0.511; FA 0.0/81 | F1 0.506; FA 3.0/151 | F1 0.355; FA 2.0/27 |
| Llama-3.1-8B few-shot v2 (2 per class) | — | F1 0.817; FA 48.0/80 | F1 1.000; FA 1.0/1 |

### xgen_val by generator

| model | deepseek/deepseek-v3.2 (57 chats) | google/gemma-3-27b-it (31 chats) | mistralai/mistral-small-3.2-24b-instruct (31 chats) | qwen/qwen3-235b-a22b-2507 (48 chats) |
|---|---|---|---|---|
| Keyword rules | F1 0.660; FA 3.0/19 | F1 0.757; FA 1.0/6 | F1 0.480; FA 3.0/12 | F1 0.646; FA 2.0/18 |
| TF-IDF + LR | F1 0.687; FA 2.0/19 | F1 0.730; FA 3.0/6 | F1 0.458; FA 7.0/12 | F1 0.762; FA 11.0/18 |
| SBERT + LR | F1 0.481; FA 13.0/19 | F1 0.584; FA 4.0/6 | F1 0.489; FA 12.0/12 | F1 0.453; FA 18.0/18 |
| DeBERTa-v3-base chat + events (lr 2e-5, 3 seeds) | F1 0.794 ± 0.012; FA 0.7/19 | F1 0.847 ± 0.029; FA 0.7/6 | F1 0.833 ± 0.019; FA 0.0/12 | F1 0.816 ± 0.030; FA 2.3/18 |
| DeBERTa-v3-base chat only, chosen (lr 2e-5, 3 seeds) | F1 0.786 ± 0.041; FA 1.3/19 | F1 0.874 ± 0.079; FA 1.0/6 | F1 0.832 ± 0.035; FA 1.0/12 | F1 0.834 ± 0.035; FA 5.3/18 |
| Llama-3.1-8B zero-shot v2 | F1 0.657; FA 2.0/19 | F1 0.696; FA 0.0/6 | F1 0.758; FA 0.0/12 | F1 0.830; FA 0.0/18 |
| Llama-3.1-8B few-shot v2 (2 per class) | F1 0.769; FA 12.0/19 | F1 0.815; FA 5.0/6 | F1 0.821; FA 7.0/12 | F1 0.729; FA 12.0/18 |

### xgen_val by length band (messages)

| model | 1-5 (58 chats) | 6-20 (107 chats) | 21+ (2 chats) |
|---|---|---|---|
| Keyword rules | F1 0.559; FA 0.0/12 | F1 0.702; FA 9.0/42 | F1 1.000; FA 0.0/1 |
| TF-IDF + LR | F1 0.642; FA 4.0/12 | F1 0.738; FA 19.0/42 | F1 1.000; FA 0.0/1 |
| SBERT + LR | F1 0.523; FA 8.0/12 | F1 0.489; FA 38.0/42 | F1 0.000; FA 1.0/1 |
| DeBERTa-v3-base chat + events (lr 2e-5, 3 seeds) | F1 0.677 ± 0.023; FA 0.0/12 | F1 0.877 ± 0.011; FA 3.7/42 | F1 1.000 ± 0.000; FA 0.0/1 |
| DeBERTa-v3-base chat only, chosen (lr 2e-5, 3 seeds) | F1 0.717 ± 0.024; FA 0.0/12 | F1 0.882 ± 0.016; FA 8.7/42 | F1 1.000 ± 0.000; FA 0.0/1 |
| Llama-3.1-8B zero-shot v2 | F1 0.762; FA 0.0/12 | F1 0.699; FA 2.0/42 | F1 1.000; FA 0.0/1 |
| Llama-3.1-8B few-shot v2 (2 per class) | F1 0.894; FA 1.0/12 | F1 0.759; FA 34.0/42 | F1 1.000; FA 1.0/1 |

### real_test by length band (messages)

| model | 1-5 (8 chats) | 6-20 (9 chats) | 21+ (4 chats) |
|---|---|---|---|
| Keyword rules | warned 3.0/8, right type 2.0/8 | warned 5.0/9, right type 5.0/9 | warned 3.0/4, right type 1.0/4 |
| TF-IDF + LR | warned 3.0/8, right type 2.0/8 | warned 7.0/9, right type 7.0/9 | warned 3.0/4, right type 2.0/4 |
| SBERT + LR | warned 7.0/8, right type 4.0/8 | warned 8.0/9, right type 5.0/9 | warned 4.0/4, right type 3.0/4 |
| DeBERTa-v3-base chat + events (lr 2e-5, 3 seeds) | warned 5.3/8, right type 3.7/8 | warned 6.3/9, right type 6.3/9 | warned 2.7/4, right type 1.0/4 |
| DeBERTa-v3-base chat only, chosen (lr 2e-5, 3 seeds) | warned 7.3/8, right type 6.3/8 | warned 7.0/9, right type 7.0/9 | warned 2.7/4, right type 1.0/4 |
| Llama-3.1-8B zero-shot v2 | warned 7.0/8, right type 6.0/8 | warned 6.0/9, right type 5.0/9 | warned 2.0/4, right type 0.0/4 |
| Llama-3.1-8B few-shot v2 (2 per class) | warned 8.0/8, right type 6.0/8 | warned 8.0/9, right type 7.0/9 | warned 4.0/4, right type 1.0/4 |

### real_test by says scam/scammer

| model | no (14 chats) | yes (7 chats) |
|---|---|---|
| Keyword rules | warned 5.0/14, right type 4.0/14 | warned 6.0/7, right type 4.0/7 |
| TF-IDF + LR | warned 7.0/14, right type 6.0/14 | warned 6.0/7, right type 5.0/7 |
| SBERT + LR | warned 12.0/14, right type 6.0/14 | warned 7.0/7, right type 6.0/7 |
| DeBERTa-v3-base chat + events (lr 2e-5, 3 seeds) | warned 8.7/14, right type 7.0/14 | warned 5.7/7, right type 4.0/7 |
| DeBERTa-v3-base chat only, chosen (lr 2e-5, 3 seeds) | warned 11.3/14, right type 10.3/14 | warned 5.7/7, right type 4.0/7 |
| Llama-3.1-8B zero-shot v2 | warned 10.0/14, right type 9.0/14 | warned 5.0/7, right type 2.0/7 |
| Llama-3.1-8B few-shot v2 (2 per class) | warned 13.0/14, right type 11.0/14 | warned 7.0/7, right type 3.0/7 |

### real_test by platform

| model | discord (9 chats) | steam (12 chats) |
|---|---|---|
| Keyword rules | warned 6.0/9, right type 3.0/9 | warned 5.0/12, right type 5.0/12 |
| TF-IDF + LR | warned 6.0/9, right type 4.0/9 | warned 7.0/12, right type 7.0/12 |
| SBERT + LR | warned 9.0/9, right type 5.0/9 | warned 10.0/12, right type 7.0/12 |
| DeBERTa-v3-base chat + events (lr 2e-5, 3 seeds) | warned 6.7/9, right type 3.3/9 | warned 7.7/12, right type 7.7/12 |
| DeBERTa-v3-base chat only, chosen (lr 2e-5, 3 seeds) | warned 7.3/9, right type 4.7/9 | warned 9.7/12, right type 9.7/12 |
| Llama-3.1-8B zero-shot v2 | warned 7.0/9, right type 4.0/9 | warned 8.0/12, right type 7.0/12 |
| Llama-3.1-8B few-shot v2 (2 per class) | warned 9.0/9, right type 5.0/9 | warned 11.0/12, right type 9.0/12 |
