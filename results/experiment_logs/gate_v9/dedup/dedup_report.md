# Filter 4 - SBERT dedup report

- Input: `data/processed/gate_v9_filtered_f3.jsonl` (472 chats)
- Model: `sentence-transformers/all-MiniLM-L6-v2`, max_seq_length=512, normalized embeddings
- Rule: inside each class, remove a chat if cosine > 0.9 to a kept chat
- Chats longer than 512 tokens (truncated for embedding): 41 (8.7%)
- Output: `data/processed/gate_v9_f4_dedup.jsonl` (472 chats)

## Per class

| label          |   before |   removed |   after |   removed_pct |
|:---------------|---------:|----------:|--------:|--------------:|
| fake_middleman |       69 |         0 |      69 |             0 |
| fake_payment   |       69 |         0 |      69 |             0 |
| impersonation  |       69 |         0 |      69 |             0 |
| legit          |      187 |         0 |     187 |             0 |
| phishing       |       78 |         0 |      78 |             0 |
| TOTAL          |      472 |         0 |     472 |             0 |

## Class share after dedup (%)

| label          |   pct |
|:---------------|------:|
| fake_middleman |  14.6 |
| fake_payment   |  14.6 |
| impersonation  |  14.6 |
| legit          |  39.6 |
| phishing       |  16.5 |

## Cross-class pairs above 0.9 (not removed, check by hand)

0 pairs, see `results/experiment_logs/gate_v9/dedup/dedup_cross_class.csv`

## Nearest-neighbour cosine (same class)

|       |   cosine |
|:------|---------:|
| count |  472     |
| mean  |    0.763 |
| std   |    0.083 |
| min   |    0.433 |
| 25%   |    0.718 |
| 50%   |    0.78  |
| 75%   |    0.828 |
| max   |    0.898 |

Histogram: `results/experiment_logs/gate_v9/dedup/maxsim_hist.png`

## Manual check of 10 removed pairs

See `dedup_manual_review.md`. Result: __/10 near-identical.
