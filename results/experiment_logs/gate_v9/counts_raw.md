# gate_v9: raw chats by class

- configs: 500 (s43_00001 .. s43_00500, file order, configs used by earlier runs skipped)
- prompt v9, few-shots configs/fewshots_v3.json, configs sha256 bc2ecdf0
- API requests: 595; tokens in 1,425,074, out 640,745
- chats file: data/raw/synthetic/chats_seed43_gate_v9.jsonl

| class | configs | accepted | accepted % | rejected on attempt 1 |
|---|---:|---:|---:|---:|
| legit | 194 | 187 | 96.4 | 21 (11%) |
| fake_middleman | 77 | 69 | 89.6 | 11 (14%) |
| fake_payment | 74 | 69 | 93.2 | 11 (15%) |
| phishing | 80 | 78 | 97.5 | 9 (11%) |
| impersonation | 75 | 69 | 92.0 | 10 (13%) |
| total | 500 | 472 | 94.4 | 62 (12%) |

Raw counts before filters 1-3, dedup and the judge.
