# Style check: openers, template phrases, few-shot copying, TF-IDF before the hook

Runs: **v8** = 396 chats (legit 168, fake_middleman 55, fake_payment 52, phishing 61, impersonation 60), few-shots `configs/fewshots_v2.json`; **gate_v9** = 396 chats (legit 155, fake_middleman 59, fake_payment 56, phishing 69, impersonation 57), few-shots `configs/fewshots_v3.json`

Only the chats the LLM judge kept (the chats of the dataset).

Every run with more than 396 chats is a sample of 396 chats (per class, same class shares as the run; seed 1).

## 1. Openers (first message)

Largest opener family or first-3-words share per class (target: none above 20%):

| | v8 | gate_v9 |
|---|---|---|
| legit | 70.2 | 21.3 |
| fake_middleman | 70.9 | 25.4 |
| fake_payment | 76.9 | 17.9 |
| phishing | 62.3 | 15.9 |
| impersonation | 35 | 12.3 |

**v8** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 1.2 | 0 | 41.1 | 9.5 | 70.2 | 0.6 | 0 | hey thanks for (24%) | 70.2 | True |
| fake_middleman | 0 | 0 | 0 | 9.1 | 70.9 | 0 | 0 | hey you still (31%) | 70.9 | True |
| fake_payment | 0 | 0 | 5.8 | 17.3 | 76.9 | 0 | 0 | yo , you (8%) | 76.9 | True |
| phishing | 54.1 | 39.3 | 0 | 62.3 | 19.7 | 0 | 0 | hey added you (11%) | 62.3 | True |
| impersonation | 21.7 | 0 | 0 | 1.7 | 1.7 | 35 | 25 | hey man it's (17%) | 35 | True |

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
| fake_middleman · hold it while i | 65.5 | 5.1 |
| fake_middleman · add <user_2> and send | 60 | 5.1 |
| fake_middleman · so they can hold | 47.3 | 0 |
| fake_middleman · to them first | 65.5 | 0 |
| fake_payment · i don't see anything | 38.5 | 5.4 |
| fake_payment · completed | 92.3 | 33.9 |
| fake_payment · receipt | 65.4 | 64.3 |
| fake_payment · i'll confirm | 75 | 39.3 |
| fake_payment · to your steam wallet | 21.2 | 14.3 |
| fake_middleman · <user_2> will hold | 0 | 35.6 |
| impersonation · friend request | 20 | 15.8 |
| phishing · open this and sign in | 32.8 | 0 |
| phishing · sign in | 98.4 | 2.9 |
| phishing · added you | 36.1 | 0 |
| phishing · saw your | 45.9 | 2.9 |
| impersonation · sent you a friend request | 16.7 | 10.5 |
| impersonation · new acc | 30 | 1.8 |
| impersonation · support | 88.3 | 63.2 |
| legit · thanks for | 48.8 | 6.5 |
| legit · opening the trade offer | 19.6 | 1.9 |
| legit · offer received | 20.2 | 3.2 |
| legit · trade window | 57.1 | 30.3 |

## 3. Most frequent class-specific 4-grams (target: none above ~30%)

| | v8 | gate_v9 |
|---|---|---|
| legit | 36.3 | 15.5 |
| fake_middleman | 65.5 | 32.2 |
| fake_payment | 40.4 | 23.2 |
| phishing | 45.9 | 13 |
| impersonation | 20 | 14 |

**v8**:

| | top class-specific 4-grams |
|---|---|
| legit | trade offer now with (36%) · in the trade window (35%) · the trade offer now (31%) |
| fake_middleman | hold it while i (65%) · them first so they (62%) · to them first so (62%) |
| fake_payment | don't see anything in (40%) · see anything in my (40%) · i don't see anything (38%) |
| phishing | and sign in so (46%) · open this and sign (39%) · this and sign in (33%) |
| impersonation | open this verification page (20%) · ? your avatar's different (18%) · this verification page now (18%) |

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
| legit | 95.8 | 53 |
| fake_middleman | 100 | 72.7 |
| fake_payment | 98.1 | 46.2 |
| phishing | 91.8 | 52.5 |
| impersonation | 91.7 | 41.7 |
| all | 95.5 | 53 |

most copied 6-grams: "hold it while i put the" (25); "they can hold it while i" (25); "first so they can hold it" (25); "so they can hold it while" (25); "opening the trade offer now with" (25)

**gate_v9**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 45.8 | 2.6 |
| fake_middleman | 47.5 | 3.4 |
| fake_payment | 57.1 | 7.1 |
| phishing | 44.9 | 0 |
| impersonation | 61.4 | 10.5 |
| all | 49.7 | 4 |

most copied 6-grams: ", accept my request so i" (3); "accept my request so i can" (3); "before i see the money ?" (2); "in now , sending the trade" (1); "it before i see the money" (1)

## 5. Game terms (code checks of the judge)

**v8**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 63 | 0 | 0 |
| discord_server | 72 | 0 | 0 |
| dota2 | 53 | 0 | 0 |
| roblox | 75 | 0 | 0 |
| rust | 57 | 0 | 0 |
| tf2 | 76 | 0 | 0 |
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
| fake_middleman | 41.2 | 6 | 33.5 | 1.3 |
| fake_payment | 51.6 | 32.3 | 50.7 | 28.4 |
| phishing | 75.1 | 31.3 | 75.1 | 27.9 |
| impersonation | 98.7 | 68.3 | 98.1 | 60.8 |
| all scams | 68.3 | 33.4 | 66.1 | 28.6 |

### (B) 5-fold cross-validation inside the run (any habit of this run)

**v8, messages + events** (chat accuracy on the last prefix: 99.2%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 340 | 140 | 41.2 | 169 |
| fake_payment | 304 | 157 | 51.6 | 119 |
| phishing | 433 | 325 | 75.1 | 96 |
| impersonation | 372 | 367 | 98.7 | 5 |
| all scams | 1449 | 989 | 68.3 | 389 |

**v8, messages only** (chat accuracy on the last prefix: 98.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 340 | 114 | 33.5 | 194 |
| fake_payment | 304 | 154 | 50.7 | 118 |
| phishing | 433 | 325 | 75.1 | 97 |
| impersonation | 372 | 365 | 98.1 | 7 |
| all scams | 1449 | 958 | 66.1 | 416 |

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

