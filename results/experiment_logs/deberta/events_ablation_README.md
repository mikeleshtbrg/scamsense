# Events ablation: do the [EVENT] lines help DeBERTa?

Two arms of the same config (DeBERTa-v3-base, lr 2e-5, no class weights), seeds 42 / 43 / 44, the same prefixes:
**chat + events** (`deberta_v1_lr2e5_s*`, from the seed study) and **chat only** (`deberta_v1_lr2e5_noev_s*`,
`drop_events: true`: every `[EVENT]` line removed from train and from every evaluation set).
The rule was written before the chat-only runs: `events_ablation_rule.md`. Full tables: `events_ablation.md`;
per-run numbers: `events_ablation_runs.csv`; Kaggle run logs: `kaggle_logs/`.

## Main numbers (mean ± sd over 3 seeds; delta = chat + events - chat only, paired by seed)

| set | metric | chat + events | chat only | delta |
|---|---|---|---|---|
| val (757, events in 87%) | chat macro-F1 | 0.999 ± 0.001 | 0.996 ± 0.003 | 0.003 ± 0.004 |
| val | legit false alarms /259 | 1.3 ± 0.6 | 4.0 ± 3.5 | -2.7 ± 2.9 |
| xgen_val (167, no events) | chat macro-F1 | 0.809 ± 0.004 | 0.824 ± 0.017 | -0.015 ± 0.020 |
| xgen_val | legit false alarms /55 | 3.7 ± 1.2 | 8.7 ± 7.4 | -5.0 ± 6.2 |
| real_test, 21 real scams (no events) | chat macro-F1 | 0.440 ± 0.042 | **0.553 ± 0.052** | **-0.113 ± 0.009** |
| real_test | scams found (right type) /21 | 11.0 ± 1.0 | 14.3 ± 1.5 | -3.3 ± 0.6 |
| real_test | legit false alarms /18 | 3.0 ± 0.0 | 3.7 ± 1.2 | -0.7 ± 1.2 |

## What it shows

1. **Events do not help where they exist.** On val (events in 87% of the chats) both arms are at the ceiling
   (0.999 vs 0.996); val cannot separate them.
2. **Training with events hurts on chats without events.** Neither xgen_val nor the real chats have a single
   `[EVENT]` line, so at test time both arms see chat only; the difference comes from training alone. On the real
   scams the chat-only model is better in every seed (delta -0.113, sd 0.009) and finds 3 more of the 21 scams.
   The model trained with events leans on them, and when they are missing it misses scams.
3. **Where the gain comes from: phishing and short chats.** Phishing recall rises without events on both sets
   without events (xgen_val 0.68 -> 0.83, real 0.33 -> 0.67, 3 of 9 -> 6 of 9). Real scams of 1-5 messages:
   0.46 -> 0.79 found. In train, phishing is the class with the fewest events (51% of its chats vs 100% for
   fake_middleman and impersonation), so "how many events a chat has" is itself a class cue that real chats never give.
4. **No "no trade offer -> scam" shortcut.** On val legit chats without a trade offer (40 chats) the chat + events
   arm raises no alarm (0.000 ± 0.000 vs 0.008 ± 0.014). The trade_offer probabilities in the generator configs stay.
5. **The cost: more false alarms, and more spread.** Chat only flags more legit chats on val (4.0 vs 1.3 /259) and on
   xgen_val (8.7 ± 7.4 vs 3.7 ± 1.2 /55; seed 43, which stopped early at 1.5 epochs, flags 31%). On the 18 real legit
   chats it is 3.7 vs 3.0: both arms are over the cap of 2 / 18, so the alert threshold is still needed.

## Verdict (rule in events_ablation_rule.md)

Events hurt on the real chats -> they are dropped. Chat only is the DeBERTa that continues (decided 21.12.2026):
`deberta_v1_lr2e5_noev`, seeds 42 / 43 / 44. Its weights are in the Kaggle version of the ablation notebook
(`notebooks/11_deberta_v1_events_ablation.ipynb`), not in the repo.

## Caveats

- The real dev set is small (21 scams, 18 legit); the real-test delta is large compared to its sd, but per-class
  numbers rest on 9-10 chats (2 for fake_middleman).
- Prefixes cut at 512 tokens by `split.py` were cut with the events inside; in the chat-only arm such a prefix can be
  a few messages shorter than needed. This touches about 3% of the scam chats.
- Chat-only seed 43 stopped early (1.5 epochs) and has the most false alarms; the spread on xgen_val false alarms is
  large (sd 7.4 of 55).
