# EDA on dataset v1.0: headline numbers per generator

Written by section 23 of `notebooks/01_data_exploration.ipynb` (one column per `SUBSET` run). `v8` = batch1, `v9_30-60-10` = gate_v9, `v9_45-40-15` = batch2 + batch3, `v9` = all three v9 batches, `all` = v1.0. Real side: `data/samples/real_test/real_test_v2.jsonl` (21 real, 18 synthetic_other).

| measure | batch 1 (03.12) | v8 | v9_30-60-10 | v9_45-40-15 | v9 | all |
|---|---|---|---|---|---|---|
| chats in the pool | 1581 | 1581 | 396 | 3104 | 3500 | 5081 |
| legit share % | 42.4 | 42.4 | 39.1 | 41 | 40.8 | 41.3 |
| messages 1-5 % | 0 | 0 | 29.8 | 47.7 | 45.7 | 31.5 |
| messages 6-20 % |  | 98.8 | 61.9 | 40.1 | 42.6 | 60.1 |
| messages 21+ % |  | 1.2 | 8.3 | 12.2 | 11.8 | 8.5 |
| chats > 512 tokens % | 8.9 | 8.9 | 9.6 | 12.5 | 12.1 | 11.1 |
| scam chats losing the hook in the last prefix | 12 | 12 | 6 | 67 | 73 | 85 |
| pre-hook share of scam prefixes % | 54 | 54.4 | 48.9 | 45.8 | 46.2 | 49.2 |
| distinct-2 (mean over classes) |  | 0.312 | 0.538 | 0.298 | 0.285 | 0.237 |
| SBERT dedup removed % | 2.9 | 2.9 | 0 | 0.9 | 0.8 | 1.5 |
| real: SBERT cosine to nearest synthetic (median) | 0.51 | 0.51 | 0.5 | 0.53 | 0.54 | 0.54 |
| real: 10-NN synthetic label right % | 76 | 76.2 | 71.4 | 71.4 | 76.2 | 76.2 |
| top-10 TF-IDF terms that are leak suspects (of 50) | 38 | 38 | 31 | 27 | 27 | 29 |
| phrase 'hold it while i' % of fake_middleman | 64 | 64 | 5 | 8 | 7 | 25 |
| phrase 'add <user_2> and send' % of fake_middleman | 60 | 60 | 5 | 5 | 5 | 22 |
| phrase 'i don't see anything' % of fake_payment | 39 | 39 | 5 | 5 | 5 | 15 |
| phrase 'open this and sign in' % of phishing | 34 | 34 | 0 | 0 | 0 | 10 |
| phrase 'added you' % of phishing |  | 30 | 0 | 0 | 0 | 9 |
| phrase 'saw your' % of phishing | 49 | 49 | 3 | 3 | 3 | 17 |
| phrase 'new acc' % of impersonation | 26 | 26 | 2 | 6 | 6 | 12 |
| phrase 'this is' % of impersonation |  | 38 | 26 | 20 | 20 | 26 |
| phrase 'thanks for' % of legit | 50 | 50 | 6 | 10 | 9 | 22 |
| phishing opener 'added you ... saw' % | 36 | 36 | 0 | 0 | 0 | 11 |
| impersonation opener 'this is ... support' % | 27 | 27 | 12 | 8 | 9 | 15 |
| impersonation opener 'new acc' % | 26 | 26 | 4 | 4 | 4 | 11 |
| largest opener family, max over classes % |  | 73 | 25 | 20 | 20 | 37 |
| copies >= 6 words from its few-shots % | 53.9 | 53.9 | 4 | 5.1 | 5 | 20.2 |
| copies >= 4 words from its few-shots % | 94.8 | 94.8 | 49.7 | 49.7 | 49.7 | 63.7 |
| no trade offer -> legit % | 11.9 | 11.9 | 11 | 12.2 | 12.1 | 12 |
| events-only macro-F1 | 0.61 | 0.61 | 0.57 | 0.59 | 0.6 | 0.6 |
| <USER_2> chats that are fake_middleman % | 55.6 | 55.6 | 63.4 | 62.8 | 62.9 | 60.4 |
