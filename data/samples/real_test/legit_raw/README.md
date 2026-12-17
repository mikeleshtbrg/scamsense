# Legit chats of the real test set (raw outputs)

The real test set (`../real_test_v2.jsonl`) has real scam chats only; no real
legit trade chat could be found. Its legit chats (`source=synthetic_other`) were
made with a separate prompt (`configs/prompts/test_legit_prompt.md`) in a new
Claude chat and a new Gemini chat, 5 chats per run:

| file | tool | type |
|------|------|------|
| `claude_regular.txt` | Claude | regular |
| `claude_hard.txt` | Claude | hard (honest, looks suspicious) |
| `gemini_regular.txt` | Gemini | regular |
| `gemini_hard.txt` | Gemini | hard |

Each chat was read by hand. `legit_decisions.csv` lists every chat (`file#chatN`),
whether it was kept, why, and its id in `real_test_v2.jsonl`. 18 of 20 were kept.
These files have no personal data: every chat was written by a model.

## Round 2 (17.12.2026)
To bring the legit part of the final test set to 25 regular + 25 hard (18 from round 1 + 2 real legit chats found during the collection + 30 here), the same prompt (`configs/prompts/test_legit_prompt.md`) was run again:

| file | tool | type | chats | kept |
|------|------|------|-------|------|
| `claude2_regular.txt` | Claude | regular | 14 | 7 |
| `claude2_hard.txt` | Claude | hard | 16 | 9 |
| `gemini2_regular.txt` | Gemini (2 new chats) | regular | 10 | 7 |
| `gemini2_hard.txt` | Gemini (2 new chats) | hard | 10 | 7 |

The Claude chats were written in the same session that collected the real chats (not a fresh chat), with the link written as `<LINK>`. The Gemini chats came from new Gemini chats with the prompt unchanged. Every chat was read; `legit_decisions_round2.csv` lists each one with kept/rejected and the reason (6 Gemini chats were rejected for duplicates or unrealistic details; 14 Claude chats were left out only to keep 15 per tool). The 30 kept chats, with `<LINK_OFFICIAL>` changed to the neutral `<LINK>`, are in `legit_round2_kept.jsonl` in the `real_test_v2` format (`source=synthetic_other`).

