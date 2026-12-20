# Style check: openers, template phrases, few-shot copying, TF-IDF before the hook

Runs: **gate_v9** = 396 chats (legit 155, fake_middleman 59, fake_payment 56, phishing 69, impersonation 57), few-shots `configs/fewshots_v3.json`; **batch2** = 1030 chats (legit 421, fake_middleman 157, fake_payment 136, phishing 173, impersonation 143), few-shots `configs/fewshots_v3.json`; **batch3** = 1030 chats (legit 424, fake_middleman 136, fake_payment 151, phishing 168, impersonation 151), few-shots `configs/fewshots_v3.json`

Only the chats the LLM judge kept (the chats of the dataset).

Every run with more than 1030 chats is a sample of 1030 chats (per class, same class shares as the run; seed 2).

## 1. Openers (first message)

Largest opener family or first-3-words share per class (target: none above 20%):

| | gate_v9 | batch2 | batch3 |
|---|---|---|---|
| legit | 21.3 | 22.3 | 18.6 |
| fake_middleman | 25.4 | 12.7 | 11 |
| fake_payment | 17.9 | 18.4 | 21.9 |
| phishing | 15.9 | 14.5 | 16.1 |
| impersonation | 12.3 | 9.8 | 7.9 |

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
| legit | 0 | 0 | 0 | 2.9 | 22.3 | 0 | 0 | hey , is (4%) | 22.3 | True |
| fake_middleman | 1.3 | 0 | 0 | 0 | 12.7 | 0 | 0 | hey man , (4%) | 12.7 | False |
| fake_payment | 0 | 0 | 0 | 0.7 | 18.4 | 0 | 0 | hey man , (5%) | 18.4 | False |
| phishing | 0 | 0 | 0 | 1.7 | 14.5 | 0 | 0 | hey man , (9%) | 14.5 | False |
| impersonation | 0 | 0 | 0 | 3.5 | 7.7 | 3.5 | 9.8 | hey man , (6%) | 9.8 | False |

**batch3** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0 | 0 | 0 | 3.5 | 18.6 | 0 | 0 | hey from the (3%) | 18.6 | False |
| fake_middleman | 1.5 | 0 | 0 | 1.5 | 11 | 0 | 0 | hey man , (5%) | 11 | False |
| fake_payment | 0.7 | 0 | 0 | 0 | 21.9 | 0.7 | 0 | hey man , (5%) | 21.9 | True |
| phishing | 0 | 0 | 0 | 4.2 | 16.1 | 0 | 0 | hey , you (6%) | 16.1 | False |
| impersonation | 0 | 0 | 0 | 2.6 | 7.9 | 4 | 6.6 | hey , we (3%) | 7.9 | False |

## 2. Template phrases (% of chats of the class)

| | gate_v9 | batch2 | batch3 |
|---|---|---|---|
| fake_middleman · hold it while i | 5.1 | 5.7 | 8.1 |
| fake_middleman · add <user_2> and send | 5.1 | 6.4 | 0.7 |
| fake_middleman · so they can hold | 0 | 0 | 0 |
| fake_middleman · to them first | 0 | 0 | 0.7 |
| fake_payment · i don't see anything | 5.4 | 5.1 | 4.6 |
| fake_payment · completed | 33.9 | 21.3 | 31.1 |
| fake_payment · receipt | 64.3 | 52.2 | 60.3 |
| fake_payment · i'll confirm | 39.3 | 41.9 | 42.4 |
| fake_payment · to your steam wallet | 14.3 | 15.4 | 12.6 |
| fake_middleman · <user_2> will hold | 35.6 | 28.7 | 22.8 |
| impersonation · friend request | 15.8 | 16.8 | 16.6 |
| phishing · open this and sign in | 0 | 0 | 0 |
| phishing · sign in | 2.9 | 1.7 | 1.2 |
| phishing · added you | 0 | 0 | 1.2 |
| phishing · saw your | 2.9 | 1.2 | 4.8 |
| impersonation · sent you a friend request | 10.5 | 2.1 | 6.6 |
| impersonation · new acc | 1.8 | 8.4 | 6 |
| impersonation · support | 63.2 | 68.5 | 69.5 |
| legit · thanks for | 6.5 | 10 | 10.1 |
| legit · opening the trade offer | 1.9 | 6.4 | 6.4 |
| legit · offer received | 3.2 | 1.4 | 0.7 |
| legit · trade window | 30.3 | 32.1 | 28.3 |

## 3. Most frequent class-specific 4-grams (target: none above ~30%)

| | gate_v9 | batch2 | batch3 |
|---|---|---|---|
| legit | 15.5 | 14 | 13.4 |
| fake_middleman | 32.2 | 27.4 | 19.1 |
| fake_payment | 23.2 | 22.8 | 21.2 |
| phishing | 13 | 8.1 | 11.3 |
| impersonation | 14 | 14 | 13.2 |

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
| legit | in the trade window (14%) · the trade offer now (8%) · , i'll wait for (8%) |
| fake_middleman | my trusted middleman <user_2> (27%) · <user_2> will hold the (25%) · to him first and (19%) |
| fake_payment | first so i can (23%) · i already sent the (22%) · to your account , (16%) |
| phishing | and follow the steps (8%) · and i'll send the (8%) · , open this and (8%) |
| impersonation | can you send the (14%) · my main got locked (13%) · , can you send (12%) |

