# Labeling guide: change log

Every change to `labeling_guide.md` is recorded here, newest first. Each entry says what changed and why. Update this file in the same commit as the guide.

## v0.6 — 2026-12-06

**Placeholders (§5)**

- Added `<REDACTED>` (personal data with no placeholder of its own, real chats only) and `[image]` (a picture was sent; content not transcribed) to the placeholder table.
- Why: both were already used in the real chats and checked by the text filter, and the README defines them, but the guide did not list them. No labeling rule changed.

## v0.5 — 2026-12-03

**Confusable pairs (§2) and hook (§3)**

- New pair: `impersonation` (person) vs `phishing` decided by an identity claim in the text.
- Hook: a vote/rate request is the `phishing` hook; a fake staff chat that ends before the harmful request has its hook at the first false staff claim.
- Why: settling the disagreements of the blind double annotation of the real test set (`data/samples/real_test/real_test_v2_adjudication.csv`); the guide did not decide hijacked friend accounts, vote requests without a link, or fake staff chats cut off before the request.

## v0.4 — 2026-12-01

**Classes (§1, §2): 7 → 5**

- `fake_support` is merged into `impersonation`. `impersonation` now covers posing as a specific person the victim knows or trusts (a friend, a clan member, a known trader, a streamer) or as official staff (support, mod, admin, "Steam/Discord staff"), and using that trust to ask for something. It stays `impersonation` even if a link comes later.
- `item_swap` is removed.
- Confusable pairs: removed `fake_support` vs `impersonation`; `fake_support` vs `phishing` is now `impersonation` vs `phishing`; `fake_middleman` vs `fake_support` is now `fake_middleman` vs `impersonation`.
- §2 intro now says how the class names differ from the proposal.
- Hook (§3): removed the `item_swap` rule. Link rule (§5): `fake_support` → `impersonation`.
- Why: we found no separate real chats of `impersonation`; `fake_support` is a subtype of it (posing as staff instead of a person), and keeping them apart made the label depend on a fine line annotators could not draw. `item_swap` overlaps all the other scam types (any scam can include a last-moment item change), so it was not a separate class. Matches the 5-class configs (commit fae9d91, attribute `impersonated`: person / staff).

## v0.3 — 2026-11-27

**Event lines (§5)**

- The `[EVENT]` example now includes the `sender` key (`[EVENT] friend_request sender=other account_age=new`), and §5 points to `event_format.md` for the event types and allowed values.
- Added: a real chat whose report shows no events has no `[EVENT]` lines.
- Why: the event format is now defined in its own file, and every key of an event type is required, so the old example was no longer valid.

## v0.2 — 2026-11-25

**Placeholders**

- The player we warn is now `<USER_WARN>`. All other participants are `<USER_1>`, `<USER_2>`, … in order of first appearance; the same person keeps the same number, including when the account name appears inside a message.
- Added `<LINK_CHECK>` for a link that cannot be classified as official or lookalike (dead, shortened, not verifiable at transcription time). Synthetic chats never use it.
- Why: `<USER_1>` for the potential victim was ambiguous once a chat has more than two participants.

**Link rule (new, §5)**

- Staff claim + `<LINK_LOOKALIKE>` → `fake_support` immediately.
- Staff claim + `<LINK_OFFICIAL>` → may be a real representative, so the link alone does not make it `fake_support`. A request for items, codes or credentials does.
- `<LINK_CHECK>` → label the best guess, add `needs_check` to `notes`, review together before computing κ.
- Why: the right label depends on the link, and an official link can belong to a real representative.

**Hook (§3)**

- The hook is the first message with the main harmful request (send an item, open a link, share a code, add a "middleman" or "rep"), not the first suspicious claim. Earlier lures are not the hook.
- `item_swap`: if the swap appears only as an `[EVENT]`, the hook is the first message after it that pushes to confirm.
- Why: the real scam example in the proposal puts the hook at message 9, after lures in messages 1 and 3.

**Classes (§2)**

- Class names and definitions aligned with the proposal, and each class now has its family ("during a trade" or "account theft").
- `fake_support` vs `phishing` vs `impersonation` clarified: a hacked real account that sends a staff lure is labeled by the hook; `impersonation` means a copy of a private person's profile.
- Added: the words "scam", "fraud" or "fake" in the text never decide the label.

**Tricky `legit` examples (§6)**

- Replaced with three cases that match the tricky legit subtypes in the data design: honest urgency with an official link, official middleman, hard bargaining.

**Privacy (§5)**

- Stated where raw real chats live (`data/raw/real/`, ignored by git) and where anonymized samples go (`data/samples/`).

**Multi-scam chats (§4)**

- One primary label: the scam type of the hook. If the hook fits two types, the one that would cause the loss first. The second type goes into `notes`.

## v0.1 — 2026-11-25

First draft: one definition and decision rule per class, hook definition, multi-scam rule, placeholders, tricky legit examples, labeling process.
