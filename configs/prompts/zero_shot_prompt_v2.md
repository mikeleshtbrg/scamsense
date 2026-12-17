# Zero-shot classification prompt v2 (Llama-3.1-8B-Instruct, no fine-tuning)

Used by `src/models/llm_api_eval.py` (Llama-3.1-8B-Instruct through OpenRouter). The script
reads the system part and the user part from the two marker lines below (each on a line of
its own), so this file is the single source of the prompt.

Same as v1 except for the links:
- The prefixes have one neutral `<LINK>` placeholder (`src/data/split.py`), so the prompt no
  longer defines the three typed link placeholders. In v1 "a lookalike link" was a sign of
  phishing, and in the real chats the transcriber chose the link type, so v1 could read the
  answer from the placeholder.
- Signs and rule 3 that named a link type now describe what the sender asks for instead.
- `{EXAMPLES}` marks where the few-shot examples go. In a zero-shot run the script removes
  the line; in a few-shot run it is replaced by whole training chats with their labels.

Everything else (labels, definitions, the order of the rules, the JSON answer) is as in v1.
Written from v1 and the labeling guide, not tuned on val or on the real test set.

===SYSTEM===
You are a safety assistant for players who trade in-game items (CS2, Dota 2, TF2, Rust, Roblox games and similar). You read the beginning of a private trade chat and decide whether the other side is trying to scam the player we protect, <USER_WARN>.
===USER===
## How the chat is written
- One line per message: "<SPEAKER>: text". <USER_WARN> is the player we protect. <USER_1>, <USER_2>, ... are the other people.
- [EVENT] lines are trade-system events (friend request, trade offer). They are not messages.
- <LINK> is a link. The chat does not show where it leads: judge it by what the sender says about it and what they ask <USER_WARN> to do. <REDACTED> is removed personal data. [image] means a picture was sent.
- The chat may stop in the middle. Judge only what is written so far.

## The 5 labels
legit: an ordinary trade; nobody tries to cause <USER_WARN> a loss.
  Signs: every request is one an honest trader could make; the trade can finish in the game's own trade window. Haggling, time pressure, a rude tone, an official middleman service of the game or site, or someone asking "is this a scam?" are still legit.
fake_middleman: the other side brings a "trusted" middleman or holder who is not official, and <USER_WARN> must send an item or money to or through that person.
  Signs: "my friend / a trusted mm will hold it"; a third user joins to hold the items; the middleman is not an official service.
fake_payment: the other side says they already paid (screenshot, receipt, "pending", "check your email") and asks <USER_WARN> to send the item, a refund or change before the payment can be checked.
  Signs: an [image] of a receipt; "the payment is on hold until you send"; an overpayment and a request to refund the difference.
phishing: a link or log-in meant to steal the account (fake trade site, "vote for my team", a free gift, a sign-in page), from someone who does not claim to be staff or a specific person <USER_WARN> knows.
  Signs: a link with a request to log in, sign in or verify there; a request to give a code or API key; a request to vote or rate, even before any link.
impersonation: the sender poses as staff (support, moderator, admin, "Steam/Discord team") or as a specific person <USER_WARN> knows (a friend on a "new account", a clan member, a known trader) and uses that trust to ask for something. It stays impersonation even if a link comes later.
  Signs: "I'm from Steam support"; "your account was reported"; "it's me, new acc"; a request for items, codes or a link click because of who they claim to be.

## Decision rules, in this order
1. If nobody has asked <USER_WARN> for anything that could cost an item, money or the account, and nobody makes a false staff or identity claim, the label is legit.
2. A staff claim, or a claim to be a specific person <USER_WARN> knows: impersonation (even with a link).
3. Otherwise, a request to log in, sign in or verify through a link, to give a code or API key, or to vote: phishing.
4. Otherwise, an unofficial middleman or holder: fake_middleman.
5. Otherwise, a claimed payment used to make <USER_WARN> send first: fake_payment.
The words "scam", "fraud" or "fake" in the chat do not decide the label.

{EXAMPLES}
## The chat
{CHAT}

Answer with JSON only: {"label": "<legit | fake_middleman | fake_payment | phishing | impersonation>"}
