# Style check: openers, template phrases, few-shot copying, TF-IDF before the hook

Runs: **gate_v9** = 396 chats (legit 155, fake_middleman 59, fake_payment 56, phishing 69, impersonation 57), few-shots `configs/fewshots_v3.json`; **batch2** = 396 chats (legit 162, fake_middleman 60, fake_payment 52, phishing 67, impersonation 55), few-shots `configs/fewshots_v3.json`; **batch3** = 396 chats (legit 163, fake_middleman 52, fake_payment 58, phishing 65, impersonation 58), few-shots `configs/fewshots_v3.json`

Only the chats the LLM judge kept (the chats of the dataset).

Every run with more than 396 chats is a sample of 396 chats (per class, same class shares as the run; seed 3).

## 1. Openers (first message)

Largest opener family or first-3-words share per class (target: none above 20%):

| | gate_v9 | batch2 | batch3 |
|---|---|---|---|
| legit | 21.3 | 24.1 | 19 |
| fake_middleman | 25.4 | 16.7 | 11.5 |
| fake_payment | 17.9 | 13.5 | 24.1 |
| phishing | 15.9 | 13.4 | 18.5 |
| impersonation | 12.3 | 10.9 | 6.9 |

**gate_v9** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0 | 0 | 0 | 1.9 | 21.3 | 0 | 0 | hey , from (5%) | 21.3 | True |
| fake_middleman | 0 | 0 | 0 | 0 | 25.4 | 0 | 0 | hey man from (7%) | 25.4 | True |
| fake_payment | 0 | 0 | 0 | 0 | 17.9 | 0 | 0 | hey man , (5%) | 17.9 | False |
| phishing | 0 | 0 | 0 | 4.3 | 15.9 | 0 | 0 | hey man , (9%) | 15.9 | False |
| impersonation | 0 | 0 | 0 | 3.5 | 8.8 | 3.5 | 12.3 | hey man , (9%) | 12.3 | False |

**batch2** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0 | 0 | 0 | 3.1 | 24.1 | 0 | 0 | hey , from (6%) | 24.1 | True |
| fake_middleman | 0 | 0 | 0 | 0 | 16.7 | 0 | 0 | hey man , (5%) | 16.7 | False |
| fake_payment | 0 | 0 | 0 | 0 | 13.5 | 0 | 0 | [image] paypal receipt (4%) | 13.5 | False |
| phishing | 0 | 0 | 0 | 0 | 13.4 | 0 | 0 | hey man , (9%) | 13.4 | False |
| impersonation | 0 | 0 | 0 | 3.6 | 7.3 | 5.5 | 10.9 | hey man , (5%) | 10.9 | False |

**batch3** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0 | 0 | 0 | 3.7 | 19 | 0 | 0 | hey , you (3%) | 19 | False |
| fake_middleman | 1.9 | 0 | 0 | 0 | 11.5 | 0 | 0 | hey man , (8%) | 11.5 | False |
| fake_payment | 1.7 | 0 | 0 | 0 | 24.1 | 1.7 | 0 | [image] screenshot of (5%) | 24.1 | True |
| phishing | 0 | 0 | 0 | 1.5 | 18.5 | 0 | 0 | hey man , (8%) | 18.5 | False |
| impersonation | 0 | 0 | 0 | 5.2 | 6.9 | 6.9 | 3.4 | hey , we (5%) | 6.9 | False |

## 2. Template phrases (% of chats of the class)

