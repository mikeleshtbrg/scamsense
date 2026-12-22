# Style check: openers, template phrases, few-shot copying, TF-IDF before the hook

Runs: **v8** = 396 chats (legit 168, fake_middleman 55, fake_payment 52, phishing 61, impersonation 60), few-shots `configs/fewshots_v2.json`; **gate_v9** = 396 chats (legit 155, fake_middleman 59, fake_payment 56, phishing 69, impersonation 57), few-shots `configs/fewshots_v3.json`

Only the chats the LLM judge kept (the chats of the dataset).

Every run with more than 396 chats is a sample of 396 chats (per class, same class shares as the run; seed 2).

## 1. Openers (first message)

Largest opener family or first-3-words share per class (target: none above 20%):

| | v8 | gate_v9 |
|---|---|---|
| legit | 67.3 | 21.3 |
| fake_middleman | 61.8 | 25.4 |
| fake_payment | 75 | 17.9 |
| phishing | 70.5 | 15.9 |
| impersonation | 28.3 | 12.3 |

**v8** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 1.2 | 0 | 30.4 | 12.5 | 67.3 | 0 | 0 | hey thanks for (17%) | 67.3 | True |
| fake_middleman | 0 | 0 | 0 | 18.2 | 61.8 | 0 | 0 | hey you still (20%) | 61.8 | True |
| fake_payment | 1.9 | 1.9 | 5.8 | 46.2 | 75 | 0 | 0 | yo you still (10%) | 75 | True |
| phishing | 44.3 | 36.1 | 3.3 | 70.5 | 21.3 | 0 | 0 | hey added you (10%) | 70.5 | True |
| impersonation | 15 | 0 | 0 | 3.3 | 1.7 | 16.7 | 28.3 | hello , this (17%) | 28.3 | True |

**gate_v9** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0 | 0 | 0 | 1.9 | 21.3 | 0 | 0 | hey , from (5%) | 21.3 | True |
| fake_middleman | 0 | 0 | 0 | 0 | 25.4 | 0 | 0 | hey man from (7%) | 25.4 | True |
| fake_payment | 0 | 0 | 0 | 0 | 17.9 | 0 | 0 | hey man , (5%) | 17.9 | False |
| phishing | 0 | 0 | 0 | 4.3 | 15.9 | 0 | 0 | hey man , (9%) | 15.9 | False |
| impersonation | 0 | 0 | 0 | 3.5 | 8.8 | 3.5 | 12.3 | hey man , (9%) | 12.3 | False |

## 2. Template phrases (% of chats of the class)

| | v8 | gate_v9 |
|---|---|---|
| fake_middleman · hold it while i | 58.2 | 5.1 |
| fake_middleman · add <user_2> and send | 56.4 | 5.1 |
| fake_middleman · so they can hold | 40 | 0 |
| fake_middleman · to them first | 60 | 0 |
| fake_payment · i don't see anything | 28.8 | 5.4 |
| fake_payment · completed | 84.6 | 33.9 |
| fake_payment · receipt | 59.6 | 64.3 |
| fake_payment · i'll confirm | 80.8 | 39.3 |
| fake_payment · to your steam wallet | 28.8 | 14.3 |
| fake_middleman · <user_2> will hold | 0 | 35.6 |
| impersonation · friend request | 33.3 | 15.8 |
| phishing · open this and sign in | 39.3 | 0 |
| phishing · sign in | 96.7 | 2.9 |
| phishing · added you | 26.2 | 0 |
| phishing · saw your | 55.7 | 2.9 |
| impersonation · sent you a friend request | 30 | 10.5 |
| impersonation · new acc | 20 | 1.8 |
| impersonation · support | 81.7 | 63.2 |
| legit · thanks for | 45.8 | 6.5 |
| legit · opening the trade offer | 20.2 | 1.9 |
| legit · offer received | 22 | 3.2 |
| legit · trade window | 54.2 | 30.3 |

## 3. Most frequent class-specific 4-grams (target: none above ~30%)

| | v8 | gate_v9 |
|---|---|---|
| legit | 33.9 | 15.5 |
| fake_middleman | 58.2 | 32.2 |
| fake_payment | 28.8 | 23.2 |
| phishing | 42.6 | 13 |
| impersonation | 30 | 14 |

**v8**:

| | top class-specific 4-grams |
|---|---|
| legit | trade offer now with (34%) · in the trade window (33%) · the trade offer now (26%) |
| fake_middleman | hold it while i (58%) · add <user_2> and send (56%) · them first so they (56%) |
| fake_payment | first and i'll confirm (29%) · first so i can (29%) · i don't see anything (29%) |
| phishing | open this and sign (43%) · this and sign in (39%) · yeah that's mine , (38%) |
| impersonation | sent you a friend (30%) · you a friend request (30%) · open this verification page (28%) |

**gate_v9**:

