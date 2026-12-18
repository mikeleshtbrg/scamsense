# Filter 4 - SBERT dedup report

- Input: `data/processed/batch2_filtered_f3.jsonl` (1238 chats)
- Model: `sentence-transformers/all-MiniLM-L6-v2`, max_seq_length=512, normalized embeddings
- Rule: inside each class, remove a chat if cosine > 0.9 to a kept chat
- Chats longer than 512 tokens (truncated for embedding): 168 (13.6%)
- Output: `data/processed/batch2_f4_dedup.jsonl` (1236 chats)

## Per class

| label          |   before |   removed |   after |   removed_pct |
|:---------------|---------:|----------:|--------:|--------------:|
| fake_middleman |      195 |         0 |     195 |          0    |
| fake_payment   |      176 |         1 |     175 |          0.57 |
| impersonation  |      171 |         0 |     171 |          0    |
| legit          |      508 |         1 |     507 |          0.2  |
| phishing       |      188 |         0 |     188 |          0    |
| TOTAL          |     1238 |         2 |    1236 |          0.16 |

## Class share after dedup (%)

| label          |   pct |
|:---------------|------:|
| fake_middleman |  15.8 |
| fake_payment   |  14.2 |
| impersonation  |  13.8 |
| legit          |  41   |
| phishing       |  15.2 |

## Cross-class pairs above 0.9 (not removed, check by hand)

1 pairs, see `results/experiment_logs/batch2/dedup/dedup_cross_class.csv`

## Nearest-neighbour cosine (same class)

|       |   cosine |
|:------|---------:|
| count | 1238     |
| mean  |    0.769 |
| std   |    0.082 |
| min   |    0.392 |
| 25%   |    0.708 |
| 50%   |    0.777 |
| 75%   |    0.843 |
| max   |    0.915 |

Histogram: `results/experiment_logs/batch2/dedup/maxsim_hist.png`

## Manual check of 10 removed pairs

See `dedup_manual_review.md`. Result: __/10 near-identical.
