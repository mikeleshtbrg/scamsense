# Robustness: perturbed input (change from the original input in brackets)

### val

| model | orig chat macro-F1 | noev (change) | typo10 (change) | typo20 (change) | slang (change) |
|---|---|---|---|---|---|
| Keyword rules | 0.677; FA 50/259 | 0.677 (+0.000); FA 50/259 | 0.663 (-0.014); FA 47/259 | 0.625 (-0.053); FA 49/259 | 0.672 (-0.006); FA 50/259 |
| TF-IDF + LR | 0.991; FA 45/259 | 0.985 (-0.006); FA 59/259 | 0.989 (-0.002); FA 48/259 | 0.987 (-0.005); FA 45/259 | 0.982 (-0.010); FA 73/259 |
| SBERT + LR | 0.928; FA 120/259 | 0.894 (-0.034); FA 156/259 | 0.902 (-0.026); FA 143/259 | 0.886 (-0.042); FA 163/259 | 0.873 (-0.055); FA 190/259 |
| DeBERTa-v3-base chat + events (lr 2e-5, 3 seeds) | 0.999 ± 0.001; FA 1.3/259 (sd 0.6) | 0.995 ± 0.007 (-0.005); FA 2.3/259 (sd 1.5) | 0.999 ± 0.002 (-0.000); FA 2.0/259 (sd 1.0) | 0.998 ± 0.003 (-0.001); FA 1.3/259 (sd 1.2) | 0.997 ± 0.000 (-0.002); FA 2.0/259 (sd 1.0) |
| DeBERTa-v3-base chat only, chosen (lr 2e-5, 3 seeds) | 0.996 ± 0.003; FA 4.0/259 (sd 3.5) | 0.996 ± 0.003 (+0.000); FA 4.0/259 (sd 3.5) | 0.995 ± 0.004 (-0.002); FA 5.7/259 (sd 4.6) | 0.989 ± 0.005 (-0.007); FA 8.0/259 (sd 5.0) | 0.981 ± 0.004 (-0.015); FA 16.0/259 (sd 4.6) |
| Llama-3.1-8B zero-shot v2 | 0.502; FA 5/259 | 0.528 (+0.026); FA 6/259 | — | — | — |
| Llama-3.1-8B few-shot v2 (2 per class) | 0.819; FA 49/81 | — | — | — | — |

### xgen_val

| model | orig chat macro-F1 | typo10 (change) | typo20 (change) | slang (change) |
|---|---|---|---|---|
| Keyword rules | 0.654; FA 9/55 | 0.622 (-0.032); FA 6/55 | 0.608 (-0.046); FA 10/55 | 0.654 (+0.000); FA 9/55 |
| TF-IDF + LR | 0.718; FA 23/55 | 0.687 (-0.031); FA 24/55 | 0.660 (-0.057); FA 21/55 | 0.740 (+0.022); FA 26/55 |
| SBERT + LR | 0.507; FA 47/55 | 0.472 (-0.035); FA 48/55 | 0.430 (-0.077); FA 48/55 | 0.531 (+0.024); FA 48/55 |
| DeBERTa-v3-base chat + events (lr 2e-5, 3 seeds) | 0.809 ± 0.004; FA 3.7/55 (sd 1.2) | 0.790 ± 0.021 (-0.020); FA 4.0/55 (sd 1.7) | 0.749 ± 0.024 (-0.060); FA 3.3/55 (sd 2.3) | 0.817 ± 0.016 (+0.008); FA 5.3/55 (sd 1.5) |
| DeBERTa-v3-base chat only, chosen (lr 2e-5, 3 seeds) | 0.824 ± 0.017; FA 8.7/55 (sd 7.4) | 0.798 ± 0.021 (-0.026); FA 8.3/55 (sd 7.8) | 0.765 ± 0.057 (-0.059); FA 7.0/55 (sd 6.9) | 0.822 ± 0.030 (-0.002); FA 9.7/55 (sd 5.5) |
| Llama-3.1-8B zero-shot v2 | 0.732; FA 2/55 | — | 0.749 (+0.017); FA 7/55 | 0.770 (+0.038); FA 2/55 |
| Llama-3.1-8B few-shot v2 (2 per class) | 0.804; FA 36/55 | — | — | — |

### real_test

| model | orig F1 between types (real scams) | typo10 (change) | typo20 (change) | slang (change) | noscam (change) |
|---|---|---|---|---|---|
| Keyword rules | 0.267; warned 11/21; FA other 4/18 | 0.246 (-0.021); warned 10/21; FA other 4/18 | 0.579 (+0.312); warned 11/21; FA other 4/18 | 0.267 (+0.000); warned 11/21; FA other 4/18 | 0.267 (+0.000); warned 11/21; FA other 4/18 |
| TF-IDF + LR | 0.407; warned 13/21; FA other 8/18 | 0.407 (+0.000); warned 13/21; FA other 9/18 | 0.407 (+0.000); warned 13/21; FA other 9/18 | 0.491 (+0.084); warned 15/21; FA other 8/18 | 0.407 (+0.000); warned 13/21; FA other 9/18 |
| SBERT + LR | 0.505; warned 19/21; FA other 13/18 | 0.435 (-0.070); warned 19/21; FA other 16/18 | 0.444 (-0.061); warned 20/21; FA other 18/18 | 0.589 (+0.084); warned 21/21; FA other 15/18 | 0.505 (+0.000); warned 19/21; FA other 12/18 |
| DeBERTa-v3-base chat + events (lr 2e-5, 3 seeds) | 0.440 ± 0.042; warned 14.3/21 (sd 1.2); FA other 3.0/18 | 0.408 ± 0.023 (-0.033); warned 14.0/21 (sd 1.0); FA other 3.0/18 | 0.469 ± 0.034 (+0.028); warned 15.0/21 (sd 1.0); FA other 3.3/18 (sd 0.6) | 0.436 ± 0.043 (-0.005); warned 14.7/21 (sd 1.2); FA other 3.0/18 | 0.440 ± 0.042 (+0.000); warned 14.3/21 (sd 1.2); FA other 3.0/18 |
| DeBERTa-v3-base chat only, chosen (lr 2e-5, 3 seeds) | 0.553 ± 0.052; warned 17.0/21; FA other 3.7/18 (sd 1.2) | 0.536 ± 0.059 (-0.017); warned 16.7/21 (sd 0.6); FA other 3.7/18 (sd 1.2) | 0.544 ± 0.056 (-0.010); warned 16.7/21 (sd 0.6); FA other 4.0/18 (sd 1.0) | 0.540 ± 0.028 (-0.013); warned 17.3/21 (sd 0.6); FA other 3.7/18 (sd 1.2) | 0.553 ± 0.052 (+0.000); warned 17.0/21; FA other 3.7/18 (sd 1.2) |
| Llama-3.1-8B zero-shot v2 | 0.446; warned 15/21; FA other 1/18 | — | 0.653 (+0.207); warned 15/21; FA other 1/18 | 0.368 (-0.078); warned 12/21; FA other 1/18 | 0.650 (+0.204); warned 14/21; FA other 1/18 |
| Llama-3.1-8B few-shot v2 (2 per class) | 0.698; warned 20/21; FA other 8/18 | — | — | — | — |
