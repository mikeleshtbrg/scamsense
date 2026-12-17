# Old vs new generator on the real dev set

| Model | Trained on | Real scams, right type | Right type: phishing · impersonation · middleman | Real scams, warned (any type) | Macro-F1 real (3 types) | False alarms, other-LLM legit | Right type at or before the hook | False alarms, own val legit |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| TF-IDF + LR | v8 | 9/21 | 0/9 · 9/10 · 0/2 | 11/21 | 0.286 | 4/18 | 7/21 | 24% |
| TF-IDF + LR | v9 | 8/21 | 1/9 · 7/10 · 0/2 | 9/21 | 0.326 | 4/18 | 5/21 | 12% |
| MiniLM + LR | v8 | 16/21 | 7/9 · 9/10 · 0/2 | 21/21 | 0.564 | 13/18 | 15/21 | 47% |
| MiniLM + LR | v9 | 13/21 | 4/9 · 9/10 · 0/2 | 17/21 | 0.491 | 13/18 | 11/21 | 53% |
| DeBERTa-v3 · mean of 3 seeds | v8 | 9.7/21 (sd 0.9) | 0.7/9 · 9/10 · 0/2 | 12.7/21 | 0.322 | 5/18 | 6.7/21 | 27% |
| DeBERTa-v3 · mean of 3 seeds | v9 | 10.7/21 (sd 3.3) | 2.7/9 · 8/10 · 0/2 | 14.3/21 | 0.384 | 8.7/18 | 7.7/21 | 14% |
