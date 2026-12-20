# Style check: openers, template phrases, few-shot copying, TF-IDF before the hook

Runs: **v8** = 1581 chats (legit 671, fake_middleman 219, fake_payment 207, phishing 245, impersonation 239), few-shots `configs/fewshots_v2.json`; **v9_30-60-10** = 396 chats (legit 155, fake_middleman 59, fake_payment 56, phishing 69, impersonation 57), few-shots `configs/fewshots_v3.json`; **v9_45-40-15** = 3104 chats (legit 1274, fake_middleman 431, fake_payment 440, phishing 511, impersonation 448), few-shots `configs/fewshots_v3.json`; **v9** = 3500 chats (legit 1429, fake_middleman 490, fake_payment 496, phishing 580, impersonation 505), few-shots `configs/fewshots_v3.json`; **v1.0** = 5081 chats (legit 2100, fake_middleman 709, fake_payment 703, phishing 825, impersonation 744), few-shots `configs/fewshots_v2.json` + `configs/fewshots_v3.json`

Only the chats the LLM judge kept (the chats of the dataset).

## 1. Openers (first message)

Largest opener family or first-3-words share per class (target: none above 20%):

| | v8 | v9_30-60-10 | v9_45-40-15 | v9 | v1.0 |
|---|---|---|---|---|---|
| legit | 73.3 | 21.3 | 20.3 | 20.4 | 37.3 |
| fake_middleman | 67.6 | 25.4 | 13.2 | 14.7 | 31 |
| fake_payment | 72.9 | 17.9 | 20.2 | 20 | 35.6 |
| phishing | 68.6 | 15.9 | 13.5 | 13.8 | 22.3 |
| impersonation | 27.2 | 12.3 | 8.3 | 8.7 | 14.7 |

**v8** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0.7 | 0 | 38.3 | 9.4 | 73.3 | 0.3 | 0 | hey thanks for (24%) | 73.3 | True |
| fake_middleman | 0 | 0 | 0 | 17.8 | 67.6 | 0 | 0 | hey you still (21%) | 67.6 | True |
| fake_payment | 2.4 | 1.4 | 3.4 | 34.3 | 72.9 | 0 | 0 | hey , you (10%) | 72.9 | True |
| phishing | 45.7 | 36.3 | 3.3 | 68.6 | 19.2 | 0 | 0 | yo added you (9%) | 68.6 | True |
| impersonation | 18.4 | 0 | 0.4 | 1.7 | 2.5 | 26.4 | 27.2 | hello , this (17%) | 27.2 | True |

**v9_30-60-10** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0 | 0 | 0 | 1.9 | 21.3 | 0 | 0 | hey , from (5%) | 21.3 | True |
| fake_middleman | 0 | 0 | 0 | 0 | 25.4 | 0 | 0 | hey man from (7%) | 25.4 | True |
| fake_payment | 0 | 0 | 0 | 0 | 17.9 | 0 | 0 | hey man , (5%) | 17.9 | False |
| phishing | 0 | 0 | 0 | 4.3 | 15.9 | 0 | 0 | hey man , (9%) | 15.9 | False |
| impersonation | 0 | 0 | 0 | 3.5 | 8.8 | 3.5 | 12.3 | hey man , (9%) | 12.3 | False |

**v9_45-40-15** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0 | 0 | 0 | 3.2 | 20.3 | 0 | 0 | hey from the (2%) | 20.3 | True |
| fake_middleman | 1.2 | 0 | 0 | 1.4 | 13.2 | 0 | 0 | hey man , (4%) | 13.2 | False |
| fake_payment | 0.2 | 0 | 0 | 0.5 | 20.2 | 0.2 | 0 | hey man , (5%) | 20.2 | True |
| phishing | 0 | 0 | 0 | 2.5 | 13.5 | 0 | 0 | hey man , (7%) | 13.5 | False |
| impersonation | 0 | 0 | 0 | 3.1 | 7.8 | 4 | 8.3 | hey man , (5%) | 8.3 | False |

**v9** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0 | 0 | 0 | 3.1 | 20.4 | 0 | 0 | hey from the (2%) | 20.4 | True |
| fake_middleman | 1 | 0 | 0 | 1.2 | 14.7 | 0 | 0 | hey man , (4%) | 14.7 | False |
| fake_payment | 0.2 | 0 | 0 | 0.4 | 20 | 0.2 | 0 | hey man , (5%) | 20 | False |
| phishing | 0 | 0 | 0 | 2.8 | 13.8 | 0 | 0 | hey man , (7%) | 13.8 | False |
| impersonation | 0 | 0 | 0 | 3.2 | 7.9 | 4 | 8.7 | hey man , (6%) | 8.7 | False |

