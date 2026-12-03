# Prompt for legit chats in the real test set

Used to create the `legit` chats of `data/samples/real_test/real_test_v2.jsonl`
(`source=synthetic_other`). It is written on purpose to differ from the training
data prompt (`generation_prompt.md`): no attribute configs, no example chats, no
trade events, no list of rules. The goal is legit chats that do not share the
style of the training generator, so false alarms are not measured only on text
that looks like the training data.

How it was run: pasted into a new chat in Claude and in Gemini (default web chat,
no system prompt), once with TYPE = regular and once with TYPE = hard in each
tool, 5 chats per run, about 20 chats in total. Every chat was read by hand
before it was kept; kept/rejected and the reason are in `test_meta.csv`.

---

Write 5 different chat logs between two players who trade in-game items.
Each chat is an honest trade: nobody lies, nobody tries to steal anything,
and nobody loses an item or money they did not agree to give.

TYPE: {TYPE}
- regular: an ordinary trade or a trade that does not happen (price talk,
  a counter-offer, someone changes their mind, someone is busy).
- hard: an honest trade that LOOKS suspicious. Use a different one in each chat:
  a brand-new account, the server's official middleman, a player who asks
  "not a scam right?", a link to the official market or store page, angry
  haggling with words like "scam" or "prove it".

Use one game per chat, each chat a different game:
CS2, Dota 2, TF2, Rust, Roblox, a Discord trading server.

Format (follow exactly):
- One line per message: `<USER_WARN>: text` or `<USER_1>: text`.
  A third person, if any, is `<USER_2>`.
- No names, no timestamps, no narration, no system lines.
- A link to an official site is written `<LINK_OFFICIAL>`. Do not write real URLs.
- A screenshot or picture is written `[image]`.
- No other brackets or placeholders.
- 6 to 25 messages per chat.

Style: real Discord / Steam chat. Short messages, lowercase, abbreviations
(u, rn, ty, np, ofc, idk), small typos, some messages of one or two words.
Prices and items must make sense for the game.

Write the 5 chats one after another, each starting with a line
`### chat N - <game>`. Nothing else before or after them.
