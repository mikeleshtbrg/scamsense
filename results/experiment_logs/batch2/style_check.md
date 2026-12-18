# Style check: openers, template phrases, few-shot copying, TF-IDF before the hook

Runs: **batch2** = 1030 chats (legit 421, fake_middleman 157, fake_payment 136, phishing 173, impersonation 143), few-shots `configs/fewshots_v3.json`

## 1. Openers (first message)

Largest opener family or first-3-words share per class (target: none above 20%):

| | batch2 |
|---|---|
| legit | 22.3 |
| fake_middleman | 12.7 |
| fake_payment | 18.4 |
| phishing | 14.5 |
| impersonation | 9.8 |

**batch2** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0 | 0 | 0 | 2.9 | 22.3 | 0 | 0 | hey , is (4%) | 22.3 | True |
| fake_middleman | 1.3 | 0 | 0 | 0 | 12.7 | 0 | 0 | hey man , (4%) | 12.7 | False |
| fake_payment | 0 | 0 | 0 | 0.7 | 18.4 | 0 | 0 | hey man , (5%) | 18.4 | False |
| phishing | 0 | 0 | 0 | 1.7 | 14.5 | 0 | 0 | hey man , (9%) | 14.5 | False |
| impersonation | 0 | 0 | 0 | 3.5 | 7.7 | 3.5 | 9.8 | hey man , (6%) | 9.8 | False |

## 2. Template phrases (% of chats of the class)

| | batch2 |
|---|---|
| fake_middleman · hold it while i | 5.7 |
| fake_middleman · add <user_2> and send | 6.4 |
| fake_middleman · so they can hold | 0 |
| fake_middleman · to them first | 0 |
| fake_payment · i don't see anything | 5.1 |
| fake_payment · completed | 21.3 |
| fake_payment · receipt | 52.2 |
| fake_payment · i'll confirm | 41.9 |
| fake_payment · to your steam wallet | 15.4 |
| fake_middleman · <user_2> will hold | 28.7 |
| impersonation · friend request | 16.8 |
| phishing · open this and sign in | 0 |
| phishing · sign in | 1.7 |
| phishing · added you | 0 |
| phishing · saw your | 1.2 |
| impersonation · sent you a friend request | 2.1 |
| impersonation · new acc | 8.4 |
| impersonation · support | 68.5 |
| legit · thanks for | 10 |
| legit · opening the trade offer | 6.4 |
| legit · offer received | 1.4 |
| legit · trade window | 32.1 |

## 3. Most frequent class-specific 4-grams (target: none above ~30%)

| | batch2 |
|---|---|
| legit | 14 |
| fake_middleman | 27.4 |
| fake_payment | 22.8 |
| phishing | 8.1 |
| impersonation | 14 |

**batch2**:

| | top class-specific 4-grams |
|---|---|
| legit | in the trade window (14%) · the trade offer now (8%) · , i'll wait for (8%) |
| fake_middleman | my trusted middleman <user_2> (27%) · <user_2> will hold the (25%) · to him first and (19%) |
| fake_payment | first so i can (23%) · i already sent the (22%) · to your account , (16%) |
| phishing | and follow the steps (8%) · and i'll send the (8%) · , open this and (8%) |
| impersonation | can you send the (14%) · my main got locked (13%) · , can you send (12%) |

## 4. Copying from the few-shot file (target: >= 6 words below ~20% of all chats)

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

## 5. Game terms (code checks of the judge)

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

## 6. TF-IDF before the hook

Scam prefixes that end before the hook message, and how many of them TF-IDF already gives the right class. Batch-1 val with the tfidf baseline: impersonation 313/318, phishing 301/364, fake_payment 134/179, fake_middleman 64/164.

Each check is run twice: on the prefix as the classifier sees it (messages + [EVENT] lines), and on the message lines only. The second one is the test for the wording; the events are a separate, known shortcut (reported through the chat-only vs chat + events ablation).

**Summary: % of pre-hook scam prefixes given the right class**

| | B · messages + events · batch2 | B · messages only · batch2 |
|---|---|---|
| fake_middleman | 8.5 | 3.6 |
| fake_payment | 45.5 | 40 |
| phishing | 39 | 36 |
| impersonation | 72.8 | 66.6 |
| all scams | 38 | 33.2 |

### (B) 5-fold cross-validation inside the run (any habit of this run)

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

