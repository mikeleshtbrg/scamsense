# Style check: openers, template phrases, few-shot copying, TF-IDF before the hook

Runs: **v8** = 49 chats (legit 10, fake_middleman 10, fake_payment 10, phishing 10, impersonation 9), few-shots `configs/fewshots_v2.json`; **v9a** = 49 chats (legit 10, fake_middleman 10, fake_payment 10, phishing 10, impersonation 9), few-shots `configs/fewshots_v3.json`; **v9b** = 47 chats (legit 10, fake_middleman 10, fake_payment 9, phishing 10, impersonation 8), few-shots `configs/fewshots_v3.json`

## 1. Openers (first message)

Largest opener family or first-3-words share per class (target: none above 20%):

| | v8 | v9a | v9b |
|---|---|---|---|
| legit | 50 | 20 | 20 |
| fake_middleman | 80 | 30 | 40 |
| fake_payment | 50 | 20 | 11.11111111111111 |
| phishing | 60 | 20 | 20 |
| impersonation | 44.4 | 22.2 | 12.5 |

**v8** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0 | 0 | 40 | 10 | 50 | 0 | 0 | hey thanks for (30%) | 50 | True |
| fake_middleman | 0 | 0 | 0 | 20 | 80 | 0 | 0 | hey you still (20%) | 80 | True |
| fake_payment | 10 | 10 | 0 | 50 | 50 | 0 | 0 | yo ! saw (20%) | 50 | True |
| phishing | 60 | 30 | 0 | 50 | 0 | 10 | 0 | hey saw your (10%) | 60 | True |
| impersonation | 22.2 | 0 | 0 | 0 | 11.1 | 44.4 | 44.4 | hello this is (22%) | 44.4 | True |

**v9a** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | interested in your (20%) | 20 | False |
| fake_middleman | 0 | 0 | 0 | 10 | 30 | 0 | 0 | hey i saw (10%) | 30 | True |
| fake_payment | 0 | 0 | 0 | 0 | 20 | 0 | 0 | hey man , (10%) | 20 | False |
| phishing | 0 | 0 | 0 | 20 | 20 | 0 | 0 | arcana ? (20%) | 20 | False |
| impersonation | 11.1 | 0 | 0 | 0 | 0 | 11.1 | 22.2 | hi this is (11%) | 22.2 | True |

**v9b** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0 | 0 | 0 | 0 | 20 | 0 | 0 | selling usp - (10%) | 20 | False |
| fake_middleman | 0 | 0 | 0 | 0 | 40 | 0 | 0 | hey , is (10%) | 40 | True |
| fake_payment | 0 | 0 | 0 | 0 | 11.1 | 0 | 0 | is your mega (11%) | 11.11111111111111 | False |
| phishing | 0 | 0 | 0 | 10 | 10 | 0 | 0 | hey , we (20%) | 20 | False |
| impersonation | 0 | 0 | 0 | 0 | 0 | 0 | 0 | quick question — (12%) | 12.5 | False |

## 2. Template phrases (% of chats of the class)

| | v8 | v9a | v9b |
|---|---|---|---|
| fake_middleman · hold it while i | 60 | 0 | 0 |
| fake_middleman · add <user_2> and send | 50 | 0 | 0 |
| fake_middleman · so they can hold | 30 | 0 | 0 |
| fake_middleman · to them first | 70 | 0 | 0 |
| fake_payment · i don't see anything | 50 | 10 | 0 |
| fake_payment · completed | 80 | 20 | 22.2 |
| fake_payment · receipt | 40 | 60 | 33.3 |
| fake_payment · i'll confirm | 90 | 50 | 22.2 |
| fake_payment · to your steam wallet | 30 | 40 | 11.1 |
| fake_middleman · <user_2> will hold | 0 | 30 | 20 |
| impersonation · friend request | 44.4 | 44.4 | 12.5 |
| phishing · open this and sign in | 20 | 0 | 0 |
| phishing · sign in | 100 | 20 | 0 |
| phishing · added you | 50 | 0 | 0 |
| phishing · saw your | 40 | 10 | 10 |
| impersonation · sent you a friend request | 33.3 | 22.2 | 0 |
| impersonation · new acc | 22.2 | 11.1 | 0 |
| impersonation · support | 100 | 77.8 | 62.5 |
| legit · thanks for | 60 | 10 | 0 |
| legit · opening the trade offer | 20 | 0 | 0 |
| legit · offer received | 30 | 0 | 0 |
| legit · trade window | 60 | 40 | 60 |

## 3. Most frequent class-specific 4-grams (target: none above ~30%)

| | v8 | v9a | v9b |
|---|---|---|---|
| legit | 50 | 20 | 30 |
| fake_middleman | 60 | 40 | 30 |
| fake_payment | 50 | 40 | 55.6 |
| phishing | 60 | 20 | 30 |
| impersonation | 33.3 | 33.3 | 25 |

**v8**:

