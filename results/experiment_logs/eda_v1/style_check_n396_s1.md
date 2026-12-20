# Style check: openers, template phrases, few-shot copying, TF-IDF before the hook

Runs: **gate_v9** = 396 chats (legit 155, fake_middleman 59, fake_payment 56, phishing 69, impersonation 57), few-shots `configs/fewshots_v3.json`; **batch2** = 396 chats (legit 162, fake_middleman 60, fake_payment 52, phishing 67, impersonation 55), few-shots `configs/fewshots_v3.json`; **batch3** = 396 chats (legit 163, fake_middleman 52, fake_payment 58, phishing 65, impersonation 58), few-shots `configs/fewshots_v3.json`

Only the chats the LLM judge kept (the chats of the dataset).

Every run with more than 396 chats is a sample of 396 chats (per class, same class shares as the run; seed 1).

## 1. Openers (first message)

Largest opener family or first-3-words share per class (target: none above 20%):

| | gate_v9 | batch2 | batch3 |
|---|---|---|---|
| legit | 21.3 | 24.1 | 21.5 |
| fake_middleman | 25.4 | 11.7 | 9.6 |
| fake_payment | 17.9 | 23.1 | 20.7 |
| phishing | 15.9 | 17.9 | 9.2 |
| impersonation | 12.3 | 12.7 | 8.6 |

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
| legit | 0 | 0 | 0 | 3.1 | 24.1 | 0 | 0 | hey , from (4%) | 24.1 | True |
| fake_middleman | 0 | 0 | 0 | 0 | 11.7 | 0 | 0 | [image] my unusual (3%) | 11.7 | False |
| fake_payment | 0 | 0 | 0 | 1.9 | 23.1 | 0 | 0 | hey man , (6%) | 23.1 | True |
| phishing | 0 | 0 | 0 | 0 | 17.9 | 0 | 0 | hey hey , (9%) | 17.9 | False |
| impersonation | 0 | 0 | 0 | 5.5 | 9.1 | 3.6 | 12.7 | hey man , (7%) | 12.7 | False |

**batch3** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0 | 0 | 0 | 4.9 | 21.5 | 0 | 0 | hey , you (4%) | 21.5 | True |
| fake_middleman | 1.9 | 0 | 0 | 1.9 | 9.6 | 0 | 0 | hey quick — (6%) | 9.6 | False |
| fake_payment | 1.7 | 0 | 0 | 0 | 20.7 | 1.7 | 0 | hey , i (7%) | 20.7 | True |
| phishing | 0 | 0 | 0 | 4.6 | 9.2 | 0 | 0 | hey we were (5%) | 9.2 | False |
| impersonation | 0 | 0 | 0 | 5.2 | 8.6 | 1.7 | 3.4 | hey , we (5%) | 8.6 | False |

## 2. Template phrases (% of chats of the class)

| | gate_v9 | batch2 | batch3 |
|---|---|---|---|
| fake_middleman · hold it while i | 5.1 | 6.7 | 9.6 |
| fake_middleman · add <user_2> and send | 5.1 | 11.7 | 1.9 |
| fake_middleman · so they can hold | 0 | 0 | 0 |
| fake_middleman · to them first | 0 | 0 | 0 |
| fake_payment · i don't see anything | 5.4 | 5.8 | 3.4 |
| fake_payment · completed | 33.9 | 15.4 | 22.4 |
| fake_payment · receipt | 64.3 | 48.1 | 56.9 |
| fake_payment · i'll confirm | 39.3 | 40.4 | 43.1 |
| fake_payment · to your steam wallet | 14.3 | 11.5 | 20.7 |
| fake_middleman · <user_2> will hold | 35.6 | 31.7 | 26.9 |
| impersonation · friend request | 15.8 | 21.8 | 20.7 |
| phishing · open this and sign in | 0 | 0 | 0 |
| phishing · sign in | 2.9 | 4.5 | 6.2 |
| phishing · added you | 0 | 0 | 3.1 |
| phishing · saw your | 2.9 | 0 | 3.1 |
| impersonation · sent you a friend request | 10.5 | 3.6 | 10.3 |
| impersonation · new acc | 1.8 | 10.9 | 6.9 |
| impersonation · support | 63.2 | 76.4 | 69 |
| legit · thanks for | 6.5 | 8.6 | 8 |
| legit · opening the trade offer | 1.9 | 4.3 | 9.8 |
| legit · offer received | 3.2 | 1.9 | 1.8 |
| legit · trade window | 30.3 | 31.5 | 35 |

## 3. Most frequent class-specific 4-grams (target: none above ~30%)

| | gate_v9 | batch2 | batch3 |
|---|---|---|---|
| legit | 15.5 | 17.3 | 17.8 |
| fake_middleman | 32.2 | 31.7 | 26.9 |
| fake_payment | 23.2 | 23.1 | 20.7 |
| phishing | 13 | 11.9 | 10.8 |
| impersonation | 14 | 14.5 | 19 |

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
| legit | in the trade window (17%) · could this be a (10%) · this be a scam (10%) |
| fake_middleman | my trusted middleman <user_2> (32%) · <user_2> will hold the (27%) · to him first and (22%) |
| fake_payment | i already sent the (23%) · [image] screenshot of a (17%) · and i'll confirm the (17%) |
| phishing | does it need my (12%) · what site is that (10%) · and i'll send the (9%) |
| impersonation | , can you send (15%) · can you send the (15%) · can you send your (15%) |

