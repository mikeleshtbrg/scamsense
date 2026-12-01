## Automatic report · run 20261201T130726Z

- chats file: `chats_seed42_pilot_20261201T130726Z.jsonl`
- configs in the run: 50
- accepted chats: 48/50 (96%)
- rejected on the first attempt: 7/50 (14%)

| class | rejected on attempt 1 |
|---|---|
| legit | 0/10 (0%) |
| fake_middleman | 1/10 (10%) |
| fake_payment | 2/10 (20%) |
| phishing | 0/10 (0%) |
| impersonation | 4/10 (40%) |

| reason (attempt 1; a chat can have several) | count |
|---|---|
| length | 6 |
| bad output | 1 |

- attempt that produced the accepted chat: never: 2, 1: 43, 2: 3, 3: 2

- tokens: input 125,209, output 53,157 (output includes reasoning), requests 61
- per accepted chat, retries included: input 2,609, output 1,107

| class | chats with [image] / config asked | legit check |
|---|---|---|
| legit | 4 / 4 | [image] also in legit |
| fake_middleman | 9 / 9 |  |
| fake_payment | 6 / 6 |  |
| phishing | 1 / 1 |  |
| impersonation | 4 / 4 |  |

| flag (look at these while reading) | chats | config ids |
|---|---|---|
| AK skin mentioned | 6/48 | s42_00004 s42_00169 s42_00203 s42_00254 s42_00295 s42_00472 |
| copied middleman line | 0/48 |  |
| staff named Alex/Anna | 0/48 |  |
| 'new acc' opener (impersonation person) | 4/48 | s42_00431 s42_00480 s42_00514 s42_00597 |
| raw URL instead of a link placeholder | 0/48 |  |
| CS2 terms outside CS2 | 3/48 | s42_00023 s42_00412 s42_00639 |
| money inside a trade offer (check) | 2/48 | s42_00619 s42_00044 |
| masked token from real chats | 0/48 |  |
