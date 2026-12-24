# How early, with few-shot Llama and TF-IDF as baselines

Descriptive, added after the final run. No model was run and no label or prediction was changed.
Script: `src/evaluation/post_final_v4.py`.

- **By the hook, and kept:** the last prediction is right, and the unbroken run of right predictions that ends there starts at or before the hook.
- **At the hook message:** the prediction at the hook message is the right type. It may change later.
- **One message before the hook:** only scams whose hook comes after message 1.

| model | set | scams | by the hook, and kept | at the hook message | scams with a hook after message 1 | right type one message before the hook | any warning one message before the hook |
|---|---|---|---|---|---|---|---|
| DeBERTa (3 seeds) | synthetic test | 509 | 504.3 | 506.3 | 426 | 129.7 | 132.0 |
| DeBERTa (3 seeds) | dev | 21 | 12.3 | 13.0 | 12 | 3.3 | 5.7 |
| DeBERTa (3 seeds) | final | 15 | 1.0 | 1.7 | 15 | 1.0 | 2.3 |
| Llama few-shot | synthetic test | 509 | 380.0 | 457.0 | 426 | 83.0 | 110.0 |
| Llama few-shot | dev | 21 | 12.0 | 15.0 | 12 | 2.0 | 5.0 |
| Llama few-shot | final | 15 | 2.0 | 9.0 | 15 | 3.0 | 10.0 |
| TF-IDF + LR | synthetic test | 509 | 497.0 | 498.0 | 426 | 278.0 | 320.0 |
| TF-IDF + LR | dev | 21 | 9.0 | 10.0 | 12 | 4.0 | 5.0 |
| TF-IDF + LR | final | 15 | 0.0 | 1.0 | 15 | 1.0 | 4.0 |

DeBERTa is the mean of 3 seeds. In the final set few-shot Llama also warns in all 6 legit chats, so a warning before the hook is not proof that it found the scam.
