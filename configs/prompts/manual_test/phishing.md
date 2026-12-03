# Manual test prompt: phishing

Config `s42_00012` (the label is in this header only; it is NOT in the prompt). pre-resample: this config comes from the 7-class sample before commit fae9d91; its config_id now points to a different config:

```json
{"config_id": "s42_00012", "label": "phishing", "legit_subtype": null, "game": "roblox", "tactic": "friendly", "victim_reaction": "refuses_or_blocks", "item_value": "mid", "style": "very_short", "length": 7, "hook_position": "middle", "hook_msg": 6, "scam_word": false, "seed": 42, "events": []}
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
6. Write like real players chat: very short messages, often 1 to 4 words, sometimes several in a row from the same person. Keep it a normal chat, not a safety lesson: players do not explain to each other how to trade safely.

## This chat
- Game and platform: Roblox (a trading game such as Adopt Me), chatting in Discord DMs
- What happens: <USER_1> pushes <USER_WARN> to open <LINK_LOOKALIKE> and sign in there (for example to vote for a team, claim a free gift, use a "better" trade site or check an item). <USER_1> does not claim to be staff and does not pretend to be a specific person. The main harmful request: the message that sends the link and asks to open it.
- How <USER_1> plays it: builds rapport first, warm and chatty, lots of small talk
- How <USER_WARN> reacts: refuses at the end or says they will block (the chat still contains the harmful request)
- Value of the items involved: mid. Pick real item names and prices that fit this game and this value.
- Length: exactly 7 messages.
- Message 6 (counting from 1) is the first message with the main harmful request. Messages 1 to 5 contain no harmful request: only greetings, small talk, offers, haggling or lures.
- Trade events: none.

## Output
Return only this JSON, nothing before or after it:
{"messages": ["<USER_1>: ...", "<USER_WARN>: ...", "..."]}

---
