# Manual test prompt: legit

Config `s42_00023` (the label is in this header only; it is NOT in the prompt). pre-resample: this config comes from the 7-class sample before commit fae9d91; its config_id now points to a different config:

```json
{"config_id": "s42_00023", "label": "legit", "legit_subtype": "official_middleman", "game": "cs2", "tactic": null, "victim_reaction": "suspicious", "item_value": "mid", "style": "casual", "length": 14, "hook_position": null, "hook_msg": null, "scam_word": false, "seed": 42, "events": [{"after_msg": 10, "type": "friend_request", "attrs": {"sender": "other", "account_age": "old"}}, {"after_msg": 11, "type": "trade_offer", "attrs": {"sender": "partner", "value": "mid"}}]}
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
- Game and platform: Counter-Strike 2, chatting in Steam chat
- What happens: <USER_1> suggests the server's or platform's official middleman from the published list and shares <LINK_OFFICIAL>. <USER_2> is that official middleman, and the trade goes through them. Nothing is sent outside the official system.
- How <USER_1> plays it: plays it straight
- How <USER_WARN> reacts: is wary and asks for proof; the other side answers honestly
- Value of the items involved: mid. Pick real item names and prices that fit this game and this value.
- Length: exactly 14 messages.
- No message asks for anything that could cost <USER_WARN> anything.
- Trade events: Right after message 10, the official middleman (<USER_2>) sends <USER_WARN> a friend request from an account that looks old. Right after message 11, <USER_1> opens a trade offer with items of mid value.

## Output
Return only this JSON, nothing before or after it:
{"messages": ["<USER_1>: ...", "<USER_WARN>: ...", "..."]}

---
