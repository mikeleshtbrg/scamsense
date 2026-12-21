# ScamSense: Catching Scams in In-Game Trading Chats

LLM4NLP course project · Vered Shaulov, Mikele Shteinberg

## 1. Overview

Players trade skins and items on Steam, Roblox and Discord, and scams look like normal trades that build up over several messages. ScamSense reads the first messages and trade events of a chat and predicts **legit** or one of **4 scam types** (fake middleman, fake payment, phishing link, impersonation of a known person or of official staff). The goal is to warn the player before they act. The main model is DeBERTa-v3-base, fine-tuned on synthetic chats and evaluated on real public scam chats. All data is in English.

**Status (interim release, 09.12.2026):** batch 1 of the synthetic data is generated and filtered (2,000 generated, 1,581 kept), four baselines and a first DeBERTa-v3 run are evaluated. So far the models do much better on synthetic chats than on real ones, and simple keyword rules are still the best model on the real scam chats. Results are in [§11](#11-results).

## 2. Repository Structure

```
scamsense/
├── README.md, requirements.txt, requirements-generation.txt,
│   environment.yml, LICENSE, .env.example, .gitignore
├── slides/                  # 01_proposal, 02_interim (PPTX + PDF); final added at the end
├── docs/                    # labeling guide and its change log, event format
├── src/
│   ├── data/                # config sampling, generation, filters, dedup, judge input, splits, prefixes
│   ├── models/              # keyword rules, TF-IDF, MiniLM baselines; zero-shot LLM
│   ├── training/            # DeBERTa-v3 fine-tuning
│   ├── evaluation/          # macro-F1, false alarms, alert time, label agreement, defect rate
│   └── utils/               # seeding, logging, compute budget, API checks, README figures
├── notebooks/               # 01 EDA, 02 baselines, 03 experiments, 04 LLM judge, 05 zero-shot Llama, 06 error analysis
├── data/
│   ├── raw/                 # synthetic/ (generated, not committed); real/ is never committed
│   ├── processed/           # filtered chats and splits (not committed, rebuilt from logs)
│   └── samples/             # small anonymized samples (see §6)
├── configs/                 # attribute space, sampled configs, prompts, few-shots, splits, model configs
├── results/                 # metrics/, predictions/, experiment_logs/, error_analysis/, figures/
├── visuals/                 # visual_abstract.png, pipeline.png, result_figures/, fonts/
└── tests/
```

**Slides:** proposal ([PPTX](slides/01_proposal.pptx), [PDF](slides/01_proposal.pdf)) · interim ([PPTX](slides/02_interim.pptx), [PDF](slides/02_interim.pdf)).

## 3. Project Motivation

Trading items between players is part of many online games. Items such as CS2 skins, Team Fortress 2 hats or Roblox limiteds are worth real money, and trades are agreed in private chats on Steam, Discord or in the game. This makes the trading chat a common place for scams: a fake "middleman" who keeps the item, a fake payment receipt, a link to a fake trade site that steals the account, or someone posing as a friend or as support staff.

A trading scam is hard to catch from one message. Most of the chat looks like an honest trade, and the harmful request (send the item first, open a link, add a "rep") comes only after some trust is built. Keyword filters see single messages and react to words, and reports and bans come after the item is already gone.

ScamSense aims to warn the player **during** the chat, at or before the message that asks for the harmful action, and to say which kind of scam it is, while raising few false alarms on honest trades. There is no public dataset of labeled in-game trading chats, so we generate a synthetic training set with an LLM and evaluate on real scam chats collected from public reports.

## 4. Problem Statement

**Input.** A chat between two players (sometimes a third account joins) on a game or trading platform. The chat is a list of messages $`m_1, \dots, m_n`$, with trade events (friend request, trade offer, account age) as `[EVENT]` lines in time order. The model sees a **prefix**: messages $`m_1, \dots, m_k`$ and the events up to message $`k`$, never anything after it.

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

ScamSense reads a trading chat message by message (with its trade events) and gives one of 5 classes for every prefix, so the player can be warned at or before the harmful request (the hook). The main model, DeBERTa-v3-base, is trained only on synthetic chats: GPT-5-mini writes each chat from a sampled config, and code checks, near-duplicate removal and an LLM judge filter it (dataset v1.0, 5,081 chats). Every model is scored with the same code on synthetic chats, on chats from 4 other LLMs and on real scam chats from public reports, with macro-F1, false alarms on legit chats and alert time.

## 6. Datasets

| Dataset | Source | Size | In the repo | Use |
|---|---|---|---|---|
| Synthetic batch 1 | Generated by us with GPT-5-mini (Azure OpenAI) | 2,000 generated → 1,581 kept | Generation log only: [`results/experiment_logs/generation_log_batch1.jsonl`](results/experiment_logs/generation_log_batch1.jsonl) | Train / val / test |
| Real seed chats | Public scam reports (Reddit, Steam Community, EpicNPC, Discord screenshots) | 8 chats, scam only | [`data/samples/seeds/seeds_v1.jsonl`](data/samples/seeds/seeds_v1.jsonl) | Starting examples for the few-shot bootstrapping |
| Dev set (real scams + other-LLM legit) | 21 real scam chats from public reports + 18 legit chats written by Claude and Gemini | 39 chats, 782 prefixes | [`data/samples/real_test/real_test_v2.jsonl`](data/samples/real_test/real_test_v2.jsonl) (file name from before it became a dev set) | Synthetic → real evaluation |
| Judge validation set | Pilot and few-shot rounds, rated by hand | 290 chats | [`data/samples/judge_eval.jsonl`](data/samples/judge_eval.jsonl) | Validating the LLM judge |
| Manual prompt test | One chat per class written with the first prompt in Claude / Gemini | 5 chats | [`data/samples/manual/`](data/samples/manual/) | Shows the prompt works |

**Classes.** 5 classes: `legit`, `fake_middleman`, `fake_payment`, `phishing`, `impersonation` (a known person or official staff). Definitions, the hook rule and edge cases are in [`docs/labeling_guide.md`](docs/labeling_guide.md) (current version v0.6; changes in [`docs/labeling_guide_changelog.md`](docs/labeling_guide_changelog.md)).

### Synthetic batch 1

- **How it is made.** 6,000 configs are sampled with seed 42 from [`configs/attribute_space.yaml`](configs/attribute_space.yaml) (40% legit, 15% per scam class). Each config fixes the label and the hook message before any text is written. GPT-5-mini writes the chat from the config with generation prompt v8 and 2 few-shot chats per class. Details in §8.
- **Fields.** Every chat keeps its `config_id`, `label`, `hook_msg`, sampled attributes (game, tactic, victim reaction, item value, style, length), `events` and `messages`. Every generation request is logged with its prompt, model, raw output, seed and token usage.
- **Filtering.** 2,000 generated → 1,998 after filters 1–3 (schema, consistency, text) → 1,940 after near-duplicate removal (SBERT cosine > 0.9 in the same class) → 1,581 after the LLM judge (Gemma 4 12B). Counts per class: [`results/experiment_logs/batch1/funnel_batch1.csv`](results/experiment_logs/batch1/funnel_batch1.csv).
- **Class balance after filtering.** legit 671, fake_middleman 219, fake_payment 207, phishing 245, impersonation 239.
- **Splits.** Split by scenario group (label + game + tactic, plus legit subtype or person/staff), so the same scenario never appears in two splits. 144 groups, target 70/15/15. Then every chat is cut into prefixes; prefixes over 512 DeBERTa-v3 tokens keep the newest 512 (738 prefixes cut).

| split | legit | fake_middleman | fake_payment | phishing | impersonation | total |
|---|---:|---:|---:|---:|---:|---:|
| train (chats) | 489 | 159 | 150 | 163 | 153 | 1,114 |
| val (chats) | 81 | 27 | 27 | 48 | 48 | 231 |
| test (chats) | 101 | 33 | 30 | 34 | 38 | 236 |
| train (prefixes) | 6,371 | 1,809 | 1,838 | 2,166 | 1,906 | 14,090 |
| val (prefixes) | 1,047 | 347 | 339 | 645 | 581 | 2,959 |
| test (prefixes) | 1,285 | 466 | 370 | 399 | 457 | 2,977 |

  Source: [`results/experiment_logs/splits/split_sizes.md`](results/experiment_logs/splits/split_sizes.md). DeBERTa trains on all legit prefixes and on scam prefixes from the hook onward (9,890 prefixes); val and test keep every prefix.
- **Access.** The chats files in `data/raw/` and `data/processed/` are not committed. `python -m src.data.rebuild_batch` rebuilds them, with no API call, from the committed generation log and the filter, near-duplicate and judge decisions in `results/experiment_logs/batch1/` (see Reproducibility).
- **Judge check.** On 50 chats rated for realism (1–5) by both of us, the two human raters agree moderately (Spearman 0.49, 90% within one point), but the LLM judge does not follow either of us (Spearman 0.06 and 0.07) and gives almost every chat a 5. So the judge is used for the label and hook checks, not as a measure of quality ([`results/metrics/judge_validation.json`](results/metrics/judge_validation.json)).
- **EDA.** All plots and the decision taken after each one are in [`notebooks/01_data_exploration.ipynb`](notebooks/01_data_exploration.ipynb); the figures are in [`results/figures/`](results/figures/).
- **License.** Generated by us; released with the repository under the MIT license.

### Real chats (seeds and dev set)

- **Source.** Scam reports that players posted publicly (screenshots and quoted chats). Transcribed by hand and anonymized; raw transcripts are never committed (`data/raw/real/` is in `.gitignore`).
- **Seeds** (`seeds_v1.jsonl`, 8 chats): fake_middleman 3, fake_payment 1, phishing 2, impersonation 2 (staff). Scam only: the chats that looked legit in the reports turned out to be scam attempts, so all legit examples are generated.
- **Dev set** (`real_test_v2.jsonl`, 39 chats): real phishing 9, impersonation 10, fake_middleman 2, fake_payment 0; plus 18 legit chats written by other LLMs (`source = synthetic_other`) and read one by one. No dev chat is a seed or a few-shot example. Labels and hooks were set by blind double labeling (Cohen's κ = 0.31 on the 21 real chats, see [`results/metrics/real_kappa.json`](results/metrics/real_kappa.json)) and adjudication ([`real_test_v2_adjudication.csv`](data/samples/real_test/real_test_v2_adjudication.csv)).
- **License.** The real chats are short, anonymized excerpts of scam reports that players posted publicly. They are shared for research and teaching only and are not covered by the repository's MIT license; the original posts belong to their authors.
- **Fields.** `id`, `source`, `platform`, `label`, `legit_subtype`, `impersonated` (person / staff), `hook_msg`, `notes`, `chat`. Real chats have no `[EVENT]` lines, because the reports show no events.

### Placeholders

Names, accounts and links are replaced in real and synthetic chats alike:

| Placeholder | Meaning |
|---|---|
| `<USER_WARN>` | The player we warn (the potential victim) |
| `<USER_1>`, `<USER_2>`, … | Everyone else, numbered by first appearance |
| `<LINK_OFFICIAL>` | A real official site, listing or staff profile |
| `<LINK_LOOKALIKE>` | A link that imitates an official one |
| `<LINK_CHECK>` | A link we could not verify (real chats only) |
| `<REDACTED>` | Personal data removed from a real chat: emails, account names, IDs, other contact details |
| `[image]` | A picture was sent here (screenshot, item photo, receipt); the content is not transcribed |
| `[EVENT] …` | A trade event on its own line, e.g. `[EVENT] friend_request sender=other account_age=new` ([`docs/event_format.md`](docs/event_format.md)) |

### Limitations

- The real set is small (21 scam chats, 3 of 4 scam types, no fake_payment, 2 fake_middleman) and it guided the EDA, so it is used as a dev set. The final test uses new real chats that stay unseen until the model is frozen.
- No real legit trade chat was found, so false alarms are measured on generated legit chats only.
- After the judge, 17% of batch 1 chats are still defective in a blind audit of 70 chats (95% CI 10–28%, target under 10%): mostly wrong items or prices and roles that flip ([`results/metrics/defect_rate_batch1.json`](results/metrics/defect_rate_batch1.json)).
- Synthetic chats repeat some phrases and openers, which a classifier can learn as shortcuts (see §11).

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
| Llama-3.1-8B zero-shot | none | Instruct model, 4-bit NF4, greedy decoding; prompt with the 5 class definitions, answer as JSON |
| **DeBERTa-v3-base (ours)** | train prefixes | Full fine-tuning with a 5-class head ([`src/training/train_deberta.py`](src/training/train_deberta.py), [`configs/deberta.yaml`](configs/deberta.yaml)) |

**Why these models.** Each one answers a different question. The keyword rules ask whether a simple filter is enough. TF-IDF asks whether the words alone separate the classes, and shows when the model learns the generator's wording. MiniLM asks whether frozen sentence embeddings are enough without fine-tuning. Llama zero-shot asks how far a general instruction model gets without our data: it is not fine-tuned on our synthetic chats. DeBERTa-v3 is an encoder, which suits a classification task better than a generative model, and it is small enough to fine-tune on one free GPU; it asks whether training on our synthetic chats helps. Checkpoints: `microsoft/deberta-v3-base`, `sentence-transformers/all-MiniLM-L6-v2`, `meta-llama/Llama-3.1-8B-Instruct`. The comparison with previous work is in the interim slides ([PDF](slides/02_interim.pdf)).

## 8. Data Augmentation and Generation

1. **Sample a config** ([`src/data/sample_configs.py`](src/data/sample_configs.py)): label, game / platform (CS2, Dota 2, TF2, Rust, Roblox, Discord), tactic, victim reaction, item value, style, length (1–5, 6–20 or 21–35 messages, the same shares in every class), hook position (from message 1), image, and for some classes a pretext or a story.
2. **Build trade events in code** (friend request, trade offer, account age).
3. **Fill the generation prompt** (v8: [`configs/prompts/generation_prompt.md`](configs/prompts/generation_prompt.md); earlier versions in the same folder) with the config and 2 few-shot chats per class ([`configs/fewshots_v2.json`](configs/fewshots_v2.json)). The few-shots were picked by bootstrapping from the real seeds over 3 rounds. The class name is never in the prompt.
4. **GPT-5-mini writes the chat** through Azure OpenAI with Curator ([`src/data/generate.py`](src/data/generate.py)); about $5 for 2,000 chats.
5. **Code checks** (schema, placeholders, events, length ±1) with up to 3 retries; every request and answer is logged.
6. **Filters**: filters 1–3 ([`src/data/filters.py`](src/data/filters.py)), near-duplicate removal ([`src/data/dedup.py`](src/data/dedup.py)), then an LLM judge (Gemma 4 12B, 4-bit, on Kaggle) that never sees the label: a chat is kept if the judge gives the same label and hook, realism ≥ 4, and code checks pass.

## 9. Training Process

First DeBERTa-v3-base run (interim, preliminary): 1 epoch, learning rate 2e-5, batch 8 with gradient accumulation 2, fp16, max length 512 keeping the newest tokens, no class weights, seed 42, one T4 GPU on Kaggle (4.2 min per epoch). Optimizer AdamW (the Hugging Face Trainer default), weight decay 0.01, linear schedule with 10% warmup, cross-entropy loss. With one epoch there is no checkpoint selection: the model after the epoch is evaluated, and its weights are not saved. Trained on 9,890 prefixes: all legit prefixes and scam prefixes from the hook onward. The training log is in [`results/experiment_logs/deberta/`](results/experiment_logs/deberta/), the plan for the full runs in [`results/experiment_logs/training_plan.md`](results/experiment_logs/training_plan.md).

## 10. Evaluation and Metrics

Every model writes one row per prefix (`chat_id`, `k`, `y_true`, `y_pred`, `hook_msg`, optional `source`) to `results/predictions/<run>.csv`. [`src/evaluation/evaluate.py`](src/evaluation/evaluate.py) computes the metrics below and saves them to `results/metrics/<run>.json` and `<run>_per_chat.csv`, overall and per source (`real`, `synthetic`, `synthetic_other`).

- **`k`**: the number of messages in the prefix, counted from 1. `[EVENT]` lines are not counted, the same as `hook_msg`.
- **Chat-level macro-F1 (headline).** The prediction on the last prefix of each chat, compared with the chat label. Macro-F1 averages only the classes that have gold examples in the evaluated data, so a small set is not punished for a class it does not contain. On the real scam chats this means the 3 scam types present (phishing, impersonation, fake_middleman).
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
python -m src.evaluation.evaluate --preds results/predictions/deberta_e1_val.csv --name deberta_e1_val --out results/check
```

## 11. Results

### Interim results (09.12.2026, preliminary)

Synthetic val = 231 chats from batch 1. Real = the 21 real scam chats of the dev set (3 scam types). "Found (type · any)" = real scam chats with the right type at the last prefix · warned with any scam type. False alarms = share of legit chats with any prefix flagged.

| Model | Macro-F1 synthetic val | Macro-F1 real scams (3 types) | Real scams found (type · any) | False alarms val legit | False alarms other-LLM legit | Alert time median (val · real) |
|---|---:|---:|---:|---:|---:|---:|
| Keyword rules | 0.752 | **0.541** | 15 / 21 · 18 | 22% | 22% | 0 · 0 |
| TF-IDF + LR, all prefixes | 0.997 | 0.286 | 9 / 21 · 11 | 17% | 28% | −5 · 0 |
| TF-IDF + LR, no pre-hook scam prefixes | 0.997 | 0.196 | 5 / 21 · 7 | 0% | 0% | 0 · +1 |
| MiniLM + LR, all prefixes | 0.919 | 0.488 | 14 / 21 · 21 | 49% | 78% | −3 · 0 |
| Llama-3.1-8B zero-shot | 0.587 | 0.418 | 10 / 21 · 14 | 1% | 11% | +1 · 0 |
| DeBERTa-v3 (ours), 1 epoch, no pre-hook scam prefixes | 0.922 | 0.286 | 9 / 21 · 11 | 2% | 6% | 0 · 0 |

Files: `results/metrics/<run>_val.json` and `<run>_real_test.json` for the runs `rules`, `tfidf`, `tfidf_drop_prehook`, `sbert`, `llama_zs`, `deberta_e1`. Per-class F1: [`results/figures/baselines_per_class_f1.png`](results/figures/baselines_per_class_f1.png). Error analysis: [`results/error_analysis/error_table.md`](results/error_analysis/error_table.md).

![Per-class F1 of the baselines and the first DeBERTa run on synthetic val and on the real scam chats](results/figures/baselines_per_class_f1.png)

**Timely detection** (share of all scam chats detected with the right class at or before the hook, §10; same runs and files as above):

| Model | Synthetic val (150 scam chats) | Real scams (21 chats) |
|---|---:|---:|
| Keyword rules | 0.75 (113) | 0.57 (12) |
| TF-IDF + LR, all prefixes | 0.99 (148) | 0.33 (7) |
| TF-IDF + LR, no pre-hook scam prefixes | 0.95 (143) | 0.10 (2) |
| MiniLM + LR, all prefixes | 0.83 (124) | 0.62 (13) |
| Llama-3.1-8B zero-shot | 0.21 (31) | 0.43 (9) |
| DeBERTa-v3 (ours), 1 epoch | 0.91 (137) | 0.29 (6) |

On real scams the ranking is close to the one by macro-F1: the rules and MiniLM warn in time most often, DeBERTa in 6 of 21 chats.

**What we see so far**

- **Strong on synthetic, weak on real.** TF-IDF reaches 0.997 on synthetic val and 0.286 on real chats, and misses all 9 real phishing chats: it learned the generator's wording ("sign in" is in 98% of synthetic phishing chats and in none of the real ones).
- **Training without pre-hook scam prefixes** removes early guesses from the opening: TF-IDF false alarms drop from 17% to 0% on val and from 28% to 0% on other-LLM legit, and the median alert time moves from −5 to 0.
- **DeBERTa after 1 epoch** warns at the hook with 2% false alarms on val, but on real chats it scores 0.286 (0 of 9 phishing) and finds the right type on 9 of 21. The keyword rules reach 0.541 only with the link type given; with a neutral `<LINK>` they score 0.267. Update 14.12: the bar is the best baseline that flags at most 8 of 81 val legit and 2 of 18 other-LLM legit, set after the baselines were run: Llama-3.1-8B zero-shot, 10 of 21 real scams with the right type (link types in its prompt; `results/metrics/bootstrap_real_dev_stratified.json`).
- **Next:** generation prompt v9 with varied openers and phrases, the full dataset, and full DeBERTa runs. The goal for the final presentation is the right type on more new real scams than the bar, under the same false-alarm cap.

## Reproducibility

**Main environment** (baselines, training, evaluation). On Google Colab (Python 3.13):

```bash
git clone https://github.com/mikeleshtbrg/scamsense.git
cd scamsense
pip install -r requirements.txt
cp .env.example .env   # then fill in the keys
```

Locally with conda: `conda env create -f environment.yml && conda activate scamsense`.

**Generation environment** (synthetic chats with Curator). Curator pins older versions of pandas and datasets, so it runs in its own Python 3.12 environment:

```bash
python3.12 -m venv .venv-gen
.venv-gen\Scripts\activate        # Windows; on Linux/macOS: source .venv-gen/bin/activate
pip install -r requirements-generation.txt
python src/utils/check_azure.py    # checks the Azure OpenAI connection
```

Environment variables are listed in `.env.example`.

**Check the interim results from the committed predictions** (no GPU and no API key needed). The prediction files of every run are in `results/predictions/`. This recomputes the metrics into a separate folder, so the committed metric files are not overwritten:

```bash
python -m src.evaluation.evaluate --preds results/predictions/deberta_e1_val.csv --name deberta_e1_val --out results/check
# expected: chat macro-F1 0.922 (same as results/metrics/deberta_e1_val.json)
python -X utf8 -m src.evaluation.plot_baselines   # per-class F1 figure -> results/figures/
python -m pytest                                  # unit tests
```

**Full pipeline** (from the repo root; each script's docstring has all its options):

| Step | Command | Output |
|---|---|---|
| 1. Sample configs | `python -m src.data.sample_configs` | `configs/sampled/configs_seed42_n6000.jsonl` (committed) |
| 2. Generate batch 1 (generation environment, Azure key, about $5) | `python -X utf8 -m src.data.generate --batch batch1 --count 2000 --chunk-size 500 --fewshots configs/fewshots_v2.json --log results/experiment_logs/generation_log_batch1.jsonl --expect-prompt v8 --expect-configs-sha 88a0779b` | `data/raw/synthetic/`, generation log |
| 3. Filters 1–3 | `python -X utf8 -m src.data.filters --chats data/raw/synthetic/chats_seed42_<run>.jsonl` | `data/processed/filtered_f3.jsonl` |
| 4. Near-duplicate removal | `python src/data/dedup.py --input data/processed/filtered_f3.jsonl` | `data/processed/filtered_f4_dedup.jsonl` |
| 5. LLM judge (Kaggle GPU) | [`notebooks/04_llm_judge.ipynb`](notebooks/04_llm_judge.ipynb); counts with `python -m src.data.funnel --batch batch1` | `results/experiment_logs/batch1/kept_12b_batch1.csv`, `funnel_batch1.csv` |
| 6. Rebuild the kept chats without the API | `python -m src.data.rebuild_batch` (`--stage generated`, `filtered` or `dedup` for the earlier stages) | `data/processed/batch1_judged.jsonl` (1,581 chats) |
| 7. Split and prefixes | `python -m src.data.split --chats data/processed/batch1_judged.jsonl` | `data/processed/splits/`, `split_sizes.md` (the same sizes as §6) |
| 8. Baselines | `python -m src.models.baselines --model rules` (also `tfidf`, `sbert`); zero-shot Llama: [`notebooks/05_zero_shot_llama.ipynb`](notebooks/05_zero_shot_llama.ipynb) on Kaggle, then `python -m src.models.zero_shot_eval --kaggle-csv <downloaded csv>` | `results/predictions/`, `results/metrics/` |
| 9. Fine-tune DeBERTa-v3 (GPU) | `python -m src.training.train_deberta --config configs/deberta.yaml` (add `--smoke` for a 4-step test) | predictions, metrics, `results/experiment_logs/deberta/` |
| 10. Evaluate any predictions file | `python -m src.evaluation.evaluate --preds <file.csv> --name <run>` | `results/metrics/<run>.json`, `<run>_per_chat.csv` |

**Inference on a new chat** is not available yet: the interim DeBERTa run does not save its weights. A script that takes a new chat and returns a prediction for every prefix will come with the final model.

## Team Members and Contributions

| Member | Contributions |
|---|---|
| Vered Shaulov | Real data: collected and anonymized the real test chats from public scam reports, built the dev set (real scams + legit chats written by Claude and Gemini, read one by one), and wrote the blind annotation and agreement tools (Cohen's κ) used to label and adjudicate it. Updated the labeling guide to 5 classes. Filtering: filters 1–3, near-duplicate removal, the LLM judge (prompt versions and validation against human ratings), the realism rating and the blind label check and defect rate of batch 1, and the filtering funnel. Baselines: keyword rules, TF-IDF + LR, MiniLM + LR and zero-shot Llama-3.1-8B. Interim presentation: slides, check of every number against the result files, and the course reviewer bot. Interim GitHub release. |
| Mikele Shteinberg | Repository structure, environments, logging and seeding utilities. First version of the labeling guide (classes, hook rule, placeholders). Config sampler with exact class quotas and trade events built in code, and the event format. EDA on length vs the 512-token limit, hook position, diversity, near-duplicates, synthetic vs real chats and label-leaking phrases, including the "too easy" check and the training run without pre-hook scam prefixes. DeBERTa-v3 training script and the first run. |
| Together | Project proposal and its revisions. Design decisions, the EDA decision table and the error analysis. Generation pipeline: manual prompt test, the generator (Curator + Pydantic), few-shot bootstrapping from the real seeds, pilot rounds and batch 1, with the cost estimate. Real seed chats. EDA on validity, coverage and class balance. Train/val/test split by scenario group with leakage tests, and the shared evaluation module. Previous work table. Interim README and rehearsal. Each of us can explain the other's code. |
