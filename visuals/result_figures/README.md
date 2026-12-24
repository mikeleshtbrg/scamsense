# Result figures

Drawn from the saved predictions by [`src/evaluation/plot_result_figures.py`](../../src/evaluation/plot_result_figures.py).
No model is run. To draw them again, from the repo root:

```
python -m src.evaluation.plot_result_figures
```

The model is the chat-only DeBERTa-v3-base, 3 seeds, plain prediction without a threshold. The **dev set** (21 real scams,
18 legit chats written by other LLMs) was used for the choices. The **final set** (15 real scams, 6 real legit chats) was
opened once. The two are always shown apart. Source of the numbers:
[`results/experiment_logs/final/`](../../results/experiment_logs/final/).

| figure | caption |
|---|---|
| `results_three_sets.png` | **Scams that end with the right type, on three sets.** DeBERTa: 506.7 of 509 on the synthetic test split, 14.3 of 21 on dev, 5.3 of 15 on the final set (mean of 3 seeds). Few-shot Llama finds more on the final set (9 of 15) and flags all 6 legit chats there. The sets hold different scam types, so the drop has more than one possible cause. Macro-F1 is not compared between the sets, because they do not have the same classes. |
| `confusion_matrices.png` | **Dev and final, last message of each chat, mean number of chats over 3 seeds.** Of the 11 final fake middleman chats, 5.7 are called impersonation, 2.7 are right and 2.7 are called legit. The final set has no phishing and one impersonation chat, dev has no fake payment. On dev, the gold labels of test_15 and test_39 are borderline. |
| `f1_by_class.png` | **F1 per class and per scam family.** In-trade scams: fake middleman and fake payment. Account theft: phishing and impersonation. The strong dev result comes from account theft (19 of its 21 scams), the final set is almost only in-trade scams (14 of 15). Rows with 1-3 chats are counts, not a measure. |
| `false_alarms.png` | **Legit chats flagged as a scam.** At any message: 3.7 of 18 on dev, 5.7 of 6 on the final set. Still flagged at the last message: 2.3 of 18 and 3.3 of 6. The final chats are longer, which gives more chances for a false alarm. In the first 22 messages only (the longest dev legit chat), it is still 3 of 6. On dev, test_43, test_48 and test_56 are flagged in every seed, test_53 and test_58 only in seed 43. |
| `alert_time.png` | **Messages between the hook and the first right prediction that stays.** Median 0 on dev and 25 ± 5 on the final set, only over the scams found with the right type. The hook is approximate: the annotators chose the same message in 3 of the 12 final chats that both called a scam. In fake middleman chats it is the first message that offers the middleman. In test_23, test_27 and test_28, which are cut before the request, it is the first false staff claim. The model reads the last 512 tokens: at the last message of the chat, the hook is no longer in the input in 9 of the 15 final scams, against 2.9% of the scams in the synthetic dataset. |
| `examples_final.png` | **One late warning and four failures of the final set, prediction after every message.** One bar is one seed, and the axis is the message number. All five end the same way in every seed. Eight fake middleman chats end as impersonation in at least one seed. In 5 of them the middleman is presented as Steam or Valve staff or as an admin, and in final_21 as an official-looking inspection service. In final_13 the right type stays from message 146, 141 and 146 (by seed), after the hook (102) and before the item is requested (150). In the two impersonation errors shown here (final_03, final_18) nobody claims to be staff, so the staff claim cannot be the only reason. |
| `examples_dev.png` | **Three failures on the development sets.** An honest story read as impersonation, a scam that is only a link, and a chat with two scam signs. More: [`results/error_analysis/`](../../results/error_analysis/). |
| `training_curves.png` | **Loss and macro-F1 during training of the chosen model.** Val loss rises while val macro-F1 stays near its maximum. Val keeps the scam messages before the hook, which were removed from train. Val macro-F1 cannot separate the settings, so they were chosen on chats of other LLMs. |
| `ablation_events.png` | **Chat only against chat + events, dev sets only.** Without the [EVENT] lines, macro-F1 on the real scams goes from 0.44 to 0.55. Most of the gain is in phishing and in scams of 1-5 messages. On chats of other LLMs the two are close. |
| `scam_scores_dev.png` | **Highest scam score of each dev chat.** The false alarms (red) get scores above 0.99, like the scams. This is why an alert threshold was not adopted. |

`funnel_*.png`: how many chats were left after each filter, for each batch of the synthetic data.