**batch3**:

| | top class-specific 4-grams |
|---|---|
| legit | in the trade window (18%) · official middleman from the (11%) · use the official middleman (10%) |
| fake_middleman | my trusted middleman <user_2> (27%) · <user_2> will hold the (23%) · send it to him (13%) |
| fake_payment | to your steam wallet (21%) · before i see the (19%) · now so i can (19%) |
| phishing | so i can send (11%) · , use this quick (8%) · does it ask for (8%) |
| impersonation | can you send the (19%) · paste the 6 - (17%) · the 6 - digit (17%) |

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

most copied 6-grams: "accept my request so i can" (3); ", accept my request so i" (3); "before i see the money ?" (2); "in now , sending the trade" (1); "it before i see the money" (1)

**batch2**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 47.5 | 5.6 |
| fake_middleman | 40 | 5 |
| fake_payment | 71.2 | 5.8 |
| phishing | 53.7 | 6 |
| impersonation | 52.7 | 7.3 |
| all | 51.3 | 5.8 |

most copied 6-grams: "in now , sending the trade" (5); "was hoping for a bit more" (3); "i was hoping for a bit" (3); "hoping for a bit more ," (2); "done , got a code and" (1)

**batch3**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 47.2 | 3.7 |
| fake_middleman | 46.2 | 1.9 |
| fake_payment | 63.8 | 10.3 |
| phishing | 47.7 | 6.2 |
| impersonation | 60.3 | 13.8 |
| all | 51.5 | 6.3 |

most copied 6-grams: "balance still shows the old amount" (3); "my balance still shows the old" (3); "still shows the old amount ," (2); "it back as soon as they" (2); "so i can show support the" (1)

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
| cs2 | 62 | 0 | 0 |
| discord_server | 74 | 0 | 0 |
| dota2 | 69 | 0 | 0 |
| roblox | 64 | 0 | 0 |
| rust | 57 | 0 | 0 |
| tf2 | 70 | 0 | 0 |
| all | 396 | 0 | 0 |

**batch3**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 62 | 0 | 0 |
| discord_server | 68 | 0 | 0 |
| dota2 | 55 | 0 | 0 |
| roblox | 68 | 0 | 0 |
| rust | 66 | 0 | 0 |
| tf2 | 77 | 0 | 0 |
| all | 396 | 0 | 0 |

## 6. TF-IDF before the hook

Scam prefixes that end before the hook message, and how many of them TF-IDF already gives the right class. Batch-1 val with the tfidf baseline: impersonation 313/318, phishing 301/364, fake_payment 134/179, fake_middleman 64/164.

Each check is run twice: on the prefix as the classifier sees it (messages + [EVENT] lines), and on the message lines only. The second one is the test for the wording; the events are a separate, known shortcut (reported through the chat-only vs chat + events ablation).

**Summary: % of pre-hook scam prefixes given the right class**

| | B · messages + events · gate_v9 | B · messages + events · batch2 | B · messages + events · batch3 | B · messages only · gate_v9 | B · messages only · batch2 | B · messages only · batch3 |
|---|---|---|---|---|---|---|
| fake_middleman | 6 | 0 | 1.1 | 1.3 | 0 | 0.5 |
| fake_payment | 32.3 | 25.3 | 14.7 | 28.4 | 20.5 | 12.8 |
| phishing | 31.3 | 11.8 | 12.6 | 27.9 | 8.2 | 8.7 |
| impersonation | 68.3 | 59.4 | 63.8 | 60.8 | 51.2 | 53.5 |
| all scams | 33.4 | 22.2 | 25.3 | 28.6 | 18.3 | 20.7 |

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

**batch2, messages + events** (chat accuracy on the last prefix: 95.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 207 | 0 | 0 | 193 |
| fake_payment | 190 | 48 | 25.3 | 132 |
| phishing | 220 | 26 | 11.8 | 186 |
| impersonation | 170 | 101 | 59.4 | 64 |
| all scams | 787 | 175 | 22.2 | 575 |

**batch2, messages only** (chat accuracy on the last prefix: 94.9%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 207 | 0 | 0 | 194 |
| fake_payment | 190 | 39 | 20.5 | 148 |
| phishing | 220 | 18 | 8.2 | 198 |
| impersonation | 170 | 87 | 51.2 | 82 |
| all scams | 787 | 144 | 18.3 | 622 |

**batch3, messages + events** (chat accuracy on the last prefix: 94.2%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 186 | 2 | 1.1 | 177 |
| fake_payment | 218 | 32 | 14.7 | 171 |
| phishing | 254 | 32 | 12.6 | 209 |
| impersonation | 260 | 166 | 63.8 | 86 |
| all scams | 918 | 232 | 25.3 | 643 |

**batch3, messages only** (chat accuracy on the last prefix: 93.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 186 | 1 | 0.5 | 176 |
| fake_payment | 218 | 28 | 12.8 | 182 |
| phishing | 254 | 22 | 8.7 | 226 |
| impersonation | 260 | 139 | 53.5 | 119 |
| all scams | 918 | 190 | 20.7 | 703 |

