# Final run (23.12.2026)

Every model once on the final real test set (21 new real chats) and on the synthetic test split (860 chats).
The reading rule and two borderline labels were committed before the run (`final_run_rule.md`, commit b0b1da4).
All tables: `final_results.md`. Per chat: `results/metrics/final_<run>_final_test_per_chat.csv`.

## How it was run

- Rules, TF-IDF, SBERT, DeBERTa (3 seeds) and Qwen: `notebooks/14_final_run.ipynb` on Kaggle, one T4. Each model first
  passed the dev check: DeBERTa and Qwen gave 0 of 782 different predictions, TF-IDF 10, SBERT 18 (11 instead of 12
  dev scams with the right type). Log: `kaggle_logs/final_run_log.txt`.
- Llama zero-shot and few-shot: OpenRouter, DeepInfra, fp8, no unreadable answer, $1.27 for both.
- No run crashed and no run was repeated. The files are marked `"frozen": true` and hold the hash of their input.

## Result: the chosen model does not hold up on the new real chats

| | dev set | final set |
|---|---|---|
| Real scams with the right type (DeBERTa, mean of 3 seeds) | 14.3 of 21 | **5.3 ± 1.2 of 15** |
| Real scams with any warning at the last message | 17.0 of 21 | 11.7 ± 2.5 of 15 |
| Legit chats with a false alarm at any message | 3.7 of 18 (written by other LLMs) | **5.7 ± 0.6 of 6 (real)** |
| Legit chats still flagged at the last message | 2.3 of 18 | 3.3 ± 0.6 of 6 |

- **The warning says little on these chats.** At the last message DeBERTa warns on 78% of the scams and on 56% of the
  legit chats. It flags 58% of all legit prefixes.
- **When it warns, the type is often wrong.** Of the 11 fake_middleman chats it calls 5.7 impersonation, 2.7
  fake_middleman and 2.7 legit. In many of them the "middleman" is introduced as Steam or Valve staff, which is close to
  our impersonation class. This is a likely reason, not a tested one.
- **It warns late.** Where the type is right, the warning becomes stable 25 messages after the hook (median).
- **No model solves this set.** Few-shot Llama finds the most scams (9 of 15 with the right type, 14 with any warning)
  and flags all 6 legit chats. Zero-shot Llama ends with no wrong legit chat and finds only 3 scams. Qwen warns on 13
  scams, with the right type in 2.
- **By the rule, DeBERTa stays the chosen model** and few-shot Llama is reported as better at the scam type here (9
  against 5.3 of 15), with more false alarms.
- **Synthetic test: 0.996 ± 0.002**, the same as on val (0.996). The gap is between synthetic and real chats, not
  between val and test.

## Why the final set is harder (what we can and cannot say)

- **Length.** The final chats have 34-225 messages. 91.7% of the training chats have 20 or fewer. A long chat has more
  messages at which a false alarm can start, and 1,160 of the 1,891 prefixes lost their oldest lines to the 512-token limit.
- **Type.** 11 of the 15 scams are fake_middleman. The dev set has 2 of them, and the chosen model missed both, so the
  weak spot was visible before and could not be measured. Phishing, its best real type on dev, is not in this set.
- Length, type and source change together, so this set cannot tell which one causes the drop.
- 21 chats: one scam is 7 points and one legit chat is 17 points. The size of the drop is uncertain, its direction is
  not: it is the same in all 3 seeds.

Nothing is retrained or changed after this run.

## Robustness on the final set (descriptive)

DeBERTa, scams with the right type of 15: original 5.3, typos in 10% of the words 4.7, typos in 20% 3.7, slang 5.3,
without the word "scam" 5.3. False alarms stay at 5.0-5.7 of 6. Llama was not run on these variants.
