# Human reference on the final set

Descriptive, added after the final run. No model was run and no label or prediction was changed.
Script: `src/evaluation/post_final_v4.py`.
Source of the first labels: `data/samples/real_test/final_test_v1_adjudication.csv`. A chat that is not in this file had the same label from both of us.

| who | scams with the final label | legit chats called a scam | different from the final label |
|---|---|---|---|
| annotator A, alone | 12 of 15 | 0 of 6 | final_08 (legit), final_10 (fake_middleman), final_18 (impersonation) |
| annotator B, alone | 12 of 15 | 0 of 6 | final_10 (fake_middleman), final_13 (legit), final_19 (legit) |
| DeBERTa, last message | 5.3 of 15 | 3.3 of 6 | mean of 3 seeds |

The human numbers are optimistic: the same two people settled the final labels, and one of them had transcribed the chats. People read the whole chat, so the fair comparison is DeBERTa at the last message.

**Scams where both of us gave the final label from the start:** 10 (final_01, final_03, final_04, final_06, final_12, final_15, final_16, final_17, final_20, final_21). DeBERTa has the right type at the last message in 2.7 of them.

**Hook:** both of us called 12 chats a scam, and in 3 of them we marked the same message.
