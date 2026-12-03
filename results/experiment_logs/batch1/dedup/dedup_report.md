# Filter 4 - SBERT dedup report

- Input: `data/processed/batch1_filtered_f3.jsonl` (1998 chats)
- Model: `sentence-transformers/all-MiniLM-L6-v2`, max_seq_length=512, normalized embeddings
- Rule: inside each class, remove a chat if cosine > 0.9 to a kept chat
- Chats longer than 512 tokens (truncated for embedding): 183 (9.2%)
- Output: `data/processed/batch1_f4_dedup.jsonl` (1940 chats)

## Per class

| label          |   before |   removed |   after |   removed_pct |
|:---------------|---------:|----------:|--------:|--------------:|
| fake_middleman |      303 |        21 |     282 |          6.93 |
| fake_payment   |      269 |        15 |     254 |          5.58 |
| impersonation  |      288 |         0 |     288 |          0    |
| legit          |      850 |        17 |     833 |          2    |
| phishing       |      288 |         5 |     283 |          1.74 |
| TOTAL          |     1998 |        58 |    1940 |          2.9  |

## Class share after dedup (%)

| label          |   pct |
|:---------------|------:|
| fake_middleman |  14.5 |
| fake_payment   |  13.1 |
| impersonation  |  14.8 |
| legit          |  42.9 |
| phishing       |  14.6 |

## Cross-class pairs above 0.9 (not removed, check by hand)

0 pairs, see `results/experiment_logs/batch1/dedup/dedup_cross_class.csv`

## Nearest-neighbour cosine (same class)

|       |   cosine |
|:------|---------:|
| count | 1998     |
| mean  |    0.843 |
| std   |    0.045 |
| min   |    0.647 |
| 25%   |    0.818 |
| 50%   |    0.851 |
| 75%   |    0.875 |
| max   |    0.932 |

Histogram: `results/experiment_logs/batch1/dedup/maxsim_hist.png`

## Manual check of 10 removed pairs

See `dedup_manual_review.md`. Result: 0/10 near-identical copies; the removed chats are same-scenario repeats (same item, trick and hook sentence). Threshold kept at 0.9.
