# Dataset v1.0: how it is built and why (18.12.2026)

The generator comparison on the real dev set (results/experiment_logs/gate/README.md) did not show a clear
gain for the new generator, so batch 1 is kept. v1.0 joins three parts:

| part | prompt | configs | length bands | chats |
|---|---|---|---|---|
| batch 1 | v8 | seed 42 | one range, 6-20 | 1,581 kept |
| generator comparison (`gate_v9`) | v9 | seed 43 (`attribute_space.yaml`) | 30 / 60 / 10 % | 396 kept |
| new batches (`batch2`, `batch3`) | v9 | seed 44 (`attribute_space_v2.yaml`) | 45 / 40 / 15 % | about 3,000 expected |

Each decision below was checked against the generation logs, the code or the real chats.

1. **Size: about 5,000 chats in two new batches.** `batch2` = configs 1-1,300 of seed 44, `batch3` = configs
   1,301-3,800. About 79% of configs end as kept chats (396/500 in the comparison), so batch 2 alone gives
   about 3,000 in total (the fallback) and both give about 5,000. Batch 2 is read by hand (10 chats per class)
   before batch 3 is run.
2. **More short and long chats in the new batches (45 / 40 / 15 %).** Of the 21 real scam chats in the dev set,
   8 have 1-5 messages and 4 have more than 20; batch 1 has none of either. With these shares v1.0 has about
   30% short and 10% long chats (about 20% and 7% with the old shares). Seed 43 is kept as it is: the new
   shares are in a new file, `configs/attribute_space_v2.yaml`, sampled with seed 44 (ids `s44_...`), so the
   comparison chats keep their configs. The group split key (label, game, tactic, ...) has no length, so the
   saved group mapping covers seed 44. Side effect: a chat whose hook is the last message has no room for a
   trade offer after it, so the share of fake_middleman / fake_payment configs with a trade offer is 44-45%
   (batch 1: 52-53%; the event rates themselves are unchanged).
3. **Long chats (21+ messages) may be +-20% off the asked length** (30 asked -> 24-36); shorter chats keep +-1.
   In the comparison 14 long configs never produced a chat, always because the model wrote too many messages;
   +-10% would have saved 9, +-20% saves 11. The prompt is not changed (a new prompt would differ from the
   comparison chats and was not tested).
4. **Chats of 2 messages may have one speaker** (only the scammer writes, as in real chats). 10 of the 28
   failed configs in the comparison were exactly this.
5. **No `<USER_WARN>` image in one-message chats.** Such a config cannot be written (only the other side
   speaks). In seed 44 each such `warn` is swapped with the `none` of a longer chat in the same class:
   image counts stay exact, no other attribute changes (`image.no_warn_in_one_message`).
6. **Extra keys in the model's JSON are ignored.** They were notes, counts or event descriptions
   (`"note": "After message 17: ..."`, `"count": 34`); only 3 of them were null. 16 first attempts in the
   comparison were rejected for this alone. Only `messages` is used, and it still goes through every check.
7. **`***` (a mask copied from real chats) is rejected while generating,** so the generator retries instead
   of losing the chat in filter 3 (2 chats of batch 1).
8. **The wrong-game term check is not extended.** Reading the matches showed that most were not errors:
   keys are a normal Steam trading currency for Rust skins too, and 6-digit codes are right for Discord,
   Roblox and phishing pages. The real errors (an AWP Asiimov in MW, an M4 in Rust) are under 0.5% of the
   chats. Listed as a limitation.
10. **The hook message must be written by the other side (added after reading batch 2).** A manual read of
   50 batch-2 chats (10 per class, before the judge) found the main request one or two messages after the
   marked hook in 6 of 40 scam chats. In 31 of 117 long scam chats the marked hook message was written by
   `<USER_WARN>` (batch 1: 4.2% of all scam chats, the comparison: 3.5%). The generator and filter 2 now
   reject such a chat, so batch 3 retries instead of losing it at the judge; batch 2 was filtered again
   with the same rule (54 chats removed). Off-by-one hooks written by the scammer are still left to the
   judge, as in batch 1. The same read found unrealistic moments the judge does not catch (an item changes
   owner, a reply to a message nobody wrote); the judge check on hand-scored chats showed the same kind of
   defect before, so it is a limitation of the whole dataset.
9. The impersonation opener "new acc" no longer repeats (1.8% of the comparison chats), so the prompt stays.

Practical: generation runs on one machine per batch; the LLM judge runs on Kaggle as before; v1.0 is split
into `data/processed/splits` (the batch-1 split is rebuilt with `src.data.rebuild_batch` when needed);
`src/data/freeze_dataset.py` writes the manifest with counts per class, batch, generator and length band.

## Batches as run (18-20.12)

| batch | configs | generated | after filters 1-4 | kept by the judge |
|---|---|---|---|---|
| batch2 | 1,300 | 1,292 | 1,236 | 1,030 (83%) |
| batch3 | 2,500 | 2,487 | 2,456 | 2,074 (85%) |

Generation ran on a separate Azure OpenAI resource (Germany West Central; the student subscription allows only a
few regions), same model and version (gpt-5-mini 2025-08-07, Global Standard, automatic version upgrades off).
Cost from the logged tokens: batch 2 $3.81, batch 3 $8.08. Batch 3 was run twice with the same command (the second
run retried the 56 configs that had failed 3 attempts; 43 succeeded). The judge returned no answer for the 4
longest batch-3 chats (the last batch on one GPU; most likely out of memory), so they are not in the dataset.
Long chats are kept less often by the judge (batch 2: 71%, batch 3: 66%; short chats 88-90%).

