# Equal input: the baselines on the same input as the chosen DeBERTa

Descriptive, added after the final run. Val, other-LLM and dev chats only; the final set was not used.
Script: `src/evaluation/equal_input_baselines.py`. DeBERTa: mean of 3 seeds. One seed for the others.

| model | input | scam prefixes in train | val F1 | val false alarms /259 | other LLMs F1 | other LLMs false alarms /55 | dev right type /21 | dev any warning /21 | dev false alarms /18 | dev F1 real scams | dev F1 all 39 chats |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TF-IDF + LR | chat + events | all | 0.991 | 45 | 0.718 | 23 | 11 | 13 | 8 | 0.407 | 0.464 |
| TF-IDF + LR | chat + events | from the hook on | 0.994 | 0 | 0.573 | 0 | 6 | 6 | 0 | 0.250 | 0.364 |
| TF-IDF + LR | chat only | all | 0.982 | 53 | 0.714 | 19 | 11 | 13 | 6 | 0.407 | 0.464 |
| TF-IDF + LR | chat only | from the hook on | 0.993 | 1 | 0.610 | 0 | 8 | 10 | 0 | 0.267 | 0.391 |
| MiniLM + LR | chat + events | all | 0.928 | 120 | 0.507 | 47 | 12 | 19 | 13 | 0.505 | 0.448 |
| MiniLM + LR | chat only | all | 0.900 | 138 | 0.551 | 45 | 13 | 21 | 12 | 0.455 | 0.444 |
| MiniLM + LR | chat only | from the hook on | 0.937 | 33 | 0.648 | 15 | 11 | 13 | 7 | 0.421 | 0.434 |
| DeBERTa-v3 (3 seeds) | chat + events | from the hook on | 0.999 | 1.3 | 0.809 | 3.7 | 11 | 14.3 | 3 | 0.440 | 0.492 |
| **DeBERTa-v3 (3 seeds, chosen)** | chat only | from the hook on | 0.996 | 4 | 0.824 | 8.7 | 14.3 | 17 | 3.7 | 0.553 | 0.600 |

DeBERTa (chosen) minus the baseline on dev, in chats, with a 95% bootstrap interval over chats:

| baseline, chat only | scam prefixes in train | right type | false alarms |
|---|---|---|---|
| TF-IDF + LR | all | +3.3 [-1.0, +7.7] | -2.3 [-7.0, +2.0] |
| TF-IDF + LR | from the hook on | +6.3 [+1.7, +10.7] | +3.7 [+1.0, +7.0] |
| MiniLM + LR | all | +1.3 [-2.0, +4.3] | -8.3 [-12.7, -4.0] |
| MiniLM + LR | from the hook on | +3.3 [-0.7, +7.3] | -3.3 [-7.0, -0.3] |
