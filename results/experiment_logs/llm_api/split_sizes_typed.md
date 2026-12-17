# Split sizes

- Input: `data/processed/batch1_judged.jsonl`
- Group mapping: `configs/splits/group_split_seed42.json`
- Prefixes cut to the last 512 tokens (microsoft/deberta-v3-base): 738
- Links in the prefixes: typed (oracle run)

| split | fake_middleman | fake_payment | impersonation | legit | phishing | total |
|---|---:|---:|---:|---:|---:|---:|
| train (chats) | 159 | 150 | 153 | 489 | 163 | 1114 |
| val (chats) | 27 | 27 | 48 | 81 | 48 | 231 |
| test (chats) | 33 | 30 | 38 | 101 | 34 | 236 |
| train (prefixes) | 1809 | 1838 | 1906 | 6371 | 2166 | 14090 |
| val (prefixes) | 347 | 339 | 581 | 1047 | 645 | 2959 |
| test (prefixes) | 466 | 370 | 457 | 1285 | 399 | 2977 |

## Real test set (`data/samples/real_test/real_test_v2.jsonl`)

39 chats, 782 prefixes. Not part of the group split.

| source | label | chats |
|---|---|---:|
| real | fake_middleman | 2 |
| real | impersonation | 10 |
| real | phishing | 9 |
| synthetic_other | legit | 18 |
