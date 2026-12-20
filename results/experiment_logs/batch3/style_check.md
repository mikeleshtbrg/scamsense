# Style check: openers, template phrases, few-shot copying, TF-IDF before the hook

Runs: **batch3** = 2074 chats (legit 853, fake_middleman 274, fake_payment 304, phishing 338, impersonation 305), few-shots `configs/fewshots_v3.json`

## 1. Openers (first message)

Largest opener family or first-3-words share per class (target: none above 20%):

| | batch3 |
|---|---|
| legit | 19.3 |
| fake_middleman | 13.5 |
| fake_payment | 21.1 |
| phishing | 13 |
| impersonation | 7.9 |

**batch3** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0 | 0 | 0 | 3.4 | 19.3 | 0 | 0 | hey , server (2%) | 19.3 | False |
| fake_middleman | 1.1 | 0 | 0 | 2.2 | 13.5 | 0 | 0 | hey , i'll (4%) | 13.5 | False |
| fake_payment | 0.3 | 0 | 0 | 0.3 | 21.1 | 0.3 | 0 | hey man , (5%) | 21.1 | True |
| phishing | 0 | 0 | 0 | 3 | 13 | 0 | 0 | hey man , (6%) | 13 | False |
| impersonation | 0 | 0 | 0 | 3 | 7.9 | 4.3 | 7.5 | hey man , (5%) | 7.9 | False |

## 2. Template phrases (% of chats of the class)

| | batch3 |
|---|---|
| fake_middleman · hold it while i | 8.8 |
| fake_middleman · add <user_2> and send | 3.6 |
| fake_middleman · so they can hold | 0 |
| fake_middleman · to them first | 0.7 |
| fake_payment · i don't see anything | 5.3 |
| fake_payment · completed | 25 |
| fake_payment · receipt | 57.9 |
| fake_payment · i'll confirm | 40.1 |
| fake_payment · to your steam wallet | 13.2 |
| fake_middleman · <user_2> will hold | 24.8 |
| impersonation · friend request | 20.3 |
| phishing · open this and sign in | 0.3 |
| phishing · sign in | 2.1 |
| phishing · added you | 0.6 |
| phishing · saw your | 3.8 |
| impersonation · sent you a friend request | 8.5 |
| impersonation · new acc | 5.6 |
| impersonation · support | 70.5 |
| legit · thanks for | 9.4 |
| legit · opening the trade offer | 6.7 |
| legit · offer received | 1.4 |
| legit · trade window | 29.8 |

## 3. Most frequent class-specific 4-grams (target: none above ~30%)

| | batch3 |
|---|---|
| legit | 14.9 |
| fake_middleman | 22.6 |
| fake_payment | 20.1 |
| phishing | 10.9 |
| impersonation | 12.8 |

**batch3**:

| | top class-specific 4-grams |
|---|---|
| legit | in the trade window (15%) · the trade offer now (9%) · on my side , (8%) |
| fake_middleman | my trusted middleman <user_2> (23%) · <user_2> will hold the (19%) · while i send the (15%) |
| fake_payment | first so i can (20%) · i already sent the (15%) · to your account , (13%) |
| phishing | i'll open it now (11%) · what site is that (9%) · so it shows the (8%) |
| impersonation | open this verification page (13%) · the 6 - digit (12%) · 6 - digit code (11%) |

## 4. Copying from the few-shot file (target: >= 6 words below ~20% of all chats)

**batch3**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 44.8 | 3.5 |
| fake_middleman | 43.1 | 1.1 |
| fake_payment | 57.6 | 6.6 |
| phishing | 48.8 | 6.5 |
| impersonation | 57 | 11.5 |
| all | 48.9 | 5.3 |

most copied 6-grams: "my balance still shows the old" (12); "balance still shows the old amount" (11); "i can do a ride potion" (11); "can do a ride potion +" (9); "it back as soon as they" (9)

## 5. Game terms (code checks of the judge)

**batch3**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 334 | 0 | 0 |
| discord_server | 359 | 0 | 0 |
| dota2 | 317 | 0 | 0 |
| roblox | 348 | 0 | 0 |
| rust | 342 | 0 | 0 |
| tf2 | 374 | 0 | 0 |
| all | 2074 | 0 | 0 |

## 6. TF-IDF before the hook

Scam prefixes that end before the hook message, and how many of them TF-IDF already gives the right class. Batch-1 val with the tfidf baseline: impersonation 313/318, phishing 301/364, fake_payment 134/179, fake_middleman 64/164.

Each check is run twice: on the prefix as the classifier sees it (messages + [EVENT] lines), and on the message lines only. The second one is the test for the wording; the events are a separate, known shortcut (reported through the chat-only vs chat + events ablation).

**Summary: % of pre-hook scam prefixes given the right class**

| | B · messages + events · batch3 | B · messages only · batch3 |
|---|---|---|
| fake_middleman | 19.8 | 9.9 |
| fake_payment | 46.6 | 46.6 |
| phishing | 54.9 | 54.4 |
| impersonation | 81.9 | 79.2 |
| all scams | 51.9 | 48.9 |

### (B) 5-fold cross-validation inside the run (any habit of this run)

**batch3, messages + events** (chat accuracy on the last prefix: 98.9%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 1154 | 228 | 19.8 | 765 |
| fake_payment | 1362 | 635 | 46.6 | 539 |
| phishing | 1536 | 844 | 54.9 | 580 |
| impersonation | 1315 | 1077 | 81.9 | 142 |
| all scams | 5367 | 2784 | 51.9 | 2026 |

**batch3, messages only** (chat accuracy on the last prefix: 98.6%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 1154 | 114 | 9.9 | 853 |
| fake_payment | 1362 | 635 | 46.6 | 589 |
| phishing | 1536 | 836 | 54.4 | 633 |
| impersonation | 1315 | 1042 | 79.2 | 177 |
| all scams | 5367 | 2627 | 48.9 | 2252 |

