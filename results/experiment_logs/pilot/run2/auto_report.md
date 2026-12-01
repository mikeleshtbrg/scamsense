## Automatic report · run 20261201T125526Z

- chats file: `chats_seed42_pilot_20261201T125526Z.jsonl`
- configs in the run: 50
- accepted chats: 48/50 (96%)
- rejected on the first attempt: 4/50 (8%)

| class | rejected on attempt 1 |
|---|---|
| legit | 1/10 (10%) |
| fake_middleman | 0/10 (0%) |
| fake_payment | 1/10 (10%) |
| phishing | 0/10 (0%) |
| impersonation | 2/10 (20%) |

| reason (attempt 1; a chat can have several) | count |
|---|---|
| length | 3 |
| image | 1 |
| scam_word=false | 1 |

- attempt that produced the accepted chat: never: 2, 1: 46, 2: 2

- tokens: input 106,944, output 50,225 (output includes reasoning), requests 56
- per accepted chat, retries included: input 2,228, output 1,046

| class | chats with [image] / config asked | legit check |
|---|---|---|
| legit | 4 / 4 | [image] also in legit |
| fake_middleman | 9 / 9 |  |
| fake_payment | 6 / 6 |  |
| phishing | 1 / 1 |  |
| impersonation | 4 / 4 |  |

| flag (look at these while reading) | chats | config ids |
|---|---|---|
| AK skin mentioned | 5/48 | s42_00004 s42_00392 s42_00331 s42_00252 s42_00597 |
| copied middleman line | 0/48 |  |
| staff named Alex/Anna | 0/48 |  |
| 'new acc' opener (impersonation person) | 4/48 | s42_00431 s42_00480 s42_00514 s42_00597 |
| raw URL instead of a link placeholder | 0/48 |  |
| CS2 terms outside CS2 | 6/48 | s42_00142 s42_00023 s42_00295 s42_00392 s42_00597 s42_00639 |
| money inside a trade offer (check) | 3/48 | s42_00023 s42_00619 s42_00044 |
| masked token from real chats | 0/48 |  |
