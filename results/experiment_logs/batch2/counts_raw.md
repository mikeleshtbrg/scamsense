# batch2: raw chats by class

- configs: 1300 (s44_00001 .. s44_01300, file order, configs used by earlier runs skipped)
- prompt v9, few-shots configs/fewshots_v3.json, configs sha256 5b2001a9
- API requests: 1405; tokens in 3,358,112, out 1,483,946
- chats file: data/raw/synthetic/chats_seed44_batch2.jsonl

| class | configs | accepted | accepted % | rejected on attempt 1 |
|---|---:|---:|---:|---:|
| legit | 509 | 508 | 99.8 | 23 (5%) |
| fake_middleman | 211 | 209 | 99.1 | 14 (7%) |
| fake_payment | 189 | 188 | 99.5 | 10 (5%) |
| phishing | 198 | 197 | 99.5 | 15 (8%) |
| impersonation | 193 | 190 | 98.4 | 20 (10%) |
| total | 1300 | 1292 | 99.4 | 82 (6%) |

Raw counts before filters 1-3, dedup and the judge.