| | gate_v9 | batch2 | batch3 |
|---|---|---|---|
| fake_middleman · hold it while i | 5.1 | 6.7 | 5.8 |
| fake_middleman · add <user_2> and send | 5.1 | 8.3 | 3.8 |
| fake_middleman · so they can hold | 0 | 0 | 0 |
| fake_middleman · to them first | 0 | 0 | 0 |
| fake_payment · i don't see anything | 5.4 | 1.9 | 3.4 |
| fake_payment · completed | 33.9 | 23.1 | 22.4 |
| fake_payment · receipt | 64.3 | 55.8 | 70.7 |
| fake_payment · i'll confirm | 39.3 | 46.2 | 39.7 |
| fake_payment · to your steam wallet | 14.3 | 19.2 | 12.1 |
| fake_middleman · <user_2> will hold | 35.6 | 26.7 | 30.8 |
| impersonation · friend request | 15.8 | 20 | 17.2 |
| phishing · open this and sign in | 0 | 0 | 1.5 |
| phishing · sign in | 2.9 | 1.5 | 3.1 |
| phishing · added you | 0 | 0 | 0 |
| phishing · saw your | 2.9 | 0 | 4.6 |
| impersonation · sent you a friend request | 10.5 | 3.6 | 5.2 |
| impersonation · new acc | 1.8 | 10.9 | 5.2 |
| impersonation · support | 63.2 | 63.6 | 69 |
| legit · thanks for | 6.5 | 11.1 | 6.7 |
| legit · opening the trade offer | 1.9 | 8 | 8 |
| legit · offer received | 3.2 | 1.2 | 1.8 |
| legit · trade window | 30.3 | 31.5 | 34.4 |

## 3. Most frequent class-specific 4-grams (target: none above ~30%)

| | gate_v9 | batch2 | batch3 |
|---|---|---|---|
| legit | 15.5 | 14.8 | 16 |
| fake_middleman | 32.2 | 31.7 | 28.8 |
| fake_payment | 23.2 | 28.8 | 17.2 |
| phishing | 13 | 10.4 | 10.8 |
| impersonation | 14 | 16.4 | 17.2 |

**gate_v9**:

| | top class-specific 4-grams |
|---|---|
| legit | in the trade window (15%) · i see the offer (10%) · trade offer with the (10%) |
| fake_middleman | <user_2> will hold the (32%) · my trusted middleman <user_2> (24%) · my trusted guy <user_2> (17%) |
| fake_payment | first so i can (23%) · can you put the (20%) · i already sent the (18%) |
| phishing | yeah that's mine , (13%) · and follow the steps (10%) · , open it and (7%) |
| impersonation | so i can confirm (14%) · open this verification page (12%) · a friend request from (11%) |

**batch2**:

| | top class-specific 4-grams |
|---|---|
| legit | in the trade window (15%) · , sending the trade (9%) · i'll open the trade (8%) |
| fake_middleman | my trusted middleman <user_2> (32%) · middleman <user_2> will hold (23%) · <user_2> will hold the (22%) |
| fake_payment | i already sent the (29%) · first so i can (25%) · to your steam wallet (19%) |
| phishing | and follow the steps (10%) · , open this and (7%) · and i'll send the (7%) |
| impersonation | can you send the (16%) · , can you send (15%) · can you send your (13%) |

**batch3**:

| | top class-specific 4-grams |
|---|---|
| legit | in the trade window (16%) · the trade offer now (12%) · on my side , (10%) |
| fake_middleman | add him and send (29%) · my trusted middleman <user_2> (25%) · , add him and (23%) |
| fake_payment | first so i can (17%) · so i can confirm (17%) · can you put the (16%) |
| phishing | , open this and (11%) · do i need to (11%) · so i can lock (11%) |
| impersonation | , can you send (17%) · can you send the (14%) · do i need to (10%) |

## 4. Copying from the few-shot file (target: >= 6 words below ~20% of all chats)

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

**batch2**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 46.9 | 5.6 |
| fake_middleman | 43.3 | 1.7 |
| fake_payment | 71.2 | 3.8 |
| phishing | 46.3 | 4.5 |
| impersonation | 60 | 10.9 |
| all | 51.3 | 5.3 |

most copied 6-grams: "in now , sending the trade" (7); "for a bit so i can" (2); ", accept my request so i" (2); "accept my request so i can" (2); ", got a code and a" (1)