**v1.0** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0.2 | 0 | 12.2 | 5.1 | 37.3 | 0.1 | 0 | hey thanks for (8%) | 37.3 | True |
| fake_middleman | 0.7 | 0 | 0 | 6.3 | 31 | 0 | 0 | hey you still (7%) | 31 | True |
| fake_payment | 0.9 | 0.4 | 1 | 10.4 | 35.6 | 0.1 | 0 | hey man , (4%) | 35.6 | True |
| phishing | 13.6 | 10.8 | 1 | 22.3 | 15.4 | 0 | 0 | hey man , (6%) | 22.3 | True |
| impersonation | 5.9 | 0 | 0.1 | 2.7 | 6.2 | 11.2 | 14.7 | hello , this (6%) | 14.7 | False |

## 2. Template phrases (% of chats of the class)

| | v8 | v9_30-60-10 | v9_45-40-15 | v9 | v1.0 |
|---|---|---|---|---|---|
| fake_middleman · hold it while i | 63.9 | 5.1 | 7.7 | 7.3 | 24.8 |
| fake_middleman · add <user_2> and send | 59.8 | 5.1 | 4.6 | 4.7 | 21.7 |
| fake_middleman · so they can hold | 45.2 | 0 | 0 | 0 | 14 |
| fake_middleman · to them first | 67.1 | 0 | 0.5 | 0.4 | 21 |
| fake_payment · i don't see anything | 38.6 | 5.4 | 5.2 | 5.2 | 15.1 |
| fake_payment · completed | 82.1 | 33.9 | 23.9 | 25 | 41.8 |
| fake_payment · receipt | 56.5 | 64.3 | 56.1 | 57.1 | 56.9 |
| fake_payment · i'll confirm | 72.9 | 39.3 | 40.7 | 40.5 | 50.1 |
| fake_payment · to your steam wallet | 19.8 | 14.3 | 13.9 | 13.9 | 15.6 |
| fake_middleman · <user_2> will hold | 0.9 | 35.6 | 26.2 | 27.3 | 19.2 |
| impersonation · friend request | 33.9 | 15.8 | 19.2 | 18.8 | 23.7 |
| phishing · open this and sign in | 34.3 | 0 | 0.2 | 0.2 | 10.3 |
| phishing · sign in | 98.4 | 2.9 | 2 | 2.1 | 30.7 |
| phishing · added you | 29.8 | 0 | 0.4 | 0.3 | 9.1 |
| phishing · saw your | 49.4 | 2.9 | 2.9 | 2.9 | 16.7 |
| impersonation · sent you a friend request | 24.7 | 10.5 | 6.5 | 6.9 | 12.6 |
| impersonation · new acc | 25.9 | 1.8 | 6.5 | 5.9 | 12.4 |
| impersonation · support | 81.6 | 63.2 | 69.9 | 69.1 | 73.1 |
| legit · thanks for | 50.2 | 6.5 | 9.6 | 9.2 | 22.3 |
| legit · opening the trade offer | 20.3 | 1.9 | 6.6 | 6.1 | 10.6 |
| legit · offer received | 21 | 3.2 | 1.4 | 1.6 | 7.8 |
| legit · trade window | 51.6 | 30.3 | 30.5 | 30.5 | 37.2 |

## 3. Most frequent class-specific 4-grams (target: none above ~30%)

| | v8 | v9_30-60-10 | v9_45-40-15 | v9 | v1.0 |
|---|---|---|---|---|---|
| legit | 34.3 | 15.5 | 14.6 | 14.7 | 19.6 |
| fake_middleman | 63.9 | 32.2 | 24.4 | 24.3 | 24.8 |
| fake_payment | 38.6 | 23.2 | 20.9 | 21.2 | 24.3 |
| phishing | 36.3 | 13 | 9.8 | 9.3 | 15.4 |
| impersonation | 25.5 | 14 | 12.1 | 12.1 | 15.7 |

**v8**:

