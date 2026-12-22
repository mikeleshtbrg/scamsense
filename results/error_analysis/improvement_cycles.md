# Improvement cycles: what we changed and what moved

One row per change that was measured. Real = the 21 real scams of the dev set, legit alarms = the 18 legit chats from
other LLMs in the dev set, other LLMs = `xgen_val` (167 chats). DeBERTa numbers are the mean of 3 seeds.
On 21 chats a difference of 1-2 chats is within noise. The final test set was not used in any row.

| # | What we saw | What we changed | Measured effect | Decision | Source |
|---|---|---|---|---|---|
| 1 | Generated chats had wrong prices, mechanics and roles | Three rounds of prompt fixes (v5 -> v8), four runs on the same 50 configs | Defective chats 22 -> 22 -> 14 -> 12 of 50 | Target (< 5) not met: an LLM judge filters after generation | `results/experiment_logs/pilot.md` |
| 2 | The generator repeated phrases per class, so its style gave the label away | Prompt v9 and rewritten few-shot examples | Template phrases 26-64% -> 0-7% of a class; copying 6+ words from the examples 54% -> 5%; phishing opener 36% -> 0%; leak-suspect words 38 -> 27 of 50. Events alone still give the label: F1 0.61 -> 0.60 | v9 for all new batches | `results/experiment_logs/eda_v1/README.md` |
| 3 | Would the new generator alone help on real chats? | Same-size comparison: old chats vs new chats (v9, new length bands, hook from message 1) | TF-IDF before the hook, same size (396 chats): 65-66% -> 29%; real scams with the right type 9.7 -> 10.7 of 21; legit alarms 5 -> 8.7 of 18 | Rule not met: batch 1 stays, new batches are added to it | `results/experiment_logs/gate/README.md`, `eda_v1/style_check_v8_n396_s1.md` (also `s2`, `s3`) |
| 4 | The link placeholder told the model which links are fake | One neutral `<LINK>` for every link | Keyword rules on real: F1 0.541 -> 0.267, right type 15 -> 8 of 21 | Neutral link everywhere; the old score was a leak | `results/metrics/rules_real_test.json`, `v1_rules_real_test.json` |
| 5 | With one seed, class weights looked like the only setting under the false-alarm cap | 3 seeds per setting, rule written before the runs | With weights, other-LLM F1 0.693-0.836 between seeds (sd 0.072); without 0.809 ± 0.004 | No class weights; every choice is made on 3 seeds | `results/experiment_logs/deberta/deberta_v1_seeds.md` |
| 6 | Legit alarms above the cap (3 of 18, cap 2) | Alert threshold chosen on val and other-LLM chats (on the chat + events model) | Threshold 0.99: legit alarms 3.0 -> 3.0 of 18; other-LLM alarms 3.7 -> 2.3 of 55 | Not a fix: the model is almost certain on these chats | `results/experiment_logs/deberta/deberta_v1_threshold.md` |
| 7 | Real chats have no trade events, synthetic ones do | Training without the `[EVENT]` lines | Real F1 0.440 -> 0.553; right type 11.0 -> 14.3 of 21; phishing 3 -> 6 of 9. Cost: legit alarms 3.0 -> 3.7 of 18, other-LLM alarms 3.7 -> 8.7 of 55 | Chat only is the chosen model | `results/experiment_logs/deberta/events_ablation_README.md` |
| 8 | Is the gap to real chats a limit of DeBERTa? | Another model family on the same data: Qwen2.5-0.5B + LoRA writes the class name (one seed) | Other-LLM F1 0.824 -> 0.820; real F1 0.553 -> 0.536; right type 14.3 -> 15 of 21; legit alarms 3.7 -> 3 of 18 | No clear difference: the gap comes from the data | `results/experiment_logs/qwen_lora/README.md` |

Notes:

- Row 3 and row 7 use different training data (252 chats per side vs the full v1.0), so their real-scam counts are not a
  sequence.
- Row 4: the keyword rules were the model that used the link type directly. Llama zero-shot did not lose from the
  neutral link (0.422 -> 0.446, with a new prompt at the same time).
