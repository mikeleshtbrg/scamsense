# Chat length and hook position: generator change (17.12.2026)

## Why

The interim review compared the real scam chats of the dev set (21) with the synthetic scam chats of batch 1 (`src/evaluation/plot_length_hook.py`, `results/figures/length_hook_real_vs_synthetic.png`):

| | real scams (21) | generator until now |
|---|---|---|
| hook at message 1 | 9 | never (`hook_min_msg: 3`) |
| chats of 1–5 messages | 7 | never (length 6–20) |
| chats of more than 20 messages | 4 | never |

Because every synthetic scam chat had at least two messages before the hook, and pre-hook scam prefixes are dropped from training, every training prefix of one or two messages was `legit`. A model can learn "short = legit", which fits the real phishing chats that open with the link and are missed.

## What changed

| file | change |
|---|---|
| `configs/attribute_space.yaml` | `length` is three bands with the same shares in every class: short 1–5 (30%), normal 6–20 (60%), long 21–35 (10%); `hook_min_msg` 3 → 1 |
| `src/data/sample_configs.py` | exact band counts per class (`length_column`), new config field `length_band`; `hook_ranges` gives a hook inside chats of one or two messages; the official middleman's friend request fits chats of one to three messages; the summary file counts bands and hooks at message 1 |
| `configs/generation.yaml` | `seed` 42 → 43: new file `configs/sampled/configs_seed43_n6000.jsonl` (SHA256 starts `bc2ecdf0`). `configs_seed42_n6000.jsonl` stays as it was: batch 1 was generated from it, and its filters and split read it |
| `src/data/generate.py` | when the hook is message 1, the prompt's hook line and opening line are replaced (the template's "messages 1 to {hook_msg-1}" and openers such as `warn_writes_first` do not fit a chat that opens with the request); the template file is unchanged (v9) |
| `src/data/trade_chat.py` | a chat of one message may have one speaker (three real scam chats are one message) |
| `src/data/split.py` | link placeholders become one neutral `<LINK>` in all prefixes (train and evaluation, synthetic and real); the typed placeholders stay in the chats files as an oracle; `--keep-link-types` for oracle runs |
| tests | bands, hook at message 1, short-chat hooks and events, one-message chats, neutral link, hook-1 prompt |

Unchanged: pre-hook scam prefixes are still dropped from training where `drop_pre_hook_scam_from_train: true` (`configs/deberta.yaml`, `configs/baselines_drop_prehook.yaml`; `configs/baselines.yaml` keeps them, as before). A scam chat whose hook is message 1 has no pre-hook prefix, so short scam prefixes now reach training.

## New configs (seed 43, 6,000)

| | per scam class (900) | legit (2,400) |
|---|---|---|
| short / normal / long | 270 / 540 / 90 | 720 / 1,440 / 240 |
| hook at message 1 | 143–167 (16–19%) | – |

Hook at message 1 is 39% of the short scam chats, 8% of the normal ones and 5% of the long ones. The real share (9 of 21) is higher; the next comparison of generators on the real chats decides whether to raise it.