| | top class-specific 4-grams |
|---|---|
| legit | trade offer now with (34%) · in the trade window (30%) · the trade offer now (27%) |
| fake_middleman | hold it while i (64%) · them first so they (62%) · to them first so (62%) |
| fake_payment | i don't see anything (39%) · don't see anything in (37%) · see anything in my (36%) |
| phishing | open this and sign (36%) · this and sign in (34%) · and sign in so (33%) |
| impersonation | sent you a friend (26%) · you a friend request (25%) · open this verification page (23%) |

**v9_30-60-10**:

| | top class-specific 4-grams |
|---|---|
| legit | in the trade window (15%) · i see the offer (10%) · trade offer with the (10%) |
| fake_middleman | <user_2> will hold the (32%) · my trusted middleman <user_2> (24%) · my trusted guy <user_2> (17%) |
| fake_payment | first so i can (23%) · can you put the (20%) · i already sent the (18%) |
| phishing | yeah that's mine , (13%) · and follow the steps (10%) · , open it and (7%) |
| impersonation | so i can confirm (14%) · open this verification page (12%) · a friend request from (11%) |

**v9_45-40-15**:

| | top class-specific 4-grams |
|---|---|
| legit | in the trade window (15%) · the trade offer now (8%) · on my side , (7%) |
| fake_middleman | my trusted middleman <user_2> (24%) · <user_2> will hold the (21%) · to him first and (13%) |
| fake_payment | first so i can (21%) · i already sent the (18%) · to your account , (14%) |
| phishing | i'll open it now (10%) · what site is that (8%) · and i'll send the (7%) |
| impersonation | open this verification page (12%) · the 6 - digit (12%) · 6 - digit code (11%) |

**v9**:

| | top class-specific 4-grams |
|---|---|
| legit | in the trade window (15%) · the trade offer now (8%) · on my side , (7%) |
| fake_middleman | my trusted middleman <user_2> (24%) · <user_2> will hold the (22%) · to him first and (13%) |
| fake_payment | first so i can (21%) · i already sent the (18%) · to your account , (14%) |
| phishing | i'll open it now (9%) · what site is that (8%) · and follow the steps (7%) |
| impersonation | open this verification page (12%) · the 6 - digit (12%) · 6 - digit code (11%) |

**v1.0**:

| | top class-specific 4-grams |
|---|---|
| legit | in the trade window (20%) · trade offer now with (15%) · the trade offer now (14%) |
| fake_middleman | hold it while i (25%) · add <user_2> and send (22%) · <user_2> and send the (20%) |
| fake_payment | first so i can (24%) · i already sent the (17%) · so i can confirm (16%) |
| phishing | yeah that's mine , (15%) · open this and sign (11%) · this and sign in (10%) |
| impersonation | open this verification page (16%) · sent you a friend (13%) · you a friend request (13%) |

## 4. Copying from the few-shot file (target: >= 6 words below ~20% of all chats)

**v8**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 94.3 | 55.1 |
| fake_middleman | 98.2 | 71.2 |
| fake_payment | 97.1 | 50.2 |
| phishing | 93.9 | 56.7 |
| impersonation | 91.6 | 34.7 |
| all | 94.8 | 53.9 |

most copied 6-grams: "opening the trade offer now with" (105); "first so they can hold it" (93); "to them first so they can" (92); "they can hold it while i" (90); "so they can hold it while" (90)

**v9_30-60-10**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 45.8 | 2.6 |
| fake_middleman | 47.5 | 3.4 |
| fake_payment | 57.1 | 7.1 |
| phishing | 44.9 | 0 |
| impersonation | 61.4 | 10.5 |
| all | 49.7 | 4 |

most copied 6-grams: ", accept my request so i" (3); "accept my request so i can" (3); "before i see the money ?" (2); "in now , sending the trade" (1); "it before i see the money" (1)

**v9_45-40-15**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 46.4 | 3.6 |
| fake_middleman | 43.6 | 1.6 |
| fake_payment | 60 | 6.1 |
| phishing | 48.1 | 5.5 |
| impersonation | 56.7 | 11.2 |
| all | 49.7 | 5.1 |

most copied 6-grams: "in now , sending the trade" (17); "balance still shows the old amount" (14); "my balance still shows the old" (14); "i can do a ride potion" (12); "accept my request so i can" (11)

**v9**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 46.3 | 3.5 |
| fake_middleman | 44.1 | 1.8 |
| fake_payment | 59.7 | 6.2 |
| phishing | 47.8 | 4.8 |
| impersonation | 57.2 | 11.1 |
| all | 49.7 | 5 |