**batch3**:

| | top class-specific 4-grams |
|---|---|
| legit | in the trade window (13%) · the trade offer now (8%) · on my side , (8%) |
| fake_middleman | my trusted middleman <user_2> (19%) · <user_2> will hold the (18%) · while i send the (17%) |
| fake_payment | first so i can (21%) · i already sent the (18%) · to your account , (15%) |
| phishing | i'll open it now (11%) · what site is that (11%) · here so i can (10%) |
| impersonation | my main got locked (13%) · , my main got (10%) · open this verification page (10%) |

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
| legit | 49.6 | 3.8 |
| fake_middleman | 44.6 | 2.5 |
| fake_payment | 65.4 | 5.1 |
| phishing | 46.8 | 3.5 |
| impersonation | 55.9 | 10.5 |
| all | 51.4 | 4.7 |

most copied 6-grams: "in now , sending the trade" (11); "accept my request so i can" (5); ", accept my request so i" (4); "balance still shows the old amount" (3); "im from the review team ," (3)

**batch3**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 46.2 | 3.8 |
| fake_middleman | 47.8 | 1.5 |
| fake_payment | 60.9 | 5.3 |
| phishing | 50 | 9.5 |
| impersonation | 56.3 | 13.2 |
| all | 50.7 | 6 |

most copied 6-grams: "in now , sending the trade" (5); ", accept my request so i" (5); "accept my request so i can" (5); "a code and a green check" (5); "wait what site is that ," (5)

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
| cs2 | 178 | 0 | 0 |
| discord_server | 169 | 0 | 0 |
| dota2 | 148 | 0 | 0 |
| roblox | 184 | 0 | 0 |
| rust | 159 | 0 | 0 |
| tf2 | 192 | 0 | 0 |
| all | 1030 | 0 | 0 |

**batch3**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 169 | 0 | 0 |
| discord_server | 179 | 0 | 0 |
| dota2 | 153 | 0 | 0 |
| roblox | 162 | 0 | 0 |
| rust | 177 | 0 | 0 |
| tf2 | 190 | 0 | 0 |
| all | 1030 | 0 | 0 |

## 6. TF-IDF before the hook

Scam prefixes that end before the hook message, and how many of them TF-IDF already gives the right class. Batch-1 val with the tfidf baseline: impersonation 313/318, phishing 301/364, fake_payment 134/179, fake_middleman 64/164.

Each check is run twice: on the prefix as the classifier sees it (messages + [EVENT] lines), and on the message lines only. The second one is the test for the wording; the events are a separate, known shortcut (reported through the chat-only vs chat + events ablation).

**Summary: % of pre-hook scam prefixes given the right class**

| | B · messages + events · gate_v9 | B · messages + events · batch2 | B · messages + events · batch3 | B · messages only · gate_v9 | B · messages only · batch2 | B · messages only · batch3 |
|---|---|---|---|---|---|---|
| fake_middleman | 6 | 8.5 | 14.6 | 1.3 | 3.6 | 8.7 |
| fake_payment | 32.3 | 45.5 | 34.5 | 28.4 | 40 | 35.2 |
| phishing | 31.3 | 39 | 46.5 | 27.9 | 36 | 44 |
| impersonation | 68.3 | 72.8 | 79.5 | 60.8 | 66.6 | 75.7 |
| all scams | 33.4 | 38 | 44.1 | 28.6 | 33.2 | 41.3 |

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

**batch2, messages + events** (chat accuracy on the last prefix: 98.8%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 698 | 59 | 8.5 | 587 |
| fake_payment | 475 | 216 | 45.5 | 182 |
| phishing | 712 | 278 | 39 | 372 |
| impersonation | 467 | 340 | 72.8 | 100 |
| all scams | 2352 | 893 | 38 | 1241 |

**batch2, messages only** (chat accuracy on the last prefix: 98.9%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 698 | 25 | 3.6 | 621 |
| fake_payment | 475 | 190 | 40 | 244 |
| phishing | 712 | 256 | 36 | 414 |
| impersonation | 467 | 311 | 66.6 | 138 |
| all scams | 2352 | 782 | 33.2 | 1417 |

**batch3, messages + events** (chat accuracy on the last prefix: 98.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 610 | 89 | 14.6 | 457 |
| fake_payment | 679 | 234 | 34.5 | 365 |
| phishing | 782 | 364 | 46.5 | 400 |
| impersonation | 638 | 507 | 79.5 | 87 |
| all scams | 2709 | 1194 | 44.1 | 1309 |

**batch3, messages only** (chat accuracy on the last prefix: 98.4%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 610 | 53 | 8.7 | 483 |
| fake_payment | 679 | 239 | 35.2 | 390 |
| phishing | 782 | 344 | 44 | 429 |
| impersonation | 638 | 483 | 75.7 | 120 |
| all scams | 2709 | 1119 | 41.3 | 1422 |

