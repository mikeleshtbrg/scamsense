# Synthetic test weighted to the type mix of the final set

Descriptive, added after the final run. No model, setting or label was changed. Counts are mean over seeds.
Script: `src/evaluation/post_final_slices.py`.

## Scams with the right type

| model | fake_middleman | fake_payment | phishing | impersonation | synthetic test, own mix | synthetic test, final mix | final set |
|---|---|---|---|---|---|---|---|
| DeBERTa (3 seeds) | 99.5% of 122 | 99.4% of 120 | 99.7% of 131 | 99.5% of 136 | 99.5% | 99.5% | 35.6% |
| Llama zero-shot | 68.0% of 122 | 46.7% of 120 | 25.2% of 131 | 36.0% of 136 | 43.4% | 61.6% | 20.0% |
| Llama few-shot | 99.2% of 122 | 95.0% of 120 | 84.0% of 131 | 66.2% of 136 | 85.5% | 96.1% | 60.0% |

Final mix: 11 fake_middleman, 3 fake_payment, 1 impersonation.
