# Alert time: the stable right type, and the first warning of any type

Descriptive, added after the final run. No model, setting or label was changed. Counts are mean over seeds.
Script: `src/evaluation/post_final_slices.py`.

## First message from which the right type stays (only scams that end with the right type)

| model | set | scams | n | right type at the end | median (messages after the hook) | at or before the hook |
|---|---|---|---|---|---|---|
| DeBERTa (3 seeds) | dev | all | 21 | 14.3 | 0.0 | 12.3 |
| DeBERTa (3 seeds) | dev | hook after message 1 | 12 | 7.0 | 0.0 | 5.3 |
| DeBERTa (3 seeds) | final | all | 15 | 5.3 | 25.0 | 1.0 |
| Llama zero-shot | dev | all | 21 | 11.0 | 0.0 | 9.0 |
| Llama zero-shot | dev | hook after message 1 | 12 | 4.0 | 0.0 | 3.0 |
| Llama zero-shot | final | all | 15 | 3.0 | 52.0 | 0.0 |
| Llama few-shot | dev | all | 21 | 14.0 | 0.0 | 12.0 |
| Llama few-shot | dev | hook after message 1 | 12 | 7.0 | 0.0 | 6.0 |
| Llama few-shot | final | all | 15 | 9.0 | 11.0 | 2.0 |

## First warning of any scam type, even if it later goes away or has the wrong type

| model | set | scams | n | ever warned | median (messages after the hook) | before the hook | at the hook | after the hook | never warned |
|---|---|---|---|---|---|---|---|---|---|
| DeBERTa (3 seeds) | dev | all | 21 | 18.7 | 0.0 | 6.0 | 11.3 | 1.3 | 2.3 |
| DeBERTa (3 seeds) | dev | hook after message 1 | 12 | 10.3 | -3.0 | 6.0 | 3.3 | 1.0 | 1.7 |
| DeBERTa (3 seeds) | final | all | 15 | 14.0 | 1.8 | 4.7 | 1.7 | 7.7 | 1.0 |
| Llama zero-shot | dev | all | 21 | 17.0 | 0.0 | 3.0 | 11.0 | 3.0 | 4.0 |
| Llama zero-shot | dev | hook after message 1 | 12 | 9.0 | 0.0 | 3.0 | 3.0 | 3.0 | 3.0 |
| Llama zero-shot | final | all | 15 | 13.0 | 10.0 | 2.0 | 0.0 | 11.0 | 2.0 |
| Llama few-shot | dev | all | 21 | 20.0 | 0.0 | 9.0 | 10.0 | 1.0 | 1.0 |
| Llama few-shot | dev | hook after message 1 | 12 | 11.0 | -8.0 | 9.0 | 1.0 | 1.0 | 1.0 |
| Llama few-shot | final | all | 15 | 15.0 | -24.0 | 14.0 | 0.0 | 1.0 | 0.0 |

An early first warning is not proof that the model saw the scam: it also warns in legit chats (DeBERTa: 5.7 of 6 on the final set, 3.7 of 18 on dev).
