# Prompt v9: varied openers and phrases (pilot, before / after)

## Why (06.12.2026)

The batch-1 analysis (`notebooks/01_data_exploration.ipynb`, parts 1-3) showed that the generator's style, not the scam, gives the label away:

- TF-IDF + logistic regression reaches chat macro-F1 0.997 on val but 0.286 on the real chats, and already gives the right class to most scam prefixes **before the hook** (val: impersonation 313/318, phishing 301/364, fake_payment 134/179, fake_middleman 64/164).
- Openers repeat per class: phishing "added you ... saw your ..." 36% ("saw your" 69%), impersonation "this is ... support / team" 27% and "it's <name> ... new acc" 26%; legit / fake_middleman / fake_payment open with "you still selling / trading ..." in 68-73%.
- Template phrases in the middle of the chat: "hold it while i" 64% and "add <user_2> and send" 60% of fake_middleman, "i don't see anything" 39% of fake_payment, "open this and sign in" 34% of phishing (0 of 9 real phishing chats say "sign in"), "sent you a friend request" 25% of impersonation.
- 54% of the chats copy six or more words in a row from a few-shot example; one legit example has money inside the trade offer ("+ $120 paypal", copied into 7% of legit).
- The judge drops more rust / dota2 / tf2 chats: CS2 terms (float, sticker) and money inside a trade offer.

The team decided to change the generator before the next batches and to regenerate batch 1 after the midterm, so the final dataset is uniform.

## What changed

| file | change |
|---|---|
| `configs/attribute_space.yaml`, `src/data/sample_configs.py` | new attribute `opener` (6 opening styles), the same spread in every class, own random stream; only the new field changed in `configs/sampled/configs_seed42_n6000.jsonl` (SHA256 starts `752f94cd`, was `88a0779b`) |
| `configs/prompts/generation_prompt.md` (v9; v8 kept as `generation_prompt_v8.md`) | line "How the chat starts" from `opener`; rule 12 forbids the repeated openers; rule 13 forbids the template phrases; rule 10 no five words in a row from the examples; stricter per-game items (CS2-only terms, no "+ $X" in a trade offer); phishing no longer needs to say "sign in" |
| `configs/fewshots_v3.json` | the 10 examples of v2 rewritten by hand: same hook, events and length, every one opens differently, no repeated opener or template phrase, the legit trade has items only |
| `src/evaluation/style_check.py` | the measures below for any run (reproduces the batch-1 numbers of the notebook) |
| `<USER_2>` | unchanged: not a presence leak (legit trades with an official middleman have it too) |

## Pilot: same 50 configs, prompt v8 (run 4 of 01.12) vs prompt v9

Command: `python -X utf8 -m src.data.generate --pilot --fewshots configs/fewshots_v3.json --expect-prompt v9 --expect-configs-sha 752f94cd`

- **v9 (kept)**: run_id `20261206T131931Z` · accepted 49/50 (s42_00286 failed 6 attempts in two runs: length, scam word) · first-attempt rejects 5/50 (2 extra JSON keys, 2 length, 1 scam word) · tokens in 140,287 / out 56,839, 1,160 out per accepted chat ≈ $0.15
- **v9 + longer forbidden list (tested, dropped)**: rule 12 also forbade any "still ...?" opener and "hi this is <role>", rule 13 also forbade "i'll confirm", "receipt", "to your steam wallet", "<USER_2> will hold", any "sent a friend request" line and "review team" / "reviewer", and few-shot s42_00736 was reworded. run_id `20261206T133535Z` · accepted 47/50 · first-attempt rejects 7/50 (4 bad output, 3 length) · tokens in 158,909 / out 80,675, 1,716 out per accepted chat (+48%)

Full numbers: `style_check_pilot.md` (v8 / v9a = kept / v9b = dropped; v9b few-shot copying is measured against the kept few-shot file); chats of the kept run: `pilot_v9_chats.md`.

| measure (target) | batch 1 pool | pilot v8 | **pilot v9 (kept)** | v9 + longer list (dropped) |
|---|---|---|---|---|
| largest opener per class, % (≤ 20) | legit 73 · fm 68 · fp 73 · phishing 69 · imp 27 | legit 50 · fm 80 · fp 50 · phishing 60 · imp 44 | legit 20 · fm 30 · fp 20 · phishing 20 · imp 22 | legit 20 · fm 40 · fp 11 · phishing 20 · imp 13 |
| largest class-specific 4-gram, % (≤ ~30) | legit 34 · fm 64 · fp 39 · phishing 36 · imp 26 | legit 50 · fm 60 · fp 50 · phishing 60 · imp 33 | legit 20 · fm 40 · fp 40 · phishing 20 · imp 33 | legit 30 · fm 30 · fp 56 · phishing 30 · imp 25 |
| chats copying ≥ 6 words from a few-shot, % (< ~20) | 53.9 | 55.1 | 4.1 | 4.3 |
| TF-IDF (A) trained on batch 1, pre-hook prefixes given the right class, messages only, % | val (with events): imp 98 · phishing 83 · fp 75 · fm 39 | imp 94 · phishing 95 · fp 81 · fm 55 · all 81 | imp 76 · phishing 66 · fp 36 · fm 6 · all 45 | imp 75 · phishing 38 · fp 48 · fm 13 · all 43 |
| TF-IDF (B) 5-fold CV inside the run, pre-hook right class, messages only, % | 83 (with events, all scams) | imp 100 · phishing 83 · fp 83 · fm 46 · all 78 | imp 52 · phishing 59 · fp 63 · fm 15 · all 47 | imp 53 · phishing 69 · fp 56 · fm 28 · all 51 |
| CS2 terms outside CS2 / money in a trade offer (code checks), chats | dropped by the judge | 0 / 2 | 1 (rust) / 0 | 0 / 1 |

## Result

- **Met**: copying from the few-shots 55% → 4%; the batch-1 template phrases are gone (fake_middleman hold line 50-70% → 0, phishing "sign in" 100% → 20%, "added you" 50% → 0); openers ≤ 20% in legit, fake_payment and phishing; TF-IDF gives the right class before the hook to 45-47% of scam prefixes instead of 78-81% (fake_middleman 6-15%); no money inside a trade offer.
- **Not met**: fake_middleman still opens with a "still ...?" question in 3 of 10 chats and impersonation with "this is ... support" in 2 of 9; fake_payment ("i'll confirm", "to your steam wallet", 40%) and fake_middleman (30-40%) still have a frequent 4-gram; before the hook TF-IDF still recognises phishing (59-66%) and impersonation (52-76%). For staff impersonation part of this is the scam itself: the false staff claim comes before the hook by design, and 40% of real impersonation chats say "support" too.
- **Longer forbidden list, tested and dropped**: banning the phrases that remained moved the repetition to new ones ("i already sent the" in 56% of fake_payment) and did not lower the TF-IDF numbers (43-51% vs 45-47%), while it cost 48% more output tokens and accepted 47 instead of 49 chats. Each class has 9-10 chats, so one chat is 10-11% and differences of this size are within noise.
- **Decision**: v9 as piloted first goes to the next batches; the remaining phrase and opener shares are re-measured on the first full v9 batch (about 300 chats per class), where they can be measured reliably.
