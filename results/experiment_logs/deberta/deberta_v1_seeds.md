# DeBERTa-v3 on dataset v1.0: lr 2e-5 over 3 seeds

Two configs, seeds 42 / 43 / 44: lr 2e-5 with class weights (chosen on seed 42 in the grid) and lr 2e-5 without.
Seed 42 is the grid run; seeds 43 and 44 were trained on Kaggle (2x T4, one run per GPU, 35-52 min per run) with
`notebooks/08_deberta_v1_seeds.ipynb`. Same code, data and settings as the grid (`deberta_v1_choice.md`).
The rule was written and committed before seeds 43 and 44 were trained: `deberta_v1_seeds_rule.md`.
Files: `seeds_runs.csv` (per seed), `seeds_summary.csv` (mean and sd), `seeds_real_by_chat.csv` (every real_test chat,
last-prefix label of every run). Script: `src/evaluation/deberta_seeds_table.py`. sd is the sample sd (ddof=1).

## Per seed

| run | stopped at epoch | val alarms | xgen_val F1 | xgen alarms | real F1 | real scams found | real legit alarms | xgen fake_middleman recall | under cap |
|---|---|---|---|---|---|---|---|---|---|
| class weights, seed 42 | 2.0 | 0/259 | 0.693 | 2/55 | 0.418 | 10/21 | 1/18 | 0.455 | yes |
| class weights, seed 43 | 3.0 | 4/259 | 0.836 | 10/55 | 0.478 | 13/21 | 5/18 | 0.773 | no |
| class weights, seed 44 | 2.0 | 1/259 | 0.777 | 9/55 | 0.421 | 11/21 | 3/18 | 0.864 | no |
| no class weights, seed 42 | 2.5 | 1/259 | 0.805 | 3/55 | 0.433 | 11/21 | 3/18 | 0.636 | no |
| no class weights, seed 43 | 3.0 | 2/259 | 0.810 | 5/55 | 0.486 | 12/21 | 3/18 | 0.818 | no |
| no class weights, seed 44 | 2.0 | 1/259 | 0.813 | 3/55 | 0.402 | 10/21 | 3/18 | 0.773 | no |

## Mean ± sd over the 3 seeds

| config | val alarm rate | xgen_val F1 | xgen alarms /55 | real F1 | real scams found /21 | real legit alarms /18 | seeds under cap |
|---|---|---|---|---|---|---|---|
| lr 2e-5, class weights | 0.006 ± 0.008 | 0.769 ± 0.072 | 7.0 ± 4.4 | 0.439 ± 0.034 | 11.3 ± 1.5 | 3.0 ± 2.0 | 1/3 |
| lr 2e-5, no class weights | 0.005 ± 0.002 | 0.809 ± 0.004 | 3.7 ± 1.2 | 0.440 ± 0.043 | 11.0 ± 1.0 | 3.0 ± 0.0 | 0/3 |
| Llama-3.1-8B zero-shot v2 (one run, the bar) | 0/81* | 0.732 | 2/55 | 0.446 | 11/21 | 1/18 | - |

\* Llama was evaluated on the earlier val (81 legit chats).

## Outcome by the rule

Neither config is under the false-alarm cap on the mean: both flag 3 of the 18 real legit chats on average (cap: 2).
By rule 4, nothing is chosen by F1. The choice on seed 42 alone (`deberta_v1_choice.md`) is kept as written there,
but it does not hold over seeds: the class-weights config was under the cap on seed 42 only.

## What the seeds show

- **Class weights make the run unstable.** xgen_val F1 ranges 0.693-0.836 (sd 0.072) and xgen alarms 2-10 of 55.
  Without class weights: 0.805-0.813 (sd 0.004) and 3-5 of 55.
- **Without class weights the model is above Llama on xgen_val in every seed** (0.809 ± 0.004 vs 0.732; mean - sd is
  above too). On real it is level with Llama (0.440 ± 0.043 vs 0.446), and it flags 3 real legit chats instead of 1.
- **The real legit alarms are the same chats.** On the last prefix, the alarms fall on three long legit chats from
  other models (test_43, test_48, test_56; 13-18 messages), all labeled impersonation, flagged by 4-5 of the 6 runs.
  The 3/18 is a property of the model on these chats, not seed noise. (The cap counts an alarm at any prefix, so the
  last-prefix view can show fewer alarms than the table.)
- **Class weights do not hurt fake_middleman.** The low xgen recall on seed 42 (0.455) was the seed: over 3 seeds it
  is 0.697 ± 0.215 with class weights and 0.742 ± 0.095 without.
- **Short chats stay the weak point.** Real scams of 1-2 messages: 2-3 of 7 found in every run; 3+ messages: 8-10 of 14.
- The real-scam count moves by up to 3 chats between seeds of one config (10-13 of 21), as in the earlier seed check.

## Weights

The best weights of the four new runs are in the Output tab of version 2 of the Kaggle notebook
`scamsense-deberta-v1-seeds` (`outputs/<run>/final/`, about 750 MB each). They are not in the repo.
