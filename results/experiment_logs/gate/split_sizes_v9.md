# Split sizes

- Input: `data/processed/gate/v9_matched.jsonl`
- Group mapping: `configs/splits/group_split_seed42.json`
- Prefixes cut to the last 512 tokens (microsoft/deberta-v3-base): 492
- Links in the prefixes: neutral <LINK>

| split | fake_middleman | fake_payment | impersonation | legit | phishing | total |
|---|---:|---:|---:|---:|---:|---:|
| train (chats) | 33 | 34 | 37 | 103 | 45 | 252 |
| val (chats) | 12 | 5 | 9 | 17 | 11 | 54 |
| test (chats) | 14 | 17 | 11 | 35 | 13 | 90 |
| train (prefixes) | 295 | 312 | 424 | 1181 | 545 | 2757 |
| val (prefixes) | 137 | 67 | 64 | 153 | 95 | 516 |
| test (prefixes) | 186 | 191 | 81 | 440 | 161 | 1059 |

## Real test set (`data/samples/real_test/real_test_v2.jsonl`)

39 chats, 782 prefixes. Not part of the group split.

| source | label | chats |
|---|---|---:|
| real | fake_middleman | 2 |
| real | impersonation | 10 |
| real | phishing | 9 |
| synthetic_other | legit | 18 |
