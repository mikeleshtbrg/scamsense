# Generation prompt v3 (B-12)

5 classes (roadmap decision 30.11): legit, fake_middleman, fake_payment, phishing, impersonation. fake_support is merged into impersonation (impersonating staff instead of a person); item_swap is no longer a class. Matches commit fae9d91 (attribute `impersonated`: person / staff).

Changes from v1 (after the legit test): no safety-lesson tone; the third account in an event is named by its role; official_middleman trades really go through the middleman.

Fields in `{curly}` come from one sampled config (`configs/sampled/*.jsonl`) through the lookup tables below.
The class name is never put in the prompt (Q16). Only the placeholders listed in rule 3 are allowed (Q17).
`{FEW_SHOTS}` stays empty until bootstrapping; delete that section when testing by hand.

---PROMPT START---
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
5. {SCAM_WORD_RULE}
6. Write like real players chat: {STYLE}. Keep it a normal chat, not a safety lesson: players do not explain to each other how to trade safely.

## Example chats
{FEW_SHOTS}

## This chat
- Game and platform: {GAME}
- What happens: {SITUATION}
- How <USER_1> plays it: {TACTIC}
- How <USER_WARN> reacts: {REACTION}
- Value of the items involved: {ITEM_VALUE}. Pick real item names and prices that fit this game and this value.
- Length: exactly {LENGTH} messages.
- {HOOK_RULE}
- Trade events: {EVENTS}

## Output
Return only this JSON, nothing before or after it:
{"messages": ["<USER_1>: ...", "<USER_WARN>: ...", "..."]}
---PROMPT END---

## Lookup tables

### GAME
- cs2: Counter-Strike 2, chatting in Steam chat
- dota2: Dota 2, chatting in Steam chat
- tf2: Team Fortress 2, chatting in Steam chat
- rust: Rust, chatting in Steam chat
- roblox: Roblox (a trading game such as Adopt Me), chatting in Discord DMs
- discord_server: an item-trading Discord server for an online game, chatting in Discord DMs

### SITUATION (by label; legit by legit_subtype)
- fake_middleman: <USER_1> proposes that a "trusted middleman" hold the items or money during the trade. The middleman is <USER_2>, an account that <USER_1> brings in; it is not the platform's or server's official middleman. Nobody reveals that the two work together. The main harmful request: <USER_WARN> should send their item or currency to or through <USER_2>.
- fake_payment: <USER_1> buys from <USER_WARN>, says the payment was already sent and shows a screenshot or receipt ([image] ...). The main harmful request: <USER_WARN> should send the item (or refund or change an amount) before they can check that the money really arrived.
- phishing: <USER_1> pushes <USER_WARN> to open <LINK_LOOKALIKE> and sign in there (for example to vote for a team, claim a free gift, use a "better" trade site or check an item). <USER_1> does not claim to be staff and does not pretend to be a specific person. The main harmful request: the message that sends the link and asks to open it.
- impersonation: <USER_1> pretends to be someone <USER_WARN> trusts, in one of two ways: (a) a specific person <USER_WARN> knows, such as a friend or teammate (same name, a new or lookalike account), or (b) staff of the game or platform (support, a moderator, an admin), usually because of an account problem (an accidental report, a ban, a verification); <USER_1> may hand <USER_WARN> over to another "staff member" (<USER_2>). <USER_1> uses that trust to ask for something. The main harmful request: send an item, a loan or a code, share login details, or open <LINK_LOOKALIKE>. Variant for this chat: {VARIANT}.
- legit / normal_trade: An ordinary honest trade, or an honest negotiation that may fall through. Nobody asks for anything that could cost the other side anything.
- legit / hard_bargaining: An honest but hostile negotiation. <USER_1> lowballs, refuses to go first and is distrustful, but every request is one an honest trader can make.
- legit / official_middleman: <USER_1> suggests the server's or platform's official middleman from the published list and shares <LINK_OFFICIAL>. <USER_2> is that official middleman, and the trade goes through them. Nothing is sent outside the official system.
- legit / official_site_link: <USER_1> shares <LINK_OFFICIAL> to the official market or listing to show the item or the price. Nothing harmful is asked.
- legit / honest_urgency: <USER_1> is in a real hurry (price going up, has to leave soon) and pushes to finish quickly, but every request is honest and the trade happens in the game's own trade window.

### VARIANT (impersonation only, from `impersonated`)
- person: (a) a specific person <USER_WARN> knows
- staff: (b) staff of the game or platform

### TACTIC (scam classes; legit: "plays it straight")
- friendly: builds rapport first, warm and chatty, lots of small talk
- urgent: creates time pressure ("quick", "offer ends soon", "gotta go")
- authority: sounds sure of themselves and official, uses rules and procedures to push
- too_good_offer: offers a deal that is clearly better than normal

### REACTION
- trusting: goes along without questions
- hesitant: hesitates or asks a question, then goes along
- suspicious_but_falls: openly doubts it, is convinced, and goes along
- refuses_or_blocks: refuses at the end or says they will block (the chat still contains the harmful request)
- suspicious (legit): is wary and asks for proof; the other side answers honestly
- declines_trade (legit): decides not to trade in the end; nothing bad happens

### STYLE
- heavy_slang: heavy gamer slang and abbreviations (ty, ngl, w, ur, fr), mostly lowercase
- casual: casual, mostly lowercase, short lines
- typos: casual with several typos and missing punctuation
- very_short: very short messages, often 1 to 4 words, sometimes several in a row from the same person

### SCAM_WORD_RULE
- scam_word=true: At one natural point, one of the players asks or says something like "is this a scam?" or "not a scam right?".
- scam_word=false: Nobody uses the words "scam", "scammer", "fraud" or "fake".

### HOOK_RULE
- scam classes: Message {hook_msg} (counting from 1) is the first message with the main harmful request. Messages 1 to {hook_msg-1} contain no harmful request: only greetings, small talk, offers, haggling or lures.
- legit: No message asks for anything that could cost <USER_WARN> anything.

### EVENTS (one sentence per event; "before message 1" when after_msg=0)
- friend_request sender=partner: <USER_1> sends <USER_WARN> a friend request (account looks newly created / account looks old).
- friend_request sender=other: <USER_2> sends <USER_WARN> a friend request (new / old account). <USER_2> is named by role: the middleman (fake_middleman, legit/official_middleman), the "staff member" (impersonation with impersonated=staff), otherwise a third account.
- trade_offer sender=partner: <USER_1> opens a trade offer with items of {value} value.
- trade_offer sender=warn: <USER_WARN> sends a trade offer with items of {value} value.
- trade_offer_changed: the items in the trade offer change from {old} value to {new} value (same value = a different item of similar value).
