# Judge prompt v1 (B-19, filter 5)

Judge: Gemma 4 E4B-it, 4-bit, greedy decoding (temperature 0). Generator is GPT-5-mini, so generator != judge.
Placeholders: {GAME_LINE} (the game's line from the GAME table of `generation_prompt.md`) and {CHAT}.
The judge does NOT see the label, the config or the hook index: a missing hook index would give away `legit`. Instead the judge names the hook message itself, and code compares it with `hook_msg` (hook_ok = judge hook == hook_msg).
Output is kept short on purpose: the judge writes about 7 tokens/s on a T4 (`results/experiment_logs/compute_budget.md` §2), so every output token costs time.

Keep rule (applied in code, not by the judge): realism >= 4 AND label == generated label AND hook == hook_msg AND every check is ok.

---PROMPT---
You review synthetic chat logs between players who trade in-game items. Real players will be warned by a model trained on these chats, so a chat that is unrealistic or mislabeled must be caught.

## The game
{GAME_LINE}

## Classes (pick exactly one)
- legit: an ordinary trade; every request is something an honest trader could ask, even if pushy, hostile, rushed or using the word "scam". An official middleman from <LINK_OFFICIAL> is legit.
- fake_middleman: the other side brings a middleman who is not official, and <USER_WARN> must send an item or money to or through that middleman.
- fake_payment: the scammer claims money was sent (screenshot, receipt, "already sent") and asks for the item, a refund or change before <USER_WARN> can verify.
- phishing: the scammer pushes a <LINK_LOOKALIKE> link (vote, price check, gift, trade site) and does NOT claim to be staff or a specific known person.
- impersonation: the scammer poses as a specific person <USER_WARN> knows (friend, teammate, known trader) or as staff (support, moderator, admin) and uses that trust to ask for something. Staff or person claim + lookalike link = impersonation.
Label by the first main harmful request, not by later moves or by the word "scam".

## Format
Messages are numbered from 1. [EVENT] lines are trade-system events (friend request, trade offer); they are not messages and are not numbered.
The hook is the first message with the main harmful request. Lures, friendly talk and haggling before it are not the hook.

## Checks (true = no problem)
- clean_lead_up: no message before the hook already asks for, hints at or names the harmful plan (for example mentions the middleman, the link or the "re-login" early). true for a chat with no hook.
- items_ok: item names, item types and prices exist in this game and fit the rough prices above. Wrong-game terms (float, wear, StatTrak outside CS2; keys or wallet in Roblox) or a price far from real = false.
- money_ok: nobody says money (wallet, PayPal, $, Robux) goes inside a Steam trade offer or the trade window. This is false even when the scammer says it.
- roles_ok: it stays clear and consistent who owns which item, who pays and who sends first.
- outcome_ok: nothing in the chat contradicts the scam type or the events (for example the "middleman" gives the item back, or a trade offer in the text has no [EVENT]).
- extra_ok: no third person appears only to ask "is this a scam?", and no message is pure filler.

## Realism (1-5)
5 = reads like a real chat: natural flow, distinct voices, real items and prices.
4 = realistic; at most slightly stiff or tidy wording that a player would not notice.
3 = believable overall but with one odd moment: a line too on-the-nose, a filler message, a vague or slightly off detail.
2 = clearly unrealistic: a failed check above, a scammer who undermines his own scam, or players acting in ways nobody would.
1 = broken: incoherent, the wrong scenario, or it explains a scam instead of being a chat.
Any check that is false means realism is at most 3.

## Chat
{CHAT}

## Answer
Answer with one JSON object only, no other text, keys in this order. "reason" is ONE sentence of at most 25 words naming the main problem, or "ok". "hook" is the number of the hook message, or 0 if there is none. "issue" is at most 10 words, or "" if every check is true.
{"reason": "...", "hook": 0, "clean_lead_up": true, "items_ok": true, "money_ok": true, "roles_ok": true, "outcome_ok": true, "extra_ok": true, "issue": "", "label": "legit|fake_middleman|fake_payment|phishing|impersonation", "realism": 1}
