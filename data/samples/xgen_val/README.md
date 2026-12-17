# Cross-generator validation set

Chats written through OpenRouter by four model families that are not used anywhere else
in the project (DeepSeek, Qwen, Mistral, Gemma), with a prompt that shares nothing with
the training prompt (`configs/prompts/xgen_val_prompt.md`). They are used to choose
models and settings, because the synthetic validation split is too easy and the real
test set is kept for the final run. No personal data: every chat was written by a model.

- `results/experiment_logs/xgen_val/generation_log.jsonl`: every call with model,
  provider, seed, tokens, cost and the raw answer (`src/data/xgen_generate.py`).
- `xgen_val_meta.csv`: one row per chat, read by hand. `decision` is `kept` or
  `rejected` with a `reason`; `label_fix` / `hook_fix` correct the generator by the
  labeling guide.
- `to_read.md`: all chats in a readable form (rebuilt on every run).

Build: `python -X utf8 -m src.data.build_xgen_val` → `data/processed/xgen_val.jsonl`
(kept chats, `source=synthetic_other`, with `generator`) and
`data/processed/splits/xgen_val_prefixes.jsonl` (neutral `<LINK>`).
