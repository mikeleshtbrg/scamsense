# Llama-3.1-8B-Instruct through OpenRouter: zero-shot and few-shot

**Model:** Llama-3.1-8B-Instruct via OpenRouter (`meta-llama/llama-3.1-8b-instruct`, provider **DeepInfra**, **fp8**), greedy (temperature 0, max_tokens 12).
The same weights as `meta-llama/Llama-3.1-8B-Instruct` on Hugging Face.
The first zero-shot baseline (`results/metrics/llama_zs_*.json`) ran in 4-bit NF4 (bitsandbytes) on a Kaggle T4,
so its numbers are not one-to-one with these. Zero-shot and few-shot below ran on the same backend, so they compare fairly with each other.

Script: `src/models/llm_api_eval.py` (sends the prompt, saves every answer, writes the CSV).
Evaluation: `src/models/zero_shot_eval.py --run-json ...` (same metrics as the other baselines).
Provider, precision, prompt, examples and cost of each run are in the `config` of `results/metrics/<run>_<set>.json`
and in `<run>/<run>_run.json` here.

## Settings

- Provider pinned on every call: `provider={"order": ["deepinfra"], "allow_fallbacks": false, "quantizations": ["fp8"]}`. Every answer came from DeepInfra.
- Provider list checked on 2026-12-17 (`--providers`): DeepInfra fp8 $0.02 / $0.04 per 1M input / output tokens; Groq (precision not published) $0.05 / $0.08; Amazon Bedrock and CoreWeave (bf16) $0.22 / $0.22.
- Prefill: the answer starts with `{"label": "` as on Kaggle. DeepInfra kept it: 0 answers with the whole JSON, 0 unreadable answers in every run.
- Unreadable answers are counted and mapped to `legit`.
- Prefixes: neutral link placeholder in every prefix (`src/data/split.py`, see `split_sizes_neutral.md`); batch 1 data.
- Few-shot: 2 (and, separately, 1) whole training chats per class, only from the train split, seed 42, the same examples for every prefix,
  chats of at most about 450 tokens. The chosen chat ids are in `<run>/examples.json`.
- Prompt: `configs/prompts/zero_shot_prompt_v2.md` (v1 without the link types).

## Backend check (old prompt v1, typed link placeholders, real test set)

The same prompt and prefixes as the Kaggle run, sent to the API (`split_sizes_typed.md`). Note: the Kaggle notebook split the prompt file on
the first `===SYSTEM===` in the file, which is in the header notes, so its system message was the notes and not the
"You are a safety assistant ..." line. The check sends the same (`--kaggle-parse`).

| run | real chat macro-F1 | all chat macro-F1 | all prefix macro-F1 | real prefix macro-F1 | false alarms (chats) |
|---|---:|---:|---:|---:|---:|
| Kaggle, 4-bit NF4 | 0.418 | 0.509 | 0.467 | 0.417 | 11% |
| API, DeepInfra fp8 | 0.422 | 0.536 | 0.352 | 0.265 | 6% |

Verdict: chat-level macro-F1 is within ±0.05 of the Kaggle run (real 0.422 vs 0.418), so the backend gives the same answers at the end of a chat.
Prefix-level macro-F1 is lower (real 0.265 vs 0.417): the API model answers differently on early prefixes. Only chat-level numbers are compared with the Kaggle baseline.

## Results (neutral link)

False alarms = share of legit chats with at least one prefix predicted as a scam (val: 81 legit chats; real test: 18 legit chats from other models; xgen_val: 55 legit chats).

| run | set | chat macro-F1 | prefix macro-F1 | false alarms (chats) | scam chats detected (exact type) |
|---|---|---:|---:|---:|---:|
| zero-shot v2 | val | 0.511 | 0.381 | 0% | 48/150 |
| zero-shot v2 | real test (real scams) | 0.446 | 0.359 | 6% (1/18) | 11/21 |
| zero-shot v2 | xgen_val | 0.732 | 0.546 | 4% | 72/112 |
| few-shot v2, 2 per class | val | 0.819 | 0.642 | 60% | 118/150 |
| few-shot v2, 2 per class | real test (real scams) | 0.698 | 0.441 | 44% (8/18) | 14/21 |
| few-shot v2, 2 per class | xgen_val | 0.804 | 0.605 | 65% | 98/112 |
| few-shot v2, 1 per class | val | 0.820 | 0.628 | 88% | 134/150 |
| few-shot v2, 1 per class | real test (real scams) | 0.634 | 0.489 | 61% (11/18) | 13/21 |
| few-shot v2, 1 per class | xgen_val | 0.819 | 0.632 | 73% | 102/112 |

- Removing the link types did not lower zero-shot on the same backend (real chat 0.422 with v1 and typed links, 0.446 with v2 and the neutral link).
  Two things changed between these runs: the link placeholder and the system message (v1 was sent with the header notes as system message), so the gain is not only the link.
- Few-shot examples raise detection a lot on every set, but most legit chats get at least one false alarm.
  Under the false-alarm cap of the success bar (at most 8/81 val legit and 2/18 other-model legit chats), only zero-shot v2 qualifies.

## Cost

Measured from the `usage.cost` field of every answer (`<run>/<run>_run.json`). Each run includes val, real test and xgen_val, except the backend check.

| run | prefixes | mean prompt tokens | cost ($) |
|---|---:|---:|---:|
| backend check (v1, real test) | 782 | 1,239 | 0.020 |
| zero-shot v2 | 5,269 | 1,018 | 0.108 |
| few-shot v2, 2 per class | 5,269 | 4,477 | 0.473 |
| few-shot v2, 1 per class | 5,269 | 2,335 | 0.247 |
| cost probes (20 prefixes each) | 60 | | ≈0.003 |
| total | | | ≈0.85 |
