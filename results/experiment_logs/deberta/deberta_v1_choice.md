# DeBERTa-v3 on dataset v1.0: the grid and the chosen config

Four runs, seed 42, one T4 each (Kaggle, two runs at a time): learning rate 2e-5 / 3e-5, with / without class weights.
3 epochs at most, val evaluated twice per epoch, early stopping after one epoch without a better val chat macro-F1,
the best checkpoint reloaded. Neutral `<LINK>` placeholder in every prefix. Pre-hook scam prefixes dropped from train
(27,736 of 37,711 train prefixes used; none at the 512-token limit).
Configs: `configs/deberta_v1/`. Table: `runs.csv`. Curves: `results/figures/deberta_v1_curves.png`.
Notebook: `notebooks/07_deberta_v1_grid.ipynb`.

## Rule (fixed before the runs)

1. False-alarm cap: at most 10% of the legit chats in val flagged, and at most 2 of the 18 legit chats from other
   models in real_test flagged.
2. Among the runs under the cap, the highest chat macro-F1 on xgen_val (chats from other generators).

The synthetic val is saturated (0.998-0.999 for every run, TF-IDF 0.994) and the 21 real scams are too few,
so neither decides.

## Results

| run | val F1 | val alarms | xgen_val F1 | xgen alarms | real F1 | real scams found | real legit alarms | under cap |
|---|---|---|---|---|---|---|---|---|
| lr 2e-5, class weights | 0.999 | 0/259 | 0.693 | 2/55 | 0.418 | 10/21 | 1/18 | yes |
| lr 2e-5 | 0.998 | 1/259 | 0.805 | 3/55 | 0.433 | 11/21 | 3/18 | no |
| lr 3e-5, class weights | 0.999 | 3/259 | 0.799 | 6/55 | 0.541 | 15/21 | 5/18 | no |
| lr 3e-5 | 0.999 | 1/259 | 0.813 | 4/55 | 0.534 | 14/21 | 3/18 | no |
| Llama-3.1-8B zero-shot v2 (bar) | 0.511* | 0/81* | 0.732 | 2/55 | 0.446 | 11/21 | 1/18 | yes |
| TF-IDF, same data | 0.994 | 0/259 | 0.573 | 0/55 | 0.250 | - | 0/18 | yes |

\* Llama was evaluated on the earlier val (81 legit chats).

## Choice

**`deberta_v1_lr2e5_cw_s42`**: the only DeBERTa run under the false-alarm cap. It does not pass the bar:
xgen_val 0.693 vs 0.732 for Llama zero-shot, real 0.418 vs 0.446.

What to keep in mind:
- The three other runs have a higher xgen_val F1 (0.80-0.81) but flag 3-5 of the 18 real legit chats. Two of them
  miss the cap by one chat, which is within the seed-to-seed spread seen before; the next step (3 seeds of the chosen
  config) shows whether the chosen one stays under the cap. The rule is kept as written, not changed after the results.
- Class weights did not help fake_middleman: xgen_val chat recall 0.455 with weights at lr 2e-5, 0.636-0.727 without.
- Agreement with TF-IDF on the 21 real scams (last-prefix label): 15/21 for the chosen run, 8-12/21 for the others.
- Real scams found by chat length: chosen run 2/7 for 1-2 messages, 8/14 for 3+ messages
  (other runs: 3-5/7 and 8-11/14). Short chats stay the hard case.
- Val loss rises after the first evaluation while train loss goes to ~0. Val keeps the pre-hook scam prefixes that
  were dropped from train, and the model calls them legit with high confidence, so val loss is not a useful
  stopping signal here; val chat macro-F1 is saturated as well.
- Time: 27-51 min per run on one T4 (3 epochs or fewer, with evaluations); the whole grid about 2.5 h on 2xT4.
