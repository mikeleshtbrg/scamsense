## Automatic report · run 20261206T133535Z

- chats file: `chats_seed42_pilot_20261206T133535Z.jsonl`
- configs in the run: 50
- accepted chats: 47/50 (94%)
- rejected on the first attempt: 7/50 (14%)

| class | rejected on attempt 1 |
|---|---|
| legit | 0/10 (0%) |
| fake_middleman | 1/10 (10%) |
| fake_payment | 1/10 (10%) |
| phishing | 1/10 (10%) |
| impersonation | 4/10 (40%) |

| reason (attempt 1; a chat can have several) | count |
|---|---|
| bad output | 4 |
| length | 3 |

- attempt that produced the accepted chat: never: 3, 1: 43, 2: 2, 3: 2

- tokens: input 158,909, output 80,675 (output includes reasoning), requests 62
- per accepted chat, retries included: input 3,381, output 1,716

| class | chats with [image] / config asked | legit check |
|---|---|---|
| legit | 4 / 4 | [image] also in legit |
| fake_middleman | 9 / 9 |  |
| fake_payment | 6 / 6 |  |
| phishing | 1 / 1 |  |
| impersonation | 4 / 4 |  |

| flag (look at these while reading) | chats | config ids |
|---|---|---|
| AK skin mentioned | 4/47 | s42_00169 s42_00254 s42_00295 s42_00472 |
| copied middleman line | 0/47 |  |
| staff named Alex/Anna | 0/47 |  |
| 'new acc' opener (impersonation person) | 1/47 | s42_00480 |
| raw URL instead of a link placeholder | 0/47 |  |
| CS2 terms outside CS2 | 1/47 | s42_00023 |
| money inside a trade offer (check) | 0/47 |  |
| masked token from real chats | 0/47 |  |
