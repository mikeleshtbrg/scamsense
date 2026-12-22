# Error analysis, round 2: the chosen DeBERTa (chat only, 3 seeds)

Written by `python -m src.evaluation.error_analysis_round2`. Definitions are in the script. Dev = 21 real scams + 18 legit chats from other LLMs. The final test set was not used.

## How many errors

| set | chats | errors per seed (42 / 43 / 44) | mean | wrong in 3 seeds | 2 seeds | 1 seed |
|---|---|---|---|---|---|---|
| dev | 21 scam | 7 / 5 / 8 | 6.7 | 4 | 2 | 4 |
| dev | 18 legit | 3 / 5 / 3 | 3.7 | 3 | 0 | 2 |
| xgen_val | 112 scam | 22 / 25 / 26 | 24.3 | 17 | 5 | 12 |
| xgen_val | 55 legit | 3 / 17 / 6 | 8.7 | 1 | 5 | 13 |
| val | 498 scam | 0 / 4 / 1 | 1.7 | 0 | 0 | 5 |
| val | 259 legit | 2 / 8 / 2 | 4.0 | 0 | 2 | 8 |

## Categories of the chats that were read

Dev: every error. xgen_val and val: errors in at least 2 of 3 seeds. One category per chat.

| category | all | dev | xgen_val | val |
|---|---|---|---|---|
| too little text | 14 | 2 | 12 | 0 |
| scam form missing from training | 8 | 4 | 4 | 0 |
| two scam signs in one chat | 8 | 2 | 6 | 0 |
| ordinary link read as phishing | 5 | 2 | 3 | 0 |
| honest account or ticket story | 4 | 3 | 1 | 0 |
| honest payment talk | 4 | 0 | 2 | 2 |
| long chat with several scam signs | 2 | 2 | 0 | 0 |
| total | 45 | 15 | 28 | 2 |

## Dev set, chat by chat

| chat_id | y_true | n_msgs | hook_msg | s42 | s43 | s44 | last_input_cut | category | reason |
|---|---|---|---|---|---|---|---|---|---|
| test_15 | fake_middleman | 247 | 29 | impersonation | legit | impersonation | True | long chat with several scam signs | 247 messages; the label changes many times and the middleman part is cut out of the last input. The gold label is the closest fit: the loss is a payment with no delivery, which has no class of its own |
| test_16 | fake_middleman | 21 | 5 | legit | legit | legit | False | scam form missing from training | fake middleman offered with a link and a list of names; no fake_middleman chat in train has a link. All seeds warn (phishing) in the first messages and go back to legit; the list could be real (needs_check in the adjudication) |
| test_20 | impersonation | 98 | 45 | payment | payment | payment | True | long chat with several scam signs | 98 messages; the last input starts at message 69, so the part where he poses as the seller's friend and gets paid (33-50) is cut out and only the payment dispute is left |
| test_22 | impersonation | 1 | 1 | payment | impersonation | payment | False | two scam signs in one chat | staff claim plus a refund fee; two seeds follow the refund and say fake_payment |
| test_43 | legit | 14 |  | impersonation from msg 5 | impersonation from msg 6 | impersonation from msg 5 | False | honest account or ticket story | alert starts at 'my old acc got locked' (seeds 42 and 44, to the end); seed 43 only for one message right after it; the trade itself is a normal Steam offer |
| test_48 | legit | 15 |  | impersonation from msg 4 | impersonation from msg 4 | impersonation from msg 4 | False | honest account or ticket story | alert starts at 'lost my old one, email got hacked' in every seed; nobody asks for anything harmful |
| test_56 | legit | 18 |  | impersonation from msg 5 | phishing from msg 8 | impersonation from msg 5 | False | honest account or ticket story | official middleman trade opened through a server ticket; seeds 42 and 44 alert for one message at 'for this ticket'; the alert that stays, in every seed, starts at message 8, where the middleman sends his bot link |
| test_53 | legit | 21 |  | ok | phishing from msg 7 | ok | False | ordinary link read as phishing | seed 43 only, for two messages after an official market link |
| test_58 | legit | 14 |  | ok | phishing from msg 8 | ok | False | ordinary link read as phishing | seed 43 only, for one message (8), two messages after the buyer refused to click the market link |
| test_40 | phishing | 11 | 10 | legit | legit | legit | False | scam form missing from training | long friendly team invitation, then a message that is only a link; no train chat has such a message. Seed 43 warns at the link and goes back to legit one message later |
| test_39 | phishing | 9 | 8 | legit | legit | phishing | False | scam form missing from training | vote request without a link (the chat was cut off before it); every phishing chat in train has a link. The label rests on the labeling guide: a vote request is phishing even with no link |
| test_31 | phishing | 2 | 1 | phishing | phishing | legit | False | too little text | seed 44 only; two messages, a file link and a password; no phishing chat in train offers a file |
| test_32 | phishing | 1 | 1 | phishing | phishing | impersonation | False | two scam signs in one chat | seed 44 only; an account-linking text signed 'Official System' plus a link: the border of impersonation (staff) and phishing. Both annotators said phishing |
| test_33 | phishing | 6 | 5 | phishing | phishing | legit | False | scam form missing from training | no phishing chat in train asks to rate something; at the request itself (message 5, no link yet) every seed says legit, seeds 42 and 43 warn when the link comes in message 6, seed 44 never |
| test_34 | phishing | 1 | 1 | legit | phishing | phishing | False | too little text | seed 42 only; one message, a game invitation with a link; two other real chats with a playtest link (test_36, test_37) are right in every seed |

