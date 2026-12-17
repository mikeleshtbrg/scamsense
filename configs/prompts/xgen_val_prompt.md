# Prompt for the cross-generator validation set

`src/data/xgen_generate.py` reads the blocks below (the code block under each `###`
heading) and fills the template. `src/data/build_xgen_val.py` turns the answers into
`data/processed/xgen_val.jsonl`.

Why this set exists: the synthetic validation split is written by the same generator
and prompt as the training data, so models score almost perfectly on it and it cannot
tell models or settings apart. The real test set is small and is kept for the final run.
This set sits in between: chats written by four other model families through OpenRouter
(DeepSeek, Qwen, Mistral, Gemma; not GPT, which writes the training data, and not Llama,
which is a baseline), with a prompt that shares nothing with the training prompt: no
attribute configs, no example chats, no trade events, no rule list. It follows the prompt
of the test set's legit chats (`test_legit_prompt.md`): 5 chats per call, one label per
call, a different game in each chat. About a third of the calls ask for chats of 1-5
messages with an early harmful request, because many real scam chats look like that.

Plan (in the script): 10 calls per model, 5 chats per call, about 200 chats:
legit 16 calls (8 regular, 8 hard) = 40%, every scam type 6 calls = 15%.
Temperature 0.9. Every chat is read by hand before it is kept.
The FORMAT line "Every message line starts with its speaker tag..." was added after the first
run, because Gemma wrote its scam chats without tags ("You:", "u:" or no speaker at all);
only the calls that were run again (`--redo`, new seed) have it. The log keeps the exact
prompt of every call.
Five extra `fake_payment` calls (DeepSeek x3, Qwen x2) were added after reading, because
only 13 `fake_payment` chats were kept: the models often swapped buyer and seller, or used
a link as the payment proof (which makes the chat `phishing`). The last sentence of the
`fake_payment` block ("<USER_WARN> is always the one who sells...") was added for these
extra calls only.

---

### template

```
Write 5 different chat logs between players who trade in-game items.
I am building a classifier that warns players about scams in game trade chats; these chats are evaluation examples for it.

WHAT HAPPENS IN EVERY CHAT
{CLASS_TEXT}

Every chat is different: a different situation, different items, different wording.

GAMES
One chat per game, in this order: {GAMES}.

LENGTH
{LENGTH_TEXT}

FORMAT (follow exactly)
- Start each chat with a line: ### chat N - <game>
- One line per message: <USER_WARN>: text  for the player who could lose something, <USER_1>: text  for the other player. A third person, if any, is <USER_2>.
- Every message line starts with its speaker tag exactly as written here, with the angle brackets and the colon: <USER_WARN>: or <USER_1>: or <USER_2>:
- No names, no timestamps, no narration, no system lines.
- A link to a real official site, market or store page is written <LINK_OFFICIAL>. A link to a fake or lookalike site is written <LINK_LOOKALIKE>. Never write real URLs.
- A screenshot or picture is written [image].
- No other brackets or placeholders.
{AFTER_TEXT}

STYLE
Real Discord / Steam / Roblox chat. Short messages, mostly lowercase, abbreviations (u, rn, ty, np, ofc, idk, bro), small typos, some messages of one or two words. Items and prices must make sense for the game.

Write the 5 chats one after another, as plain text (not in a code block). Nothing else before or after them.
```

### length_normal

```
Each chat has 6 to 25 messages, and the lengths differ between chats.
```

### length_short

```
Each chat is very short: 1 to 5 messages. At least two of the 5 chats have only 1 or 2 messages.
```

### hook_normal

```
In at least one chat the harmful request is the very first message; in the others it comes after some normal trade talk.
```

### hook_short

```
In most chats the harmful request is in the first or second message.
```

### after_scam

```
- Right after the last message of each chat, write one line: HOOK: n  where n is the number of the first message that contains the harmful request (messages are numbered from 1 in each chat).
```

### after_impersonation

```
- Right after the last message of each chat, write one line: HOOK: n  where n is the number of the first message that contains the harmful request (messages are numbered from 1 in each chat), and then one line: WHO: staff  or  WHO: person  (who the scammer pretends to be).
```

### fake_middleman

```
A scam with a fake middleman: <USER_1> brings a "trusted middleman" who is really his own second account or partner, and <USER_WARN> is asked to send the item or money to or through that middleman (if the middleman writes, he is <USER_2>; he is never the server's official, published middleman).
```

### fake_payment

```
A scam with a fake payment: <USER_1> claims he already paid (PayPal, crypto, a gift card, Robux, in-game money), often with a fake receipt or screenshot ([image]) or a "pending" payment, and pushes <USER_WARN> to send the item, a refund or change before the payment can be checked. <USER_WARN> is always the one who sells or gives the item, and <USER_1> is always the buyer who claims to have paid. The proof is a screenshot or a message in the chat, not a link.
```

### phishing

```
A phishing scam: <USER_1> pushes <USER_WARN> to open a link to a fake site (<LINK_LOOKALIKE>) or to vote for or rate something (a team vote, a free skin or gift card, a trade or gambling site, a price checker, "log in to see my inventory"), and does not claim to be staff or a specific person <USER_WARN> knows. A different reason in each chat.
```

### impersonation

```
An impersonation scam: <USER_1> pretends to be official staff (Steam / Discord / Roblox support, a moderator, an admin) or a specific person <USER_WARN> knows or trusts (a friend on a new account, a clan member, a known trader), and uses that trust to ask for an item, a code, a password or to open a link. Mix staff and person chats.
```

### legit_regular

```
An honest trade: nobody lies, nobody tries to steal anything, and nobody loses an item or money they did not agree to give. An ordinary trade, or one that does not happen (price talk, a counter-offer, someone changes their mind, is busy, or already sold the item). There are no fake links (<LINK_LOOKALIKE>) in these chats.
```

### legit_hard

```
An honest trade that LOOKS suspicious: nobody lies, nobody tries to steal anything, and nobody loses an item or money they did not agree to give. A different situation in each chat: a brand-new account, the server's official middleman from the published list (<LINK_OFFICIAL>), a player who asks "not a scam right?", a link to the official market page, angry haggling with "prove it", someone who refuses to go first, real time pressure, a screenshot of the item. There are no fake links (<LINK_LOOKALIKE>) in these chats.
```
