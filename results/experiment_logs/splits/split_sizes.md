# Split sizes

- Input: `data/processed/batch1_filtered_f3.jsonl` minus `results/experiment_logs/batch1/dedup/dedup_pairs.csv`
- Group mapping: `configs/splits/group_split_seed42.json`
- Prefixes cut to the last 512 tokens (microsoft/deberta-v3-base): 961

| split | fake_middleman | fake_payment | impersonation | legit | phishing | total |
|---|---:|---:|---:|---:|---:|---:|
| train (chats) | 206 | 179 | 189 | 583 | 193 | 1350 |
| val (chats) | 33 | 36 | 54 | 112 | 52 | 287 |
| test (chats) | 43 | 39 | 45 | 138 | 38 | 303 |
| train (prefixes) | 2498 | 2266 | 2476 | 7629 | 2654 | 17523 |
| val (prefixes) | 440 | 488 | 664 | 1432 | 700 | 3724 |
| test (prefixes) | 627 | 504 | 555 | 1789 | 470 | 3945 |

## Real test set (`data/samples/real_test/real_test_v2.jsonl`)

39 chats, 782 prefixes. Not part of the group split.

| source | label | chats |
|---|---|---:|
| real | fake_middleman | 2 |
| real | impersonation | 9 |
| real | phishing | 10 |
| synthetic_other | legit | 18 |
