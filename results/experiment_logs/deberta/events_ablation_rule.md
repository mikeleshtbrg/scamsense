# Events ablation (chat only vs chat + events): rule written before the runs

Written on 21.12.2026, before the chat-only runs were trained.

## What runs

| arm | config | runs |
|---|---|---|
| chat + events | `deberta_v1_lr2e5` (lr 2e-5, no class weights, the config chosen after the grid and the seed study) | seeds 42, 43, 44 from the seed study, not trained again |
| chat only | `deberta_v1_lr2e5_noev` (the same config with `drop_events: true`) | seeds 42, 43, 44, new |

`drop_events: true` removes every `[EVENT]` line from the train prefixes and from every evaluation set inside
`train_deberta.py`. The prefixes stay the same rows (same chat_id and k; k never counted events), so every metric,
alert time included, is paired with the chat + events run of the same seed. Early stopping stays on val chat macro-F1.

Known side effect: `split.py` cut long prefixes to 512 tokens with the event lines inside, so a cut prefix of the
chat-only arm can be a few message lines shorter than it would be if the split had been built without events.
This touches only prefixes at the token limit (2.9% of the scam chats in the EDA) and is reported, not fixed.

## Reporting

Every number is mean ± sd over the 3 seeds (sample sd), and the paired delta (chat + events - chat only) as mean ± sd.
Reported separately on val (synthetic, events present), xgen_val (other generators) and real_test (real scams and
18 legit chats from other models, no events at all), and on each set per class, per length band (1-5 / 6-20 / 21+
messages) and, where the set has events, for chats with and without a trade offer.

## Rule

1. **Events stay only if they do not hurt on the real chats.** They hurt if, on real_test, the mean delta in chat
   macro-F1 on the real scams is negative and larger in size than its sd, or the chat + events arm flags at least one
   more of the 18 legit chats on average. Real chats have no events, so the real test cannot show that events help;
   it can only show that training with them costs something on chat-only input.
2. **Shortcut.** If chat + events is better than chat only on val (mean delta above its sd) but not on real_test,
   the gain is a shortcut of the generator configs (the events-only classifier reaches macro-F1 0.60 on v1.0), not
   a skill that transfers. This is reported as such in the final slides.
3. **"No offer -> scam" shortcut.** If, on val legit chats without a trade offer, the chat + events arm has a
   higher false-alarm rate than the chat-only arm (mean delta above its sd), the model uses the shortcut, and the
   trade_offer probabilities in `configs/attribute_space_v2.yaml` are revisited.
4. No conclusion from a difference of one or two chats, or from a delta smaller than its sd.
   On xgen_val the sd between seeds was 0.004 for this config, on real scams 0.043: a real-test delta smaller than
   about 0.04 is noise.