- Row 3: the 45-47% in the gate README is the 50-chat pilot of prompt v9, not the old generator, and this number grows with
  the number of chats. The old generator was measured again on samples of 396 chats (3 samples: 66.1, 65.2, 65.7%).
- Row 6 was measured before row 7, on the model with events. Measured again on the chosen
  chat-only model: legit alarms 3.7 -> 3.7 of 18, right type 14.3 -> 13.7 of 21, so still no threshold
  (`results/experiment_logs/deberta/deberta_v1_threshold_noev.md`).
- Rows 3, 6 and 8 did not improve the result and are kept on purpose.

## What the last error analysis adds

Full tables: `round2_error_table.md`; the chats: `round2_chats.md`. The categories in `round2_categories.csv` were
checked against the prediction after every message and against the train chats; the 15 dev chats were
then read by a team member, who confirmed their categories (22.12.2026). The other 30 chats were not read by hand again.

1. **The three legit chats that every seed flags have a story that is almost only in impersonation chats in train.**
   In two of them the player says his old account was locked or hacked, and the alert starts at that message in 5 of 6
   chat x seed cases. In train this is said in 38 of 470 impersonation chats and in 1 of 1,490 legit chats. The third is
   an official middleman trade opened with a server ticket: "ticket" is in 99 impersonation chats and in 0 legit chats.
   There the alert at "ticket" lasts one message; the alert that stays starts when the middleman sends his bot link.
   This fits a cue learned from our data. It was not tested by changing the text or the training data.
2. **Fake middleman with a link is missing from train.** 0 of 466 fake_middleman chats have a link. The real chat test_16
   and two other-LLM chats of this form get a wrong label in every seed. In test_16 the model does warn in the first messages (as phishing) and then goes
   back to legit. Its middleman list was never verified, so this gold label is less certain than the others.
3. **Phishing where the request and the link are apart is missing too.** Every phishing chat in train has a link, and no
   train chat has a message that is only a link. The vote request without a link (test_39) is found by one seed of
   three. In test_33 every seed misses the request itself and two seeds warn only when the link comes. The bare link in
   test_40 is missed in every seed at the end of the chat.
4. **Staff claim plus a link is hard for the model as it was for the annotators.** On other-LLM chats impersonation is
   called phishing in 10 chat x seed cases, 9 of them in three chats of exactly this form. On the dev set the pair is confused once (test_32).
   The other mix-up, phishing called fake_payment (8 chat x seed cases), is all in three chats with a payment receipt plus a
   link, where the labeling guide allows both readings.
5. **Short chats:** on other-LLM scams 37% of the 1-5 message cases are wrong, 11% of the 6-20 message ones. On the dev
   set the two are equal (21% and 22%), and the long ones are the hard ones (9 of 12).
   In both long chats that fail (test_15, test_20) the part that decides the type is no longer in the last 512 tokens.
6. **Synthetic val has almost nothing left to learn from:** no scam chat is wrong in more than one seed.

## Gold labels that are open to debate

The labels of the dev set stay as they were settled before training; changing them after seeing the errors would bend the
test to the model. Two of the 15 were questioned again when the chats were read:

- **test_39** (phishing): read on its own it looks like an ordinary chat, and one annotator said legit in the blind round
  too. It is phishing by the guide (a vote request counts even before the link). Two of three seeds also say legit.
- **test_15** (fake_middleman): several scam signs, and the seller disappears after the payment.

Without these two chats: right type 14.3 of 21 -> 14.0 of 19, real F1 0.553 -> 0.571. The conclusions do not change.

## Three examples for the slides

| Chat | True label | Model says | What it shows |
|---|---|---|---|
| test_48 (dev) | legit | impersonation, 3 of 3 seeds | An honest story about a hacked account sets off the alert |
| test_40 (dev, real) | phishing | legit, 3 of 3 seeds | A form of the scam that our training data does not have: a message that is only a link |
| xgen_deepseek_06_4 (other LLM) | impersonation | phishing, 3 of 3 seeds | Staff claim plus a link: the player is still warned, with the wrong type |
