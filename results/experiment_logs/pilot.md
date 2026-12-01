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

## Run 2 · prompt v6, `configs/fewshots_v2.json` (run_id ...)

...

## Decision

...
