# DeBERTa-v3 on dataset v1.0: alert threshold over 3 seeds

The config that continues (lr 2e-5, no class weights; `deberta_v1_lr2e5_s42` / `_s43` / `_s44`) flags 3 of the 18
real legit chats in every seed (cap: 2). This checks whether a higher bar for an alert, `1 - p(legit) >= tau`,
brings it under the cap without training again. The rule was written and committed before any probability was
computed: `deberta_v1_threshold_rule.md`. `tau` is chosen per seed on the legit chats of val and xgen_val only.

Probabilities: computed once on Kaggle (2x T4, inference only, about 75 s per seed) from the saved best weights
with `notebooks/09_deberta_threshold.ipynb` and `src/evaluation/deberta_threshold.py`. Check: their argmax gives
the saved predictions on every prefix of every set (one exception: 2 of 8,231 val prefixes of seed 43, fp16
rounding; no chat-level number changes).
Files: `threshold_runs.csv` (per seed and mode), `threshold_summary.csv` (mean and sd, ddof=1),
`threshold_curve.csv` (every tau: alerts on the calibration sets), `results/predictions/<run>_<set>_probs.csv`,
`results/predictions/<run>_thr_<set>.csv`, `results/metrics/<run>_thr_<set>.json`.

## Outcome by the rule

| seed | tau | xgen_val legit alerts at tau | val legit alerts at tau | rule met |
|---|---|---|---|---|
| 42 | 0.99 | 3/55 | 1/259 | no |
| 43 | 0.99 | 3/55 | 2/259 | no |
| 44 | 0.99 | 1/55 | 1/259 | yes (only at 0.99) |

No value on the grid 0.50-0.99 brings seeds 42 and 43 to the Llama level on xgen_val (2/55), so by rule 4 they keep
0.99 and are reported as they are. The grid is not extended after the fact.

## Per seed

| run | mode | tau | val alerts /259 | xgen_val F1 | xgen alerts /55 | real F1 | real scams found /21 | real legit alerts /18 | short scams found /7 | alert time median (mean) |
|---|---|---|---|---|---|---|---|---|---|---|
| seed 42 | argmax | - | 1 | 0.805 | 3 | 0.433 | 11 | 3 | 3 | 0.0 (-2.45) |
| seed 42 | threshold | 0.99 | 1 | 0.797 | 3 | 0.433 | 11 | 3 | 3 | 0.0 (-2.45) |
| seed 43 | argmax | - | 2 | 0.810 | 5 | 0.486 | 12 | 3 | 3 | 0.0 (-2.17) |
| seed 43 | threshold | 0.99 | 2 | 0.815 | 3 | 0.486 | 12 | 3 | 3 | 0.0 (-2.17) |
| seed 44 | argmax | - | 1 | 0.813 | 3 | 0.402 | 10 | 3 | 2 | 0.0 (-2.5) |
| seed 44 | threshold | 0.99 | 1 | 0.805 | 1 | 0.418 | 10 | 3 | 2 | 0.0 (-2.5) |

## Mean ± sd over the 3 seeds

| mode | tau | xgen_val F1 | xgen alerts /55 | real F1 | real scams found /21 | real legit alerts /18 | short scams found /7 | alert time median |
|---|---|---|---|---|---|---|---|---|
| argmax (no threshold) | - | 0.809 ± 0.004 | 3.7 ± 1.2 | 0.440 ± 0.043 | 11.0 ± 1.0 | 3.0 ± 0.0 | 2.7 ± 0.6 | 0.0 ± 0.0 |
| threshold | 0.99 ± 0.00 | 0.806 ± 0.009 | 2.3 ± 1.2 | 0.446 ± 0.036 | 11.0 ± 1.0 | 3.0 ± 0.0 | 2.7 ± 0.6 | 0.0 ± 0.0 |
| Llama-3.1-8B zero-shot v2 (one run) | - | 0.732 | 2 | 0.446 | 11 | 1 | 5 | 0.0 |

## What it shows

- **The threshold does not move the real legit alerts: 3/18 in every seed, with and without it.** The cap of 2/18 is
  not reached by a threshold.
- **The three chats are flagged with near-certainty.** The highest `1 - p(legit)` over the prefixes of test_43,
  test_48 and test_56 is at least 0.9997 in every seed (0.99999 in seeds 42 and 43). The other 15 real legit chats
  stay below 0.0001. So these are not borderline calls: the model is as sure about them as about the real scams it
  finds (median highest `1 - p(legit)` on the real scams: 0.9998-1.0). No threshold separates them from the scams.
- **The threshold costs almost nothing either.** No real scam is lost, the short scams stay at 2.7/7, the alert time
  does not move, and xgen_val F1 changes by less than its sd. It removes 1.3 xgen legit alerts on average.
- **The probabilities are not calibrated.** Almost every prediction is near 0 or near 1 (`threshold_curve.csv`:
  the alerts on the calibration sets barely change between 0.50 and 0.99). A softmax score of a fine-tuned
  classifier is a ranking, not a probability; a threshold on it can only help where the model is unsure, and here
  it rarely is.
- **Conclusion:** the three alerts come from what the model learned about these long legit chats (all three are
  labeled impersonation), not from where the decision line sits. Fixing them needs a change to the model or the
  data, and the error analysis of these three chats is where to look. The model is reported with the false-alarm
  limitation (3/18 on legit chats written by other models), next to Llama (1/18).
