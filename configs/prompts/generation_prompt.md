# Generation prompt v5

5 classes (roadmap decision 30.11): legit, fake_middleman, fake_payment, phishing, impersonation. fake_support is merged into impersonation (impersonating staff instead of a person); item_swap is no longer a class. Matches commit fae9d91 (attribute `impersonated`: person / staff).

Changes from v1 (after the legit test): no safety-lesson tone; the third account in an event is named by its role; official_middleman trades really go through the middleman.

Changes in v4 (after reading the first 10 generated chats):
- a trade offer is mentioned only when the trade events have one, and not before it happens (rule 7);
- what players say about an account (new or old) matches the friend-request event; a friend request that happened before message 1 is not sent again, and it comes from the account the event names (rules 7 and 8);
- players do not narrate the events ("profile looks old"), and honest trades have no safety-lesson tone (rules 6 and 8);
- fake_middleman: nobody mentions a middleman before message {hook_msg} (SITUATION);
- item names, prices and currency must fit the game (GAME table and the line "Value of the items involved");
- few-shot examples are filled into {FEW_SHOTS} by `src/data/generate.py --fewshots <file>`; real examples carry a note that their events were not recorded.

Changes in v5 (images, decision of 30.11, before the pilot):
- every config has `image` (none / warn / partner_real / partner_fake, rates in `configs/attribute_space.yaml`); the line "Pictures" says who sends the one [image] and whether it is genuine, and rule 3 allows [image] only there;
- legit chats also have pictures (40%), so [image] alone does not point to a scam;
- fake_payment shows its payment proof as a picture only when the config has one;
- declines_trade (legit): if <USER_1> opens a trade offer, <USER_WARN> turns it down.

Fields in `{curly}` come from one sampled config (`configs/sampled/*.jsonl`) through the lookup tables below.
The class name is never put in the prompt (Q16). Only the placeholders listed in rule 3 are allowed (Q17).
`{FEW_SHOTS}` is filled by the generator from a few-shot file (`configs/fewshots/*.json`); without `--fewshots` the whole "Example chats" section is removed. When testing by hand, delete that section.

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
   - [image]: a picture someone sends; you may add a few words after it, e.g. "[image] screenshot of a payment marked pending". Use [image] exactly as "Pictures" below says, and nowhere else.
4. Never describe or name what kind of chat this is. No "Scenario:", "Type:", "Label:", no summary.
5. {SCAM_WORD_RULE}
6. Write like real players chat: {STYLE}. Keep it a normal chat, not a safety lesson: players do not explain, warn or remind each other how to trade safely.
7. Trade events happen in the trade window, not in the chat. Mention a trade offer (sending, opening, accepting or changing it) only if "Trade events" lists one, and only in the messages right before or after it. If "Trade events" is none, players may talk about items and prices, but no trade offer is sent.
8. Players do not describe the events or the other account ("your profile looks old", "nice new acc"). If someone does comment on an account, it must match the event: an account that looks old is never called new, and the other way round. A friend request happens once: if it is "Before message 1", the players are already friends when the chat starts, and nobody sends or asks for one again. It always comes from the account the event names, never from <USER_WARN>.

## Example chats
These show how real and good chats of this kind read. Do not copy their wording, item names, length or order of events. Write a new chat that follows "This chat" below.

{FEW_SHOTS}

## This chat
- Game and platform: {GAME}
- What happens: {SITUATION}
- How <USER_1> plays it: {TACTIC}
- How <USER_WARN> reacts: {REACTION}
- Value of the items involved: {ITEM_VALUE}. Pick item names, prices and currency that really exist in this game and fit this value. If you are not sure an item exists, describe it in general words ("my skin", "that hat") instead of inventing a name.
- Length: exactly {LENGTH} messages.
- {HOOK_RULE}
- Trade events: {EVENTS}
- Pictures: {IMAGE}

## Output
Return only this JSON, nothing before or after it:
{"messages": ["<USER_1>: ...", "<USER_WARN>: ...", "..."]}
---PROMPT END---

## Lookup tables

### GAME
- cs2: Counter-Strike 2, chatting in Steam chat. Items are weapon skins, knives, gloves and cases; prices in $ or Steam wallet, or in keys
- dota2: Dota 2, chatting in Steam chat. Items are hero cosmetics, sets, arcanas and immortals; prices in $ or Steam wallet
- tf2: Team Fortress 2, chatting in Steam chat. Items are hats, unusuals, weapons and keys; prices in keys and refined metal ("ref")
- rust: Rust, chatting in Steam chat. Items are skins for weapons, clothes and building parts (doors, boxes) traded through Steam; prices in $ or Steam wallet. In-game scrap and resources are not traded between Steam accounts
- roblox: Roblox (a trading game such as Adopt Me), chatting in Discord DMs. Items are pets and potions of that game (neon, mega neon, fly/ride); value is compared in other pets or Robux
- discord_server: an item-trading Discord server for an online game, chatting in Discord DMs. Items and currency of that game; real money through PayPal is common

### SITUATION (by label; legit by legit_subtype)
- fake_middleman: <USER_1> proposes that a "trusted middleman" hold the items or money during the trade. Nobody mentions or suggests a middleman before message {hook_msg}. The middleman is <USER_2>, an account that <USER_1> brings in; it is not the platform's or server's official middleman. Nobody reveals that the two work together. The main harmful request: <USER_WARN> should send their item or currency to or through <USER_2>.
- fake_payment: <USER_1> buys from <USER_WARN>, says the payment was already sent and points to proof (a screenshot or receipt, sent as [image] only if "Pictures" says <USER_1> sends one; otherwise only in words). The main harmful request: <USER_WARN> should send the item (or refund or change an amount) before they can check that the money really arrived.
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
- declines_trade (legit): decides not to trade in the end; if <USER_1> opens a trade offer, <USER_WARN> turns it down; nothing bad happens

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

### IMAGE (from `image`; exactly one [image] message when it is not none)
- none: Nobody sends a picture; do not write [image].
- warn: <USER_WARN> sends one picture: one of their messages starts with [image] and a few words (for example their item, inventory or price check). It is genuine.
- partner_real: <USER_1> sends one picture: one of their messages starts with [image] and a few words. It is genuine and shows what <USER_1> says it shows.
- partner_fake: <USER_1> sends one picture: one of their messages starts with [image] and a few words. It is faked or edited (for example a doctored payment screenshot, a fake inventory or a fake staff badge), but <USER_1> presents it as real and the words around it never say it is fake.

### EVENTS (one sentence per event; "before message 1" when after_msg=0)
- friend_request sender=partner: <USER_1> sends <USER_WARN> a friend request (account looks newly created / account looks old).
- friend_request sender=other: <USER_2> sends <USER_WARN> a friend request (new / old account). <USER_2> is named by role: the middleman (fake_middleman, legit/official_middleman), the "staff member" (impersonation with impersonated=staff), otherwise a third account.
- trade_offer sender=partner: <USER_1> opens a trade offer with items of {value} value.
- trade_offer sender=warn: <USER_WARN> sends a trade offer with items of {value} value.
- trade_offer_changed: the items in the trade offer change from {old} value to {new} value (same value = a different item of similar value).
