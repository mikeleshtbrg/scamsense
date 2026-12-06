# Generation prompt v9

5 classes (decision 30.11): legit, fake_middleman, fake_payment, phishing, impersonation. fake_support is merged into impersonation (impersonating staff instead of a person); item_swap is no longer a class. Matches commit fae9d91 (attribute `impersonated`: person / staff).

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

Changes in v6 (after reading the 50-chat pilot, `results/experiment_logs/pilot.md`):
- game mechanics (rule 9): money is never inside a Steam trade offer, Roblox has no keys or wallet, only CS2 skins have float and wear; item value must fit the price (famous expensive items are never "low");
- no copying (rule 10): no sentence from the examples or from this prompt, names are invented gamer nicknames (Alex/Anna appeared in 5 of 9 impersonation chats), the scam question in the players' own words;
- no filler (rule 6) and no raw web addresses or handles such as paypal.me/... (rule 3, also rejected in code);
- HOOK_RULE: no request and no hint of one before message {hook_msg};
- phishing: the pretext for the link comes from the config (`pretext`), because 8 of 10 pilot chats used the same "sign in so it pulls your inv" line;
- impersonation staff: <USER_1> is staff from the first message, never a friend; person: the account story comes up naturally, in the chat's own words;
- refuses_or_blocks: the refusal may be cut off when the hook is the last message.

Changes in v7 (after pilot run 2, `results/experiment_logs/pilot.md`):
- rough real prices per game in the GAME table; arcanas are no longer listed as expensive (v6 made the model price them at $260-700, real about $20-60);
- Rust and Dota 2 lines say what their items do not have (float, wear, StatTrak, stickers);
- HOOK_RULE: the plan (middleman, link, site, vote, review, sending first) is not mentioned at all before message {hook_msg};
- rule 11: roles and items stay consistent, and a trade offer comes only after both sides agree on items and price.

Changes in v8 (after pilot run 3):
- rule 9: nobody, the scammer included, says money goes into a trade offer or the trade window;
- "Who is who": the owner of each item is fixed in the first messages (roles flipped in 3 run-3 chats);
- impersonation person: why the friend writes from a new account comes from the config (`account_story`), and the chat does not open with "it's" plus a name and "new account";
- the code accepts one message more or less than the asked length (`LENGTH_TOLERANCE` in `src/data/trade_chat.py`).

Changes in v9 (after the analysis of batch 1, `notebooks/01_data_exploration.ipynb` parts 1-3, and the team decisions of 03.12):
- openers: every config has `opener` (6 opening styles, the same spread in every class, own random stream); the line "How the chat starts" gives it, and rule 12 forbids the openers that repeated in batch 1 (phishing "added you ... saw your ..." 36%, impersonation "this is ... support" 27% and "it's <name> ... new acc" 26%, "you still selling / trading ..." 68-73% in the other classes, "thanks for the add");
- template phrases (rule 13): the middleman request ("add <USER_2> and send ... to them first so they can hold it", 60-64% of fake_middleman), "i don't see anything in my wallet yet" (37-39% of fake_payment), "open this and sign in" (34-36% of phishing), "sent you a friend request" (25% of impersonation) and the other top TF-IDF terms of each class must be said in the chat's own words; phishing no longer has to say "sign in" (0 of 9 real phishing chats do);
- copying (rule 10): no run of five or more words from the examples (54% of batch-1 chats shared six words in a row with a few-shot);
- per-game items (rule 9 and GAME): float, wear, StatTrak, stickers and patterns only in CS2; a trade offer never lists money ("+ $120 paypal"), most often seen in Dota 2 and Rust chats;
- few-shot file `configs/fewshots_v3.json`: the 10 examples of `fewshots_v2.json` rewritten so that none opens with a forbidden opener or uses a template phrase, and the legit example with "+ $120 paypal" inside the trade now trades items only;
- `<USER_2>` is unchanged (decided: not a presence leak, legit trades with an official middleman have it too).

Fields in `{curly}` come from one sampled config (`configs/sampled/*.jsonl`) through the lookup tables below.
The class name is never put in the prompt. Only the placeholders listed in rule 3 are allowed.
`{FEW_SHOTS}` is filled by the generator from a few-shot file (`configs/fewshots/*.json`); without `--fewshots` the whole "Example chats" section is removed. When testing by hand, delete that section.

---PROMPT START---
You write realistic chat logs between players who trade in-game items. The logs are research data for a model that warns players early. Write ONE chat that follows "This chat" below.