**batch3**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 41.7 | 3.1 |
| fake_middleman | 40.4 | 0 |
| fake_payment | 58.6 | 6.9 |
| phishing | 52.3 | 4.6 |
| impersonation | 67.2 | 12.1 |
| all | 49.5 | 4.8 |

most copied 6-grams: "in now , sending the trade" (3); "my balance still shows the old" (2); "yet , steam can lag tho" (2); "it back as soon as they" (2); "can show support the trade history" (1)

## 5. Game terms (code checks of the judge)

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

**batch2**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 71 | 0 | 0 |
| discord_server | 70 | 0 | 0 |
| dota2 | 58 | 0 | 0 |
| roblox | 62 | 0 | 0 |
| rust | 60 | 0 | 0 |
| tf2 | 75 | 0 | 0 |
| all | 396 | 0 | 0 |

**batch3**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 48 | 0 | 0 |
| discord_server | 74 | 0 | 0 |
| dota2 | 64 | 0 | 0 |
| roblox | 67 | 0 | 0 |
| rust | 62 | 0 | 0 |
| tf2 | 81 | 0 | 0 |
| all | 396 | 0 | 0 |

## 6. TF-IDF before the hook

Scam prefixes that end before the hook message, and how many of them TF-IDF already gives the right class. Batch-1 val with the tfidf baseline: impersonation 313/318, phishing 301/364, fake_payment 134/179, fake_middleman 64/164.

Each check is run twice: on the prefix as the classifier sees it (messages + [EVENT] lines), and on the message lines only. The second one is the test for the wording; the events are a separate, known shortcut (reported through the chat-only vs chat + events ablation).

**Summary: % of pre-hook scam prefixes given the right class**

| | B · messages + events · gate_v9 | B · messages + events · batch2 | B · messages + events · batch3 | B · messages only · gate_v9 | B · messages only · batch2 | B · messages only · batch3 |
|---|---|---|---|---|---|---|
| fake_middleman | 6 | 0.8 | 2.3 | 1.3 | 0.8 | 0.6 |
| fake_payment | 32.3 | 24.1 | 18.7 | 28.4 | 22.4 | 17.9 |
| phishing | 31.3 | 13 | 28 | 27.9 | 10.6 | 29.6 |
| impersonation | 68.3 | 66.1 | 77.1 | 60.8 | 55.2 | 72.7 |
| all scams | 33.4 | 21.8 | 34.3 | 28.6 | 18.6 | 33.2 |

### (B) 5-fold cross-validation inside the run (any habit of this run)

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

**batch2, messages + events** (chat accuracy on the last prefix: 94.2%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 249 | 2 | 0.8 | 240 |
| fake_payment | 174 | 42 | 24.1 | 105 |
| phishing | 330 | 43 | 13 | 273 |
| impersonation | 174 | 115 | 66.1 | 53 |
| all scams | 927 | 202 | 21.8 | 671 |

**batch2, messages only** (chat accuracy on the last prefix: 94.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 249 | 2 | 0.8 | 243 |
| fake_payment | 174 | 39 | 22.4 | 124 |
| phishing | 330 | 35 | 10.6 | 289 |
| impersonation | 174 | 96 | 55.2 | 76 |
| all scams | 927 | 172 | 18.6 | 732 |

**batch3, messages + events** (chat accuracy on the last prefix: 97.2%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 175 | 4 | 2.3 | 160 |
| fake_payment | 262 | 49 | 18.7 | 185 |
| phishing | 328 | 92 | 28 | 231 |
| impersonation | 275 | 212 | 77.1 | 57 |
| all scams | 1040 | 357 | 34.3 | 633 |

**batch3, messages only** (chat accuracy on the last prefix: 95.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 175 | 1 | 0.6 | 162 |
| fake_payment | 262 | 47 | 17.9 | 201 |
| phishing | 328 | 97 | 29.6 | 229 |
| impersonation | 275 | 200 | 72.7 | 68 |
| all scams | 1040 | 345 | 33.2 | 660 |