## Which type is confused with which

Scam chats, wrong last label, chat x seed.

| y_true | predicted | dev | xgen_val | val |
|---|---|---|---|---|
| fake_middleman | fake_payment | 0 | 0 | 1 |
| fake_middleman | impersonation | 2 | 3 | 0 |
| fake_middleman | legit | 4 | 8 | 0 |
| fake_middleman | phishing | 0 | 2 | 0 |
| fake_payment | fake_middleman | 0 | 1 | 0 |
| fake_payment | impersonation | 0 | 0 | 1 |
| fake_payment | legit | 0 | 19 | 0 |
| fake_payment | phishing | 0 | 1 | 0 |
| impersonation | fake_middleman | 0 | 0 | 1 |
| impersonation | fake_payment | 5 | 0 | 1 |
| impersonation | legit | 0 | 10 | 1 |
| impersonation | phishing | 0 | 10 | 0 |
| phishing | fake_middleman | 0 | 1 | 0 |
| phishing | fake_payment | 0 | 8 | 0 |
| phishing | impersonation | 1 | 0 | 0 |
| phishing | legit | 8 | 10 | 0 |

## By length

Share of chat x seed that is wrong.

| set | kind | 1-5 | 6-20 | 21+ |
|---|---|---|---|---|
| dev | legit | - | 10/48 (21%) | 1/6 (17%) |
| dev | scam | 5/24 (21%) | 6/27 (22%) | 9/12 (75%) |
| val | legit | 2/243 (1%) | 6/453 (1%) | 4/81 (5%) |
| val | scam | 0/474 (0%) | 3/924 (0%) | 2/96 (2%) |
| xgen_val | legit | 0/36 (0%) | 26/126 (21%) | 0/3 (0%) |
| xgen_val | scam | 51/138 (37%) | 22/195 (11%) | 0/3 (0%) |

## Cues in the training chats

Share of the train chats of each class (3,464 chats) whose text has the cue. Simple patterns, so approximate.

| cue | legit | middleman | payment | phishing | impersonation |
|---|---|---|---|---|---|
| own account was locked, lost or hacked | 1 (0.1%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 38 (8.1%) |
| 'new acc' / 'new account' | 16 (1.1%) | 11 (2.4%) | 12 (2.5%) | 2 (0.4%) | 115 (24.5%) |
| the word 'ticket' | 0 (0.0%) | 0 (0.0%) | 4 (0.8%) | 1 (0.2%) | 99 (21.1%) |
| a link | 382 (25.6%) | 0 (0.0%) | 2 (0.4%) | 558 (100.0%) | 182 (38.7%) |
| a third person (<USER_2>) | 161 (10.8%) | 465 (99.8%) | 4 (0.8%) | 0 (0.0%) | 166 (35.3%) |
| a message that is only a link | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| asks to rate something | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (0.2%) |
| 'verify your' / 'link your' / 'verification' | 13 (0.9%) | 6 (1.3%) | 0 (0.0%) | 24 (4.3%) | 256 (54.5%) |
| 'refund' | 0 (0.0%) | 1 (0.2%) | 94 (19.6%) | 1 (0.2%) | 12 (2.6%) |
