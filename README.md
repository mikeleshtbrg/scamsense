# ScamSense: Catching Scams in In-Game Trading Chats

LLM4NLP course project · Vered Shaulov, Mikele Shteinberg

## 1. Overview

Players trade skins and items on Steam, Roblox and Discord, and scams look like normal trades that build up over several messages. ScamSense reads the first messages and trade events of a chat and predicts **legit** or one of **4 scam types** (fake middleman, fake payment, phishing link, impersonation of a known person or of official staff) before the player acts. The main model is DeBERTa-v3-base, fine-tuned on synthetic chats and evaluated on real public scam chats. All data is in English.

**Status (interim, 09.12.2026):** batch 1 of the synthetic data is generated and filtered, four baselines and a first DeBERTa-v3 run are evaluated. Results are in [§11](#11-results).

## 2. Repository Structure

```
scamsense/
├── README.md, requirements.txt, requirements-generation.txt,
│   environment.yml, LICENSE, .env.example
├── slides/                  # proposal, interim, final (PPTX + PDF)
├── docs/                    # labeling guide and its change log, event format
├── src/
│   ├── data/                # config sampling, generation, filters, dedup, judge input, splits, prefixes
│   ├── models/              # keyword rules, TF-IDF, MiniLM baselines; zero-shot LLM
│   ├── training/            # DeBERTa-v3 fine-tuning
│   ├── evaluation/          # macro-F1, false alarms, alert time, label agreement, defect rate
│   └── utils/               # seeding, logging, compute budget, API checks
├── notebooks/               # 01 EDA, 02 baselines, 03 experiments, 04 LLM judge, 05 zero-shot Llama, 06 error analysis
├── data/
│   ├── raw/                 # synthetic/ (generated, not committed); real/ is never committed
│   ├── processed/           # filtered chats and splits (not committed, rebuilt from logs)
│   └── samples/             # small anonymized samples (see §6)
├── configs/                 # attribute space, sampled configs, prompts, few-shots, splits, model configs
├── results/                 # metrics/, predictions/, experiment_logs/, error_analysis/, figures/
├── visuals/                 # visual abstract, result_figures/
└── tests/
```

## 3. Project Motivation

Trading items between players is part of many online games. Items such as CS2 skins, Team Fortress 2 hats or Roblox limiteds are worth real money, and trades are agreed in private chats on Steam, Discord or in the game. This makes the trading chat a common place for scams: a fake "middleman" who keeps the item, a fake payment receipt, a link to a fake trade site that steals the account, or someone posing as a friend or as support staff.

A trading scam is hard to catch from one message. Most of the chat looks like an honest trade, and the harmful request (send the item first, open a link, add a "rep") comes only after some trust is built. Keyword filters see single messages and react to words, and reports and bans come after the item is already gone.

ScamSense aims to warn the player **during** the chat, at or before the message that asks for the harmful action, and to say which kind of scam it is, while raising few false alarms on honest trades. There is no public dataset of labeled in-game trading chats, so we generate a synthetic training set with an LLM and evaluate on real scam chats collected from public reports.

## 4. Problem Statement

**Input.** A chat between two players (sometimes a third account joins) on a game or trading platform. The chat is a list of messages $`m_1, \dots, m_n`$, with trade events (friend request, trade offer, account age) as `[EVENT]` lines in time order. The model sees a **prefix**: messages $`m_1, \dots, m_k`$ and the events up to message $`k`$, never anything after it.

**Output.** One of 5 classes for every prefix: `legit`, `fake_middleman`, `fake_payment`, `phishing`, `impersonation`.

**Hook.** Every scam chat has a hook message $`h`$: the first message with the main harmful request. A good model gives the right scam class at prefix $`k = h`$ or earlier and keeps it until the end, and never flags a legit chat.

**Research question.** Can a DeBERTa classifier trained on synthetic trading chats warn earlier and more reliably than keyword rules and a zero-shot LLM on real scam chats?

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

![ScamSense visual abstract](visuals/visual_abstract.png)

From a sampled config (label, game, tactic, hook position) GPT-5-mini writes a chat; code checks, near-duplicate removal and an LLM judge filter it; chats are split by scenario group and cut into prefixes; DeBERTa-v3 classifies every prefix, and we measure macro-F1, false alarms and alert time on synthetic and real chats.

## 6. Datasets

| Dataset | Source | Size | In the repo | Use |
|---|---|---|---|---|
| Synthetic batch 1 | Generated by us with GPT-5-mini (Azure OpenAI) | 2,000 generated → 1,581 kept | Generation log only: [`results/experiment_logs/generation_log_batch1.jsonl`](results/experiment_logs/generation_log_batch1.jsonl) | Train / val / test |
| Real seed chats | Public scam reports (Reddit, Steam Community, EpicNPC, Discord screenshots) | 8 chats, scam only | [`data/samples/seeds/seeds_v1.jsonl`](data/samples/seeds/seeds_v1.jsonl) | Starting examples for the few-shot bootstrapping |
| Real dev set | 21 real scam chats from public reports + 18 legit chats written by Claude and Gemini | 39 chats, 782 prefixes | [`data/samples/real_test/real_test_v2.jsonl`](data/samples/real_test/real_test_v2.jsonl) | Synthetic → real evaluation |
| Judge validation set | Pilot and few-shot rounds, rated by hand | 290 chats | [`data/samples/judge_eval.jsonl`](data/samples/judge_eval.jsonl) | Validating the LLM judge |
| Manual prompt test | One chat per class written with the first prompt in Claude / Gemini | 5 chats | [`data/samples/manual/`](data/samples/manual/) | Shows the prompt works |

**Classes.** 5 classes: `legit`, `fake_middleman`, `fake_payment`, `phishing`, `impersonation` (a known person or official staff). Definitions, the hook rule and edge cases are in [`docs/labeling_guide.md`](docs/labeling_guide.md) (current version v0.5; changes in [`docs/labeling_guide_changelog.md`](docs/labeling_guide_changelog.md)).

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
- **Access.** The chats files in `data/raw/` and `data/processed/` are not committed. They are rebuilt from the committed generation log and the filter and judge outputs in `results/experiment_logs/batch1/`.
- **License.** Generated by us; released with the repository under the MIT license.

### Real chats (seeds and dev set)

- **Source.** Scam reports that players posted publicly (screenshots and quoted chats). Transcribed by hand and anonymized; raw transcripts are never committed (`data/raw/real/` is in `.gitignore`).
- **Seeds** (`seeds_v1.jsonl`, 8 chats): fake_middleman 3, fake_payment 1, phishing 2, impersonation 2 (staff). Scam only: the chats that looked legit in the reports turned out to be scam attempts, so all legit examples are generated.
- **Dev set** (`real_test_v2.jsonl`, 39 chats): real phishing 9, impersonation 10, fake_middleman 2, fake_payment 0; plus 18 legit chats written by other LLMs (`source = synthetic_other`) and read one by one. No dev chat is a seed or a few-shot example. Labels and hooks were set by blind double labeling (Cohen's κ = 0.31 on the 21 real chats, see [`results/metrics/real_kappa.json`](results/metrics/real_kappa.json)) and adjudication ([`real_test_v2_adjudication.csv`](data/samples/real_test/real_test_v2_adjudication.csv)).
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

All models classify every prefix into the 5 classes and are scored with the same code (§10).

| Model | Training | Setup |
|---|---|---|
| Keyword rules | none | One regex per class; first match wins, otherwise legit |
| TF-IDF + LR | train prefixes | Word 1–2-grams, sublinear TF, logistic regression (C = 1) |
| MiniLM + LR | train prefixes | Frozen `all-MiniLM-L6-v2` sentence embeddings + logistic regression |
| Llama-3.1-8B zero-shot | none | Instruct model, 4-bit NF4, greedy decoding; prompt with the 5 class definitions, answer as JSON |
| **DeBERTa-v3-base (ours)** | train prefixes | Full fine-tuning with a 5-class head ([`src/training/train_deberta.py`](src/training/train_deberta.py), [`configs/deberta.yaml`](configs/deberta.yaml)) |

## 8. Data Augmentation and Generation

1. **Sample a config** ([`src/data/sample_configs.py`](src/data/sample_configs.py)): label, game / platform (CS2, Dota 2, TF2, Rust, Roblox, Discord), tactic, victim reaction, item value, style, length (6–20 messages), hook position, image, and for some classes a pretext or a story.
2. **Build trade events in code** (friend request, trade offer, account age).
3. **Fill the generation prompt** ([`configs/prompts/`](configs/prompts/)) with the config and 2 few-shot chats per class ([`configs/fewshots_v2.json`](configs/fewshots_v2.json)). The few-shots were picked by bootstrapping from the real seeds over 3 rounds. The class name is never in the prompt.
4. **GPT-5-mini writes the chat** through Azure OpenAI with Curator ([`src/data/generate.py`](src/data/generate.py)); about $5 for 2,000 chats.
5. **Code checks** (schema, placeholders, events, length ±1) with up to 3 retries; every request and answer is logged.
6. **Filters**: filters 1–3 ([`src/data/filters.py`](src/data/filters.py)), near-duplicate removal ([`src/data/dedup.py`](src/data/dedup.py)), then an LLM judge (Gemma 4 12B, 4-bit, on Kaggle) that never sees the label: a chat is kept if the judge gives the same label and hook, realism ≥ 4, and code checks pass.

## 9. Training Process

First DeBERTa-v3-base run (interim, preliminary): 1 epoch, learning rate 2e-5, batch 8 with gradient accumulation 2, fp16, max length 512 keeping the newest tokens, no class weights, seed 42, one T4 GPU on Kaggle (4.2 min per epoch). Trained on 9,890 prefixes: all legit prefixes and scam prefixes from the hook onward. The training log is in [`results/experiment_logs/deberta/`](results/experiment_logs/deberta/), the plan for the full runs in [`results/experiment_logs/training_plan.md`](results/experiment_logs/training_plan.md).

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

Run it on a predictions file (from the repo root):

```bash
python -m src.evaluation.evaluate --preds results/predictions/deberta_e1_val.csv --name deberta_e1_val --out results/metrics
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

**What we see so far**

- **Strong on synthetic, weak on real.** TF-IDF reaches 0.997 on synthetic val and 0.286 on real chats, and misses all 9 real phishing chats: it learned the generator's wording ("sign in" is in 98% of synthetic phishing chats and in none of the real ones).
- **Training without pre-hook scam prefixes** removes early guesses from the opening: TF-IDF false alarms drop from 17% to 0% on val and from 28% to 0% on other-LLM legit, and the median alert time moves from −5 to 0.
- **DeBERTa after 1 epoch** warns at the hook with 2% false alarms on val, but on real chats it scores 0.286 (0 of 9 phishing) and does not yet beat the keyword rules (0.541), which never saw our generator.
- **Next:** generation prompt v9 with varied openers and phrases, the full dataset, and full DeBERTa runs. The goal for the final presentation is to beat the rules on real scam chats with fewer false alarms.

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
python -m venv .venv-gen
.venv-gen\Scripts\activate        # Windows; on Linux/macOS: source .venv-gen/bin/activate
pip install -r requirements-generation.txt
python src/utils/check_azure.py    # checks the Azure OpenAI connection
```

Environment variables are listed in `.env.example`. Data preparation, training, evaluation and inference commands will be added as the pipeline is built.

## Team Members and Contributions

| Member | Contributions |
|---|---|
| Vered Shaulov | _To be written._ |
| Mikele Shteinberg | _To be written._ |
