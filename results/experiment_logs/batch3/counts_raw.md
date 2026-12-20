# batch3: raw chats by class

- configs: 2500 (s44_01301 .. s44_03800, file order, configs used by earlier runs skipped)
- prompt v9, few-shots configs/fewshots_v3.json, configs sha256 5b2001a9
- API requests: 2946; tokens in 7,057,558, out 3,155,541
- chats file: data/raw/synthetic/chats_seed44_batch3.jsonl

| class | configs | accepted | accepted % | rejected on attempt 1 |
|---|---:|---:|---:|---:|
| legit | 1005 | 1004 | 99.9 | 55 (5%) |
| fake_middleman | 356 | 354 | 99.4 | 33 (9%) |
| fake_payment | 371 | 368 | 99.2 | 46 (12%) |
| phishing | 383 | 381 | 99.5 | 47 (12%) |
| impersonation | 385 | 380 | 98.7 | 66 (17%) |
| total | 2500 | 2487 | 99.5 | 247 (10%) |

Raw counts before filters 1-3, dedup and the judge.
