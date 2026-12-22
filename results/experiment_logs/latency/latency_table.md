# Response time and cost per model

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

- 200 random val prefixes of dataset v1.0 (seed 42), `[EVENT]` lines removed, the same prefixes for every model
  except Llama. Tokenization is included, model loading is not.
- One chat = 10.87 prefixes on average (val of v1.0): the model reads the chat again after every message.
- Cost on the T4: time x $0.526 per hour (AWS g4dn.xlarge on demand, us-east-1, checked 2026-12-22), for a machine that
  is busy all the time. Kaggle itself is free. Keyword rules and TF-IDF use only the CPU, so for them it is an upper bound.
- Llama ran through an API: its time is the response time of one call, network included, with 6 calls in parallel, and its cost is
  what the API charged. Its prefixes are those of the API runs, so the times are not one-to-one with the T4 rows.