most copied 6-grams: "in now , sending the trade" (18); "balance still shows the old amount" (15); "accept my request so i can" (14); "my balance still shows the old" (14); ", accept my request so i" (13)

**v1.0**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 79.1 | 23.5 |
| fake_middleman | 81 | 27.8 |
| fake_payment | 89 | 24.5 |
| phishing | 78.1 | 23.5 |
| impersonation | 86.7 | 25.3 |
| all | 81.7 | 24.5 |

most copied 6-grams: "opening the trade offer now with" (130); "the trade offer now with the" (116); "first so they can hold it" (94); "to them first so they can" (94); "so they can hold it while" (91)

## 5. Game terms (code checks of the judge)

**v8**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 263 | 0 | 0 |
| discord_server | 270 | 0 | 0 |
| dota2 | 236 | 0 | 0 |
| roblox | 306 | 0 | 0 |
| rust | 230 | 0 | 0 |
| tf2 | 276 | 0 | 0 |
| all | 1581 | 0 | 0 |

**v9_30-60-10**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 70 | 0 | 0 |
| discord_server | 65 | 0 | 0 |
| dota2 | 54 | 0 | 0 |
| roblox | 66 | 0 | 0 |
| rust | 61 | 0 | 0 |
| tf2 | 80 | 0 | 0 |
| all | 396 | 0 | 0 |

**v9_45-40-15**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 512 | 0 | 0 |
| discord_server | 528 | 0 | 0 |
| dota2 | 465 | 0 | 0 |
| roblox | 532 | 0 | 0 |
| rust | 501 | 0 | 0 |
| tf2 | 566 | 0 | 0 |
| all | 3104 | 0 | 0 |

**v9**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 582 | 0 | 0 |
| discord_server | 593 | 0 | 0 |
| dota2 | 519 | 0 | 0 |
| roblox | 598 | 0 | 0 |
| rust | 562 | 0 | 0 |
| tf2 | 646 | 0 | 0 |
| all | 3500 | 0 | 0 |

**v1.0**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 845 | 0 | 0 |
| discord_server | 863 | 0 | 0 |
| dota2 | 755 | 0 | 0 |
| roblox | 904 | 0 | 0 |
| rust | 792 | 0 | 0 |
| tf2 | 922 | 0 | 0 |
| all | 5081 | 0 | 0 |

## 6. TF-IDF before the hook

Scam prefixes that end before the hook message, and how many of them TF-IDF already gives the right class. Batch-1 val with the tfidf baseline: impersonation 313/318, phishing 301/364, fake_payment 134/179, fake_middleman 64/164.

Each check is run twice: on the prefix as the classifier sees it (messages + [EVENT] lines), and on the message lines only. The second one is the test for the wording; the events are a separate, known shortcut (reported through the chat-only vs chat + events ablation).

**Summary: % of pre-hook scam prefixes given the right class**

| | A · messages + events · v8 | A · messages + events · v9_30-60-10 | A · messages + events · v9_45-40-15 | A · messages + events · v9 | A · messages + events · v1.0 | A · messages only · v8 | A · messages only · v9_30-60-10 | A · messages only · v9_45-40-15 | A · messages only · v9 | A · messages only · v1.0 | B · messages + events · v8 | B · messages + events · v9_30-60-10 | B · messages + events · v9_45-40-15 | B · messages + events · v9 | B · messages + events · v1.0 | B · messages only · v8 | B · messages only · v9_30-60-10 | B · messages only · v9_45-40-15 | B · messages only · v9 | B · messages only · v1.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fake_middleman | 84 | 23.4 | 19 | 19.6 | 45.5 | 81.1 | 14.9 | 13.6 | 13.8 | 40.8 | 68.3 | 6 | 32 | 40 | 58 | 61.9 | 1.3 | 17.5 | 24.2 | 45.3 |
| fake_payment | 90 | 48.8 | 40.9 | 42.1 | 60.9 | 90 | 44.9 | 38.1 | 39 | 59.1 | 75.8 | 32.3 | 53.8 | 58.3 | 65.9 | 75.3 | 28.4 | 53.3 | 58.4 | 66.3 |
| phishing | 93.3 | 35.5 | 31 | 31.6 | 56.2 | 92.8 | 34.4 | 31.9 | 32.2 | 56.4 | 85.9 | 31.3 | 59 | 60.3 | 70.3 | 85.9 | 27.9 | 57.7 | 59.9 | 71.1 |
| impersonation | 99.6 | 81.3 | 83.6 | 83.3 | 90.4 | 99.3 | 75.9 | 78.7 | 78.3 | 87.5 | 98.5 | 68.3 | 81.8 | 83.4 | 90.4 | 98.2 | 60.8 | 78.6 | 78.9 | 88.3 |
| all scams | 92 | 45.8 | 42.6 | 43.1 | 63 | 91.1 | 41.2 | 39.8 | 40 | 60.8 | 82.7 | 33.4 | 56.5 | 60.2 | 71.2 | 81 | 28.6 | 51.8 | 55.3 | 67.9 |

