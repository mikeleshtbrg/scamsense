# Filter 4 - SBERT dedup report

- Input: `data/samples/dedup_pilot.jsonl` (194 chats)
- Model: `sentence-transformers/all-MiniLM-L6-v2`, max_seq_length=512, normalized embeddings
- Rule: inside each class, remove a chat if cosine > 0.9 to a kept chat
- Chats longer than 512 tokens (truncated for embedding): 14 (7.2%)
- Output: `data/samples/dedup_pilot/kept.jsonl` (193 chats)

## Per class

| label          |   before |   removed |   after |   removed_pct |
|:---------------|---------:|----------:|--------:|--------------:|
| fake_middleman |       38 |         0 |      38 |          0    |
| fake_payment   |       40 |         0 |      40 |          0    |
| impersonation  |       38 |         0 |      38 |          0    |
| legit          |       39 |         0 |      39 |          0    |
| phishing       |       39 |         1 |      38 |          2.56 |
| TOTAL          |      194 |         1 |     193 |          0.52 |

## Class share after dedup (%)

| label          |   pct |
|:---------------|------:|
| fake_middleman |  19.7 |
| fake_payment   |  20.7 |
| impersonation  |  19.7 |
| legit          |  20.2 |
| phishing       |  19.7 |

## Cross-class pairs above 0.9 (not removed, check by hand)

0 pairs, see `results/experiment_logs/dedup_pilot/dedup_cross_class.csv`

## Nearest-neighbour cosine (same class)

|       |   cosine |
|:------|---------:|
| count |  194     |
| mean  |    0.797 |
| std   |    0.058 |
| min   |    0.585 |
| 25%   |    0.764 |
| 50%   |    0.804 |
| 75%   |    0.838 |
| max   |    0.902 |

Histogram: `results/experiment_logs/dedup_pilot/hist.png`

## Manual check of 10 removed pairs

See `dedup_manual_review.md`. Result: 1/1 removed pair accepted, 3/3 pairs below the threshold correctly kept (only 1 pair was above 0.9). Threshold stays 0.9.
