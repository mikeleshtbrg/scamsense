# Old vs new generator on the real dev set (17.12.2026)

Question: do chats from the new generator (prompt v9, length bands 1-5 / 6-20 / 21-35, hook from message 1)
warn about more real scams than the same number of batch-1 chats (prompt v8), without more false alarms?

## Setup

- New side: 500 configs (seed 43) -> 472 generated (28 failed 3 attempts, see caveats) -> 472 after filters 1-3
  and near-duplicates -> 396 kept by the LLM judge (84%; batch 1: 79%). Generation check: ../gate_v9/generation_check.md
- Old side: sampled from the 1,581 judged batch-1 chats to the same count in every split x class cell
  (matched_sizes.md): 252 train / 54 val chats per side.
- Neutral link placeholder in every prefix on both sides. Trained on train only.
- Evaluated on the 21 real scams and 18 other-LLM legit chats of the dev set.
- TF-IDF + LR and MiniLM + LR as configs/baselines.yaml; DeBERTa-v3 as configs/deberta.yaml with 3 epochs, seeds 42/43/44.

## Rule (proposed before the runs)

Pass if DeBERTa (mean of 3 seeds) finds the right type in at least 2 more real scams than the old side,
false alarms on the 18 other-LLM legit chats rise by at most 1, and no baseline drops by 2 or more.

## Results (gate_table.md)

| Model | Right type, old -> new | False alarms other-LLM legit, old -> new |
|---|---|---|
| TF-IDF + LR | 9 -> 8 /21 | 4 -> 4 /18 |
| MiniLM + LR | 16 -> 13 /21 | 13 -> 13 /18 |
| DeBERTa-v3 (mean of 3 seeds) | 9.7 -> 10.7 /21 (sd 0.9 / 3.3) | 5 -> 8.7 /18 |

DeBERTa finds more real phishing with the new data (0.7 -> 2.7 of 9), but raises false alarms and varies a lot
between seeds. TF-IDF accuracy right before the hook (messages only) fell from 45-47% in the earlier style check
to 29% here, so the new chats give away the type less before the hook.

## Decision

The gate fails: +1.0 right type is below +2, false alarms rise by 3.7, and MiniLM drops by 3.
Dataset v1.0 = batch 1 + new batches from the fixed generator; batch 1 is not regenerated.

## Caveats

- 21 real chats: a difference of 1-2 chats is within noise.
- 28 of the 500 new configs never produced an accepted chat, for systematic reasons: 14 of 49 long chats
  (the model writes too many messages) and 10 of 18 two-message scam chats (only the scammer speaks),
  so the new side under-represents both.
