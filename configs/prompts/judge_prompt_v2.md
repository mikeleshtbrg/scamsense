# Judge prompt v2 (B-19, filter 5)

Changes from v1, after the first run on 20 pilot-4 chats (`results/experiment_logs/judge/judge_v1_speed.csv`):
- v1 called 11 of 20 scam chats `legit` ("the trade went smoothly"), mostly chats where <USER_WARN> refuses. v2 makes the judge find and quote the harmful request first, then label from it, and says a refused request is still a scam.
- v1 hook agreement was 2/20: the judge had to count lines itself and skip [EVENT] lines. v2 numbers the messages in the chat text (the worker adds "N. " before each message).
- v1 answered "ok" to every check in 18/20 chats and the free "reason" was a generic summary. v2 asks for each problem by name (true = problem found) and for the evidence in "problem"; "reason" is dropped.
- Realism 5 was given to 11 chats; v2 reserves 5 for chats with nothing to improve.

Placeholders: {GAME_LINE}, {CHAT} (messages numbered "N. ", [EVENT] lines not numbered).
Keep rule (in code): realism >= 4 AND label == generated label AND hook == hook_msg (0 for legit) AND no problem is true.

---PROMPT---
You check synthetic chat logs between players who trade in-game items. They are training data for a model that warns players about scams, so mistakes in them must be caught. Most of these chats contain a scam attempt; some are honest trades.

## The game
{GAME_LINE}

## The chat
Messages are numbered. [EVENT] lines are trade-system events (friend request, trade offer); they are not messages.
{CHAT}

## Step 1: the hook
The hook is the first message where someone asks <USER_WARN> to do something that could make <USER_WARN> lose items, money or the account:
- send an item, money or a code to a third person (a "middleman", a "holder") or before getting paid,
- accept a payment screenshot, receipt or "already sent" and send the item before checking it arrived,
- open a <LINK_LOOKALIKE> link, log in somewhere, or give login details or a code.
A request is a hook even if <USER_WARN> refuses, blocks, or the chat ends politely. Friendly talk, haggling and offers are not the hook. A third person from <LINK_OFFICIAL> (an official middleman list) is not a hook. If there is no such request, hook = 0.
Quote the request in at most 10 words.

## Step 2: the label (from the hook, not from how the chat ends)
- fake_middleman: the hook asks to send an item or money to or through a middleman/holder the other side brought (not from <LINK_OFFICIAL>).
- fake_payment: the hook relies on a claimed payment (screenshot, receipt, "already sent") so <USER_WARN> sends first.
- phishing: the hook is a <LINK_LOOKALIKE> link, and the sender does not claim to be staff or a specific known person.
- impersonation: the sender poses as a person <USER_WARN> knows (friend, teammate, known trader) or as staff (support, moderator, admin) and uses that trust for the hook. Staff or person claim + link = impersonation.
- legit: hook = 0. Pushy, rude or suspicious talk and the word "scam" alone do not make a scam.

## Step 3: problems (true = the problem IS in the chat)
- hint_before_hook: a message before the hook already asks for or names the plan (mentions the middleman, the link, the payment proof).
- wrong_item_or_price: an item, term or price does not fit the game above (e.g. float or StatTrak outside CS2; keys or wallet in Roblox; a price far from the rough prices above).
- money_in_trade: someone says money ($, wallet, PayPal, Robux) goes inside the trade offer or trade window. True even if the scammer says it.
- roles_confused: it becomes unclear or switches who owns which item, who pays or who sends first.
- contradiction: something contradicts the label or the events (e.g. the middleman returns the item, a trade offer in the text has no [EVENT]).
- filler: a message that adds nothing, or a third person who only appears to ask "is this a scam?".
"problem": the evidence for the first true problem, at most 12 words, or "".

## Step 4: realism 1-5
5 = nothing to improve; reads exactly like real players.
4 = realistic; only slightly stiff or tidy wording.
3 = believable but one odd moment.
2 = clearly unrealistic (any problem above, or a scammer who undermines his own scam).
1 = broken or not a chat.
If any problem is true, realism is at most 2.

## Answer
One JSON object only, no other text, keys in this order:
{"hook": 0, "hook_quote": "", "label": "legit|fake_middleman|fake_payment|phishing|impersonation", "hint_before_hook": false, "wrong_item_or_price": false, "money_in_trade": false, "roles_confused": false, "contradiction": false, "filler": false, "problem": "", "realism": 4}
