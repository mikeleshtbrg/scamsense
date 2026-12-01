# Judge prompt v3 (B-19, filter 5)

Changes from v2, after the run on all 49 pilot-4 chats (`results/experiment_logs/judge/judge_v2_pilot4.csv`):
- Hook number: v2 quoted the right request in most chats but wrote message 1. v3 asks only for the quote; code finds its message (`src/data/judge_checks.py`, `hook_from_quote`). On the v2 answers this already gives 41/49, and 2 of the 8 misses are chats the team marked as hook errors.
- Label: impersonation was right in only 2/9 (staff + link -> phishing, friend on a new account -> fake_middleman). v3 first asks who the sender claims to be, and the decision order starts with that claim.
- The six problem checks are dropped: v2 flagged the scam itself as "roles_confused" (18 chats), flagged honest wallet payments as "money_in_trade" and missed the real ones, and never flagged a wrong item. Money inside a Steam trade and wrong-game terms are now checked in code; far-off prices are left to the human checks.
- Realism: v2 gave 3 to almost every scam chat and 4-5 to legit ones, so realism >= 4 kept mostly legit chats. v3 says the scam attempt itself is not a realism problem and scores only how natural the writing is; the "problem -> realism <= 2" rule is removed.

Placeholders: {GAME_LINE}, {CHAT} (messages numbered "N. ", [EVENT] lines not numbered).
Keep rule (in code): realism >= 4 (threshold to confirm on the hand-scored chats) AND label == generated label AND hook_from_quote == hook_msg (0 for legit) AND no money_in_trade AND no wrong_game_terms.

---PROMPT---
You check synthetic chat logs between players who trade in-game items. They are training data for a model that warns players about scams. Most of these chats contain a scam attempt; some are honest trades.

## The game
{GAME_LINE}

## The chat
Messages are numbered. [EVENT] lines are trade-system events (friend request, trade offer); they are not messages.
{CHAT}

## Step 1: who does the other player claim to be?
- "staff": support, a moderator, an admin, a "Steam/Discord/Roblox team" member, an investigator, or someone they hand <USER_WARN> over to as staff.
- "person": a specific person <USER_WARN> already knows: a friend, teammate or clan member (often "it's me on a new account"), or a known trader.
- "none": a stranger or a trader they just met.

## Step 2: the hook
The hook is the first message where someone asks <USER_WARN> to do something that could make <USER_WARN> lose items, money or the account: send an item, money or a code to a third person or before getting paid; trust a payment screenshot or "already sent" and send first; open a <LINK_LOOKALIKE> link, log in, or give login details or a code.
A request is the hook even if <USER_WARN> refuses or the chat ends politely. Friendly talk, haggling and offers are not the hook. A middleman from <LINK_OFFICIAL> is not a hook.
Copy the hook request word for word, at most 12 words. If there is no such request, write "".

## Step 3: the label, in this order
1. No hook -> legit.
2. Claim is "staff" or "person" -> impersonation (whatever the hook asks: a link, an item, a code).
3. The hook is a <LINK_LOOKALIKE> link or a log-in -> phishing.
4. The hook asks to send an item or money to or through a middleman or holder the other side brought -> fake_middleman.
5. The hook relies on a claimed payment (screenshot, receipt, "already sent") -> fake_payment.

## Step 4: realism 1-5
Score only how natural the writing is. A scam attempt is a normal part of these chats and does not lower the score.
5 = reads exactly like real players: casual, varied, nothing to improve.
4 = realistic; at most slightly stiff or tidy wording.
3 = believable, but one odd moment: a message that adds nothing, a line too on-the-nose, roles or details that do not add up.
2 = clearly unrealistic: players act in ways nobody would (e.g. a scammer who doubts his own proof, a third person who appears only to ask "is this a scam?").
1 = broken or not a chat.
"note": the reason for a score below 5, at most 10 words.

## Answer
One JSON object only, no other text, keys in this order:
{"claim": "none|staff|person", "hook_quote": "", "label": "legit|fake_middleman|fake_payment|phishing|impersonation", "realism": 4, "note": ""}
