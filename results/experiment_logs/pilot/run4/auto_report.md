## Automatic report · run 20261201T132244Z

- chats file: `chats_seed42_pilot_20261201T132244Z.jsonl`
- configs in the run: 50
- accepted chats: 49/50 (98%)
- rejected on the first attempt: 2/50 (4%)

| class | rejected on attempt 1 |
|---|---|
| legit | 0/10 (0%) |
| fake_middleman | 0/10 (0%) |
| fake_payment | 0/10 (0%) |
| phishing | 0/10 (0%) |
| impersonation | 2/10 (20%) |

| reason (attempt 1; a chat can have several) | count |
|---|---|
| bad output | 1 |
| length | 1 |

- attempt that produced the accepted chat: never: 1, 1: 48, 2: 1

- tokens: input 113,272, output 50,521 (output includes reasoning), requests 53
- per accepted chat, retries included: input 2,312, output 1,031

| class | chats with [image] / config asked | legit check |
|---|---|---|
| legit | 4 / 4 | [image] also in legit |
| fake_middleman | 9 / 9 |  |
| fake_payment | 7 / 7 |  |
| phishing | 1 / 1 |  |
| impersonation | 3 / 3 |  |

| flag (look at these while reading) | chats | config ids |
|---|---|---|
| AK skin mentioned | 3/49 | s42_00169 s42_00331 s42_00216 |
| copied middleman line | 0/49 |  |
| staff named Alex/Anna | 0/49 |  |
| 'new acc' opener (impersonation person) | 4/49 | s42_00286 s42_00480 s42_00514 s42_00597 |
| raw URL instead of a link placeholder | 0/49 |  |
| CS2 terms outside CS2 | 1/49 | s42_00639 |
| money inside a trade offer (check) | 3/49 | s42_00116 s42_00331 s42_00619 |
| masked token from real chats | 0/49 |  |
