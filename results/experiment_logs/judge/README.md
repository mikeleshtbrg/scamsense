# LLM judge, filter 5 (2026-12-01)

The judge reads every generated chat, re-labels it and rates its realism. A chat is kept only if the judge agrees with the generated label and hook. This file records how the judge was built and tested before it runs on batch 1.

## Final setup

- **Model:** `google/gemma-4-12B-it`, 4-bit (bitsandbytes), one model per T4 on Kaggle (2×T4, two processes), batches of 4, greedy decoding. Generator is GPT-5-mini, so generator ≠ judge ≠ tested models.
- **Prompt:** `configs/prompts/judge_prompt_v3.md`. The judge sees the game line (rough prices) and the chat with numbered messages, not the label or the hook index. It answers `claim` (none/staff/person), `hook_quote`, `label`, `realism` 1-5, `note`.
- **Code** (`src/data/judge_checks.py`, copied into the notebook):
  - hook number = the message that contains the judge's quote (`hook_from_quote`);
  - a scam label with claim staff/person becomes `impersonation`;
  - `money_in_trade`: money put inside a Steam trade offer (CS2, Dota 2, TF2, Rust);
  - `wrong_game_terms`: CS2-only terms (float, StatTrak, wear names, stickers, patina) outside CS2, keys or Steam wallet in Roblox.
- **Keep rule:** realism ≥ 4 AND judge label == generated label AND judge hook == `hook_msg` (0 for legit) AND both code checks pass. This is the proposal's rule (slide 9: "keep ≥ 4 and same label") plus the hook and the code checks.
- **Notebook:** `notebooks/04_llm_judge.ipynb`. Input for a batch: `python -X utf8 src/data/make_judge_input.py --chats <batch file> --source batch1`, upload `data/processed/judge_input_batch1.jsonl` to the Kaggle dataset.

## Test set

`data/samples/judge_eval.jsonl` (built by `src/data/make_judge_eval.py`): 290 chats the team already scored by hand (realism 1-5; label, events, hook, items ok), from bootstrapping rounds 2-3 and pilot runs 1-4. Round 1 is left out because many of its check columns were blank. **Defective** = realism ≤ 2 or any check = 0, as in `../pilot.md`. The prompt was tuned on pilot run 4 (49 chats, same generator prompt v8 as batch 1); the other 241 chats are the hold-out.

## Versions

| run | model, prompt | chats | valid JSON | label | hook | what we learned |
|---|---|---|---|---|---|---|
| v1_speed | E4B, v1 | 20 (pilot4) | 100% | 40% | 10% | Scam chats called legit when the victim refuses ("trade went smoothly"); the judge cannot count messages; every check answered "ok". |
| v2_pilot4 | E4B, v2 | 49 | 100% | 76% | 27% | Quoting the hook first fixed most labels; the hook quote was right but the number was not (mostly 1); problem checks flagged the scam itself. |
| v3_pilot4 | E4B, v3 | 49 | 100% | 92%* | 92% | Hook from the quote in code works; claim is named right but the rule "claim → impersonation" is not applied (*with the rule in code); realism 5 for all 49. |
| v4_pilot4 | E4B, v4 (+2 scored examples, "odd things" list) | 49 | 82% | 71% | 82% | Realism still does not separate; the "odd things" are the scam moves; 9 empty answers; batch 8 ran out of memory. E4B cannot rate realism. |
| **12b_pilot4** | **12B, v3** | 49 | 100% | **100%** | 96% | Realism separates on this set. |
| **12b_holdout** | **12B, v3** | 241 | 100% | **100%** (240/241) | 93% | Label and hook hold on unseen chats. |

## Keep rule against the hand scores (12B)

| set | chats | defective before | kept | defective among kept | good chats dropped |
|---|---|---|---|---|---|
| pilot 4 (prompt v8, like batch 1) | 49 | 11 (22%) | 43 (88%) | 5 (12%) | 0/38 |
| hold-out (rounds 2-3, pilot 1-3, older prompts) | 241 | 98 (41%) | 198 (82%) | 60 (30%) | 5/143 (3%) |

The realism threshold matters little: on the hold-out, realism ≥ 0 keeps 202 with 63 defective, ≥ 4 keeps 198 with 60 defective. Almost all removed chats are removed by the label, the hook or the code checks.

**What the judge does not catch.** Of the 60 defective chats kept in the hold-out, the hand notes show: items or prices wrong 35 (only problem in 22), unrealistic moments 19 (filler, roles flip, the victim accepts his own offer), an `[EVENT]` that does not match the text 13, a hint before the hook 11. Far-off prices need market knowledge the judge does not have. The pilot target (fewer than 10% defective among kept chats, `../pilot.md`) is not met on pilot 4 (12%). The human checks (realism ratings, κ sample) measure this on batch 1.

## Speed (Kaggle 2×T4, 4-bit)

| model | batch | input / output tokens per chat | per GPU | both GPUs |
|---|---|---|---|---|
| E4B, compute-budget measurement (one model split over 2 GPUs, short rubric) | 1 | 312 / 60 | — | 8.8 s/chat |
| E4B, v1 | 8 | 1,324 / 118 | 4.6 s/chat | about 2.3 s/chat |
| 12B, v3 | 4 | 1,162 / 47 | 5.6-6.1 s/chat | about 2.9 s/chat |

12B: model loading about 1.5 min (download about 3-5 min in a new session). Batch 1 (about 2,000 chats) ≈ 1.6 h; 8,000 chats ≈ 6.5 h, which fits one Kaggle account's week (about 30 GPU h).

## Files

- `judge_<run>.csv`: one row per chat with the judge's answer, the code checks, `judge_keep` and the hand scores.
- `../../../configs/prompts/judge_prompt_v1.md` … `v4.md`: each prompt starts with what changed and why.
