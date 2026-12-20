# Split sizes

- Input: `data/processed/v1.0/chats.jsonl`
- Group mapping: `configs/splits/group_split_seed42.json`
- Prefixes cut to the last 512 tokens (microsoft/deberta-v3-base): 3906
- Links in the prefixes: neutral <LINK>

| split | fake_middleman | fake_payment | impersonation | legit | phishing | total |
|---|---:|---:|---:|---:|---:|---:|
| train (chats) | 466 | 480 | 470 | 1490 | 558 | 3464 |
| val (chats) | 121 | 103 | 138 | 259 | 136 | 757 |
| test (chats) | 122 | 120 | 136 | 351 | 131 | 860 |
| train (prefixes) | 4489 | 4829 | 4833 | 17500 | 6060 | 37711 |
| val (prefixes) | 1212 | 1045 | 1358 | 2948 | 1668 | 8231 |
| test (prefixes) | 1400 | 1209 | 1265 | 4124 | 1381 | 9379 |

## Real test set (`data/samples/real_test/real_test_v2.jsonl`)

39 chats, 782 prefixes. Not part of the group split.

| source | label | chats |
|---|---|---:|
| real | fake_middleman | 2 |
| real | impersonation | 10 |
| real | phishing | 9 |
| synthetic_other | legit | 18 |
