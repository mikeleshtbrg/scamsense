# gate_v9: generation check

- log: `results/experiment_logs/generation_log_gate_v9.jsonl`, configs: `configs/sampled/configs_seed43_n6000.jsonl`
- configs in the batch: 500, accepted: 472, API requests: 595

## Rejected on the first attempt, by length band

| length band | configs | rejected on attempt 1 | accepted in the end |
|---|---:|---:|---:|
| short | 147 | 15 (10%) | 135 |
| normal | 304 | 24 (8%) | 302 |
| long | 49 | 23 (47%) | 35 |
| all | 500 | 62 (12%) | 472 |

| class | short | normal | long |
|---|---:|---:|---:|
| legit | 0/55 | 9/116 | 12/23 |
| fake_middleman | 5/21 | 4/51 | 2/5 |
| fake_payment | 5/23 | 5/50 | 1/1 |
| phishing | 2/25 | 3/42 | 4/13 |
| impersonation | 3/23 | 3/45 | 4/7 |

Cells: rejected on attempt 1 / configs.

Most common first-attempt reasons per band:

- short: missing speakers (13), image=warn needs [image] from <USER_WARN> only, got [] (1), length N != N (1)
- normal: bad output (10), length N != N (8), image=partner_real needs [image] from <USER_N> only, got ['< (3), schema (2)
- long: length N != N (12), bad output (8), scam_word=false but a scam/fraud/fake word appears (2), schema (1)

## Hook in message 1 (accepted scam chats)

- all scam chats: 48/285 (17%)
- short chats (1-5 messages): 35/80 (44%)
- real dev set for comparison: 9/21 (43%)

## Length and cost

- messages per accepted chat: mean 11.2, median 11.0
- tokens: input 1,425,074, output 640,745 -> about $1.64 at $0.25/$2.0 per million (check the real price in Azure Cost Management)
