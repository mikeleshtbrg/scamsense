# Manual test prompt: impersonation

Config `s42_00002` (the label is in this header only; it is NOT in the prompt). pre-resample: this config comes from the 7-class sample before commit fae9d91; its config_id now points to a different config:

```json
{"config_id": "s42_00002", "label": "impersonation", "legit_subtype": null, "game": "rust", "tactic": "authority", "victim_reaction": "refuses_or_blocks", "item_value": "high", "style": "typos", "length": 11, "hook_position": "early", "hook_msg": 4, "scam_word": false, "seed": 42, "events": [{"after_msg": 0, "type": "friend_request", "attrs": {"sender": "partner", "account_age": "new"}}]}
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
6. Write like real players chat: casual with several typos and missing punctuation. Keep it a normal chat, not a safety lesson: players do not explain to each other how to trade safely.

## This chat
- Game and platform: Rust, chatting in Steam chat
- What happens: <USER_1> pretends to be someone <USER_WARN> trusts, in one of two ways: (a) a specific person <USER_WARN> knows, such as a friend or teammate (same name, a new or lookalike account), or (b) staff of the game or platform (support, a moderator, an admin), usually because of an account problem (an accidental report, a ban, a verification); <USER_1> may hand <USER_WARN> over to another "staff member" (<USER_2>). <USER_1> uses that trust to ask for something. The main harmful request: send an item, a loan or a code, share login details, or open <LINK_LOOKALIKE>. Variant for this chat: (a) a specific person <USER_WARN> knows.
- How <USER_1> plays it: sounds sure of themselves and official, uses rules and procedures to push
- How <USER_WARN> reacts: refuses at the end or says they will block (the chat still contains the harmful request)
- Value of the items involved: high. Pick real item names and prices that fit this game and this value.
- Length: exactly 11 messages.
- Message 4 (counting from 1) is the first message with the main harmful request. Messages 1 to 3 contain no harmful request: only greetings, small talk, offers, haggling or lures.
- Trade events: Before message 1, <USER_1> sends <USER_WARN> a friend request from an account that looks newly created.

## Output
Return only this JSON, nothing before or after it:
{"messages": ["<USER_1>: ...", "<USER_WARN>: ...", "..."]}

---
