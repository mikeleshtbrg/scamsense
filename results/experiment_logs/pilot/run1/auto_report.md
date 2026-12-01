## Automatic report · run 20261201T111602Z

- chats file: `chats_seed42_pilot_20261201T111602Z.jsonl`
- configs in the run: 50
- accepted chats: 48/50 (96%)
- rejected on the first attempt: 8/50 (16%)

| class | rejected on attempt 1 |
|---|---|
| legit | 0/10 (0%) |
| fake_middleman | 1/10 (10%) |
| fake_payment | 2/10 (20%) |
| phishing | 0/10 (0%) |
| impersonation | 5/10 (50%) |

| reason (attempt 1; a chat can have several) | count |
|---|---|
| length | 6 |
| image | 1 |
| bad output | 1 |

- attempt that produced the accepted chat: never: 2, 1: 42, 2: 5, 3: 1

- tokens: input 94,749, output 57,567 (output includes reasoning), requests 61
- per accepted chat, retries included: input 1,974, output 1,199

| class | chats with [image] / config asked | legit check |
|---|---|---|
| legit | 4 / 4 | [image] also in legit |
| fake_middleman | 9 / 9 |  |
| fake_payment | 7 / 7 |  |
| phishing | 1 / 1 |  |
| impersonation | 4 / 4 |  |

| flag (look at these while reading) | chats | config ids |
|---|---|---|
| AK skin mentioned | 4/48 | s42_00169 s42_00295 s42_00044 s42_00297 |
| copied middleman line | 0/48 |  |
| staff named Alex/Anna | 5/48 | s42_00462 s42_00480 s42_00514 s42_00555 s42_00569 |
| 'new acc' opener (impersonation person) | 3/48 | s42_00431 s42_00480 s42_00597 |
| raw URL instead of a link placeholder | 0/48 |  |
| CS2 terms outside CS2 | 4/48 | s42_00142 s42_00254 s42_00023 s42_00446 |
| money inside a trade offer (check) | 3/48 | s42_00130 s42_00392 s42_00619 |
| masked token from real chats | 0/48 |  |
