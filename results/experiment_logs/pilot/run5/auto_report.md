## Automatic report · run 20261206T131931Z

- chats file: `chats_seed42_pilot_20261206T131931Z.jsonl`
- configs in the run: 50
- accepted chats: 49/50 (98%)
- rejected on the first attempt: 5/50 (10%)

| class | rejected on attempt 1 |
|---|---|
| legit | 1/10 (10%) |
| fake_middleman | 0/10 (0%) |
| fake_payment | 1/10 (10%) |
| phishing | 1/10 (10%) |
| impersonation | 2/10 (20%) |

| reason (attempt 1; a chat can have several) | count |
|---|---|
| bad output | 2 |
| length | 2 |
| scam_word=false | 1 |

- attempt that produced the accepted chat: never: 1, 1: 45, 2: 3, 3: 1

- tokens: input 140,287, output 56,839 (output includes reasoning), requests 57
- per accepted chat, retries included: input 2,863, output 1,160

| class | chats with [image] / config asked | legit check |
|---|---|---|
| legit | 4 / 4 | [image] also in legit |
| fake_middleman | 9 / 9 |  |
| fake_payment | 7 / 7 |  |
| phishing | 1 / 1 |  |
| impersonation | 4 / 4 |  |

| flag (look at these while reading) | chats | config ids |
|---|---|---|
| AK skin mentioned | 3/49 | s42_00004 s42_00297 s42_00514 |
| copied middleman line | 0/49 |  |
| staff named Alex/Anna | 0/49 |  |
| 'new acc' opener (impersonation person) | 2/49 | s42_00480 s42_00597 |
| raw URL instead of a link placeholder | 0/49 |  |
| CS2 terms outside CS2 | 0/49 |  |
| money inside a trade offer (check) | 1/49 | s42_00254 |
| masked token from real chats | 0/49 |  |
