# Filter 4 - SBERT dedup report

- Input: `data/processed/batch3_filtered_f3.jsonl` (2487 chats)
- Model: `sentence-transformers/all-MiniLM-L6-v2`, max_seq_length=512, normalized embeddings
- Rule: inside each class, remove a chat if cosine > 0.9 to a kept chat
- Chats longer than 512 tokens (truncated for embedding): 381 (15.3%)
- Output: `data/processed/batch3_f4_dedup.jsonl` (2456 chats)

## Per class

| label          |   before |   removed |   after |   removed_pct |
|:---------------|---------:|----------:|--------:|--------------:|
| fake_middleman |      354 |        12 |     342 |          3.39 |
| fake_payment   |      368 |        14 |     354 |          3.8  |
| impersonation  |      380 |         1 |     379 |          0.26 |
| legit          |     1004 |         3 |    1001 |          0.3  |
| phishing       |      381 |         1 |     380 |          0.26 |
| TOTAL          |     2487 |        31 |    2456 |          1.25 |

## Class share after dedup (%)

| label          |   pct |
|:---------------|------:|
| fake_middleman |  13.9 |
| fake_payment   |  14.4 |
| impersonation  |  15.4 |
| legit          |  40.8 |
| phishing       |  15.5 |

## Cross-class pairs above 0.9 (not removed, check by hand)

6 pairs, see `results/experiment_logs/batch3/dedup/dedup_cross_class.csv`

## Nearest-neighbour cosine (same class)

|       |   cosine |
|:------|---------:|
| count | 2487     |
| mean  |    0.79  |
| std   |    0.077 |
| min   |    0.444 |
| 25%   |    0.742 |
| 50%   |    0.799 |
| 75%   |    0.853 |
| max   |    0.924 |

Histogram: `results/experiment_logs/batch3/dedup/maxsim_hist.png`

## Manual check of 10 removed pairs

See `dedup_manual_review.md`. Result: __/10 near-identical.
