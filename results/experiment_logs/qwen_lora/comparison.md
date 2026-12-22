# Qwen2.5-0.5B + LoRA vs DeBERTa (chat only) and Llama zero-shot

Written by `python -m src.evaluation.qwen_lora_table`. DeBERTa: mean ± sd over 3 seeds. Qwen: one seed.
Same prefixes, no `[EVENT]` lines, same evaluation module.

| number | Qwen 0.5B + LoRA | DeBERTa chat only | Llama-3.1-8B zero-shot | Qwen vs DeBERTa |
|---|---:|---:|---:|---|
| val: chat macro-F1 | 0.994 | 0.996 ± 0.003 | 0.528 | no clear difference |
| val: legit chats flagged /259 | 7 | 4.0 ± 3.5 | 6 | no clear difference |
| xgen_val: chat macro-F1 | 0.820 | 0.824 ± 0.017 | 0.732 | no clear difference |
| xgen_val: legit chats flagged /55 | 9 | 8.7 ± 7.4 | 2 | no clear difference |
| real scams: chat macro-F1 | 0.536 | 0.553 ± 0.052 | 0.446 | no clear difference |
| real scams: right type /21 | 15 | 14.3 ± 1.5 | 11 | no clear difference |
| real scams: warned (any scam type) /21 | 18 | 17.0 ± 0.0 | 15 | no clear difference |
| real_test: legit chats flagged /18 | 3 | 3.7 ± 1.2 | 1 | no clear difference |
