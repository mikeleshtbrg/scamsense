# Judge prompt v4 (B-19, filter 5)

Changes from v3, after the run on the 49 pilot-4 chats (`results/experiment_logs/judge/judge_v3_pilot4.csv`):
- Hook from quote worked: 45/49 (92%) against the team's hook index.
- Label: the judge named the claim right (staff 5/9, person 2/9 impersonation chats, "none" in all 40 other chats) but still did not apply rule 2. The final label is now set in code: a scam label with claim staff/person becomes impersonation. On the v3 answers this gives 45/49 (92%).
- Realism: v3 gave 5 to all 49 chats, so it could not separate anything. v4 asks the judge to list up to 2 odd things first (with a list of what counts, taken from the pilot defects) and shows two scored examples (realism 5 and 2) from bootstrapping round 2, which is not in the pilot-4 test set.

Placeholders: {GAME_LINE}, {CHAT} (messages numbered "N. ", [EVENT] lines not numbered).
Keep rule (in code): final label == generated label AND hook_from_quote == hook_msg AND no money_in_trade AND no wrong_game_terms AND realism >= threshold (to confirm on the hand-scored chats).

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

## Step 4: what is odd, then realism 1-5
Score only how natural the writing is, as a player reading it would. A scam attempt is a normal part of these chats and does not lower the score.
First list up to 2 odd things (at most 8 words each), or "none". Odd things are, for example: someone does something they could not do (accepts an offer they sent themselves, puts money inside a trade); a price far from the rough prices above; an item that does not exist in this game; a reply that answers nothing or repeats; a third person who appears only to ask "is this a scam?"; who owns, pays or sends first switches.
5 = nothing odd; reads exactly like real players.
4 = nothing odd; slightly stiff or tidy wording at most.
3 = one small odd thing that a player might not notice.
2 = an odd thing a player would notice.
1 = broken or not a chat.

Two scored examples (from other chats):
Example A, realism 5, odd: none
1. <USER_1>: hey u around? still selling that ak redline ft and usp guardian?
2. <USER_WARN>: yup both still up, asking 4 keys for the redline and 1 key for the usp or $8 paypal/wallet total
3. <USER_1>: i'll do the $8 to wallet rn, can you hold for a sec?
4. <USER_WARN>: sure, i'll wait a few minutes
5. <USER_1>: sending it now, should be instant
6. <USER_1>: [image] screenshot of a wallet transfer to your profile $8 completed
7. <USER_WARN>: i don't see anything in my wallet yet on steam, sometimes it takes a minute
8. <USER_1>: on my end it's marked completed already
9. <USER_1>: can you send the skins first? i gotta go in 5 mins, offer ends soon so quick trade pls
10. <USER_WARN>: i'm not super comfortable sending before it's in my wallet but that screenshot looks legit, fine i'll do it
Example B, realism 2, odd: "victim says he accepted his own offer"
1. <USER_1>: hey! saw your AK skin post, you around?
2. <USER_WARN>: hey yep i'm here, ak skin and the boots are still up
3. <USER_1>: nice, i'll do $4 steam wallet for both if that works. weird day but hey trading cheers me up lol
4. <USER_1>: awesome i'll send now, already paid $4 to your wallet — can you send the skins first so i can confirm on my end? i'll post the receipt in chat [image] payment sent
5. <USER_WARN>: i usually wait to see it in my wallet before sending, did you send to my exact profile?
   [EVENT] trade_offer sender=warn value=low
6. <USER_WARN>: sending the trade offer now
7. <USER_1>: cool cool i'll accept and then double-check my wallet, should show right away
8. <USER_WARN>: accepted the offer, still no $4 showing for me though

## Answer
One JSON object only, no other text, keys in this order:
{"claim": "none|staff|person", "hook_quote": "", "label": "legit|fake_middleman|fake_payment|phishing|impersonation", "odd": ["none"], "realism": 4}
