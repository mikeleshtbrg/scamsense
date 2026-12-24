# ScamSense: Catching Scams in In-Game Trading Chats

LLM4NLP course project · Vered Shaulov, Mikele Shteinberg

## 1. Overview

Players trade skins and items on Steam, Roblox and Discord, and scams look like normal trades that build up over several messages. ScamSense reads the first messages of a chat and predicts **legit** or one of **4 scam types** (fake middleman, fake payment, phishing link, impersonation of a known person or of official staff). The goal is to warn the player before they act. The main model is DeBERTa-v3-base, fine-tuned on synthetic chats and evaluated on real public scam chats. All data is in English.

**Status (24.12.2026):** the data, the models and the results are frozen. The final test ran once, on 21 new real chats and on the synthetic test split. On synthetic chats DeBERTa reaches macro-F1 0.996. On the new real chats, which are long and mostly fake middleman scams, it finds the right type in about 5 of 15 scams and raises a false alarm in almost every one of the 6 legit chats, so it is not ready to warn real players. On the 21 real scams of the dev set it found about 14. Results are in [§11](#11-results).

## 2. Repository Structure

```
scamsense/
├── README.md, requirements.txt, requirements-generation.txt,
│   environment.yml, LICENSE, .env.example, .gitignore
├── slides/                  # 01_proposal, 02_interim, 03_final (PPTX + PDF)
├── docs/                    # labeling guide and its change log, event format, dataset v1.0 decisions, previous work table
├── src/
│   ├── data/                # config sampling, generation, filters, dedup, judge input, splits, prefixes
│   ├── models/              # keyword rules, TF-IDF, MiniLM baselines; zero-shot and few-shot LLM
│   ├── training/            # DeBERTa-v3 fine-tuning, Qwen2.5 + LoRA
│   ├── evaluation/          # metrics, label agreement, defect rate, seeds, events ablation, robustness, latency,
│   │                        #   error analysis, final run, result figures
│   └── utils/               # seeding, logging, compute budget, API checks, README figures
├── notebooks/               # 01 EDA, 04 LLM judge, 05 zero-shot Llama, 06 error analysis, 07-09 DeBERTa grid,
│                            #   seeds and threshold, 10 robustness, 11 events ablation, 12 Qwen + LoRA, 13 response time,
│                            #   14 final run
├── data/
│   ├── raw/                 # synthetic/ (generated, not committed); real/ is never committed
│   ├── processed/           # filtered chats and splits (not committed, rebuilt from logs)
│   └── samples/             # small anonymized samples (see §6)
├── configs/                 # attribute space, sampled configs, prompts, few-shots, splits, model configs
├── results/                 # metrics/, predictions/, experiment_logs/, error_analysis/, figures/
├── visuals/                 # visual_abstract.png, pipeline.png, result_figures/, fonts/
└── tests/
```

**Slides:** proposal ([PPTX](slides/01_proposal.pptx), [PDF](slides/01_proposal.pdf)) · interim ([PPTX](slides/02_interim.pptx), [PDF](slides/02_interim.pdf)) · final ([PPTX](slides/03_final.pptx), [PDF](slides/03_final.pdf), hidden backup slides included). Previous work table: [`docs/previous_work_table.xlsx`](docs/previous_work_table.xlsx).

## 3. Project Motivation

Trading items between players is part of many online games. Items such as CS2 skins, Team Fortress 2 hats or Roblox limiteds are worth real money, and trades are agreed in private chats on Steam, Discord or in the game. This makes the trading chat a common place for scams: a fake "middleman" who keeps the item, a fake payment receipt, a link to a fake trade site that steals the account, or someone posing as a friend or as support staff.

A trading scam is hard to catch from one message. Most of the chat looks like an honest trade, and the harmful request (send the item first, open a link, add a "rep") comes only after some trust is built. Keyword filters see single messages and react to words, and reports and bans come after the item is already gone.

ScamSense aims to warn the player **during** the chat, at or before the message that asks for the harmful action, and to say which kind of scam it is, while raising few false alarms on honest trades. There is no public dataset of labeled in-game trading chats, so we generate a synthetic training set with an LLM and evaluate on real scam chats collected from public reports.

## 4. Problem Statement

**Input.** A chat between two players (sometimes a third account joins) on a game or trading platform. The chat is a list of messages $`m_1, \dots, m_n`$, with trade events (friend request, trade offer, account age) as `[EVENT]` lines in time order. The model sees a **prefix**: messages $`m_1, \dots, m_k`$, never anything after it. The baselines also read the events up to message $`k`$; the chosen DeBERTa reads the messages only, because training with events made it worse on real chats, which have none (§11).

**Output.** One of 5 classes for every prefix: `legit`, `fake_middleman`, `fake_payment`, `phishing`, `impersonation`.

**Hook.** Every scam chat has a hook message $`h`$: the first message with the main harmful request. A good model gives the right scam class at prefix $`k = h`$ or earlier and keeps it until the end, and never flags a legit chat.

**Research question.** Can a classifier trained only on synthetic in-game trading chats recognize the scam type in real chats, and how early in the conversation?

### Input / output example

A generated `fake_middleman` chat (Team Fortress 2, from [`configs/fewshots_v2.json`](configs/fewshots_v2.json), id `s42_00802`), hook at message 3:

```
1  <USER_1>: you still selling the Unusual Burning Team Captain?
2  <USER_WARN>: yeah thinking 35 buds or about 150 keys, depends what you got
3  <USER_1>: i can do 150 keys right now but gotta go in 5, add <USER_2> and send the hat to them first so they can hold it while i put the keys in and they release when i confirm
   [EVENT] friend_request sender=other account_age=new
4  <USER_WARN>: why would i send it first? can't you put the keys in trade to me?
5  <USER_1>: they do this all the time, offer's only for a few mins, need to finish fast
6  <USER_WARN>: alright added <USER_2>, accepting their request now and i'll send the hat when they say ready
```

The chat gives 6 prefixes ($`k = 1 \dots 6`$). The gold label of every prefix is `fake_middleman` and `hook_msg = 3`. If a model predicts `legit` for $`k = 1, 2`$ and `fake_middleman` from $`k = 3`$ to the end, its chat-level prediction is correct and its alert time is $`3 - 3 = 0`$ (warned at the hook). See §10 for the metrics.

## 5. Visual Abstract

![ScamSense visual abstract: input chat prefix, DeBERTa-v3 model, 5-class output and early warning, with the synthetic training data and the synthetic and real evaluation sets](visuals/visual_abstract.png)

ScamSense reads a trading chat message by message and gives one of 5 classes for every prefix, so the player can be warned at or before the harmful request (the hook). The main model, DeBERTa-v3-base, is trained only on synthetic chats: GPT-5-mini writes each chat from a sampled config, and code checks, near-duplicate removal and an LLM judge filter it (dataset v1.0, 5,081 chats). Every model is scored with the same code on synthetic chats, on chats from 4 other LLMs and on real scam chats from public reports, with macro-F1, false alarms on legit chats and alert time.

## 6. Datasets

| Dataset | Source | Size | In the repo | Use |
|---|---|---|---|---|
| **Synthetic dataset v1.0** | Generated by us with GPT-5-mini (Azure OpenAI) | 6,251 generated → 5,081 kept | Generation logs and filter decisions; rebuilt with one block of commands (see Reproducibility) | Train / val / test |
| Other-LLM chats | DeepSeek-V3.2, Qwen3-235B, Mistral Small 3.2, Gemma 3 27B (OpenRouter), read one by one | 223 read → 167 kept (55 legit, 112 scam) | [`data/samples/xgen_val/`](data/samples/xgen_val/) | Choosing models and settings |
| Dev set (real scams, LLM-written legit chats) | 21 real scam chats from public reports + 18 legit chats written by Claude and Gemini | 39 chats, 782 prefixes | [`real_test_v2.jsonl`](data/samples/real_test/real_test_v2.jsonl) (file name from before it became a dev set) | Synthetic → real evaluation during development |
| Real final test set | New real chats from public reports | 21 chats | [`final_test_v1.jsonl`](data/samples/real_test/final_test_v1.jsonl) | Used once, after the models are frozen |
| Real seed chats | Public scam reports (Reddit, Steam Community, EpicNPC, Discord screenshots) | 8 chats, scam only | [`seeds_v1.jsonl`](data/samples/seeds/seeds_v1.jsonl) | Starting examples for the few-shot bootstrapping |
| Judge validation set | Pilot and few-shot rounds, rated by hand | 290 chats | [`judge_eval.jsonl`](data/samples/judge_eval.jsonl) | Validating the LLM judge |
| Manual prompt test | One chat per class written with the first prompt in Claude / Gemini | 5 chats | [`data/samples/manual/`](data/samples/manual/) | Shows the prompt works |

**Classes.** 5 classes: `legit`, `fake_middleman`, `fake_payment`, `phishing`, `impersonation` (a known person or official staff). Definitions, the hook rule and edge cases are in [`docs/labeling_guide.md`](docs/labeling_guide.md) (current version v0.6; changes in [`docs/labeling_guide_changelog.md`](docs/labeling_guide_changelog.md)).

### Synthetic dataset v1.0

- **How it is made.** Each chat starts from a sampled config that fixes the label and the hook message before any text is written (40% legit, 15% per scam class). GPT-5-mini writes the chat from the config and 2 few-shot chats per class. Details in §8.
- **Four batches.** Batch 1 uses prompt v8. The later batches use prompt v9, with varied openers and with short and long chats, which batch 1 does not have. Why the batches are joined and how each choice was made: [`docs/dataset_v1_decisions.md`](docs/dataset_v1_decisions.md).

| batch | prompt | length mix (1–5 / 6–20 / 21–35 messages) | generated | after filters 1–3 | after near-duplicate removal | kept by the LLM judge |
|---|---|---|---:|---:|---:|---:|
| batch 1 | v8 | 6–20 only | 2,000 | 1,998 | 1,940 | 1,581 |
| generator comparison | v9 | 30 / 60 / 10% | 472 | 472 | 472 | 396 |
| batch 2 | v9 | 45 / 40 / 15% | 1,292 | 1,238 | 1,236 | 1,030 |
| batch 3 | v9 | 45 / 40 / 15% | 2,487 | 2,487 | 2,456 | 2,074 |
| **total** | | | **6,251** | **6,195** | **6,104** | **5,081** |

  Source: `results/experiment_logs/<batch>/funnel_<batch>.csv`. The manifest with counts and hashes: [`manifest_v1.0.json`](results/experiment_logs/datasets/manifest_v1.0.json).
- **Class balance.** legit 2,100 (41%), phishing 825, impersonation 744, fake_middleman 709, fake_payment 703.
- **Length.** 31.5% of the chats have 1–5 messages, 60.1% have 6–20 and 8.5% have 21 or more.
- **Splits.** Split by scenario group (label + game + tactic, plus legit subtype or person/staff), so the same scenario never appears in two splits ([`tests/test_leakage.py`](tests/test_leakage.py)). 144 groups, target 70/15/15. Then every chat is cut into prefixes; a prefix over 512 DeBERTa-v3 tokens keeps the newest 512 (3,906 prefixes cut).

| split | legit | fake_middleman | fake_payment | phishing | impersonation | total |
|---|---:|---:|---:|---:|---:|---:|
| train (chats) | 1,490 | 466 | 480 | 558 | 470 | 3,464 |
| val (chats) | 259 | 121 | 103 | 136 | 138 | 757 |
| test (chats) | 351 | 122 | 120 | 131 | 136 | 860 |
| train (prefixes) | 17,500 | 4,489 | 4,829 | 6,060 | 4,833 | 37,711 |
| val (prefixes) | 2,948 | 1,212 | 1,045 | 1,668 | 1,358 | 8,231 |
| test (prefixes) | 4,124 | 1,400 | 1,209 | 1,381 | 1,265 | 9,379 |

  Source: [`split_sizes_v1.0.md`](results/experiment_logs/splits/split_sizes_v1.0.md). The synthetic test split was opened once, in the final run.
- **Fields.** Every chat keeps its `config_id`, `label`, `hook_msg`, `events` and `messages`; the sampled attributes (game, tactic, victim reaction, item value, style, length) are in the config with the same `config_id`. Every generation request is logged with its prompt, model, raw output, seed and token usage.
- **Label check.** Both of us labeled 150 chats blind (30 per class: 70 from batch 1, 80 from the v9 batches, balanced over the length bands). Cohen's κ = 0.95 (95% CI 0.91–0.98), and after settling the disagreements the generator's label was right in all 150. The hardest border is staff impersonation with a link vs phishing. Files: [`label_check_150_kappa.json`](results/metrics/label_check_150_kappa.json), [`label_check_batch1_kappa.json`](results/metrics/label_check_batch1_kappa.json), [`label_check_v1_kappa.json`](results/metrics/label_check_v1_kappa.json).
- **Defect check.** In the same 150 chats we marked defective ones (wrong items or game mechanics, prices far off, roles that flip): 17% in batch 1 (95% CI 10–28%) and 24% in the v9 batches (16–34%), above our target of 10%. The labels are reliable, the realism is not perfect. What counts as defective is subjective: the two raters agree only weakly on it (κ = 0.17 on the v9 chats). Files: [`defect_rate_batch1.json`](results/metrics/defect_rate_batch1.json), [`defect_rate_v1.json`](results/metrics/defect_rate_v1.json).
- **Judge check.** On 50 chats rated for realism (1–5) by both of us, the two human raters agree moderately (Spearman 0.49, 90% within one point), but the LLM judge does not follow either of us (Spearman 0.06 and 0.07) and gives almost every chat a 5. So the judge is used for the label and hook checks, not as a measure of quality ([`judge_validation.json`](results/metrics/judge_validation.json)).
- **EDA.** Findings per generator and for the whole dataset, with the commands: [`results/experiment_logs/eda_v1/README.md`](results/experiment_logs/eda_v1/README.md). Notebook: [`notebooks/01_data_exploration.ipynb`](notebooks/01_data_exploration.ipynb) (the environment variable `EDA_SUBSET` picks the part of the dataset); figures: [`results/figures/eda_v1/`](results/figures/eda_v1/).
- **Access.** The chats files in `data/raw/` and `data/processed/` are not committed. They are rebuilt with no API call from the committed generation logs and the filter, near-duplicate and judge decisions (see Reproducibility).
- **License.** Generated by us; released with the repository under the MIT license.

### Other-LLM chats

The synthetic val split is too easy: TF-IDF already scores 0.99 on it. So models and settings are compared on chats from four LLM families that wrote none of the training data, with a prompt that shares nothing with ours ([`xgen_val_prompt.md`](configs/prompts/xgen_val_prompt.md)). We read all 223 chats by hand, rejected 56 and corrected labels and hooks by the labeling guide. Kept: legit 55, phishing 38, fake_payment 31, fake_middleman 22, impersonation 21. They have no `[EVENT]` lines.

### Real chats

- **Source.** Scam reports that players posted publicly (screenshots and quoted chats). Transcribed by hand and anonymized; raw transcripts are never committed (`data/raw/real/` is in `.gitignore`).
- **Seeds** (8 chats): fake_middleman 3, fake_payment 1, phishing 2, impersonation 2 (staff). Scam only: the chats that looked legit in the reports turned out to be scam attempts, so all legit training examples are generated.
- **Dev and final test.** No chat of these sets is a seed or a few-shot example. Every choice is made on the dev set and the other-LLM chats; the final set is scored once and reported separately. Both together are in [`real_test_v3.jsonl`](data/samples/real_test/real_test_v3.jsonl) (60 chats):

| set | source | legit | fake_middleman | fake_payment | phishing | impersonation | total |
|---|---|---:|---:|---:|---:|---:|---:|
| dev | real | 0 | 2 | 0 | 9 | 10 | 21 |
| dev | other LLMs (`synthetic_other`) | 18 | 0 | 0 | 0 | 0 | 18 |
| final test | real | 6 | 11 | 3 | 0 | 1 | 21 |
| **both** | | **24** | **13** | **3** | **9** | **11** | **60** |

- **Labeling.** Each of us labeled every chat alone, without seeing the other's labels (text only, new ids, a different order for each), then settled the disagreements with the guide.

| set | Cohen's κ | agreement | files |
|---|---:|---:|---|
| dev, 21 real chats | 0.31 | 48% | [`real_kappa.json`](results/metrics/real_kappa.json), [`real_test_v2_adjudication.csv`](data/samples/real_test/real_test_v2_adjudication.csv) |
| final test, 21 real chats | 0.69 (95% CI 0.38–0.92) | 81% | [`real_kappa_final_test_v1.json`](results/metrics/real_kappa_final_test_v1.json), [`final_test_v1_adjudication.csv`](data/samples/real_test/final_test_v1_adjudication.csv) |

  Both numbers are optimistic: one of us had transcribed the real chats before labeling, so this was not fully blind. Scripts, in order: [`make_blind_annotation.py`](src/data/make_blind_annotation.py) → [`annotation_agreement.py`](src/evaluation/annotation_agreement.py) → [`apply_adjudication.py`](src/data/apply_adjudication.py). The synthetic label check adds [`make_label_check_sample.py`](src/data/make_label_check_sample.py) before them and [`combine_kappa.py`](src/evaluation/combine_kappa.py) and [`defect_rate.py`](src/evaluation/defect_rate.py) after.
- **Fields.** `id`, `source`, `platform`, `label`, `legit_subtype`, `impersonated` (person / staff), `hook_msg`, `notes`, `chat`. Real chats have no `[EVENT]` lines, because the reports show no events.
- **License.** The real chats are short, anonymized excerpts of scam reports that players posted publicly. They are shared for research and teaching only and are not covered by the repository's MIT license; the original posts belong to their authors.

### Placeholders

Names, accounts and links are replaced in real and synthetic chats alike:

| Placeholder | Meaning |
|---|---|
| `<USER_WARN>` | The player we warn (the potential victim) |
| `<USER_1>`, `<USER_2>`, … | Everyone else, numbered by first appearance |
| `<LINK_OFFICIAL>` | A real official site, listing or staff profile |
| `<LINK_LOOKALIKE>` | A link that imitates an official one |
| `<LINK_CHECK>` | A link we could not verify (real chats only) |
| `<LINK>` | What the models see: every link placeholder becomes `<LINK>` in the prefixes, so the link type cannot give the class away |
| `<REDACTED>` | Personal data removed from a real chat: emails, account names, IDs, other contact details |
| `[image]` | A picture was sent here (screenshot, item photo, receipt); the content is not transcribed |
| `[EVENT] …` | A trade event on its own line, e.g. `[EVENT] friend_request sender=other account_age=new` ([`docs/event_format.md`](docs/event_format.md)) |

### Limitations

- **The real sets are small.** Dev has 21 scam chats of 3 types (2 fake_middleman, no fake_payment); the final set has 15 scam chats of 3 types (no phishing, 1 impersonation) and 6 legit chats. A difference of 1–2 chats is within noise.
- **False alarms on real legit chats** are measured on 6 chats only, all long. During development they were measured on legit chats written by other LLMs, which turned out to be too easy a check (3.7 of 18 there, 5.7 of 6 on the real ones).
- **Realism.** 17–24% of the kept synthetic chats still have a defect (see the defect check), and the judge keeps long chats less often than short ones.
- **Style shortcuts.** Synthetic chats repeat phrases and openers. Prompt v9 removed most of the habits of batch 1 (its template phrases fell from 26–64% of a scam class to 0–7%), but about a third of v1.0 is batch 1, and TF-IDF still scores 0.99 on synthetic val.
- **Hook position on real chats** is hard to agree on: in the final set the two annotators marked the same message in 3 of the 12 chats that both called a scam, before settling.
- **Truncation.** In 2.9% of the synthetic scam chats, keeping the newest 512 tokens cuts the hook out of the last prefix.

## 7. Models and Pipeline

![ScamSense pipeline: synthetic data steps, real test chats, the six models and the shared evaluation](visuals/pipeline.png)

The pipeline has four parts. **A.** Synthetic data: sample a config, build trade events in code, generate the chat with GPT-5-mini, run code checks, filters and near-duplicate removal, keep the chats the LLM judge agrees with, freeze dataset v1.0 and split it by scenario group into prefixes. **B.** Real chats, used only for testing: collected from public scam reports, anonymized and labeled blind by two annotators. **C.** Six models classify every prefix. **D.** One evaluation script scores all of them on the same sets.

Both figures are drawn by [`src/utils/make_readme_figures.py`](src/utils/make_readme_figures.py) (`python -m src.utils.make_readme_figures`); the numbers in them are constants at the top of the script, and the font (Carlito, SIL Open Font License) is in `visuals/fonts/`.

All models classify every prefix into the 5 classes and are scored with the same code (§10).

| Model | Training | Setup |
|---|---|---|
| Keyword rules | none | One regex per class; first match wins, otherwise legit |
| TF-IDF + LR | train prefixes | Word 1–2-grams, sublinear TF, logistic regression (C = 1) |
| MiniLM + LR | train prefixes | Frozen `all-MiniLM-L6-v2` sentence embeddings + logistic regression |
| Llama-3.1-8B zero-shot / few-shot | none | Instruct model through OpenRouter (DeepInfra, fp8), greedy decoding; prompt with the 5 class definitions, answer as JSON; few-shot adds 2 training chats per class ([`src/models/llm_api_eval.py`](src/models/llm_api_eval.py)) |
| **DeBERTa-v3-base (ours)** | train prefixes, chat only | Full fine-tuning with a 5-class head, 3 seeds ([`src/training/train_deberta.py`](src/training/train_deberta.py), [`configs/deberta_v1/`](configs/deberta_v1/)) |
| Qwen2.5-0.5B + LoRA | 20,000 train prefixes, chat only | Generative: writes the class name; LoRA r = 16 on the attention layers ([`src/training/train_qwen_lora.py`](src/training/train_qwen_lora.py), [`configs/qwen_lora/`](configs/qwen_lora/)) |

**Why these models.** Each one answers a different question. The keyword rules ask whether a simple filter is enough. TF-IDF asks whether the words alone separate the classes, and shows when the model learns the generator's wording. MiniLM asks whether frozen sentence embeddings are enough without fine-tuning. Llama asks how far a general instruction model gets without training on our data. DeBERTa-v3 is an encoder, which suits a classification task better than a generative model, and it is small enough to fine-tune on one free GPU; it asks whether training on our synthetic chats helps. Qwen + LoRA asks whether a small generative model that writes the class name can reach the encoder. Checkpoints: `microsoft/deberta-v3-base`, `sentence-transformers/all-MiniLM-L6-v2`, `meta-llama/Llama-3.1-8B-Instruct`, `Qwen/Qwen2.5-0.5B-Instruct`. The comparison with previous work is in the interim slides ([PDF](slides/02_interim.pdf)).

## 8. Data Augmentation and Generation

1. **Sample a config** ([`src/data/sample_configs.py`](src/data/sample_configs.py)): label, game / platform (CS2, Dota 2, TF2, Rust, Roblox, Discord), tactic, victim reaction, item value, style, length, hook position, image, and for some classes a pretext or a story. 6,000 configs per seed: seed 42 (batch 1, 6–20 messages) and seed 43 (generator comparison) from [`configs/attribute_space.yaml`](configs/attribute_space.yaml), seed 44 (batches 2–3) from [`configs/attribute_space_v2.yaml`](configs/attribute_space_v2.yaml), which has more short and long chats.
2. **Build trade events in code** (friend request, trade offer, account age).
3. **Fill the generation prompt** with the config and 2 few-shot chats per class: prompt v8 with [`fewshots_v2.json`](configs/fewshots_v2.json) for batch 1, prompt v9 ([`generation_prompt.md`](configs/prompts/generation_prompt.md)) with [`fewshots_v3.json`](configs/fewshots_v3.json) for the rest. Earlier prompt versions are in the same folder. The few-shots were picked by bootstrapping from the real seeds over 3 rounds. The class name is never in the prompt.
4. **GPT-5-mini writes the chat** through Azure OpenAI with Curator ([`src/data/generate.py`](src/data/generate.py)). Cost: about $5 for batch 1 and $11.89 for batches 2–3.
5. **Code checks** (schema, placeholders, events, the hook is written by the other side, length ±1 message or ±20% for long chats) with up to 3 attempts; every request and answer is logged.
6. **Filters**: filters 1–3 ([`src/data/filters.py`](src/data/filters.py)), near-duplicate removal (SBERT cosine > 0.9 in the same class, [`src/data/dedup.py`](src/data/dedup.py)), then an LLM judge (Gemma 4 12B, 4-bit, on Kaggle) that never sees the label: a chat is kept if the judge gives the same label and hook, realism ≥ 4, and code checks pass.

**Old vs new generator.** Before generating the rest we compared 500 configs of the new generator with the same number of batch 1 chats, with a rule written before the runs. DeBERTa found 10.7 instead of 9.7 of the 21 real scams, below the +2 we had asked for, and false alarms went up, so batch 1 was kept and the new batches were added to it ([`results/experiment_logs/gate/README.md`](results/experiment_logs/gate/README.md)).

## 9. Training Process

**DeBERTa-v3-base.** Input: the chat prefix without `[EVENT]` lines, max length 512 keeping the newest tokens. Train prefixes: all legit prefixes and scam prefixes from the hook onward (27,736 of 37,711), so the model is not taught to guess a scam before there is any sign of one; the evaluation sets keep every prefix.

| Setting | Value |
|---|---|
| Learning rate | 2e-5, linear schedule with 10% warmup |
| Batch | 8 with gradient accumulation 2 (effective 16), grouped by length |
| Optimizer, loss | AdamW (weight decay 0.01), cross-entropy without class weights |
| Epochs | up to 3; val evaluated twice per epoch, early stopping after 2 evaluations without a better val chat macro-F1, best checkpoint reloaded |
| Seeds | 42, 43, 44; results are mean ± sd |
| Hardware | one T4 on Kaggle, fp16, 27–52 min per run |

**How the setup was chosen.** Each comparison had a written rule before its runs:

1. **Grid** (learning rate 2e-5 / 3e-5, with / without class weights, one seed): [`deberta_v1_choice.md`](results/experiment_logs/deberta/deberta_v1_choice.md).
2. **Three seeds** for lr 2e-5: class weights looked best on one seed, but over 3 seeds they made the runs unstable (0.769 ± 0.072 on other-LLM chats, against 0.809 ± 0.004 without), so they were dropped: [`deberta_v1_seeds.md`](results/experiment_logs/deberta/deberta_v1_seeds.md).
3. **Events ablation**: training without `[EVENT]` lines is better on real chats, so the chosen model reads the chat only: [`events_ablation_README.md`](results/experiment_logs/deberta/events_ablation_README.md).
4. **Alert threshold**: warning only above a scam probability τ, checked on the chosen chat-only model. It removed none of the false alarms on the legit chats of the dev set (3.7 of 18 with and without it), because the model is almost certain on the chats it gets wrong, and it lost a few short scams (14.3 → 13.7 of 21 real scams found). The plain prediction is used: [`deberta_v1_threshold_noev.md`](results/experiment_logs/deberta/deberta_v1_threshold_noev.md). The same check on the model with events gave the same answer: [`deberta_v1_threshold.md`](results/experiment_logs/deberta/deberta_v1_threshold.md).

Training command (one GPU; needs the rebuilt dataset, see [Reproducibility](#reproducibility)):

```bash
python -m src.training.train_deberta --config configs/deberta_v1/deberta_v1_lr2e5_noev_s42.yaml   # also s43, s44
```

The best weights are saved to `outputs/<run>/final/`.

Training logs (loss and macro-F1 per evaluation): [`results/experiment_logs/deberta/`](results/experiment_logs/deberta/). Curves of the grid: [`deberta_v1_curves.png`](results/figures/deberta_v1_curves.png). Val loss rises while val macro-F1 stays flat, because val keeps the pre-hook scam prefixes that were removed from train.

**Qwen2.5-0.5B + LoRA.** One epoch on 20,000 random train prefixes (same filter, chat only), LoRA r = 16, α = 32 on the attention layers, learning rate 2e-4, loss on the answer tokens only, seed 42. An answer that is not one of the 5 labels counts as an error. How the result will be read was written before the run: [`qwen_lora_rule.md`](results/experiment_logs/qwen_lora/qwen_lora_rule.md).

## 10. Evaluation and Metrics

Every model writes one row per prefix (`chat_id`, `k`, `y_true`, `y_pred`, `hook_msg`, optional `source`) to `results/predictions/<run>.csv`. [`src/evaluation/evaluate.py`](src/evaluation/evaluate.py) computes the metrics below and saves them to `results/metrics/<run>.json` and `<run>_per_chat.csv`, overall and per source (`real`, `synthetic`, `synthetic_other`).

- **`k`**: the number of messages in the prefix, counted from 1. `[EVENT]` lines are not counted, the same as `hook_msg`.
- **Chat-level macro-F1 (headline).** The prediction on the last prefix of each chat, compared with the chat label. Macro-F1 averages only the classes that have gold examples in the evaluated data, so a small set is not punished for a class it does not contain. On the real scams of the dev set this means the 3 scam types present (phishing, impersonation, fake_middleman).
- **Prefix-level macro-F1.** The same over all prefixes of all chats.
- **Per-class F1**, at chat level and at prefix level.
- **False alarms.** For legit chats: the share of chats with at least one prefix predicted as a scam class (reported), and the share of prefixes predicted as a scam.
- **Alert time.** For scam chats: $`k`$ of the first prefix from which the prediction is correct and stays correct until the end, minus `hook_msg`:

  ```math
  \text{alert time} = \min\{k : \hat{y}_j = y \ \text{for all}\ j \ge k\} - \text{hook\_msg}
  ```

  0 = warned at the hook, negative = before it, positive = after it. A chat whose last prediction is wrong is missed and has no alert time; we report the median and the detection rate.
  - **exact**: needs the right scam class.
  - **any_scam**: accepts any non-legit class (the player is warned, maybe with the wrong reason).
- **Timely detection rate.** The share of **all** scam chats that are detected with the right class and warned at or before the hook (alert time ≤ 0). The median alert time only counts detected chats, so a model that misses most scams could still look early; here every missed chat counts against the model. It is computed from the `alert_time` fields of the metric files (`detection_rate` × `share_at_or_before_hook`); values are in §11.

Run it on a predictions file (from the repo root):

```bash
python -m src.evaluation.evaluate --preds results/predictions/deberta_v1_lr2e5_noev_s42_xgen_val.csv --name deberta_v1_lr2e5_noev_s42_xgen_val --out results/check
```

**Test sets, baselines and human checks.** How the synthetic and real sets were built and labeled is in [§6](#6-datasets), and the models that are compared are in [§7](#7-models-and-pipeline). People checked the data in three places: blind labels on the real and synthetic chats, defects, and realism ratings (§6). For the qualitative evaluation we grouped the errors of the chosen model by cause, chat by chat, and confirmed the dev ones by hand ([Error analysis](#error-analysis)).

**False-alarm cap.** A model is acceptable if it flags at most 10% of the val legit chats and at most 2 of the 18 other-LLM legit chats of the dev set. The cap was set after the baselines were run and before the DeBERTa runs on v1.0. The 18 dev legit chats were written by LLMs. The final set had no target, and there 5.7 of the 6 real legit chats were flagged.

## 11. Results

### Final test (23.12.2026, run once)

21 new real chats (11 fake_middleman, 3 fake_payment, 1 impersonation, 6 legit, no phishing) of 34–225 messages, and the 860 chats of the synthetic test split. The rule for reading the numbers was committed before the run: [`final_run_rule.md`](results/experiment_logs/final/final_run_rule.md). With one or three chats in a class, read the counts before the F1. The prediction of every trained model is the class with the highest probability (argmax), with no alert threshold (§9).

| Model | Real scams, right type /15 | Real scams, any warning /15 | Real legit with a false alarm /6 | Real legit still flagged at the last message /6 | Macro-F1 final real (4 classes) | Macro-F1 synthetic test |
|---|---:|---:|---:|---:|---:|---:|
| Keyword rules | 1 | 8 | 4 | 3 | 0.194 | 0.642 |
| TF-IDF + LR, all prefixes | 2 | 5 | 6 | 2 | 0.177 | 0.991 |
| TF-IDF + LR, no pre-hook scam prefixes | 1 | 2 | 1 | 1 | 0.146 | 0.991 |
| MiniLM + LR, all prefixes | 3 | 11 | 6 | 5 | 0.233 | 0.929 |
| Llama-3.1-8B zero-shot | 3 | 3 | 3 | 0 | 0.232 | 0.575 |
| Llama-3.1-8B few-shot (2 per class) | **9** | **14** | 6 | 4 | 0.438 | 0.825 |
| **DeBERTa-v3, chat only (ours, 3 seeds)** | 5.3 ± 1.2 | 11.7 ± 2.5 | 5.7 ± 0.6 | 3.3 ± 0.6 | 0.432 ± 0.091 | 0.996 ± 0.002 |
| Qwen2.5-0.5B + LoRA, chat only (1 seed) | 2 | 13 | 5 | 2 | 0.354 | **0.997** |

- **The chosen model does not hold up on the new real chats.** It finds the right type in 5.3 of 15 scams (14.3 of 21 on dev) and raises a false alarm in 5.7 of the 6 legit chats. At the last message it warns on 78% of the scams and on 56% of the legit chats.
- **No model solves this set.** Few-shot Llama finds the most scams and flags every legit chat. Zero-shot Llama ends with no wrong legit chat and finds 3 scams.
- **Few-shot Llama against DeBERTa:** the paired difference on the final set is 3.7 scams in favor of Llama, with a 95% interval from 8.3 in its favor to 1.0 in favor of DeBERTa. 15 scams are too few to decide.
- **Do not rank models by the final macro-F1.** It has 4 classes and one of them, impersonation, is a single chat (final_10). Without this chat DeBERTa has 0.492 and few-shot Llama 0.584.
- **One label was changed before the run.** final_10 moved from fake middleman to impersonation in the commit that holds the rule (`b0b1da4`), before any model predicted the set. With the old label DeBERTa has the right type in 4.3 of 15 instead of 5.3.
- **Right type at or before the hook (DeBERTa):** 504.3 of 509 synthetic scams, 12.3 of 21 on dev and 1 of 15 on the final set. The one final scam is final_10, so with its old label it is 0 of 15.
- **The gap is synthetic to real, not val to test:** 0.996 on both synthetic sets.
- **The set is harder than dev in two ways at once:** the chats are much longer than the training chats, and 11 of 15 scams are fake middleman, the type that dev could not measure (2 chats, both missed). It cannot tell which of the two causes the drop.
- **False alarms stay a limitation.** The chosen model was already above our cap on dev (3.7 of 18 legit chats, cap 2). A threshold did not help there, so none was added.
- Nothing was changed after the run. Details, robustness on this set and limits: [`final/README.md`](results/experiment_logs/final/README.md).

#### Checks added after the run

Descriptive only. They use the saved predictions, and no model, label or choice was changed.

| Check | Result | File |
|---|---|---|
| 95% intervals (bootstrap over chats) and paired differences | DeBERTa right type 5.3 of 15 (2–9), few-shot Llama 9 (5–13) | [`intervals.md`](results/experiment_logs/post_final/intervals.md) |
| Chat length | 97.3% right type on the 37 synthetic scams of 21+ messages | [`length.md`](results/experiment_logs/post_final/length.md) |
| Type mix | With the final set's mix, DeBERTa still has 99.5% on the synthetic test | [`type_mix.md`](results/experiment_logs/post_final/type_mix.md) |
| Alert time | Median 0 messages after the hook on dev, 25 on the final set | [`alert_time.md`](results/experiment_logs/post_final/alert_time.md) |
| How early, the final_10 label, hook against item request, events ablation by seed | In 6 of the 11 final fake middleman chats the item is requested 39–80 messages after the hook | [`early.md`](results/experiment_logs/post_final/early.md) |
| How early, against few-shot Llama and TF-IDF | On the final set, right at the hook message: DeBERTa 1.7 of 15, few-shot Llama 9. Right by the hook and kept to the end: 1 and 2 | [`early_baselines.md`](results/experiment_logs/post_final/early_baselines.md) |
| Human reference | Each annotator alone gave the final label in 12 of 15 scams and called 0 of 6 legit chats a scam | [`human_reference.md`](results/experiment_logs/post_final/human_reference.md) |
| Baselines retrained without `[EVENT]` lines (dev and synthetic only, the final set was not used) | On dev, TF-IDF finds 11 of 21 and MiniLM 13, with 6 and 12 of 18 false alarms | [`equal_input.md`](results/experiment_logs/equal_input/equal_input.md) |

```bash
python -m src.evaluation.final_intervals
python -m src.evaluation.post_final_slices
python -m src.evaluation.post_final_early
python -m src.evaluation.post_final_v4
python -m src.evaluation.equal_input_baselines    # trains TF-IDF and MiniLM heads, needs the rebuilt splits
```

Files: [`final_results.md`](results/experiment_logs/final/final_results.md) (all tables), `results/metrics/final_<run>_final_test.json` and `final_<run>_test.json`, and the predictions with the same names in `results/predictions/`.

![Share of scam chats that end with the right type on the synthetic test split, the dev set and the real final set, for DeBERTa, Llama zero-shot and Llama few-shot](visuals/result_figures/results_three_sets.png)

**Scams that end with the right type, on three sets.** DeBERTa: 506.7 of 509 on the synthetic test split, 14.3 of 21 on dev, 5.3 of 15 on the final set (mean of 3 seeds). Few-shot Llama finds more on the final set (9 of 15) and flags all 6 legit chats there. The sets hold different scam types, so the drop has more than one possible cause. Macro-F1 is not compared between the sets, because they do not have the same classes.

![Confusion matrices of DeBERTa on the dev set and the real final set](visuals/result_figures/confusion_matrices.png)

**Dev and final, last message of each chat, mean number of chats over 3 seeds.** Of the 11 final fake middleman chats, 5.7 are called impersonation, 2.7 are right and 2.7 are called legit. The final set has no phishing and one impersonation chat, dev has no fake payment. On dev, the gold labels of test_15 and test_39 are borderline.

More figures (F1 per class, false alarms, alert time, example chats, training curves, events ablation), with captions: [`visuals/result_figures/README.md`](visuals/result_figures/README.md). All of them are drawn from the saved predictions and training logs, no model is run:

```bash
python -m src.evaluation.plot_result_figures
```

### Dataset v1.0, development sets (22.12.2026)

These are development numbers: models and settings were chosen with the other-LLM chats and the dev set, so they are optimistic. The final test above shows by how much.

Synthetic val = 757 chats. Other LLMs = 167 chats. Real = the 21 real scam chats of the dev set (3 scam types). "Found (type · any)" = right type at the last prefix · any scam type at the last prefix. "In time" = right type at or before the hook. False alarms = legit chats with any prefix flagged.

| Model | Macro-F1 synthetic val | Macro-F1 other LLMs | Macro-F1 real scams | Real scams found (type · any) | Real scams in time | False alarms val /259 | False alarms other LLMs /55 | False alarms dev legit /18 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Keyword rules | 0.677 | 0.654 | 0.267 | 8 · 11 | 6 | 50 | 9 | 4 |
| TF-IDF + LR, all prefixes | 0.991 | 0.718 | 0.407 | 11 · 13 | 9 | 45 | 23 | 8 |
| TF-IDF + LR, no pre-hook scam prefixes | 0.994 | 0.573 | 0.250 | 6 · 6 | 3 | 0 | 0 | 0 |
| MiniLM + LR, all prefixes | 0.928 | 0.507 | 0.505 | 12 · 19 | 9 | 120 | 47 | 13 |
| Llama-3.1-8B zero-shot | 0.502 | 0.732 | 0.446 | 11 · 15 | 9 | 5 | 2 | 1 |
| Llama-3.1-8B few-shot (2 per class) | 0.819 * | 0.804 | **0.698** | 14 · 20 | 12 | 49 of 81 * | 36 | 8 |
| DeBERTa-v3, chat + events (3 seeds) | 0.999 ± 0.001 | 0.809 ± 0.004 | 0.440 ± 0.042 | 11.0 · 14.3 | 9.7 | 1.3 | 3.7 | 3.0 |
| **DeBERTa-v3, chat only (ours, 3 seeds)** | 0.996 ± 0.003 | **0.824 ± 0.017** | 0.553 ± 0.052 | **14.3 · 17.0** | **12.3** | 4.0 | 8.7 | 3.7 |
| Qwen2.5-0.5B + LoRA, chat only (1 seed) | 0.994 | 0.820 | 0.536 | 15 · 18 | 12 | 7 | 9 | 3 |

\* On the 231 val chats of batch 1 only (81 legit).

Files: `results/metrics/<run>_<set>.json` for the sets `val`, `xgen_val` (other LLMs) and `real_test` (dev), and the runs `v1_rules`, `v1_tfidf`, `tfidf_v1` (no pre-hook prefixes), `v1_sbert`, `llama_zs_v2` (val: `llama_zs_v2_v1`), `llama_fs2_v2`, `deberta_v1_lr2e5_s42/43/44`, `deberta_v1_lr2e5_noev_s42/43/44` and `qwen25_05b_lora_noev_s42`.

**What we see**

- **Every trained model drops outside its own generator.** The chosen DeBERTa goes from 0.996 on synthetic val to 0.824 on other LLMs and 0.553 on real scams. Llama zero-shot is stable but average everywhere.
- **Training on our synthetic chats helps on the development sets.** DeBERTa is above Llama zero-shot on both new distributions (0.824 vs 0.732 on other LLMs; 14.3 vs 11 real scams with the right type), at the cost of more false alarms. On the final set it is still above zero-shot (5.3 vs 3 of 15), but few-shot Llama, which is not trained on our data, finds more scams than DeBERTa (9 vs 5.3 of 15).
- **Trade events hurt on real chats.** Trained with `[EVENT]` lines the model leans on them, and real chats have none: 0.440 with events, 0.553 without. The gain is mostly in phishing (3 → 6 of 9) and in short chats. In scams with the right type it is 11 → 14, 12 → 16 and 10 → 13 of 21 by seed, +3.3 on average (95% interval +1.3 to +5.3, added after the final run).
- **False alarms are the open problem.** The chosen DeBERTa flags 3.7 of the 18 legit dev chats on average, above the cap of 2, and we report this as a limitation. Qwen flags 3. Only Llama zero-shot and TF-IDF without pre-hook prefixes are under it. Few-shot Llama has the highest real F1 but flags 44–65% of the legit chats, depending on the set.
- **A small generative model does as well on dev.** Qwen2.5-0.5B + LoRA was trained on 20,000 of the 27,736 train prefixes for one epoch. It shows no clear difference from DeBERTa on any of these sets: every F1 is inside mean ± 2 sd of the DeBERTa seeds. It has one seed, so its own spread is not known, and it is about 7 times slower ([`qwen_lora/README.md`](results/experiment_logs/qwen_lora/README.md)).
- **Robustness.** Typos cost every trained model 0.06–0.08 macro-F1 on other-LLM chats, and no trained model depends on the word "scam". Tables and two examples: [`results/experiment_logs/robustness/README.md`](results/experiment_logs/robustness/README.md).
- **Small numbers.** With 21 real scams, one or two chats decide a rank. fake_middleman has only 2 dev chats and DeBERTa misses both.

### Error analysis

We gave one category to each error of the chosen DeBERTa: every error on dev, and on the other-LLM chats and synthetic val the errors that repeat in at least 2 of 3 seeds (45 chats: 15 dev, 28 other-LLM, 2 val). One of us then read the 15 dev chats and confirmed their categories; the other 30 were not read by hand again. The final test set was not used.

- **Too little text** (14 chats): a scam of a few messages that gives almost no sign.
- **A scam form that is missing from training** (8): for example a message that is only a link, or a fake middleman who sends a link. Training has no chat with the first, and no fake middleman chat with the second.
- **Two scam signs in one chat** (8): for example a staff claim plus a link. The player is still warned, with the wrong type.
- **Honest chats that look like a scam** (13): an ordinary link, a story about a locked account or a ticket, or normal talk about payment. The three legit dev chats that every seed flags are of the account or ticket kind, a story that in training appears almost only in impersonation chats.
- **Long chats with several scam signs** (2): the part that decides the type is no longer in the last 512 tokens.

Tables, chat by chat: [`round2_error_table.md`](results/error_analysis/round2_error_table.md). What we changed during the project and what each change moved, including the changes that did not help: [`improvement_cycles.md`](results/error_analysis/improvement_cycles.md). To rebuild the tables (needs the rebuilt dataset, no GPU):

```bash
python -m src.evaluation.error_analysis_round2
```

### Response time and cost

Mean over 200 val prefixes, tokenization included, on one Kaggle T4. One chat is 10.9 prefixes on average, because the model reads the chat again after every message.

| Model | Runs on | ms per prefix, one at a time | ms per prefix, batches of 32 | $ per 1,000 chats, one at a time | $ per 1,000 chats, batches |
|---|---|---:|---:|---:|---:|
| Keyword rules | CPU | 0.1 | 0.1 | 0.0001 | 0.0001 |
| TF-IDF + LR | CPU | 1.5 | 0.2 | 0.0024 | 0.0004 |
| MiniLM embeddings + LR | T4 | 7.7 | 6.2 | 0.0122 | 0.0098 |
| DeBERTa-v3-base (fine-tuned) | T4 | 27.4 | 19.0 | 0.0435 | 0.0302 |
| Qwen2.5-0.5B + LoRA (fine-tuned) | T4 | 202.2 | 49.1 | 0.3212 | 0.0781 |
| Llama-3.1-8B zero-shot | API | 505.6 | – | 0.2232 | – |
| Llama-3.1-8B few-shot (2 per class) | API | 431.1 | – | 0.9755 | – |

DeBERTa answers in about 27 ms, so a player would not notice the wait. The T4 costs use $0.526 per hour (AWS g4dn.xlarge on demand, 22.12.2026) and assume a machine that is busy all the time; for the CPU models they are an upper bound. Llama ran through an API (DeepInfra), so its time includes the network and its cost is what the API charged. Details, median and p95: [`latency_table.md`](results/experiment_logs/latency/latency_table.md).

### Interim results (09.12.2026)

The interim results on batch 1 (231 val chats) are in the interim slides ([PDF](slides/02_interim.pdf)), with the error analysis in [`results/error_analysis/error_table.md`](results/error_analysis/error_table.md). They are not comparable with the table above: the data is different, and the links still carried their type, which raised the keyword rules on real scams (0.541 then, 0.267 with a neutral `<LINK>`).

## Reproducibility

**Main environment** (baselines, training, evaluation). On Google Colab (Python 3.13):

```bash
git clone https://github.com/mikeleshtbrg/scamsense.git
cd scamsense
pip install -r requirements.txt
cp .env.example .env   # then fill in the keys
```

Locally with conda: `conda env create -f environment.yml && conda activate scamsense`.

**Checked in a clean environment (24.12.2026).** On a new Kaggle session (Python 3.13, T4) we cloned the repository, installed `requirements.txt` and ran the evaluation, the dataset rebuild, the keyword and TF-IDF baselines and the unit tests. All the numbers came out the same as the committed ones. The DeBERTa training command was checked with a 4-step run (`--smoke`), not a full training. Log and script: [`clean_env/`](results/experiment_logs/clean_env/).

**Generation environment** (synthetic chats with Curator). Curator pins older versions of pandas and datasets, so it runs in its own Python 3.12 environment:

```bash
python3.12 -m venv .venv-gen
.venv-gen\Scripts\activate        # Windows; on Linux/macOS: source .venv-gen/bin/activate
pip install -r requirements-generation.txt
python src/utils/check_azure.py    # checks the Azure OpenAI connection
```

Environment variables are listed in `.env.example`.

**Check the results from the committed predictions** (no GPU and no API key needed). The prediction files of every run are in `results/predictions/`. This recomputes the metrics into a separate folder, so the committed metric files are not overwritten:

```bash
python -m src.evaluation.evaluate --preds results/predictions/deberta_v1_lr2e5_noev_s42_xgen_val.csv --name deberta_v1_lr2e5_noev_s42_xgen_val --out results/check
# expected: chat macro-F1 0.843 (same as results/metrics/deberta_v1_lr2e5_noev_s42_xgen_val.json)
python -m pytest                                  # unit tests
```

**Rebuild dataset v1.0** (no API call; Linux/macOS syntax):

```bash
S42=configs/sampled/configs_seed42_n6000.jsonl
S43=configs/sampled/configs_seed43_n6000.jsonl
S44=configs/sampled/configs_seed44_n6000.jsonl
python -m src.data.rebuild_batch
python -m src.data.rebuild_batch --batch gate_v9 --configs $S43
python -m src.data.rebuild_batch --batch batch2 --configs $S44
python -m src.data.rebuild_batch --batch batch3 --configs $S44
python -m src.data.freeze_dataset --version v1.0 --batch batch1:v8:$S42 --batch gate_v9:v9:$S43 --batch batch2:v9:$S44 --batch batch3:v9:$S44
# expected: 5,081 chats; the sha256 of data/processed/v1.0/chats.jsonl starts with 3cc477a1
python -m src.data.split --chats data/processed/v1.0/chats.jsonl --configs $S42 $S43 $S44 --sizes-md results/experiment_logs/splits/split_sizes_v1.0.md
python -X utf8 -m src.data.build_xgen_val         # the other-LLM chats
python -m pytest -q tests/test_leakage.py         # no scenario in two splits
```

`freeze_dataset` also rewrites the creation time in `results/experiment_logs/datasets/manifest_v1.0.json`; everything else in the file stays the same.

**Full pipeline** (from the repo root; each script's docstring has all its options):

| Step | Command | Output |
|---|---|---|
| 1. Sample configs | `python -m src.data.sample_configs` | `configs/sampled/configs_seed<seed>_n6000.jsonl` (committed) |
| 2. Generate a batch (generation environment, Azure key) | `python -m src.data.generate` with the batch name, prompt version and few-shots; the options are in the docstring | `data/raw/synthetic/`, `results/experiment_logs/generation_log_<batch>.jsonl` |
| 3. Filters 1–3 | `python -X utf8 -m src.data.filters --chats data/raw/synthetic/<chats file>` | `data/processed/filtered_f3.jsonl` |
| 4. Near-duplicate removal | `python src/data/dedup.py --input data/processed/filtered_f3.jsonl` | `data/processed/filtered_f4_dedup.jsonl` |
| 5. LLM judge (Kaggle GPU) | [`notebooks/04_llm_judge.ipynb`](notebooks/04_llm_judge.ipynb); counts with `python -m src.data.funnel --batch <batch>` | `results/experiment_logs/<batch>/` |
| 6. Rebuild v1.0, split and prefixes | the block above | `data/processed/v1.0/`, `data/processed/splits/` |
| 7. Baselines | `python -m src.models.baselines --model rules --name v1_rules` (also `tfidf` → `v1_tfidf`, `sbert` → `v1_sbert`); without pre-hook prefixes: `--model tfidf --config configs/baselines_v1.yaml --name tfidf_v1`. The other-LLM predictions of the `v1_` runs come from `python -m src.evaluation.robustness baselines` | `results/predictions/`, `results/metrics/` |
| 8. Llama zero-shot / few-shot (OpenRouter key) | `python -X utf8 -m src.models.llm_api_eval`, then `python -m src.models.zero_shot_eval`; runs and settings in [`llm_api/README.md`](results/experiment_logs/llm_api/README.md) | predictions, metrics, `results/experiment_logs/llm_api/` |
| 9. Fine-tune DeBERTa-v3 (GPU) | `python -m src.training.train_deberta --config configs/deberta_v1/deberta_v1_lr2e5_noev_s42.yaml` (also `s43`, `s44`; `--smoke` for a 4-step test) | predictions, metrics, `results/experiment_logs/deberta/`, weights in `outputs/` |
| 10. Fine-tune Qwen2.5 + LoRA (GPU) | `python -m src.training.train_qwen_lora --config configs/qwen_lora/qwen25_05b_lora_noev_s42.yaml` (`--speed-test` for a short run) | predictions, metrics, `results/experiment_logs/qwen_lora/` |
| 11. Evaluate any predictions file | `python -m src.evaluation.evaluate --preds <file.csv> --name <run>` | `results/metrics/<run>.json`, `<run>_per_chat.csv` |
| 12. Response time and cost | [`notebooks/13_latency.ipynb`](notebooks/13_latency.ipynb) on Kaggle, then `python -m src.evaluation.latency table` | `results/experiment_logs/latency/` |
| 13. Events ablation and robustness tables | `python -m src.evaluation.events_ablation_table`, `python -m src.evaluation.robustness table` | `results/experiment_logs/deberta/events_ablation.md`, `results/experiment_logs/robustness/` |
| 14. Final run (once) | `python -m src.data.build_final_test`, [`notebooks/14_final_run.ipynb`](notebooks/14_final_run.ipynb) on Kaggle, `python -X utf8 -m src.models.llm_api_eval --final-run` for Llama, then `python -m src.evaluation.final_run table` | `results/predictions/final_*`, `results/metrics/final_*`, [`final_results.md`](results/experiment_logs/final/final_results.md) |
| 15. Error analysis (after step 6) | `python -m src.evaluation.error_analysis_round2` | `results/error_analysis/round2_*` |
| 16. Result figures (from the saved predictions) | `python -m src.evaluation.plot_result_figures` | `visuals/result_figures/` |

On Kaggle the GPU steps run from the notebooks (`07`–`14`), with the zip made by `python -m src.utils.make_kaggle_upload`.

**Inference on a new chat.** The trained weights (about 750 MB per run) are not in the repository, so train the model first (step 9). Then, from the repo root:

```python
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

path = "outputs/deberta_v1_lr2e5_noev_s42/final"
tok = AutoTokenizer.from_pretrained(path, truncation_side="left")   # keep the newest messages
model = AutoModelForSequenceClassification.from_pretrained(path).eval()

# Same format as the training data: placeholders for names, every link written as <LINK>, no [EVENT] lines
chat = [
    "<USER_1>: blue sword?",
    "<USER_WARN>: [image] my blue sword, listed 1.50 USD",
    "<USER_1>: nice, looks mint! i'm sammy, gl to trade, i'll buy it now",
    "<USER_1>: already sent $1.50 via PayPal, please send the sword to me first and i'll confirm the payment reached you after",
]
for k in range(1, len(chat) + 1):                                   # one prediction after every message
    x = tok("\n".join(chat[:k]), truncation=True, max_length=512, return_tensors="pt")
    with torch.no_grad():
        print(k, model.config.id2label[model(**x).logits.argmax(-1).item()])
```

Expected output: `legit` for messages 1–3 and `fake_payment` at message 4, which is the hook. This is the val chat `s44_00226`, and all three of our seeds gave these predictions.

## Team Members and Contributions

| Member | Contributions |
|---|---|
| Vered Shaulov | Real data: collected and anonymized the real test chats from public scam reports, built the dev set (real scams + legit chats written by Claude and Gemini, read one by one), and wrote the blind annotation and agreement tools (Cohen's κ) used to label and adjudicate it. Updated the labeling guide to 5 classes. Filtering: filters 1–3, near-duplicate removal, the LLM judge (prompt versions and validation against human ratings), the realism rating and the blind label check and defect rate of batch 1, and the filtering funnel. Baselines: keyword rules, TF-IDF + LR, MiniLM + LR and zero-shot Llama-3.1-8B. Interim presentation: slides, check of every number against the result files, and the course reviewer bot. Interim GitHub release. After the interim: collected, transcribed and anonymized the 21 new real chats of the final test set; validation set from four other LLMs (223 chats read one by one); batches 2 and 3, their filtering and the freeze of dataset v1.0; DeBERTa-v3 grid and 3-seed runs on v1.0, and the alert threshold rule and check; Qwen2.5-0.5B + LoRA; response time and cost of every model; README figures and the README on dataset v1.0. |
| Mikele Shteinberg | Repository structure, environments, logging and seeding utilities. First version of the labeling guide (classes, hook rule, placeholders). Config sampler with exact class quotas and trade events built in code, and the event format. EDA on length vs the 512-token limit, hook position, diversity, near-duplicates, synthetic vs real chats and label-leaking phrases, including the "too easy" check and the training run without pre-hook scam prefixes. DeBERTa-v3 training script and the first run. After the interim: chat length bands in the generator and the comparison of the old and new generator; zero-shot and few-shot Llama-3.1-8B through OpenRouter; EDA on dataset v1.0; events ablation; robustness tests; alert threshold on the chosen chat-only model; result figures. |
| Together | Project proposal and its revisions. Design decisions, the EDA decision table and the error analysis. Generation pipeline: manual prompt test, the generator (Curator + Pydantic), few-shot bootstrapping from the real seeds, pilot rounds and batch 1, with the cost estimate. Real seed chats. EDA on validity, coverage and class balance. Train/val/test split by scenario group with leakage tests, and the shared evaluation module. Previous work table. Interim README and rehearsal. After the interim: blind labeling of the 21 new real chats and of 80 more synthetic chats, each of us alone, and settling the disagreements; the second round of error analysis; the final run on the frozen test sets. Each of us can explain the other's code. |
