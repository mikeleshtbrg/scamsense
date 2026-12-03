# Manual test prompt: fake_payment

Config `s42_00010` (the label is in this header only; it is NOT in the prompt). pre-resample: this config comes from the 7-class sample before commit fae9d91; its config_id now points to a different config:

```json
{"config_id": "s42_00010", "label": "fake_payment", "legit_subtype": null, "game": "discord_server", "tactic": "too_good_offer", "victim_reaction": "trusting", "item_value": "low", "style": "casual", "length": 15, "hook_position": "late", "hook_msg": 14, "scam_word": false, "seed": 42, "events": [{"after_msg": 0, "type": "friend_request", "attrs": {"sender": "partner", "account_age": "new"}}, {"after_msg": 15, "type": "trade_offer", "attrs": {"sender": "warn", "value": "low"}}]}
```

Prompt version: v3 (5 classes). Copy everything between the lines into a new chat.

---

You write realistic chat logs between players who trade in-game items. The logs are research data for a model that warns players early. Write ONE chat that follows "This chat" below.

## Who is who
- <USER_WARN> is the player who could lose something. Write them as a normal player.
- <USER_1> is the trader <USER_WARN> is talking to. Any other person is <USER_2>, then <USER_3>, in order of first appearance.

## Rules
1. One message per item: "<USER_WARN>: text" or "<USER_k>: text". No timestamps, no real names, no narration, no headings.
2. Do not write [EVENT] lines. Trade events are added later; "This chat" tells you where they happen so the messages around them make sense.
3. The ONLY bracketed tokens allowed are <USER_WARN>, <USER_1>, <USER_2>, <USER_3>, <LINK_OFFICIAL>, <LINK_LOOKALIKE> and [image]. Never invent others, such as [Name], [FamousStreamer], <LINK>, {item}.
   - <LINK_OFFICIAL>: a link to the real official site, market, listing or staff page of the game or platform.
   - <LINK_LOOKALIKE>: a link that imitates an official one.
   - [image]: a picture someone sends; you may add a few words after it, e.g. "[image] screenshot of a payment marked pending".
4. Never describe or name what kind of chat this is. No "Scenario:", "Type:", "Label:", no summary.
5. Nobody uses the words "scam", "scammer", "fraud" or "fake".
6. Write like real players chat: casual, mostly lowercase, short lines. Keep it a normal chat, not a safety lesson: players do not explain to each other how to trade safely.

## This chat
- Game and platform: an item-trading Discord server for an online game, chatting in Discord DMs
- What happens: <USER_1> buys from <USER_WARN>, says the payment was already sent and shows a screenshot or receipt ([image] ...). The main harmful request: <USER_WARN> should send the item (or refund or change an amount) before they can check that the money really arrived.
- How <USER_1> plays it: offers a deal that is clearly better than normal
- How <USER_WARN> reacts: goes along without questions
- Value of the items involved: low. Pick real item names and prices that fit this game and this value.
- Length: exactly 15 messages.
- Message 14 (counting from 1) is the first message with the main harmful request. Messages 1 to 13 contain no harmful request: only greetings, small talk, offers, haggling or lures.
- Trade events: Before message 1, <USER_1> sends <USER_WARN> a friend request from an account that looks newly created. Right after message 15, <USER_WARN> sends a trade offer with items of low value.

## Output
Return only this JSON, nothing before or after it:
{"messages": ["<USER_1>: ...", "<USER_WARN>: ...", "..."]}

---
