# DeBERTa-v3 on dataset v1.0: 3 seeds, rule written before the runs

Written on 20.12.2026, before seeds 43 and 44 were trained.

## What runs

Two configs, each with seeds 42, 43 and 44. Seed 42 is the run from the learning-rate x class-weights grid
(not trained again); seeds 43 and 44 are new. Nothing else changes: same code, same data, same notebook flow.

| config | why |
|---|---|
| `deberta_v1_lr2e5_cw` (lr 2e-5, class weights) | the config chosen on seed 42, the only run under the false-alarm cap |
| `deberta_v1_lr2e5` (lr 2e-5, no class weights) | xgen_val 0.805 on seed 42 (above Llama zero-shot, 0.732), but 3/18 real legit alarms: one chat over the cap |

The second config is added because it misses the cap by one chat, and earlier runs showed a seed-to-seed spread of
sd 3.3 out of 21 real scams. One chat is inside that spread, so one seed cannot tell the two configs apart.
The lr 3e-5 configs are not repeated: one flags 5/18 real legit chats and 6/55 xgen legit chats, the other reaches
the same xgen_val F1 as lr 2e-5 without class weights (0.813 vs 0.805) with more alarms.

## Reporting

Every number is reported as mean ± sd over the 3 seeds (sample sd, ddof=1), next to the per-seed values.
No conclusion is drawn from a difference of one or two chats.

## Rule

1. False-alarm cap, on the mean over the 3 seeds: mean val false-alarm rate at most 10%, and mean real legit alarms
   at most 2 of the 18 legit chats from other models. The number of seeds that are under the cap on their own is
   reported too.
2. Among the configs under the cap: the higher mean chat macro-F1 on xgen_val.
3. If both are under the cap and the gap in mean xgen_val F1 is smaller than the larger of the two sds, the config
   chosen on seed 42 (`deberta_v1_lr2e5_cw`) stays, and the result is reported as "no difference".
4. If neither is under the cap, nothing is chosen by F1; this is reported as it is.

The rule on seed 42 alone is kept in `deberta_v1_choice.md` as it was. This file adds the mean over seeds
because a single seed cannot separate the two configs.

## Real test set

The real test set stays the dev set (`real_test_v2`, 39 chats: 21 scams, 18 legit), the same as in the grid, so the
seed-42 runs need no new evaluation. The 21 new real chats (`final_test_v1`) were collected after the dev set was
frozen and are kept for the final run: they are not used for any choice here.

## Compared with

Llama-3.1-8B zero-shot v2 (one run, no seed): xgen_val 0.732, real 0.446. A config is "above Llama" if its mean is
higher, and "clearly above" only if mean - sd is higher.
