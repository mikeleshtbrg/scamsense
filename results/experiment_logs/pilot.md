# Pilot: 50 chats (2026-12-01)

Before bulk generation: 50 chats, read in full, to find the failures the code checks cannot see, fix them and run again.

## Setup

- Configs: `python -X utf8 -m src.data.generate --pilot --fewshots <file>`: 10 per class, drawn with a fixed seed from the first 100 configs of each class (legit 2 per subtype, impersonation 5 person + 5 staff); no overlap with the bootstrapping rounds. Every run uses the same 50 configs.
- Before run 1 the configs were sampled again: new `image` attribute, `post_hook_offer` 0.82 (chats with a trade_offer: fake_middleman 52.7%, fake_payment 52.0%, legit 85.8%), legit `declines_trade` offers only from the other side.
- GPT-5-mini (Azure), reasoning_effort=low, temperature 1.0, up to 3 attempts per config.
- Each chat was read and scored in `pilot/runN/scores.csv` (realism 1-5; label, events, hook, items: 1 = ok, 0 = problem; `why`).
- **Defective** = never accepted after 3 attempts, or a 0 in label_ok / events_ok / hook_ok / items_ok, or realism ≤ 2. Wrong game mechanics or far-off prices count (items_ok = 0). A hint of the harmful request before `hook_msg` counts as a hook error. Target: fewer than 5 of 50 (< 10%).

## Run 1 · prompt v5, `configs/fewshots_v1.json` (run_id 20261201T111602Z)

- Accepted 48/50; rejected on attempt 1: 8/50 (16%): wrong length 6, missing [image] 1, extra JSON key 1 (the model wrote an event as a key). Bootstrapping rounds: 24% / 16% / 18%. impersonation had 5/10 first-attempt rejections (long chats, wrong length).
- Never accepted: s42_00331 (length, then "scam" word), s42_00286 (length, then an empty answer).
- Tokens per accepted chat, retries included: input 1,974, output 1,199.
- **Defective: 22/50** (20 read + 2 never accepted). Mean realism 3.4. With only label / events / hook / realism ≤ 2 it would be 13/50.
- Worked: labels right in 48/48; [image] as the config asks in 25/25, also in 4 legit chats; declines_trade offers come from the other side; AK skins in 4/48 (rounds: 13/47, 19/49, 12/48); the copied middleman line is gone (rounds: 6/10).

| problem | chats | cause | fix for run 2 |
|---|---|---|---|
| game mechanics and items: money inside a Steam trade, keys/wallet in Roblox, float in Rust, items that do not exist, far-off prices | 17 (e.g. 00295, 00342, 00454, 00472, 00521, 00004, 00156, 00254) | the prompt names currencies per game but not what a trade can hold; "value" not tied to real prices | prompt rule 9 (mechanics), value scale with examples of what is never low |
| copied lines | phishing 8/10 "open this and sign in so it pulls your inv"; "is this a scam? not a scam right?" in every scam-word chat; Team Captain from a few-shot | both phishing examples use that line; the prompt itself shows the scam question | prompt rule 10 (own words, no example item names), scam-word rule without a sample phrase, phishing `pretext` attribute (7 pretexts, even), one phishing example replaced (`fewshots_v2.json`) |
| names and openers in impersonation | "Alex" in 5/9, "it's <name>, new acc" opener in 4 person chats | model defaults (Alex is not in the examples) | rule 10 (invented nicknames), person: account story told naturally |
| hook too early or late | 00116, 00431, 00555, 00639 | a lead-up message already asks or hints (re-login, send first) | HOOK_RULE: no request and no hint before `hook_msg`, the request itself in `hook_msg` |
| staff config, but USER_1 acts as a friend | 00555, 00569 | variant text too loose | staff: presents as staff from the first message |
| other: offer in the text without an event (00130), filler messages (00198), "steam... sorry, roblox" (00635), raw link paypal.me/username (00446), confused roles (00049) | 5 | | rule 6 (no filler), raw links rejected in code |

Config finding (left as is): in 112 of 900 `refuses_or_blocks` configs the hook is the last message, so the refusal cannot appear (00342, 00392). The label depends on the harmful request, not on the reaction; the prompt now says the chat may end at the request.

Details: `pilot/run1/auto_report.md`, `pilot/run1/review.md`, `pilot/run1/scores.csv`.

## Run 2 · prompt v6, `configs/fewshots_v2.json` (run_id 20261201T125526Z)

- Accepted 48/50; rejected on attempt 1: 4/50 (8%): wrong length 3, missing [image] 1, scam word 1.
- Never accepted: s42_00301 and s42_00286, both wrong length on all 3 attempts (the model writes 20 messages for 18-19).
- Tokens per accepted chat, retries included: input 2,228, output 1,046.
- **Defective: 22/50** (20 read + 2 never accepted); lenient count 13/50. Mean realism 3.4. By class: legit 6, fake_middleman 5, fake_payment 5, phishing 2, impersonation 2. (00431 re-scored as a hook error when run 3 was read: msg 12 already proposes moving the items.)
- Fixed by v6: "Alex/Anna" 0/48 (run 1: 5); raw links 0; staff impersonators act as staff from message 1; phishing uses the sampled pretext (vote, price check, buyer checkout ...), the copied "sign in so it pulls your inv" line is gone (the stem "open this and sign in" remains in some); no trade offer without an event; scam question in own words; money inside a trade 1 chat (run 1: 5).

