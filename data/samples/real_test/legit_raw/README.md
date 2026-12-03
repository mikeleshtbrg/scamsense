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
