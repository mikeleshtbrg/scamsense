# DeBERTa-v3 on dataset v1.0: alert threshold on the chat-only model, 3 seeds

**Decision: no threshold. The final run uses the plain prediction (argmax).**

The same check as `deberta_v1_threshold.md`, now on the model that continues: chat only,
`deberta_v1_lr2e5_noev_s42` / `_s43` / `_s44`. It flags 3.7 of the 18 real legit chats on average (cap: 2). A prefix
gets an alert only if `1 - p(legit) >= tau`. `tau` is chosen per seed on the legit chats of val and xgen_val, never on
the dev set. The rule and the condition for adopting the threshold were committed before the run:
`deberta_v1_threshold_rule.md` (addendum).

Run: 22.12.2026, Kaggle, inference only, about 80 s per seed, `notebooks/09_deberta_threshold.ipynb`. The `[EVENT]`
lines are removed first, as in training. Check: the argmax of the new probabilities gives the saved prediction on every
prefix of every set, in all 3 seeds.

## Choice of tau

| seed | tau | xgen_val legit alerts at tau (cap 2/55) | val legit alerts at tau (cap 10% of 259) | rule met |
|---|---|---|---|---|
| 42 | 0.98 | 2 | 1 | yes |
| 43 | 0.99 | 15 | 7 | no |
| 44 | 0.99 | 5 | 2 | no |

No value on the grid 0.50-0.99 meets the xgen_val cap for seeds 43 and 44, so they keep 0.99, as the rule says.

## Per seed

| seed | mode | tau | val alerts /259 | xgen_val F1 | xgen alerts /55 | real F1 | real scams found /21 | real legit alerts /18 | short scams found /7 | alert time median (mean) |
|---|---|---|---|---|---|---|---|---|---|---|
| 42 | argmax | - | 2 | 0.843 | 3 | 0.547 | 14 | 3 | 5 | 0.0 (-1.86) |
| 42 | threshold | 0.98 | 1 | 0.841 | 2 | 0.519 | 13 | 3 | 4 | 0.0 (-2.08) |
| 43 | argmax | - | 8 | 0.811 | 17 | 0.607 | 16 | 5 | 7 | 0.0 (-1.62) |
| 43 | threshold | 0.99 | 7 | 0.785 | 15 | 0.588 | 15 | 5 | 6 | 0.0 (-1.33) |
| 44 | argmax | - | 2 | 0.818 | 6 | 0.505 | 13 | 3 | 4 | 0.0 (-2.15) |
| 44 | threshold | 0.99 | 2 | 0.819 | 5 | 0.505 | 13 | 3 | 4 | 0.0 (-2.00) |

## Mean ± sd over the 3 seeds

| mode | tau | xgen_val F1 | xgen alerts /55 | real F1 | real scams found /21 | real legit alerts /18 | short scams found /7 | alert time median |
|---|---|---|---|---|---|---|---|---|
| argmax (no threshold) | - | 0.824 ± 0.017 | 8.7 ± 7.4 | 0.553 ± 0.051 | 14.3 ± 1.5 | 3.7 ± 1.2 | 5.3 ± 1.5 | 0.0 ± 0.0 |
| threshold | 0.99 ± 0.01 | 0.815 ± 0.028 | 7.3 ± 6.8 | 0.537 ± 0.044 | 13.7 ± 1.2 | 3.7 ± 1.2 | 4.7 ± 1.2 | 0.0 ± 0.0 |
| Llama-3.1-8B zero-shot v2 (one run) | - | 0.732 | 2 | 0.446 | 11 | 1 | 5 | 0.0 |

## The rule, applied

| condition | needed | result | met |
|---|---|---|---|
| mean real legit alerts drop by at least 1 of 18 | 2.7 or less | 3.7 -> 3.7 | no |
| mean real scams found drop by no more than 1 of 21 | 13.3 or more | 14.3 -> 13.7 | yes |

Both conditions are required, so the threshold is not used.

## What it shows

- **No false alarm on a real legit chat is removed, in any seed.** The model is almost certain on them. The highest
  `1 - p(legit)` of each flagged chat is above 0.9999 in seeds 42 and 44 (test_43, test_48, test_56) and between 0.993 and
  0.9999 in seed 43 (the same three, and test_53, test_58). The other real legit chats stay below 0.03.
- **What it does remove is short scams.** Two are lost: test_31 in seed 42 (phishing, 2 messages, highest score 0.85)
  and test_22 in seed 43 (impersonation, 1 message, 0.986). With so little text the model is less sure, so a higher bar
  drops exactly the chats that are hardest to catch early.
- **A different tau would not fix it.** In seeds 42 and 43 the lost scam scores lower than every flagged legit chat,
  so any tau that removes a false alarm loses that scam as well.
- **On chats from other LLMs it helps a little** (8.7 -> 7.3 of 55), mostly from seed 43, which still flags 15.

## Limits

The dev set has 18 legit chats (written by other LLMs) and 21 real scams, so one chat moves a count by about 5%. The model goes to the final run
above the false-alarm cap (3.7 against 2 of 18), and this is reported as a limitation. `final_test_v1` was not used here.

Files: `threshold_noev_runs.csv`, `threshold_noev_summary.csv`, `threshold_noev_curve.csv`,
`results/predictions/<run>_<set>_probs.csv`, `results/predictions/<run>_thr_<set>.csv`,
`results/metrics/<run>_thr_<set>.json`.
