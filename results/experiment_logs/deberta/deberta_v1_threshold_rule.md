# DeBERTa-v3 on dataset v1.0: alert threshold, rule written before the probabilities were computed

Written on 21.12.2026, before any class probability of these runs was looked at. The saved predictions only hold
the argmax label, so the probabilities are computed once from the saved weights (inference only, no training).

## Why a threshold

The config that continues is lr 2e-5 without class weights (`deberta_v1_lr2e5_s42` / `_s43` / `_s44`). It flags
3 of the 18 real legit chats in every seed (cap: 2), and the alerts fall on the same three long legit chats
(test_43, test_48, test_56; see `deberta_v1_seeds.md`). The model is stable across seeds, so retraining is not
expected to move these chats; a higher bar for an alert is the only change that does not need a new run.

## Rule

1. With the threshold, a prefix gets an alert only if `1 - p(legit) >= tau`; the alert's class is the scam class
   with the highest probability. Otherwise the prefix is legit. Without the threshold = the saved argmax labels.
2. `tau` is chosen per run on the calibration sets only: the legit chats of `val` (259) and `xgen_val` (55).
   `real_test` is never used to choose it.
3. `tau` = the smallest value on the grid 0.50, 0.51, ..., 0.99 for which
   (a) at most 2 of the 55 xgen_val legit chats get an alert at any prefix (the level of Llama-3.1-8B zero-shot v2,
       2/55), and
   (b) at most 10% of the val legit chats get an alert at any prefix (the val cap used for every DeBERTa choice).
   Alerts only go down as `tau` goes up, so the smallest such value keeps as many scam alerts as possible.
4. If no value on the grid meets (a) and (b), the run keeps 0.99 and this is reported as it is.
5. After `tau` is fixed, it is applied once to val, xgen_val and real_test. The real legit cap (2 of 18) is checked
   on the result, not used to move `tau`.

## Reporting

For each seed and as mean ± sd over the 3 seeds (sample sd, ddof=1), with and without the threshold: `tau`,
xgen_val chat macro-F1, xgen alerts /55, real chat macro-F1, real scams found /21, real legit alerts /18, short real
scams (1-2 messages) found /7, and alert time (exact, median over the detected real scams). A threshold delays
alerts and can drop the short scams, so the alert time and the short-scam count are reported next to the alert
counts. No conclusion is drawn from a difference of one or two chats.

## Real test set

Only the dev set (`real_test_v2`, 39 chats: 21 scams, 18 legit). The 21 new real chats (`final_test_v1`) stay
untouched for the final run.

## Files

Script: `src/evaluation/deberta_threshold.py` (`predict` on the GPU, `analyze` on the CPU).
Notebook: `notebooks/09_deberta_threshold.ipynb`.

## Addendum: the chat-only runs

Added after the rule above was applied to the chat + events runs and before any class probability of the chat-only
runs was computed. The DeBERTa that continues is now chat only (`deberta_v1_lr2e5_noev_s42` / `_s43` / `_s44`), so the
same rule is applied to it with nothing changed: the same grid, the same two caps, `tau` chosen per run on val and
xgen_val legit chats only. The `[EVENT]` lines are removed from every set first, as in training.

The threshold is used in the final run only if it lowers the mean number of real legit alerts by at least 1 of 18 (from
3.7 to 2.7 or less) and the mean number of real scams found does not drop by more than 1 of 21. Otherwise the plain
prediction (argmax) is used. A smaller drop in alerts is less than one chat and is treated as noise.

Tables: `threshold_noev_curve.csv`, `threshold_noev_runs.csv`, `threshold_noev_summary.csv`.