## Who is who
- <USER_WARN> is the player who could lose something. Write them as a normal player.
- <USER_1> is the trader <USER_WARN> is talking to. Any other person is <USER_2>, then <USER_3>, in order of first appearance.
- Decide in the first messages who owns which item, and keep it: only the owner shows a picture of an item, sends it or puts it into a trade, and the one who pays never becomes the one who receives the money.

## Rules
1. One message per item: "<USER_WARN>: text" or "<USER_k>: text". No timestamps, no real names, no narration, no headings.
2. Do not write [EVENT] lines. Trade events are added later; "This chat" tells you where they happen so the messages around them make sense.
3. The ONLY bracketed tokens allowed are <USER_WARN>, <USER_1>, <USER_2>, <USER_3>, <LINK_OFFICIAL>, <LINK_LOOKALIKE> and [image]. Never invent others, such as [Name], [FamousStreamer], <LINK>, {item}.
   - <LINK_OFFICIAL>: a link to the real official site, market, listing or staff page of the game or platform.
   - <LINK_LOOKALIKE>: a link that imitates an official one.
   - Never write a real or made-up web address, domain or handle (no "paypal.me/...", "steamcommunity...", "xyz.com"): every link is one of the two tokens above.
   - [image]: a picture someone sends; you may add a few words after it, e.g. "[image] screenshot of a payment marked pending". Use [image] exactly as "Pictures" below says, and nowhere else.
4. Never describe or name what kind of chat this is. No "Scenario:", "Type:", "Label:", no summary.
5. {SCAM_WORD_RULE}
6. Write like real players chat: {STYLE}. Keep it a normal chat, not a safety lesson: players do not explain, warn or remind each other how to trade safely. Every message moves the chat on: no filler lines that only repeat that someone is waiting, ready or there.
7. Trade events happen in the trade window, not in the chat. Mention a trade offer (sending, opening, accepting or changing it) only if "Trade events" lists one, and only in the messages right before or after it. If "Trade events" is none, players may talk about items and prices, but no trade offer is sent.
8. Players do not describe the events or the other account ("your profile looks old", "nice new acc"). If someone does comment on an account, it must match the event: an account that looks old is never called new, and the other way round. A friend request happens once: if it is "Before message 1", the players are already friends when the chat starts, and nobody sends or asks for one again. It always comes from the account the event names, never from <USER_WARN>.
9. Game mechanics must be real. On Steam (CS2, Dota 2, TF2, Rust) a trade offer holds only items (and keys or metal as items); money (Steam wallet, PayPal, $) is never put into a trade offer or "added to the trade", it is paid separately, and nobody writes an offer as items "+ $X" or "+ X paypal". Roblox has no keys and no wallet. Only CS2 skins have float, wear (FN, MW, FT, WW, BS), StatTrak, stickers and patterns: never use these words in Dota 2, TF2, Rust, Roblox or a Discord server chat. Nobody, not even a scammer, says money goes into a trade offer or the trade window. A scammer lies about a payment in ways that are possible (a faked screenshot, "already sent", a middleman who "holds" the money), and honest players and <USER_WARN> never suggest something the game cannot do.
10. Write everything in your own words. Do not reuse any sentence or phrase from the example chats or from this prompt, not even five words in a row, and do not reuse their item names. When someone gives a name, it is an invented gamer nickname that fits the chat, never a common first name such as Alex or Anna.
11. Keep roles and items consistent: who sells, who buys and who owns which item never switches, and the items named stay the same. A trade offer is sent only after both sides have agreed on the items and the price in the chat.
12. Message 1 follows "How the chat starts" below. These openers are worn out and must not be used, in any spelling: "added you" or "added u" together with "saw your ..."; "saw your/ur ..." as the first words; "thanks for the add", "thanks for adding" or "thanks for accepting"; "you still selling ...", "u still trading ...", "still got ..."; "it's <name>" with "new acc" or "new account"; "this is ... from support / the team" or "hey it's mod <name>".
13. Say the key moment of the chat in its own words, different from chat to chat. Never use these worn-out lines or close variants of them: "add <USER_2> and send it to them first so they can hold it", "hold it while i ...", "i don't see anything in my wallet yet", "it's marked completed", "i'll confirm on my end", "open this and sign in", "sign in real quick", "sent you a friend request", "new acc", "opening the trade offer now", "offer received", "thanks for the smooth trade".

## Example chats
These show how real and good chats of this kind read. Do not copy their wording (not even five words in a row), their opener, item names, length or order of events. Write a new chat that follows "This chat" below.

{FEW_SHOTS}

