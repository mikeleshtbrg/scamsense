# Old vs new generator on the real dev set (DD.12.2026)

Question: do ~500 chats from the new generator (prompt v9, length bands 1-5 / 6-20 / 21-35, hook from message 1)
warn about more real scams than the same number of batch-1 chats (prompt v8), without more false alarms?

Setup: both sides filtered the same way (filters 1-3, near-duplicates, LLM judge), matched per split and class
(matched_sizes.md), neutral link placeholder in all prefixes. Trained on train only; evaluated on the 21 real scams
and 18 other-LLM legit chats. DeBERTa: 3 epochs, seeds 42/43/44.

Rule (set before looking): ...

Results: gate_table.md. Generation check: ../gate_v9/generation_check.md

Decision: regenerate everything with the new generator / keep batch 1 + the generator fix.
Why: ...
Caveat: 21 real chats; a difference of 1-2 chats is within noise.