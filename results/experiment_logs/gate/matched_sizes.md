# Matched training data

- A = v8: `data/processed/batch1_judged.jsonl`
- B = v9: `data/processed/gate_v9_judged.jsonl`
- seed 42; in every (split, class) cell the larger side is sampled down

| split | class | v8 before | v9 before | both after |
|---|---|---:|---:|---:|
| train | legit | 489 | 103 | 103 |
| train | fake_middleman | 159 | 33 | 33 |
| train | fake_payment | 150 | 34 | 34 |
| train | phishing | 163 | 45 | 45 |
| train | impersonation | 153 | 37 | 37 |
| val | legit | 81 | 17 | 17 |
| val | fake_middleman | 27 | 12 | 12 |
| val | fake_payment | 27 | 5 | 5 |
| val | phishing | 48 | 11 | 11 |
| val | impersonation | 48 | 9 | 9 |
| test | legit | 101 | 35 | 35 |
| test | fake_middleman | 33 | 14 | 14 |
| test | fake_payment | 30 | 17 | 17 |
| test | phishing | 34 | 13 | 13 |
| test | impersonation | 38 | 11 | 11 |
| train | all | 1114 | 252 | 252 |
| val | all | 231 | 54 | 54 |
| test | all | 236 | 90 | 90 |
