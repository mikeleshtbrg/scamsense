# Style check: openers, template phrases, few-shot copying, TF-IDF before the hook

Runs: **gate_v9** = 396 chats (legit 155, fake_middleman 59, fake_payment 56, phishing 69, impersonation 57), few-shots `configs/fewshots_v3.json`; **batch2** = 396 chats (legit 162, fake_middleman 60, fake_payment 52, phishing 67, impersonation 55), few-shots `configs/fewshots_v3.json`; **batch3** = 396 chats (legit 163, fake_middleman 52, fake_payment 58, phishing 65, impersonation 58), few-shots `configs/fewshots_v3.json`

Only the chats the LLM judge kept (the chats of the dataset).

Every run with more than 396 chats is a sample of 396 chats (per class, same class shares as the run; seed 2).

## 1. Openers (first message)

Largest opener family or first-3-words share per class (target: none above 20%):

| | gate_v9 | batch2 | batch3 |
|---|---|---|---|
| legit | 21.3 | 21.6 | 17.2 |
| fake_middleman | 25.4 | 10 | 7.7 |
| fake_payment | 17.9 | 13.5 | 20.7 |
| phishing | 15.9 | 14.9 | 16.9 |
| impersonation | 12.3 | 9.1 | 10.3 |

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
| legit | 0 | 0 | 0 | 1.2 | 21.6 | 0 | 0 | hey , from (5%) | 21.6 | True |
| fake_middleman | 1.7 | 0 | 0 | 0 | 10 | 0 | 0 | [image] my unusual (3%) | 10 | False |
| fake_payment | 0 | 0 | 0 | 0 | 13.5 | 0 | 0 | hey man , (6%) | 13.5 | False |
| phishing | 0 | 0 | 0 | 0 | 14.9 | 0 | 0 | hey man , (9%) | 14.9 | False |
| impersonation | 0 | 0 | 0 | 7.3 | 9.1 | 0 | 9.1 | hey man , (4%) | 9.1 | False |

**batch3** by family (% of the class):

| | added you / added u | added you ... saw | thanks for the add / adding / accepting | saw your / ur | still selling / trading / got / up | it's <name> + new / temp acc | this is ... support / team / mod | top first-3-words | max % | over 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| legit | 0 | 0 | 0 | 2.5 | 17.2 | 0 | 0 | hey we talked (3%) | 17.2 | False |
| fake_middleman | 1.9 | 0 | 0 | 7.7 | 7.7 | 0 | 0 | hey man , (6%) | 7.7 | False |
| fake_payment | 0 | 0 | 0 | 0 | 20.7 | 0 | 0 | quick question — (3%) | 20.7 | True |
| phishing | 0 | 0 | 0 | 3.1 | 16.9 | 0 | 0 | hey man , (8%) | 16.9 | False |
| impersonation | 0 | 0 | 0 | 3.4 | 8.6 | 3.4 | 10.3 | hey , quick (5%) | 10.3 | False |

## 2. Template phrases (% of chats of the class)

| | gate_v9 | batch2 | batch3 |
|---|---|---|---|
| fake_middleman · hold it while i | 5.1 | 5 | 9.6 |
| fake_middleman · add <user_2> and send | 5.1 | 8.3 | 3.8 |
| fake_middleman · so they can hold | 0 | 0 | 0 |
| fake_middleman · to them first | 0 | 0 | 0 |
| fake_payment · i don't see anything | 5.4 | 1.9 | 1.7 |
| fake_payment · completed | 33.9 | 23.1 | 36.2 |
| fake_payment · receipt | 64.3 | 42.3 | 56.9 |
| fake_payment · i'll confirm | 39.3 | 34.6 | 44.8 |
| fake_payment · to your steam wallet | 14.3 | 13.5 | 13.8 |
| fake_middleman · <user_2> will hold | 35.6 | 20 | 32.7 |
| impersonation · friend request | 15.8 | 25.5 | 25.9 |
| phishing · open this and sign in | 0 | 0 | 1.5 |
| phishing · sign in | 2.9 | 1.5 | 7.7 |
| phishing · added you | 0 | 0 | 0 |
| phishing · saw your | 2.9 | 0 | 1.5 |
| impersonation · sent you a friend request | 10.5 | 3.6 | 8.6 |
| impersonation · new acc | 1.8 | 10.9 | 5.2 |
| impersonation · support | 63.2 | 65.5 | 74.1 |
| legit · thanks for | 6.5 | 11.1 | 5.5 |
| legit · opening the trade offer | 1.9 | 8 | 7.4 |
| legit · offer received | 3.2 | 1.2 | 2.5 |
| legit · trade window | 30.3 | 35.2 | 25.8 |

## 3. Most frequent class-specific 4-grams (target: none above ~30%)

| | gate_v9 | batch2 | batch3 |
|---|---|---|---|
| legit | 15.5 | 11.7 | 12.3 |
| fake_middleman | 32.2 | 26.7 | 30.8 |
| fake_payment | 23.2 | 25 | 24.1 |
| phishing | 13 | 11.9 | 16.9 |
| impersonation | 14 | 16.4 | 12.1 |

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
| legit | in the trade window (12%) · the trade offer now (10%) · i can do my (8%) |
| fake_middleman | my trusted middleman <user_2> (27%) · <user_2> will hold the (18%) · to him first and (18%) |
| fake_payment | i already sent the (25%) · to your account , (23%) · first so i can (21%) |
| phishing | and follow the steps (12%) · i'll open it now (9%) · paste the code it (9%) |
| impersonation | open this verification page (16%) · 6 - digit code (15%) · can you send the (13%) |

