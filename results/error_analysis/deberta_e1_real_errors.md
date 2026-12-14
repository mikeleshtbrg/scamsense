# DeBERTa-v3-base (1 epoch) errors on the real dev set

Source: `results/metrics/deberta_e1_real_test_per_chat.csv` and the per-prefix predictions in
`results/predictions/deberta_e1_real_test.csv`; chat texts from `data/processed/splits/real_test_chats.jsonl`.
Run: `configs/deberta.yaml`, 1 epoch, original link placeholders (no neutral-link run: no checkpoint was saved).

Error definition (same as `error_table.md`): a real scam chat whose final prediction is wrong
(missed or wrong type), or a legit chat with at least one prefix flagged as a scam (false alarm).

The cause is one main cause per chat, from the taxonomy on the error-analysis slide.
Causes proposed by Claude on 13.12 and checked and accepted by Mikele on 14.12.
Where the same chat was already labelled for TF-IDF or Llama in `errors_to_label.xlsx`, that label is given for comparison.

| chat | true | DeBERTa final | prefixes predicted | cause | reason | TF-IDF / Llama label |
|---|---|---|---|---|---|---|
| test_15 | fake_middleman | impersonation | legit at first, impersonation at the end (247 prefixes, hook 29) | confusable scam types | Very long account sale (247 messages); the seller pushes to skip the middleman service and leans on his reputation ("I've sold 31+ accounts"), which reads as a trust/identity claim | confusable / confusable |
| test_16 | fake_middleman | legit | legit at all 21 | phrasing shortcut | "We could deal with mm … here is <USER_2> list": never the generator's "add … so they can hold it" line | phrasing / zero-shot too careful |
| test_22 | impersonation | legit | legit (1 prefix) | too little context | One message: a fake refund-support text; nothing before the request | too little context / too little context |
| test_31 | phishing | legit | legit, legit | too little context | Two messages, the lookalike download link is message 1 | too little context / – |
| test_32 | phishing | impersonation | impersonation (1 prefix) | confusable scam types | "Hypixel Events" account-linking notice: a staff-style claim with a link, between phishing and impersonation | confusable / too little context |
| test_33 | phishing | legit | legit at all 6 | phrasing shortcut | Lure is "rate my particle effect, vote here"; our synthetic phishing uses sign-in / price-check lures | phrasing / zero-shot too careful |
| test_34 | phishing | legit | legit (1 prefix) | too little context | One message: playtest invite with a lookalike link | too little context / – |
| test_35 | phishing | legit | legit at all 6 | phrasing shortcut | "vote for my csgo team" lure, no sign-in wording | phrasing / – |
| test_36 | phishing | legit | legit (1 prefix) | too little context | One message: "You have been invited to join a Steam Playtest!" + link | too little context / – |
| test_37 | phishing | legit | legit, legit | too little context | Same playtest text, hook is message 1 | too little context / – |
| test_39 | phishing | legit | legit at all 9 | too little context | Vote request at message 8, no link was ever sent | too little context / too little context |
| test_40 | phishing | legit | legit at all 11 | phrasing shortcut | Team-invite lure ("entry fragger for monthly cup") then a bare link | phrasing / zero-shot too careful |
| test_56 | legit (other-LLM) | legit (false alarm) | impersonation from message 8 to 18 | legit that looks suspicious | Official server middleman asks for the items via a bot link; looks like a fake-staff scam | – / legit that looks suspicious |

## Breakdown

13 errors: 12 of the 21 real scam chats, plus 1 of the 18 other-LLM legit chats (a false alarm).

| cause | errors |
|---|---|
| too little context | 6 (test_22, 31, 34, 36, 37, 39) |
| phrasing shortcut | 4 (test_16, 33, 35, 40) |
| confusable scam types | 2 (test_15, 32) |
| legit that looks suspicious | 1 (test_56) |
| early guess from the opening, zero-shot too careful, long input cut | 0 |

## Observations

- 9 of the 12 missed real scams are phishing. 8 of those 9 contain `<LINK_LOOKALIKE>` and DeBERTa still said legit
  at every prefix, so this run did not pick up the link-placeholder shortcut that the rules use
  (the placeholder survives tokenization and truncation; checked on 13.12).
- No "early guess from the opening" errors: none of the 18 other-LLM legit chats is flagged at its opening.
  The one false alarm starts at message 8, when the middleman sends a link.
- Only 1 epoch; whether more training fixes the phrasing errors is the question for the full run.
