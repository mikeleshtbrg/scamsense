# batch1: raw chats by class

- configs: 2000 (s42_00005 .. s42_02209, file order, configs used by earlier runs skipped)
- prompt v8, few-shots configs/fewshots_v2.json, configs sha256 88a0779b
- API requests: 2202; tokens in 4,538,968, out 2,116,451
- chats file: data/raw/synthetic/chats_seed42_batch1.jsonl

| class | configs | accepted | accepted % | rejected on attempt 1 |
|---|---:|---:|---:|---:|
| legit | 850 | 850 | 100.0 | 47 (6%) |
| fake_middleman | 303 | 303 | 100.0 | 20 (7%) |
| fake_payment | 270 | 270 | 100.0 | 18 (7%) |
| phishing | 289 | 289 | 100.0 | 34 (12%) |
| impersonation | 288 | 288 | 100.0 | 32 (11%) |
| total | 2000 | 2000 | 100.0 | 151 (8%) |

Raw counts before filters 1-3, dedup and the judge.