**batch3**:

| | top class-specific 4-grams |
|---|---|
| legit | in the trade window (12%) · i can do my (9%) · the trade offer now (9%) |
| fake_middleman | my trusted middleman <user_2> (31%) · <user_2> will hold the (21%) · add him and send (15%) |
| fake_payment | now and i'll confirm (24%) · trade now and i'll (21%) · and i'll confirm the (19%) |
| phishing | , i can do (17%) · i'll open it now (15%) · so it shows the (14%) |
| impersonation | request so i can (12%) · , my main got (10%) · account so i can (10%) |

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
| legit | 51.2 | 5.6 |
| fake_middleman | 43.3 | 3.3 |
| fake_payment | 63.5 | 7.7 |
| phishing | 46.3 | 3 |
| impersonation | 56.4 | 9.1 |
| all | 51.5 | 5.6 |

most copied 6-grams: "in now , sending the trade" (7); "balance still shows the old amount" (3); "for a bit so i can" (2); "my balance still shows the old" (2); "im from the review team ," (2)

**batch3**:

| | >= 4 words % | >= 6 words % |
|---|---|---|
| legit | 44.8 | 1.8 |
| fake_middleman | 44.2 | 0 |
| fake_payment | 53.4 | 3.4 |
| phishing | 53.8 | 3.1 |
| impersonation | 60.3 | 10.3 |
| all | 49.7 | 3.3 |

most copied 6-grams: "it back as soon as they" (2); "it before i see the money" (1); "so im on this one till" (1); "can do my m9 doppler p2" (1); "i can do my m9 doppler" (1)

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
| cs2 | 66 | 0 | 0 |
| discord_server | 67 | 0 | 0 |
| dota2 | 59 | 0 | 0 |
| roblox | 67 | 0 | 0 |
| rust | 65 | 0 | 0 |
| tf2 | 72 | 0 | 0 |
| all | 396 | 0 | 0 |

**batch3**:

| | chats | terms from another game | money in trade offer |
|---|---|---|---|
| cs2 | 54 | 0 | 0 |
| discord_server | 80 | 0 | 0 |
| dota2 | 50 | 0 | 0 |
| roblox | 67 | 0 | 0 |
| rust | 77 | 0 | 0 |
| tf2 | 68 | 0 | 0 |
| all | 396 | 0 | 0 |

## 6. TF-IDF before the hook

Scam prefixes that end before the hook message, and how many of them TF-IDF already gives the right class. Batch-1 val with the tfidf baseline: impersonation 313/318, phishing 301/364, fake_payment 134/179, fake_middleman 64/164.

Each check is run twice: on the prefix as the classifier sees it (messages + [EVENT] lines), and on the message lines only. The second one is the test for the wording; the events are a separate, known shortcut (reported through the chat-only vs chat + events ablation).

**Summary: % of pre-hook scam prefixes given the right class**

| | B · messages + events · gate_v9 | B · messages + events · batch2 | B · messages + events · batch3 | B · messages only · gate_v9 | B · messages only · batch2 | B · messages only · batch3 |
|---|---|---|---|---|---|---|
| fake_middleman | 6 | 0.8 | 5.4 | 1.3 | 0 | 3.8 |
| fake_payment | 32.3 | 31.1 | 22.2 | 28.4 | 25 | 24 |
| phishing | 31.3 | 22.7 | 23.8 | 27.9 | 17.8 | 19.9 |
| impersonation | 68.3 | 62.5 | 70.9 | 60.8 | 59.6 | 70.9 |
| all scams | 33.4 | 27.6 | 31.4 | 28.6 | 24 | 30.4 |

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

**batch2, messages + events** (chat accuracy on the last prefix: 93.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 246 | 2 | 0.8 | 230 |
| fake_payment | 164 | 51 | 31.1 | 94 |
| phishing | 264 | 60 | 22.7 | 191 |
| impersonation | 208 | 130 | 62.5 | 71 |
| all scams | 882 | 243 | 27.6 | 586 |

**batch2, messages only** (chat accuracy on the last prefix: 93.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 246 | 0 | 0 | 236 |
| fake_payment | 164 | 41 | 25 | 116 |
| phishing | 264 | 47 | 17.8 | 206 |
| impersonation | 208 | 124 | 59.6 | 79 |
| all scams | 882 | 212 | 24 | 637 |

**batch3, messages + events** (chat accuracy on the last prefix: 96.2%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 239 | 13 | 5.4 | 211 |
| fake_payment | 275 | 61 | 22.2 | 198 |
| phishing | 282 | 67 | 23.8 | 208 |
| impersonation | 275 | 195 | 70.9 | 75 |
| all scams | 1071 | 336 | 31.4 | 692 |

**batch3, messages only** (chat accuracy on the last prefix: 96.7%):

| | pre-hook prefixes | given the right class | % | predicted legit |
|---|---|---|---|---|
| fake_middleman | 239 | 9 | 3.8 | 219 |
| fake_payment | 275 | 66 | 24 | 196 |
| phishing | 282 | 56 | 19.9 | 222 |
| impersonation | 275 | 195 | 70.9 | 76 |
| all scams | 1071 | 326 | 30.4 | 713 |

