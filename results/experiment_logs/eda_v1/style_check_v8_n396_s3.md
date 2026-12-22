# Style check: openers, template phrases, few-shot copying, TF-IDF before the hook

Runs: **v8** = 396 chats (legit 168, fake_middleman 55, fake_payment 52, phishing 61, impersonation 60), few-shots `configs/fewshots_v2.json`; **gate_v9** = 396 chats (legit 155, fake_middleman 59, fake_payment 56, phishing 69, impersonation 57), few-shots `configs/fewshots_v3.json`

Only the chats the LLM judge kept (the chats of the dataset).

Every run with more than 396 chats is a sample of 396 chats (per class, same class shares as the run; seed 3).

## 1. Openers (first message)

Largest opener family or first-3-words share per class (target: none above 20%):

| | v8 | gate_v9 |
|---|---|---|
| legit | 78.6 | 21.3 |
| fake_middleman | 69.1 | 25.4 |
| fake_payment | 75 | 17.9 |
| phishing | 75.4 | 15.9 |
| impersonation | 30 | 12.3 |

**v8** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 1.2 | 0 | 39.3 | 9.5 | 78.6 | 0 | 0 | hey thanks for (23%) | 78.6 | True |
| fake_middleman | 0 | 0 | 0 | 10.9 | 69.1 | 0 | 0 | hey you still (20%) | 69.1 | True |
| fake_payment | 3.8 | 1.9 | 3.8 | 32.7 | 75 | 0 | 0 | hey you still (12%) | 75 | True |
| phishing | 52.5 | 42.6 | 1.6 | 75.4 | 13.1 | 0 | 0 | yo added you (11%) | 75.4 | True |
| impersonation | 30 | 0 | 0 | 0 | 1.7 | 28.3 | 23.3 | hey man it's (15%) | 30 | True |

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
| fake_middleman · hold it while i | 74.5 | 5.1 |
| fake_middleman · add <user_2> and send | 74.5 | 5.1 |
| fake_middleman · so they can hold | 52.7 | 0 |
| fake_middleman · to them first | 81.8 | 0 |
| fake_payment · i don't see anything | 48.1 | 5.4 |
| fake_payment · completed | 86.5 | 33.9 |
| fake_payment · receipt | 57.7 | 64.3 |
| fake_payment · i'll confirm | 69.2 | 39.3 |
| fake_payment · to your steam wallet | 17.3 | 14.3 |
| fake_middleman · <user_2> will hold | 0 | 35.6 |
| impersonation · friend request | 25 | 15.8 |
| phishing · open this and sign in | 26.2 | 0 |
| phishing · sign in | 98.4 | 2.9 |
| phishing · added you | 29.5 | 0 |
| phishing · saw your | 50.8 | 2.9 |
| impersonation · sent you a friend request | 16.7 | 10.5 |
| impersonation · new acc | 35 | 1.8 |
| impersonation · support | 81.7 | 63.2 |
| legit · thanks for | 51.8 | 6.5 |
| legit · opening the trade offer | 19 | 1.9 |
| legit · offer received | 21.4 | 3.2 |
| legit · trade window | 48.8 | 30.3 |

## 3. Most frequent class-specific 4-grams (target: none above ~30%)

| | v8 | gate_v9 |
|---|---|---|
| legit | 31 | 15.5 |
| fake_middleman | 74.5 | 32.2 |
| fake_payment | 48.1 | 23.2 |
| phishing | 34.4 | 13 |
| impersonation | 25 | 14 |

**v8**:

| | top class-specific 4-grams |
|---|---|
| legit | trade offer now with (31%) · in the trade window (29%) · the trade offer now (24%) |
| fake_middleman | add <user_2> and send (75%) · hold it while i (75%) · them first so they (75%) |
| fake_payment | don't see anything in (48%) · i don't see anything (48%) · see anything in my (48%) |
| phishing | yeah that's mine , (34%) · open this and sign (28%) · and sign in so (26%) |
| impersonation | , added you from (25%) · can you send the (23%) · , you sure it's (17%) |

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
| legit | 93.5 | 51.8 |
| fake_middleman | 98.2 | 81.8 |
| fake_payment | 98.1 | 59.6 |
| phishing | 96.7 | 57.4 |
| impersonation | 91.7 | 40 |
| all | 94.9 | 56.1 |

most copied 6-grams: "to them first so they can" (29); "them first so they can hold" (28); "first so they can hold it" (28); "so they can hold it while" (27); "they can hold it while i" (27)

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
| cs2 | 80 | 0 | 0 |
| discord_server | 59 | 0 | 0 |
| dota2 | 62 | 0 | 0 |
| roblox | 72 | 0 | 0 |
| rust | 53 | 0 | 0 |
| tf2 | 70 | 0 | 0 |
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
| fake_middleman | 43.2 | 6 | 37.7 | 1.3 |
| fake_payment | 61.4 | 32.3 | 62.4 | 28.4 |
| phishing | 65.1 | 31.3 | 62.9 | 27.9 |
| impersonation | 96.4 | 68.3 | 95.6 | 60.8 |
| all scams | 67.6 | 33.4 | 65.7 | 28.6 |

### (B) 5-fold cross-validation inside the run (any habit of this run)

**v8, messages + events** (chat accuracy on the last prefix: 98.5%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 366 | 158 | 43.2 | 168 |
| fake_payment | 306 | 188 | 61.4 | 86 |
| phishing | 404 | 263 | 65.1 | 117 |
| impersonation | 412 | 397 | 96.4 | 15 |
| all scams | 1488 | 1006 | 67.6 | 386 |

**v8, messages only** (chat accuracy on the last prefix: 98.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 366 | 138 | 37.7 | 188 |
| fake_payment | 306 | 191 | 62.4 | 84 |
| phishing | 404 | 254 | 62.9 | 128 |
| impersonation | 412 | 394 | 95.6 | 17 |
| all scams | 1488 | 977 | 65.7 | 417 |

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

