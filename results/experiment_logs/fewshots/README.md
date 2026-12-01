# Few-shot selection by bootstrapping (2026-12-01)

The generation prompt (`configs/prompts/generation_prompt.md`, v4) shows the model example chats of the same class as the config it writes. The final 10 examples, 2 per class, are in `configs/fewshots_v1.json`.

## Method

Bootstrapping (course 04, "Bootstrapping data generation"): start with the best examples available, generate, keep the best outputs as the examples of the next round, repeat.

| round | examples in the prompt | configs |
|---|---|---|
| 1 | real seed chats for the scam classes (`data/samples/seeds/seeds_v1.jsonl`) + the manual fake_payment chat; legit without examples (no real legit seed; the manual legit chat comments on the other account's age, which prompt rule 8 forbids); impersonation=person without examples (both real impersonation seeds are staff) | 10 per class |
| 2 | best 2-3 per class of round 1 (`configs/fewshots/round2.json`) | 10 new per class |
| 3 | best 2 per class of round 2 (`configs/fewshots/round3.json`) | 10 new per class |

- Configs: `python -X utf8 -m src.data.generate --round R --fewshots <file>` takes, per class, 10 configs after the first 100 of that class in `configs/sampled/configs_seed42_n6000.jsonl`, so the rounds do not share configs with each other or with the pilot.
- Every chat was read in `roundR/review.md` and scored in `roundR/scores.csv`: realism 1-5, label correct, messages fit the `[EVENT]` lines, hook is the first harmful request, items and prices fit the game. No LLM judge was used yet; the realism scale is the one the judge will be checked against.
- Test chats were never used (labeling guide §7).
- Model: GPT-5-mini on Azure, `reasoning_effort=low`, temperature 1.0, up to 3 attempts per config. Every request is in `../generation_log.jsonl` with its `few_shot_ids`.

## Results

| round | accepted | rejected on attempt 1 | of these: wrong length | other rejections |
|---|---|---|---|---|
| 1 | 47/50 | 12 (24%) | 10 | extra JSON keys |
| 2 | 49/50 | 8 (16%) | 6 | extra JSON key, missing "scam" with scam_word=true |
| 3 | 48/50 | 9 (18%) | 7 | extra JSON keys, scam word with scam_word=false |

Wrong length (off by 1-2 messages) is the main rejection; the code catches it and retries.

## Findings

1. **The examples are copied.** The middleman's line "hey added, i'll hold the item and the money until both sides confirm" from one round-2 example appears in 1 chat of round 2 and in 6 of 10 fake_middleman chats of round 3. Staff impersonators are often called "Alex" or "Anna", and every impersonation=person chat opens with "it's <name>, new account, my old one got locked". The final selection therefore prefers examples that differ from each other (game, victim reaction, wording) over the highest single scores.
2. **"AK" everywhere.** AK skins appear in 13/47, 19/49 and 12/48 chats. Part of it came from the prompt's own example "my ak skin"; it was replaced by "my skin", "that hat" after round 3, so no round ran with the new wording.
3. **Hook position is not always where the config puts it**: the harmful request sometimes comes one message before or after `hook_msg`, or a middleman is pitched before the hook. Code cannot see this; it needs the LLM judge and reading.
4. **Items and prices**: CS2 terms (float, Field-Tested, StatTrak) appear in Rust, Dota 2 and Roblox chats; Steam wallet money is put inside Steam trade offers; some prices are far off (e.g. an M4A1 Howl for $6).
5. One chat contained a raw profile URL instead of a link placeholder; the placeholder check only looks at bracketed tokens.

## Final selection (`configs/fewshots_v1.json`)

| class | example | from round | why |
|---|---|---|---|
| legit | s42_00324 (normal_trade) | 2 | short high-value trade with an inspect image; the only legit example with `[image]` |
| legit | s42_00332 (official_site_link) | 3 | honest official listing link in Roblox, no image |
| fake_middleman | s42_00690 | 2 | hook without the "trusted middleman" template, real TF2 hat and price |
| fake_middleman | s42_00802 | 3 | short urgent hook, victim falls, no copied middleman line |
| fake_payment | s42_00739 | 2 | receipt image as a lure before the hook, victim gives in |
| fake_payment | s42_00761 | 3 | cheap Dota 2 set, receipt image inside the hook |
| phishing | s42_00828 | 2 | "checker site" sign-in pretext, firm refusal |
| phishing | s42_00864 | 3 | TF2 checker-site pretext, victim goes along |
| impersonation (person) | s42_00758 | 2 | friend on a "new account" asks for items early; refusal |
| impersonation (staff) | s42_00736 | 2 | fake moderator hands over to a second "support" account, link then login code |

3 of the 10 examples contain `[image]`.

Rebuild the file from the scores:

```
python -m src.data.fewshots pick --chats <round 1-3 chat files> --scores results/experiment_logs/fewshots/round{1,2,3}/scores.csv --column final --final --out configs/fewshots_v1.json
```

The chat files themselves (`data/raw/synthetic/chats_seed42_round*_*.jsonl`) are not in git; every chosen chat is stored in full in `configs/fewshots_v1.json`.

**Configs resampled after these rounds (2026-12-01).** Before the pilot the configs were sampled again (new `image` attribute, `post_hook_offer` 0.82, legit `declines_trade` offers only from the other side). Every config id keeps its label and attributes, but the trade events of many configs changed (89 of the 150 configs used in rounds 1-3), so the review and pick of rounds 1-3 can no longer be reproduced from the config ids alone. `configs/fewshots_v1.json` is not affected: it stores the full chats with their events.

**`configs/fewshots_v2.json` (2026-12-01, after the pilot).** Same as v1 except one phishing example: s42_00864 is replaced by s42_00753 (round 1, cashback-promo pretext, victim goes along), because 8 of 10 pilot phishing chats copied the "open this and sign in so it pulls your inv" line of the two phishing examples. s42_00753 was cut after message 11 by hand: its last 3 messages sent a trade offer that has no trade_offer event. See `../pilot.md`.
