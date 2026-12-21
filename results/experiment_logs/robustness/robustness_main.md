# Robustness: main table

| model | val (GPT-5-mini) chat F1 | val without [EVENT] | xgen_val (other LLMs) chat F1 | real: F1 between types | real: warned | real: right type | real: alert time (median, right type) | false alarms val | false alarms val without [EVENT] | false alarms xgen_val legit | false alarms synthetic_other (legit by other LLMs) | false alarms real legit | drop val -> real | drop val without [EVENT] -> real |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Keyword rules | 0.677 | 0.677 | 0.654 | 0.267 | 11/21 | 8/21 | 0.0 | 19% | 19% | 9/55 | 4/18 | not measured (0 real legit chats) | 0.411 | 0.411 |
| TF-IDF + LR | 0.991 | 0.985 | 0.718 | 0.407 | 13/21 | 11/21 | 0.0 | 17% | 23% | 23/55 | 8/18 | not measured (0 real legit chats) | 0.584 | 0.578 |
| SBERT + LR | 0.928 | 0.894 | 0.507 | 0.505 | 19/21 | 12/21 | 0.0 | 46% | 60% | 47/55 | 13/18 | not measured (0 real legit chats) | 0.423 | 0.389 |
| DeBERTa-v3-base chat + events (lr 2e-5, 3 seeds) | 0.999 ± 0.001 | 0.995 ± 0.007 | 0.809 ± 0.004 | 0.440 ± 0.042 | 14.3/21 (sd 1.2) | 11.0/21 (sd 1.0) | 0.0 ± 0.0 | 1% ± 0% | 1% ± 1% | 3.7/55 (sd 1.2) | 3.0/18 | not measured (0 real legit chats) | 0.559 | 0.554 |
| DeBERTa-v3-base chat only, chosen (lr 2e-5, 3 seeds) | 0.996 ± 0.003 | 0.996 ± 0.003 | 0.824 ± 0.017 | 0.553 ± 0.052 | 17.0/21 | 14.3/21 (sd 1.5) | 0.0 ± 0.0 | 2% ± 1% | 2% ± 1% | 8.7/55 (sd 7.4) | 3.7/18 (sd 1.2) | not measured (0 real legit chats) | 0.443 | 0.443 |
| Llama-3.1-8B zero-shot v2 | 0.502 | 0.528 | 0.732 | 0.446 | 15/21 | 11/21 | 0.0 | 2% | 2% | 2/55 | 1/18 | not measured (0 real legit chats) | 0.056 | 0.082 |
| Llama-3.1-8B few-shot v2 (2 per class) * | 0.819 | — | 0.804 | 0.698 | 20/21 | 14/21 | 0.0 | 60% | — | 36/55 | 8/18 | not measured (0 real legit chats) | 0.120 | — |

DeBERTa: mean ± sd over seeds 42/43/44 (counts are means). The chat-only DeBERTa (the model that continues) is trained and evaluated without [EVENT] lines, so its val column is already val without [EVENT]. F1 = chat-level macro-F1 (last prefix). real = the real scam chats of the real test set (dev, 21 chats); F1 between types = macro-F1 over the scam classes present there. warned = the last prediction is a scam class; right type = the last prediction is the gold class; alert time = k of the first prefix from which the right type stays, minus the hook message. false alarms = legit chats with at least one prefix predicted as a scam. synthetic_other = 18 legit chats written with other LLMs, kept in the real test file. * = val of batch 1 only (231 chats), not v1.0