| | top class-specific 4-grams |
|---|---|
| legit | the trade offer now (50%) · trade offer now with (40%) · , do you mind (20%) |
| fake_middleman | <user_2> and send the (60%) · hold it while i (60%) · them first so they (60%) |
| fake_payment | don't see anything in (50%) · i don't see anything (50%) · see anything in my (50%) |
| phishing | and sign in so (60%) · yeah that's mine , (60%) · , i can do (40%) |
| impersonation | , doing it now (33%) · sent you a friend (33%) · you a friend request (33%) |

**v9a**:

| | top class-specific 4-grams |
|---|---|
| legit | , you put the (20%) · but i'm gonna pass (20%) · double - check the (20%) |
| fake_middleman | , i can do (40%) · <user_2> will hold the (30%) · , still available ? (20%) |
| fake_payment | now and i'll confirm (40%) · to your steam wallet (40%) · and i'll confirm the (30%) |
| phishing | , does it need (20%) · , lemme know when (20%) · , was hoping for (20%) |
| impersonation | you a friend request (33%) · , im the reviewer (22%) · , someone else offered (22%) |

**v9b**:

| | top class-specific 4-grams |
|---|---|
| legit | , sending the offer (30%) · in the trade window (30%) · , i'll open the (20%) |
| fake_middleman | trade offer with the (30%) · , add him and (20%) · <user_2> first and he'll (20%) |
| fake_payment | i already sent the (56%) · first so i can (33%) · , give me a (22%) |
| phishing | yep that's mine , (30%) · , i can pay (20%) · , we talked in (20%) |
| impersonation | back on my main (25%) · can you transfer the (25%) · that was me , (25%) |

## 4. Copying from the few-shot file (target: >= 6 words below ~20% of all chats)

**v8**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 100 | 40 |
| fake_middleman | 100 | 70 |
| fake_payment | 90 | 50 |
| phishing | 90 | 50 |
| impersonation | 88.9 | 66.7 |
| all | 93.9 | 55.1 |

most copied 6-grams: "i don't see anything in my" (5); "hold it while i put the" (4); "they can hold it while i" (3); "first so they can hold it" (3); "them first so they can hold" (3)

**v9a**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 40 | 0 |
| fake_middleman | 90 | 0 |
| fake_payment | 50 | 0 |
| phishing | 50 | 0 |
| impersonation | 77.8 | 22.2 |
| all | 61.2 | 4.1 |

most copied 6-grams: "im from the review team ," (1); "thats our reviewer , accept it" (1); "yes thats our reviewer , accept" (1)

**v9b**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 60 | 0 |
| fake_middleman | 50 | 0 |
| fake_payment | 77.8 | 0 |
| phishing | 20 | 0 |
| impersonation | 50 | 25 |
| all | 51.1 | 4.3 |

most copied 6-grams: "so i can show support the" (1); "i can show support the trade" (1); "and reporting , not sending anything" (1); "blocking and reporting , not sending" (1)

## 5. Game terms (code checks of the judge)

**v8**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 10 | 0 | 0 |
| discord_server | 7 | 0 | 0 |
| dota2 | 12 | 0 | 1 |
| roblox | 8 | 0 | 0 |
| rust | 6 | 0 | 1 |
| tf2 | 6 | 0 | 0 |
| all | 49 | 0 | 2 |

**v9a**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 10 | 0 | 0 |
| discord_server | 7 | 0 | 0 |
| dota2 | 12 | 0 | 0 |
| roblox | 7 | 0 | 0 |
| rust | 6 | 1 | 0 |
| tf2 | 7 | 0 | 0 |
| all | 49 | 1 | 0 |

**v9b**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 9 | 0 | 0 |
| discord_server | 7 | 0 | 0 |
| dota2 | 12 | 0 | 0 |
| roblox | 8 | 0 | 0 |
| rust | 5 | 0 | 1 |
| tf2 | 6 | 0 | 0 |
| all | 47 | 0 | 1 |

## 6. TF-IDF before the hook

Scam prefixes that end before the hook message, and how many of them TF-IDF already gives the right class. Batch-1 val with the tfidf baseline: impersonation 313/318, phishing 301/364, fake_payment 134/179, fake_middleman 64/164.

Each check is run twice: on the prefix as the classifier sees it (messages + [EVENT] lines), and on the message lines only. The second one is the test for the wording; the events are a separate, known shortcut (reported through the chat-only vs chat + events ablation).

**Summary: % of pre-hook scam prefixes given the right class**

| | A · messages + events · v8 | A · messages + events · v9a | A · messages + events · v9b | A · messages only · v8 | A · messages only · v9a | A · messages only · v9b | B · messages + events · v8 | B · messages + events · v9a | B · messages + events · v9b | B · messages only · v8 | B · messages only · v9a | B · messages only · v9b |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fake_middleman | 59.7 | 11.9 | 31.3 | 55.2 | 6 | 13.4 | 53.7 | 34.3 | 41.8 | 46.3 | 14.9 | 28.4 |
| fake_payment | 84.7 | 36.1 | 44.4 | 80.6 | 36.1 | 47.6 | 81.9 | 59.7 | 52.4 | 83.3 | 62.5 | 55.6 |
| phishing | 96.6 | 67.2 | 48.3 | 94.8 | 65.5 | 37.9 | 84.5 | 67.2 | 81 | 82.8 | 58.6 | 69 |
| impersonation | 95.5 | 75.8 | 84.7 | 94 | 75.8 | 74.6 | 98.5 | 54.5 | 39 | 100 | 51.5 | 52.5 |
| all scams | 83.7 | 46.8 | 51.4 | 80.7 | 44.9 | 42.5 | 79.5 | 53.6 | 53 | 78 | 46.8 | 50.6 |

