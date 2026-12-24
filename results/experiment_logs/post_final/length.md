# Chat length and the 512-token input

Descriptive, added after the final run. No model, setting or label was changed. Counts are mean over seeds.
Script: `src/evaluation/post_final_slices.py`.

## Synthetic test, by chat length

| model | messages | scams | right type | share |
|---|---|---|---|---|
| DeBERTa (3 seeds) | 1-5 | 171 | 170.7 | 99.8% |
| DeBERTa (3 seeds) | 6-20 | 301 | 300.0 | 99.7% |
| DeBERTa (3 seeds) | 21+ | 37 | 36.0 | 97.3% |
| Llama zero-shot | 1-5 | 171 | 74.0 | 43.3% |
| Llama zero-shot | 6-20 | 301 | 135.0 | 44.9% |
| Llama zero-shot | 21+ | 37 | 12.0 | 32.4% |
| Llama few-shot | 1-5 | 171 | 149.0 | 87.1% |
| Llama few-shot | 6-20 | 301 | 259.0 | 86.0% |
| Llama few-shot | 21+ | 37 | 27.0 | 73.0% |

## Is the hook message still in the input at the last message?

| model | set | hook at the last message | scams | right type | share | any warning |
|---|---|---|---|---|---|---|
| DeBERTa (3 seeds) | synthetic test | in the input | 492 | 490.7 | 99.7% | 491.0 |
| DeBERTa (3 seeds) | synthetic test | outside the input | 17 | 16.0 | 94.1% | 17.0 |
| DeBERTa (3 seeds) | synthetic test | in the input, 21+ messages | 22 | 22.0 | 100.0% | 22.0 |
| DeBERTa (3 seeds) | final set | in the input | 6 | 2.7 | 44.4% | 4.7 |
| DeBERTa (3 seeds) | final set | outside the input | 9 | 2.7 | 29.6% | 7.0 |
| Llama zero-shot | synthetic test | in the input | 492 | 219.0 | 44.5% | 260.0 |
| Llama zero-shot | synthetic test | outside the input | 17 | 2.0 | 11.8% | 6.0 |
| Llama zero-shot | synthetic test | in the input, 21+ messages | 22 | 11.0 | 50.0% | 11.0 |
| Llama zero-shot | final set | in the input | 6 | 1.0 | 16.7% | 1.0 |
| Llama zero-shot | final set | outside the input | 9 | 2.0 | 22.2% | 2.0 |
| Llama few-shot | synthetic test | in the input | 492 | 425.0 | 86.4% | 478.0 |
| Llama few-shot | synthetic test | outside the input | 17 | 10.0 | 58.8% | 17.0 |
| Llama few-shot | synthetic test | in the input, 21+ messages | 22 | 19.0 | 86.4% | 21.0 |
| Llama few-shot | final set | in the input | 6 | 4.0 | 66.7% | 6.0 |
| Llama few-shot | final set | outside the input | 9 | 5.0 | 55.6% | 8.0 |