| | top class-specific 4-grams |
|---|---|
| legit | in the trade window (15%) · i see the offer (10%) · trade offer with the (10%) |
| fake_middleman | <user_2> will hold the (32%) · my trusted middleman <user_2> (24%) · my trusted guy <user_2> (17%) |
| fake_payment | first so i can (23%) · can you put the (20%) · i already sent the (18%) |
| phishing | yeah that's mine , (13%) · and follow the steps (10%) · , open it and (7%) |
| impersonation | so i can confirm (14%) · open this verification page (12%) · a friend request from (11%) |

## 4. Copying from the few-shot file (target: >= 6 words below ~20% of all chats)

**v8**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 92.3 | 58.3 |
| fake_middleman | 96.4 | 60 |
| fake_payment | 98.1 | 50 |
| phishing | 93.4 | 54.1 |
| impersonation | 93.3 | 33.3 |
| all | 93.9 | 53 |

most copied 6-grams: "opening the trade offer now with" (29); "to them first so they can" (22); "first so they can hold it" (21); "them first so they can hold" (21); "so they can hold it while" (19)

**gate_v9**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 45.8 | 2.6 |
| fake_middleman | 47.5 | 3.4 |
| fake_payment | 57.1 | 7.1 |
| phishing | 44.9 | 0 |
| impersonation | 61.4 | 10.5 |
| all | 49.7 | 4 |

most copied 6-grams: "accept my request so i can" (3); ", accept my request so i" (3); "before i see the money ?" (2); "in now , sending the trade" (1); "it before i see the money" (1)

## 5. Game terms (code checks of the judge)

**v8**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 77 | 0 | 0 |
| discord_server | 73 | 0 | 0 |
| dota2 | 63 | 0 | 0 |
| roblox | 74 | 0 | 0 |
| rust | 56 | 0 | 0 |
| tf2 | 53 | 0 | 0 |
| all | 396 | 0 | 0 |

**gate_v9**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 70 | 0 | 0 |
| discord_server | 65 | 0 | 0 |
| dota2 | 54 | 0 | 0 |
| roblox | 66 | 0 | 0 |
| rust | 61 | 0 | 0 |
| tf2 | 80 | 0 | 0 |
| all | 396 | 0 | 0 |

## 6. TF-IDF before the hook

Scam prefixes that end before the hook message, and how many of them TF-IDF already gives the right class. Batch-1 val with the tfidf baseline: impersonation 313/318, phishing 301/364, fake_payment 134/179, fake_middleman 64/164.

Each check is run twice: on the prefix as the classifier sees it (messages + [EVENT] lines), and on the message lines only. The second one is the test for the wording; the events are a separate, known shortcut (reported through the chat-only vs chat + events ablation).

**Summary: % of pre-hook scam prefixes given the right class**

| | B · messages + events · v8 | B · messages + events · gate_v9 | B · messages only · v8 | B · messages only · gate_v9 |
|---|---|---|---|---|
| fake_middleman | 35.5 | 6 | 29.2 | 1.3 |
| fake_payment | 71 | 32.3 | 70.2 | 28.4 |
| phishing | 64.6 | 31.3 | 65.6 | 27.9 |
| impersonation | 95.1 | 68.3 | 95.1 | 60.8 |
| all scams | 66.7 | 33.4 | 65.2 | 28.6 |

### (B) 5-fold cross-validation inside the run (any habit of this run)

**v8, messages + events** (chat accuracy on the last prefix: 98.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 363 | 129 | 35.5 | 190 |
| fake_payment | 410 | 291 | 71 | 91 |
| phishing | 387 | 250 | 64.6 | 116 |
| impersonation | 364 | 346 | 95.1 | 16 |
| all scams | 1524 | 1016 | 66.7 | 413 |

**v8, messages only** (chat accuracy on the last prefix: 98.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 363 | 106 | 29.2 | 209 |
| fake_payment | 410 | 288 | 70.2 | 94 |
| phishing | 387 | 254 | 65.6 | 111 |
| impersonation | 364 | 346 | 95.1 | 17 |
| all scams | 1524 | 994 | 65.2 | 431 |

**gate_v9, messages + events** (chat accuracy on the last prefix: 97.2%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 316 | 19 | 6 | 278 |
| fake_payment | 303 | 98 | 32.3 | 177 |
| phishing | 355 | 111 | 31.3 | 233 |
| impersonation | 278 | 190 | 68.3 | 51 |
| all scams | 1252 | 418 | 33.4 | 739 |

**gate_v9, messages only** (chat accuracy on the last prefix: 96.2%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 316 | 4 | 1.3 | 281 |
| fake_payment | 303 | 86 | 28.4 | 205 |
| phishing | 355 | 99 | 27.9 | 250 |
| impersonation | 278 | 169 | 60.8 | 85 |
| all scams | 1252 | 358 | 28.6 | 821 |