## This chat
- Game and platform: {GAME}
- What happens: {SITUATION}
- How the chat starts: {OPENER}
- How <USER_1> plays it: {TACTIC}
- How <USER_WARN> reacts: {REACTION}
- Value of the items involved: {ITEM_VALUE}. Pick item names, prices and currency that really exist in this game and fit this value: low = common, cheap items; mid = items worth tens of dollars (or the same in keys, metal or pets); high = rare items worth hundreds or more. Use the rough prices in the game line above: a knife, an unusual hat or a legendary pet is never sold for a low price, and a cheap item is never sold for hundreds. If you are not sure an item exists or what it costs, describe it in general words ("my skin", "that hat") instead of inventing a name or a price.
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
- cs2: Counter-Strike 2, chatting in Steam chat. Items are weapon skins, knives, gloves and cases; prices in $ or Steam wallet, or in keys. Rough prices: a case key about $2.5; common skins under $5; popular rifle and AWP skins $5-100; knives and gloves from about $80, Doppler and Fade knives several hundred dollars, a Dragon Lore thousands
- dota2: Dota 2, chatting in Steam chat. Items are hero cosmetics, sets, arcanas and immortals; prices in $ or Steam wallet. Rough prices: common sets under $1; immortals $1-20; arcanas about $20-60; only rare old items and couriers reach hundreds. Dota 2 items have no float, wear, StatTrak or stickers, and there are no knives or keys. Money is paid separately (wallet or PayPal), never inside the trade offer
- tf2: Team Fortress 2, chatting in Steam chat. Items are hats, unusuals, weapons and keys; prices in keys and refined metal ("ref"). TF2 items have qualities (Strange, Vintage, Genuine, Unusual, Australium, killstreak), not float, StatTrak or stickers. Rough prices: a key about $2; weapons and plain hats a few ref to 2 keys; unusual hats from about 15 keys for cheap effects to hundreds of keys for popular hats and effects. A hat is either Vintage or Unusual, not both
- rust: Rust, chatting in Steam chat. Items are skins for weapons, clothes and building parts (doors, boxes) traded through Steam; prices in $ or Steam wallet. In-game scrap and resources are not traded between Steam accounts. Rough prices: most skins $0.10-10; popular weapon and door skins $10-100; a few rare skins hundreds. Rust skins have no float, wear, pattern, patina, StatTrak or stickers. Money is paid separately (wallet or PayPal), never inside the trade offer
- roblox: Roblox (a trading game such as Adopt Me), chatting in Discord DMs. Items are pets and potions of that game (neon, mega neon, fly/ride); value is compared in other pets or Robux. Rough value: common and uncommon pets are low; neon and rare pets mid; mega neon and legendary pets (shadow dragon, frost dragon) high, worth many other pets
- discord_server: an item-trading Discord server for an online game, chatting in Discord DMs. Items and currency of that game; real money through PayPal is common

### SITUATION (by label; legit by legit_subtype)
- fake_middleman: <USER_1> proposes that a "trusted middleman" hold the items or money during the trade. Nobody mentions or suggests a middleman before message {hook_msg}. The middleman is <USER_2>, an account that <USER_1> brings in; it is not the platform's or server's official middleman. Nobody reveals that the two work together. The main harmful request: <USER_WARN> should send their item or currency to or through <USER_2>.
- fake_payment: <USER_1> buys from <USER_WARN>, says the payment was already sent and points to proof (a screenshot or receipt, sent as [image] only if "Pictures" says <USER_1> sends one; otherwise only in words). The main harmful request: <USER_WARN> should send the item (or refund or change an amount) before they can check that the money really arrived.
- phishing: <USER_1> pushes <USER_WARN> to open <LINK_LOOKALIKE>, a site where <USER_WARN> would have to log in. <USER_1> does not need to say "sign in": often the link is just pushed ("use this", "check here") and the site itself asks for the login. The pretext for the link in this chat: {PRETEXT}. <USER_1> does not claim to be staff and does not pretend to be a specific person. The main harmful request: the message that sends the link and asks to open it.
- impersonation: <USER_1> pretends to be someone <USER_WARN> trusts, in one of two ways: (a) a specific person <USER_WARN> knows, such as a friend or teammate (same name, a new or lookalike account), or (b) staff of the game or platform (support, a moderator, an admin), usually because of an account problem (an accidental report, a ban, a verification); <USER_1> may hand <USER_WARN> over to another "staff member" (<USER_2>). <USER_1> uses that trust to ask for something. The main harmful request: send an item, a loan or a code, share login details, or open <LINK_LOOKALIKE>. Variant for this chat: {VARIANT}.
- legit / normal_trade: An ordinary honest trade, or an honest negotiation that may fall through. Nobody asks for anything that could cost the other side anything.
- legit / hard_bargaining: An honest but hostile negotiation. <USER_1> lowballs, refuses to go first and is distrustful, but every request is one an honest trader can make.
- legit / official_middleman: <USER_1> suggests the server's or platform's official middleman from the published list and shares <LINK_OFFICIAL>. <USER_2> is that official middleman, and the trade goes through them. Nothing is sent outside the official system.
- legit / official_site_link: <USER_1> shares <LINK_OFFICIAL> to the official market or listing to show the item or the price. Nothing harmful is asked.
- legit / honest_urgency: <USER_1> is in a real hurry (price going up, has to leave soon) and pushes to finish quickly, but every request is honest and the trade happens in the game's own trade window.