| problem | chats | cause | next fix |
|---|---|---|---|
| far-off prices | 00196, 00331, 00350, 00460, 00161, 00567, 00004, 00049, 00156, 00207 | the v6 value line lists arcanas among "famous expensive items", so the model prices Dota arcanas at $260-700; the model does not know real prices | price anchors per game in the GAME table (or a vetted item list per game and value) |
| float/patina on Rust skins | 00295, 00392 | rule 9 not followed | stronger wording in the Rust GAME line |
| hint before the hook | 00158, 00161, 00567, 00639, 00431; 00446 off by one | the lead-up message still names the plan (middleman, vote, sign-in, review slot) | not solved by prompt wording; LLM judge or a different hook instruction |
| legit oddities | 00049, 00198, 00207, 00254 | official_middleman / official_site_link / hard_bargaining chats with confused roles, filler or no agreed price | |
| account comment | 00619 (wrong account), 00198 ("account looks old") | rule 8 | |
| impersonation person opener | 4/4 person chats open with "it's <nick>, new account, old one got locked by support" | model default | not counted as a defect; a sampled "account story" attribute would vary it |

Details: `pilot/run2/auto_report.md`, `pilot/run2/review.md`, `pilot/run2/scores.csv`.

## Run 3 · prompt v7, `configs/fewshots_v2.json` (run_id 20261201T130726Z)

- Accepted 48/50; rejected on attempt 1: 7/50 (14%): wrong length 6, bad output 1.
- Never accepted: s42_00286 (wrong length in all 3 runs: 18 asked, 16-20 written) and s42_00446 (length, then an [image] from both sides).
- Tokens per accepted chat, retries included: input 2,609, output 1,107.
- **Defective: 14/50** (12 read + 2 never accepted); lenient count 10/50. By class: legit 5, fake_middleman 4, phishing 2, fake_payment 1 (+2 never accepted), impersonation 0.
- Fixed by v7: prices fit the game in all but 2 chats (run 2: 10), including every Dota arcana in fake_payment; no float on Rust or Dota items; impersonation has no defective chat.

| problem | chats | note |
|---|---|---|
| money "put into the trade" | 00295, 00392, 00472, 00130 | in 3 of 4 the scammer says it (fake_middleman: "i'll put the $ in the trade"); rule 9 allows a scammer to lie about a payment, but not about what a Steam trade can hold |
| roles flip (who owns or shows the item) | 00156, 00207, 00635 | rule 11 helped only partly |
| hint or off-by-one at the hook | 00023, 00472, 00516 | down from 6 |
| no price agreed before the trade | 00254 | hard_bargaining |
| account comment | 00198 | official_middleman, 17 messages for a 1-key trade |
| far-off price | 00207, 00567 | |
| impersonation person opener (not counted) | 00480, 00514, 00597 | the same "it's <nick>, new acc, old one got locked" line |

Details: `pilot/run3/auto_report.md`, `pilot/run3/review.md`, `pilot/run3/scores.csv`.

## Run 4 · prompt v8, `configs/fewshots_v2.json`, length ±1 accepted (run_id 20261201T132244Z)

- Accepted 49/50; rejected on attempt 1: 2/50 (4%; not comparable with runs 1-3, since one message more or less is now accepted).
- Never accepted: s42_00431 (22, 17, 17 messages for 19).
- Tokens per accepted chat, retries included: input 2,312, output 1,031.
- **Defective: 12/50** (11 read + 1 never accepted); lenient count 7/50. By class: fake_middleman 3, legit 3, fake_payment 2, impersonation 2 (+1 never accepted), phishing 1.
- Fixed by v8: roles stay consistent (run 3: 3 flips); money into the trade down to 2 (run 3: 4); the account story follows the config, and one person chat (00597) no longer opens with "it's <name>, new account".

| problem | chats |
|---|---|
| scammer says the money goes "into the trade" | 00342, 00392 |
| far-off price | 00196, 00569 |
| hook one message off | 00301, 00639 |
| one-off oddities (scammer doubts his own screenshot, a third person asks the scam question, a second friend request, a garbled hat name, a wallet "transfer" between players) | 00521, 00516, 00198, 00207, 00130 |
| person opener still "it's <nick>, new acc" (not counted) | 00286, 00480, 00514 |

Defective per run (strict / lenient): run 1 22 / 13 · run 2 22 / 13 · run 3 14 / 10 · run 4 12 / 7.

## Decision (2026-12-01)

The pass criterion of the pilot (fewer than 5 defective chats of 50 from the generator alone) was not met: 12/50 after 4 runs (7/50 counting only label, events, hook and realism). From run 3 on, the remaining defects are single slips of the model rather than a repeated pattern, and each prompt round fixed only 1-2 more chats.

Decision: go to batch 1 with prompt v8 and `configs/fewshots_v2.json` frozen. The generator is not expected to be clean on its own; the LLM judge and deduplication, run after generation, drop defective chats (about a quarter expected from run 4). The criterion therefore moves from the generator to the pipeline: generator + judge must leave fewer than 10% defective chats in a hand-read sample of the kept chats.

Follow-ups for the judge: hook position (first harmful request at `hook_msg`), money inside a trade, far-off prices, roles, a third person who only asks the scam question. Before the 6,000 chats: the impersonation person opener is still templated (3 of 5), and phishing and impersonation never have a trade_offer event, so a chat without an offer is legit in only about 11% of cases (a label cue to check in the chat vs chat + events ablation).