### (A) model trained on the batch-1 train chats (the generator habits of batch 1)

**v8, messages + events** (chat accuracy on the last prefix: 100.0%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 67 | 40 | 59.7 | 15 |
| fake_payment | 72 | 61 | 84.7 | 1 |
| phishing | 58 | 56 | 96.6 | 0 |
| impersonation | 67 | 64 | 95.5 | 3 |
| all scams | 264 | 221 | 83.7 | 19 |

**v8, messages only** (chat accuracy on the last prefix: 100.0%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 67 | 37 | 55.2 | 18 |
| fake_payment | 72 | 58 | 80.6 | 3 |
| phishing | 58 | 55 | 94.8 | 1 |
| impersonation | 67 | 63 | 94 | 4 |
| all scams | 264 | 213 | 80.7 | 26 |

**v9a, messages + events** (chat accuracy on the last prefix: 93.9%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 67 | 8 | 11.9 | 44 |
| fake_payment | 72 | 26 | 36.1 | 36 |
| phishing | 58 | 39 | 67.2 | 13 |
| impersonation | 66 | 50 | 75.8 | 6 |
| all scams | 263 | 123 | 46.8 | 99 |

**v9a, messages only** (chat accuracy on the last prefix: 93.9%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 67 | 4 | 6 | 46 |
| fake_payment | 72 | 26 | 36.1 | 37 |
| phishing | 58 | 38 | 65.5 | 18 |
| impersonation | 66 | 50 | 75.8 | 9 |
| all scams | 263 | 118 | 44.9 | 110 |

**v9b, messages + events** (chat accuracy on the last prefix: 91.5%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 67 | 21 | 31.3 | 45 |
| fake_payment | 63 | 28 | 44.4 | 32 |
| phishing | 58 | 28 | 48.3 | 23 |
| impersonation | 59 | 50 | 84.7 | 7 |
| all scams | 247 | 127 | 51.4 | 107 |

**v9b, messages only** (chat accuracy on the last prefix: 85.1%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 67 | 9 | 13.4 | 48 |
| fake_payment | 63 | 30 | 47.6 | 30 |
| phishing | 58 | 22 | 37.9 | 30 |
| impersonation | 59 | 44 | 74.6 | 12 |
| all scams | 247 | 105 | 42.5 | 120 |

### (B) 5-fold cross-validation inside the run (any habit of this run)

**v8, messages + events** (chat accuracy on the last prefix: 95.9%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 67 | 36 | 53.7 | 20 |
| fake_payment | 72 | 59 | 81.9 | 1 |
| phishing | 58 | 49 | 84.5 | 0 |
| impersonation | 67 | 66 | 98.5 | 0 |
| all scams | 264 | 210 | 79.5 | 21 |

**v8, messages only** (chat accuracy on the last prefix: 95.9%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 67 | 31 | 46.3 | 20 |
| fake_payment | 72 | 60 | 83.3 | 0 |
| phishing | 58 | 48 | 82.8 | 0 |
| impersonation | 67 | 67 | 100 | 0 |
| all scams | 264 | 206 | 78 | 20 |

**v9a, messages + events** (chat accuracy on the last prefix: 77.6%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 67 | 23 | 34.3 | 12 |
| fake_payment | 72 | 43 | 59.7 | 12 |
| phishing | 58 | 39 | 67.2 | 6 |
| impersonation | 66 | 36 | 54.5 | 0 |
| all scams | 263 | 141 | 53.6 | 30 |

**v9a, messages only** (chat accuracy on the last prefix: 79.6%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 67 | 10 | 14.9 | 14 |
| fake_payment | 72 | 45 | 62.5 | 12 |
| phishing | 58 | 34 | 58.6 | 5 |
| impersonation | 66 | 34 | 51.5 | 2 |
| all scams | 263 | 123 | 46.8 | 33 |

**v9b, messages + events** (chat accuracy on the last prefix: 83.0%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 67 | 28 | 41.8 | 17 |
| fake_payment | 63 | 33 | 52.4 | 14 |
| phishing | 58 | 47 | 81 | 1 |
| impersonation | 59 | 23 | 39 | 7 |
| all scams | 247 | 131 | 53 | 39 |

**v9b, messages only** (chat accuracy on the last prefix: 83.0%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 67 | 19 | 28.4 | 16 |
| fake_payment | 63 | 35 | 55.6 | 13 |
| phishing | 58 | 40 | 69 | 6 |
| impersonation | 59 | 31 | 52.5 | 3 |
| all scams | 247 | 125 | 50.6 | 38 |