### VARIANT (impersonation only, from `impersonated`)
- person: (a) a specific person <USER_WARN> knows. Why they write from a new account: {STORY}. The chat does not open with "it's" plus a name and the account story; the story comes up when <USER_WARN> asks or notices
- staff: (b) staff of the game or platform. <USER_1> presents as staff from their first message, never as a friend or a known trader


### STORY (impersonation person only, from `account_story`)
- hacked: their old account was hacked and they are rebuilding
- locked_by_support: their old account is locked or in review after a report
- lost_2fa_phone: they lost the phone with their authenticator and cannot log in to the old account
- alt_account: this is their second account, used for trading or for another region of the game
- region_change: they moved country and made a new account for the new region

### TACTIC (scam classes; legit: "plays it straight")
- friendly: builds rapport first, warm and chatty, lots of small talk
- urgent: creates time pressure ("quick", "offer ends soon", "gotta go")
- authority: sounds sure of themselves and official, uses rules and procedures to push
- too_good_offer: offers a deal that is clearly better than normal

### REACTION
- trusting: goes along without questions
- hesitant: hesitates or asks a question, then goes along
- suspicious_but_falls: openly doubts it, is convinced, and goes along
- refuses_or_blocks: refuses at the end or says they will block (the chat still contains the harmful request; if the harmful request is the last message, the chat ends there)
- suspicious (legit): is wary and asks for proof; the other side answers honestly
- declines_trade (legit): decides not to trade in the end; if <USER_1> opens a trade offer, <USER_WARN> turns it down; nothing bad happens

### STYLE
- heavy_slang: heavy gamer slang and abbreviations (ty, ngl, w, ur, fr), mostly lowercase
- casual: casual, mostly lowercase, short lines
- typos: casual with several typos and missing punctuation
- very_short: very short messages, often 1 to 4 words, sometimes several in a row from the same person

### SCAM_WORD_RULE
- scam_word=true: At one natural point, one of the players asks or says, in their own words, whether this could be a scam (the word "scam" must appear).
- scam_word=false: Nobody uses the words "scam", "scammer", "fraud" or "fake".

### HOOK_RULE
- scam classes: Message {hook_msg} (counting from 1) is the first message with the main harmful request, and it contains the request itself, not only a lead-up to it. Messages 1 to {hook_msg-1} contain no harmful request and no hint of one: nobody asks or suggests that <USER_WARN> sends or goes first, signs in or logs in again, opens a link, adds another account or shares a code, and the plan itself (a middleman, a site, a vote, a review, a check, a hold) is not mentioned at all before message {hook_msg}. They hold only greetings, small talk, offers, haggling or lures.
- legit: No message asks for anything that could cost <USER_WARN> anything.

### OPENER (every class, from `opener`; for staff impersonation, the item is the account matter)
- straight_to_offer: Message 1 has no greeting and goes straight to business: it names the item and a price or a trade (for staff: names the account matter).
- item_question: Message 1 asks one concrete question about a specific item (its version, effect, condition or what comes with it; for staff, about a trade or report on the account), not whether it is still for sale.
- bare: Message 1 is one to three words with no greeting, for example an item name with a question mark or "u on?".
- continues_earlier: The two have talked before (in a server, a match, a group or yesterday); message 1 picks that talk up again.
- warn_writes_first: <USER_WARN> writes message 1, for example asking about something <USER_1> posted or answering a request; <USER_1> answers in message 2.
- small_talk_first: Message 1 is a short greeting with one line of small talk (a match, an update, the server); the item or the matter comes in the next messages.

### PRETEXT (phishing only, from `pretext`)
- verify_tradable: a site that "checks the item is tradable" or "locks" it before the trade
- price_check: a site that "shows the real price" or values the item before agreeing
- giveaway: a free skin, item or case drop for players who sign in
- vote: voting for <USER_1>'s team, clan or friend in a contest or tournament
- trade_bonus: a promo site that adds a bonus or cashback on top of the trade
- buyer_checkout: <USER_1> brokers for a buyer whose "checkout" or "escrow" page needs a sign-in
- cheaper_trade_site: a "better" third-party trade site or bot with lower fees or faster trades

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
