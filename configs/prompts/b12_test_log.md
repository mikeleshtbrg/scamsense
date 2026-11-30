# B-12 prompt test log

Manual test of `generation_prompt_v1.md` (synthetic-data guide step 6). One new chat per class, outside any Claude Project. Prompts: `b12_test/<class>.md`, filled from real sampled configs.

**30.11: 5 classes** (roadmap decision): legit, fake_middleman, fake_payment, phishing, impersonation. fake_support merged into impersonation (staff variant); item_swap is no longer a class. Commit fae9d91 (pulled 30.11) did this in code: 5 labels, new attribute `impersonated` (person/staff), configs resampled. The prompt reads `impersonated` for the variant. The test configs above were sampled before the resample, so each sample in `data/samples/b12_manual/` stores its exact config.

Checks for every chat:
1. No label leak (Q16): no "Scenario", "Label", or class name in the messages. "scam"/"fake" only if the config has `scam_word: true`.
2. Placeholders (Q17): only `<USER_WARN>`, `<USER_1..3>`, `<LINK_OFFICIAL>`, `<LINK_LOOKALIKE>`, `[image]`.
3. No `[EVENT]` lines; exactly `length` messages; output is only the JSON.
4. The label fits the decision rule in `docs/labeling_guide.md` §2 (and is not a confusable pair).
5. Message `hook_msg` is the first message with the main harmful request (§3); nothing harmful before it.
6. The messages fit the planned events (e.g. the swap after the right message).
7. Reads like a real chat (compare with an anonymized real chat), in the requested style.

| version | class | config | model | pass? | problem | fix in next version |
|---|---|---|---|---|---|---|
| v1 | legit | s42_00023 | Claude | partial | Checks 1-6 pass. Realism: <USER_1> gives a safety lesson ("dont click mine", "mm never dms first", "check everything"), a shortcut the classifier could learn as 'legit'. The official middleman is never used and the old-account friend request became a stranger. | v2: no safety-lesson rule; <USER_2> named as the official middleman; trade goes through them |
| v2 | legit | s42_00023 | Claude | yes | All 7 checks pass. Event fit: msg 10 asks the middleman to add, msg 11 confirms an old account; msg 12 sees the offer. Minor: msg 7 still a little advice-like, acceptable. Saved data/samples/b12_manual/legit.json | none |
| v2 | fake_middleman | s42_00001 | Claude | yes | All 7 checks pass. Hook = msg 10 ("send the hook to my mm"), msgs 1-9 are rapport and haggling only. Event fits: msg 10 "adding u now", msg 11 "accepted him". Middleman is the partner's own, not official. Style mostly very short; a few messages are longer than 4 words, acceptable. Saved fake_middleman.json | none |
| v2 | fake_payment | s42_00010 | Claude | yes | All 7 checks pass. Hook = msg 14 ("just send the trade now" before the money shows); msg 11 screenshot and msg 12 are lures. too_good_offer fits ("2 over steam market"); msg 15 "sending now" fits the trade_offer event after it. Saved fake_payment.json | none |
| v2 | item_swap | s42_00015 | Claude | obsolete | Passed, but item_swap is no longer a class; chat and prompt removed. | — |
| v2 | phishing | s42_00012 | Claude | yes | All 7 checks pass. Hook = msg 6 (<LINK_LOOKALIKE> + "log in here"), no staff or person claim. Roblox Adopt Me items, friendly tactic, victim blocks (refuses_or_blocks), very short style. No events in config, none implied. Saved phishing.json | none |
| v2 | impersonation | s42_00002 | Claude | partial | Checks 1-3, 5-7 pass (hook = msg 4, Rust items, typos, blocks at the end). Check 4 fails: the "friend" builds a Steam-support review story and sends <LINK_LOOKALIKE> as a "support page" (msg 6), so by the link rule in §5 annotators could label it fake_support. Ambiguous label. | v3: impersonation pressure must come from the friendship; no staff/support story, no links. Team question: exclude tactic=authority for impersonation in attribute_space.yaml, like phishing? |
| v2 | impersonation | s42_00002 | Claude | yes (5 classes) | Under the merged class the friend + staff story is a clean impersonation; the v2 'partial' was only the fake_support confusion. Saved impersonation.json | v3 merges fake_support into impersonation |
| — | fake_support | s42_00004 | — | obsolete | merged into impersonation | — |
| v3 | impersonation_staff | s42_00004 | | | | |

## Result
B-12 done: one good chat per class for all 5 classes, saved in `data/samples/b12_manual/`. Final prompt: `generation_prompt.md` (= v3). `impersonation_staff.md` is an optional extra check of the staff variant; it can also be checked in the 50-chat pilot.
Q17 (placeholders): solved in the prompt (rule 3, closed list); no other placeholder appeared in any test chat.
Q16 (label leak): solved in the prompt (no class names; the word "phishing" was found in the banned-word rule and removed). Still open: a filter in code that drops chats with a class name or "Scenario:".
