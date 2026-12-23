# Compute budget (2026-12-01)

How many tokens, dollars and GPU hours the project needs, based on the pilot (prompt v8, `configs/fewshots_v2.json`, run_id `20261201T132244Z`) and the `usage` field in `generation_log.jsonl`.
Recompute the API numbers with `python -X utf8 -m src.utils.compute_budget`.

## 1. Generation API (GPT-5-mini on Azure)

**Pilot run 4:** 50 configs, 53 requests, 49 accepted chats.
- Tokens: input 113,272; output 50,521 (34,176 of them reasoning).
- Per accepted chat, retries included: **2,312 input, 1,031 output**.
- The chat text itself is about 290 output tokens (median 264). The rest of the output is reasoning.

**Spent so far** (all 455 requests since 30.11): input 771,385, output 389,064 ≈ **$0.97**.

**Price:** $0.25 per 1M input tokens, $2.00 per 1M output tokens (GPT-5-mini, Global Standard). Check the real charge in Azure Cost Management after batch 1.

**How many to generate:** the target is 6,000 chats after filtering. In the pilot, 12 of 50 chats were defective, so the judge will reject about a quarter. That means generating 7,500–8,000.

| accepted chats | requests | input tokens | output tokens | cost (USD) | API time at 20 req/min (h) |
|---|---|---|---|---|---|
| 6,000 | 6,490 | 13.87M | 6.19M | 15.84 | 5.4 |
| 7,500 | 8,112 | 17.34M | 7.73M | 19.80 | 6.8 |
| 8,000 | 8,653 | 18.49M | 8.25M | 21.12 | 7.2 |

- **Worst case:** take the highest per-chat input of any pilot run (2,609, run 3) and the highest output (1,199, run 1). At those rates, 8,000 chats cost about $24.4.
- **Time:** the generator is capped at 20 requests/minute. The pilot runs ran at 16–19/min. Run 4 measured 5/min, but that came from one 456-second wait on a single request. Expect 8,000 chats to take about 7–9 hours of API time, and batch 1 (about 2,000 chats) about 2 hours.
- **Rate limit:** 20 requests/minute × about 3,100 tokens per request ≈ 62k tokens/minute; the Azure deployment's quota is 100k TPM, so the cap of 20 requests/minute fits with about 40% to spare.
- **Budget:** the generation uses about a quarter of the $100 Azure credit. The margin covers rerunning a full batch.

## 2. GPU (judge measured, the rest estimated)

Hardware: a free T4 (about 15 GB usable, no bf16, so fp16 or quantized).

| model | what runs | memory on T4 | tokens per item | estimated time |
|---|---|---|---|---|
| Gemma 4 12B-it (judge, chosen after the judge tests) | 8,000 generated chats | 4-bit, one model per T4, batch 4 fits | measured with prompt v3: 1,162 in, 47 out | **measured** on 290 pilot chats (Kaggle 2×T4, 4-bit, batch 4, two processes): about 2.9 s/chat → batch 1 about 1.6 h, 8,000 chats about 6.5 h |
| Gemma 4 E4B-it (judge, first tried) | — | 16-bit needs 17.9 GB (does not fit); 8-bit 8.9 GB or 4-bit 4.5 GB fit | short rubric: 312 in, 60 out | measured on 20 pilot chats (2×T4, 4-bit, batch 1, one model split over both GPUs): 8.8 s/chat → 19.5 h; with batch 8 and one model per T4 (judge tests): about 2.3 s/chat. Not used: it cannot rate realism (`judge/README.md`) |
| Llama-3.1-8B-Instruct 4-bit (zero-shot) | every prefix of validation (231 chats, 2,959 prefixes) + the real test set (39 chats, 782 prefixes) = 3,741 prefixes | NF4, one model per T4, batch 8 fits | prompt about 1,000–1,500 tokens in, ≤ 8 out (the answer starts with `{"label": "`) | **measured** (2026-12-03, Kaggle 2×T4, two processes): 1.8 s/prefix per GPU → 59 min wall time for 3,741 prefixes, model download and loading included. The earlier estimate counted chats, not prefixes |
| DeBERTa-v3-base (fine-tune) | batch 1: 9,890 training prefixes (scam prefixes before the hook removed), max_length 512, fp16, batch 8 × 2 | fits on one T4 | — | **measured** (2026-12-03, Kaggle, one T4; with two GPUs, DataParallel in transformers 5 doubled the logged loss, so one GPU is used): 4.2 min per epoch without the val evaluations, 39 training prefixes/s; 7.4 min with four val evaluations (48 s each). The earlier estimate (30–40 min per run) counted chats, not prefixes. Full dataset (about 4× batch 1): about 16 min per epoch → 3 epochs about 50 min, about 1 h per run with the val evaluations; about 6 runs (main, seeds, ablations, MiniLM) → about 6 h |

Total: 6.5 + 1 + 6 ≈ 13.5 h; with 30% for setup, downloads and idle time **about 18 GPU hours**, within one Kaggle account's weekly quota. (Before the judge tests, with the unbatched E4B judge: about 32 h.)

## 3. Free quotas

- **Kaggle:** about 30 GPU hours per week per account (2×T4). The exact quota is shown in the account settings. Sessions last up to 12 h, and idle time counts against the quota. With two accounts that is about 60 h a week.
- **Colab free tier:** a T4 is not guaranteed and there is no published quota; sessions last up to 12 h. Use it as a backup.
- **Conclusion:** fits for free. Run the judge per batch (batch 1 of about 2,000 chats ≈ 1.6 h); the second account is spare.

