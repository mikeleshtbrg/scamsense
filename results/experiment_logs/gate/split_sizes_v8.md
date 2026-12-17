# Split sizes

- Input: `data/processed/gate/v8_matched.jsonl`
- Group mapping: `configs/splits/group_split_seed42.json`
- Prefixes cut to the last 512 tokens (microsoft/deberta-v3-base): 422
- Links in the prefixes: neutral <LINK>

| split | fake_middleman | fake_payment | impersonation | legit | phishing | total |
|---|---:|---:|---:|---:|---:|---:|
| train (chats) | 33 | 34 | 37 | 103 | 45 | 252 |
| val (chats) | 12 | 5 | 9 | 17 | 11 | 54 |
| test (chats) | 14 | 17 | 11 | 35 | 13 | 90 |
| train (prefixes) | 347 | 449 | 505 | 1364 | 608 | 3273 |
| val (prefixes) | 131 | 71 | 98 | 219 | 152 | 671 |
| test (prefixes) | 198 | 202 | 139 | 439 | 144 | 1122 |

## Real test set (`data/samples/real_test/real_test_v2.jsonl`)

39 chats, 782 prefixes. Not part of the group split.

| source | label | chats |
|---|---|---:|
| real | fake_middleman | 2 |
| real | impersonation | 10 |
| real | phishing | 9 |
| synthetic_other | legit | 18 |