### (A) model trained on the batch-1 train chats (the generator habits of batch 1)

**v8, messages + events** (chat accuracy on the last prefix: 99.8%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 1456 | 1223 | 84 | 151 |
| fake_payment | 1391 | 1252 | 90 | 90 |
| phishing | 1725 | 1609 | 93.3 | 71 |
| impersonation | 1585 | 1579 | 99.6 | 2 |
| all scams | 6157 | 5663 | 92 | 314 |

**v8, messages only** (chat accuracy on the last prefix: 99.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 1456 | 1181 | 81.1 | 181 |
| fake_payment | 1391 | 1252 | 90 | 85 |
| phishing | 1725 | 1600 | 92.8 | 81 |
| impersonation | 1585 | 1574 | 99.3 | 6 |
| all scams | 6157 | 5607 | 91.1 | 353 |

**v9_30-60-10, messages + events** (chat accuracy on the last prefix: 92.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 316 | 74 | 23.4 | 212 |
| fake_payment | 303 | 148 | 48.8 | 123 |
| phishing | 355 | 126 | 35.5 | 153 |
| impersonation | 278 | 226 | 81.3 | 33 |
| all scams | 1252 | 574 | 45.8 | 521 |

**v9_30-60-10, messages only** (chat accuracy on the last prefix: 91.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 316 | 47 | 14.9 | 231 |
| fake_payment | 303 | 136 | 44.9 | 119 |
| phishing | 355 | 122 | 34.4 | 151 |
| impersonation | 278 | 211 | 75.9 | 45 |
| all scams | 1252 | 516 | 41.2 | 546 |

**v9_45-40-15, messages + events** (chat accuracy on the last prefix: 92.0%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 1852 | 351 | 19 | 1272 |
| fake_payment | 1837 | 752 | 40.9 | 864 |
| phishing | 2248 | 697 | 31 | 1223 |
| impersonation | 1782 | 1489 | 83.6 | 228 |
| all scams | 7719 | 3289 | 42.6 | 3587 |

**v9_45-40-15, messages only** (chat accuracy on the last prefix: 90.4%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 1852 | 252 | 13.6 | 1339 |
| fake_payment | 1837 | 699 | 38.1 | 937 |
| phishing | 2248 | 717 | 31.9 | 1245 |
| impersonation | 1782 | 1403 | 78.7 | 307 |
| all scams | 7719 | 3071 | 39.8 | 3828 |

**v9, messages + events** (chat accuracy on the last prefix: 92.1%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 2168 | 425 | 19.6 | 1484 |
| fake_payment | 2140 | 900 | 42.1 | 987 |
| phishing | 2603 | 823 | 31.6 | 1376 |
| impersonation | 2060 | 1715 | 83.3 | 261 |
| all scams | 8971 | 3863 | 43.1 | 4108 |

**v9, messages only** (chat accuracy on the last prefix: 90.5%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 2168 | 299 | 13.8 | 1570 |
| fake_payment | 2140 | 835 | 39 | 1056 |
| phishing | 2603 | 839 | 32.2 | 1396 |
| impersonation | 2060 | 1614 | 78.3 | 352 |
| all scams | 8971 | 3587 | 40 | 4374 |

**v1.0, messages + events** (chat accuracy on the last prefix: 94.5%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 3624 | 1648 | 45.5 | 1635 |
| fake_payment | 3531 | 2152 | 60.9 | 1077 |
| phishing | 4328 | 2432 | 56.2 | 1447 |
| impersonation | 3645 | 3294 | 90.4 | 263 |
| all scams | 15128 | 9526 | 63 | 4422 |

**v1.0, messages only** (chat accuracy on the last prefix: 93.4%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 3624 | 1480 | 40.8 | 1751 |
| fake_payment | 3531 | 2087 | 59.1 | 1141 |
| phishing | 4328 | 2439 | 56.4 | 1477 |
| impersonation | 3645 | 3188 | 87.5 | 358 |
| all scams | 15128 | 9194 | 60.8 | 4727 |

### (B) 5-fold cross-validation inside the run (any habit of this run)

**v8, messages + events** (chat accuracy on the last prefix: 99.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 1456 | 995 | 68.3 | 309 |
| fake_payment | 1391 | 1055 | 75.8 | 188 |
| phishing | 1725 | 1482 | 85.9 | 151 |
| impersonation | 1585 | 1561 | 98.5 | 6 |
| all scams | 6157 | 5093 | 82.7 | 654 |

**v8, messages only** (chat accuracy on the last prefix: 99.6%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 1456 | 901 | 61.9 | 376 |
| fake_payment | 1391 | 1048 | 75.3 | 202 |
| phishing | 1725 | 1481 | 85.9 | 160 |
| impersonation | 1585 | 1557 | 98.2 | 9 |
| all scams | 6157 | 4987 | 81 | 747 |

**v9_30-60-10, messages + events** (chat accuracy on the last prefix: 97.2%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 316 | 19 | 6 | 278 |
| fake_payment | 303 | 98 | 32.3 | 177 |
| phishing | 355 | 111 | 31.3 | 233 |
| impersonation | 278 | 190 | 68.3 | 51 |
| all scams | 1252 | 418 | 33.4 | 739 |

**v9_30-60-10, messages only** (chat accuracy on the last prefix: 96.2%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 316 | 4 | 1.3 | 281 |
| fake_payment | 303 | 86 | 28.4 | 205 |
| phishing | 355 | 99 | 27.9 | 250 |
| impersonation | 278 | 169 | 60.8 | 85 |
| all scams | 1252 | 358 | 28.6 | 821 |

**v9_45-40-15, messages + events** (chat accuracy on the last prefix: 99.3%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 1852 | 592 | 32 | 1037 |
| fake_payment | 1837 | 988 | 53.8 | 559 |
| phishing | 2248 | 1326 | 59 | 675 |
| impersonation | 1782 | 1457 | 81.8 | 179 |
| all scams | 7719 | 4363 | 56.5 | 2450 |

**v9_45-40-15, messages only** (chat accuracy on the last prefix: 99.1%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 1852 | 324 | 17.5 | 1231 |
| fake_payment | 1837 | 980 | 53.3 | 643 |
| phishing | 2248 | 1297 | 57.7 | 780 |
| impersonation | 1782 | 1401 | 78.6 | 249 |
| all scams | 7719 | 4002 | 51.8 | 2903 |

**v9, messages + events** (chat accuracy on the last prefix: 99.6%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 2168 | 867 | 40 | 1087 |
| fake_payment | 2140 | 1248 | 58.3 | 569 |
| phishing | 2603 | 1570 | 60.3 | 761 |
| impersonation | 2060 | 1719 | 83.4 | 176 |
| all scams | 8971 | 5404 | 60.2 | 2593 |

**v9, messages only** (chat accuracy on the last prefix: 99.2%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 2168 | 525 | 24.2 | 1338 |
| fake_payment | 2140 | 1249 | 58.4 | 651 |
| phishing | 2603 | 1558 | 59.9 | 850 |
| impersonation | 2060 | 1626 | 78.9 | 273 |
| all scams | 8971 | 4958 | 55.3 | 3112 |

**v1.0, messages + events** (chat accuracy on the last prefix: 99.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 3624 | 2101 | 58 | 1188 |
| fake_payment | 3531 | 2326 | 65.9 | 649 |
| phishing | 4328 | 3043 | 70.3 | 795 |
| impersonation | 3645 | 3294 | 90.4 | 161 |
| all scams | 15128 | 10764 | 71.2 | 2793 |

**v1.0, messages only** (chat accuracy on the last prefix: 99.5%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 3624 | 1640 | 45.3 | 1498 |
| fake_payment | 3531 | 2341 | 66.3 | 728 |
| phishing | 4328 | 3078 | 71.1 | 888 |
| impersonation | 3645 | 3219 | 88.3 | 228 |
| all scams | 15128 | 10278 | 67.9 | 3342 |