## 4. Still to measure

- The real Azure cost of batch 1, taken from Cost Management. Update section 1. (Batches 2 and 3 are checked, see section 6.)
- Model access on Hugging Face: Llama 3.1 is gated (accept the license), while Gemma 4 is under Apache 2.0. Access worked for the zero-shot run (2026-12-03).
- Judge speed measured in the judge tests (2026-12-01), see `judge/README.md`.

## 5. Llama-3.1-8B through OpenRouter (2026-12-17)

Zero-shot and few-shot ran through the OpenRouter API (provider DeepInfra, fp8) instead of a Kaggle GPU, so this baseline costs dollars, not GPU hours.
Each run covers val (2,959 prefixes), the real test set (782) and xgen_val (1,528), except the backend check (real test only).

| run | prefixes | mean prompt tokens | cost ($) | s per call |
|---|---:|---:|---:|---:|
| backend check (prompt v1, real test) | 782 | 1,239 | 0.020 | 0.45 |
| zero-shot v2 | 5,269 | 1,018 | 0.108 | 0.51 |
| few-shot v2, 2 per class | 5,269 | 4,477 | 0.473 | 0.43 |
| few-shot v2, 1 per class | 5,269 | 2,335 | 0.247 | 0.45 |
| total (with three 20-prefix cost probes) | | | ≈0.85 | |

Price on 2026-12-17: $0.02 / $0.04 per 1M input / output tokens. 6 calls in parallel: a full run of 3,741 prefixes takes about 6 minutes.
Exact numbers: `results/experiment_logs/llm_api/<run>/<run>_run.json`.

## 6. What dataset v1.0 and its runs really used (2026-12-22)

| item | used | source |
|---|---|---|
| Generation, batch 2 (GPT-5-mini) | $3.81 | logged tokens, `docs/dataset_v1_decisions.md` |
| Generation, batch 3 (GPT-5-mini) | $8.08 | logged tokens, `docs/dataset_v1_decisions.md` |
| Generation, batches 2 and 3 together | **$11.89** | matches the charge in Azure on 2026-12-20 (a separate Azure account from batch 1) |
| LLM judge on the new batches (Gemma 4 12B, Kaggle 2×T4) | about 6.5 GPU hours | Kaggle session times |
| DeBERTa-v3-base on v1.0, up to 3 epochs | 27–52 min per run on one T4; 11 runs, 7.8 hours of training in total | `deberta/*_train_log.json` |
| Qwen2.5-0.5B + LoRA, one epoch on 20,000 prefixes | 24.5 min training + 5.7 min prediction on one T4 | `qwen_lora/README.md` |
| Kaggle overhead (queue, setup, model download) | about 15–20 min per notebook version | observed |
| Llama zero-shot v2 on the v1.0 val (8,231 prefixes) | $0.174, and $0.173 without `[EVENT]` lines | `llm_api/llama_zs_v2_v1*/` |
| Llama zero-shot v2 for the robustness checks (typos, slang, no "scam") | $0.110 | `llm_api/llama_zs_v2_{typo20,slang,noscam}/` |
| Llama before the final run, all runs through OpenRouter | **$1.31** | every `llm_api/*/*_run.json` without `final_` |
| Llama in the final run (11,270 prefixes each) | $0.244 zero-shot + $1.024 few-shot = **$1.27** | `llm_api/final_llama_*/` |
| Final run of the other 8 runs, with the dev check and the robustness variants | 35 min on one T4 | `final/kaggle_logs/final_run_log.txt` |
| DeBERTa robustness (inference on the perturbed inputs) | one Kaggle notebook version on 2×T4 | `notebooks/10_deberta_robustness.ipynb` |

## 7. Response time and cost of using each model

Measured on one Kaggle T4 with `notebooks/13_latency.ipynb` and `src/evaluation/latency.py`.
The table and how it was measured: `latency/latency_table.md`.

| model | measured on | ms per prefix, mean | median | p95 | ms per prefix in batches of 32 | $ per 1,000 chats, one at a time | $ per 1,000 chats, batches |
|---|---|---:|---:|---:|---:|---:|---:|
| Keyword rules | Kaggle Tesla T4 machine, CPU | 0.1 | 0.1 | 0.2 | 0.1 | 0.0001 | 0.0001 |
| TF-IDF + LR | Kaggle Tesla T4 machine, CPU | 1.5 | 1.5 | 1.9 | 0.2 | 0.0024 | 0.0004 |
| MiniLM embeddings + LR | Kaggle Tesla T4 machine, GPU | 7.7 | 7.6 | 9.8 | 6.2 | 0.0122 | 0.0098 |
| DeBERTa-v3-base (fine-tuned) | Kaggle Tesla T4 machine, GPU | 27.4 | 27.2 | 29.1 | 19.0 | 0.0435 | 0.0302 |
| Qwen2.5-0.5B + LoRA (fine-tuned) | Kaggle Tesla T4 machine, GPU | 202.2 | 186.4 | 258.9 | 49.1 | 0.3212 | 0.0781 |
| Llama-3.1-8B zero-shot | API (DeepInfra, fp8) | 505.6 | – | – | – | 0.2232 | – |
| Llama-3.1-8B few-shot (1 per class) | API (DeepInfra, fp8) | 449.0 | – | – | – | 0.5097 | – |
| Llama-3.1-8B few-shot (2 per class) | API (DeepInfra, fp8) | 431.1 | – | – | – | 0.9755 | – |
