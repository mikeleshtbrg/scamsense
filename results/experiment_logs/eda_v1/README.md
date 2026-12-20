# EDA on dataset v1.0 (20.12.2026)

The batch-1 EDA (`notebooks/01_data_exploration.ipynb`, 03.12) run again on dataset v1.0
(5,081 chats, `data/processed/v1.0/chats.jsonl`, sha256 `3cc477a1…`), once per generator and once for the
whole dataset, plus the style check of every generator.

| run (`SUBSET`) | batches | generator | chats |
|---|---|---|---|
| `v8` | batch1 | prompt v8, few-shots v2, one length range 6-20 | 1,581 |
| `v9_30-60-10` | gate_v9 | prompt v9, few-shots v3, length bands 30/60/10 | 396 |
| `v9_45-40-15` | batch2 + batch3 | prompt v9, few-shots v3, length bands 45/40/15 | 3,104 |
| `v9` | gate_v9 + batch2 + batch3 | prompt v9 | 3,500 |
| `all` | all four | v1.0 | 5,081 |

Real side: `data/samples/real_test/real_test_v2.jsonl` (21 real chats, 18 synthetic_other legit), the real dev
set of the v1.0 split.

## Files

| file | what |
|---|---|
| `summary_table.md` | headline numbers of every run next to the batch-1 numbers of 03.12 (section 23 of the notebook) |
| `metrics_<SUBSET>.json` | the same numbers, one file per run |
| `style_check_v1.md` | `src/evaluation/style_check.py` on every generator and on v1.0: openers, template phrases, 4-grams, few-shot copying, game terms, TF-IDF before the hook (A: model trained on batch-1 train chats; B: 5-fold CV inside the run), with and without `[EVENT]` lines |
| `style_check_n1030_s{1,2,3}.md`, `style_check_n396_s{1,2,3}.md` | TF-IDF before the hook (B) at the same sample size for every batch (3 seeds) |
| `../../figures/eda_v1/<SUBSET>/` | the 13 EDA figures of each run |
| `../../metrics/v1_{rules,tfidf,tfidf_drop_prehook,sbert}_*` | baselines trained on the v1.0 split (section 20) |

## How it was run (from the repo root, `.venv`)

```
# split v1.0 (if data/processed/splits is not the v1.0 split)
python -m src.data.split --chats data/processed/v1.0/chats.jsonl --configs configs/sampled/configs_seed42_n6000.jsonl configs/sampled/configs_seed43_n6000.jsonl configs/sampled/configs_seed44_n6000.jsonl --sizes-md results/experiment_logs/splits/split_sizes_v1.0.md
# baselines for section 20
python -m src.models.baselines --model rules --name v1_rules
python -m src.models.baselines --model tfidf --name v1_tfidf
python -m src.models.baselines --model tfidf --config configs/baselines_drop_prehook.yaml --name v1_tfidf_drop_prehook
python -m src.models.baselines --model sbert --name v1_sbert
# the notebook, once per SUBSET (PowerShell; "all" last, in place)
foreach ($s in "v8","v9_30-60-10","v9_45-40-15","v9") { $env:EDA_SUBSET=$s; python -m jupyter nbconvert --to notebook --execute notebooks\01_data_exploration.ipynb --output-dir results\check\eda --output "nb_$s.ipynb" --ExecutePreprocessor.timeout=-1 }
$env:EDA_SUBSET="all"; python -m jupyter nbconvert --to notebook --execute --inplace notebooks\01_data_exploration.ipynb --ExecutePreprocessor.timeout=-1
# style check (see the docstring of style_check.py for the full command), and the same-size runs
python -X utf8 -m src.evaluation.style_check --judged --batch-log <4 batch logs> --configs <3 configs files> --run v8=batch1:configs/fewshots_v2.json ... --out results/experiment_logs/eda_v1/style_check_v1.md
python -X utf8 -m src.evaluation.style_check --judged --no-transfer --batch-log <gate_v9, batch2, batch3 logs> --configs <seed 43, seed 44> --run gate_v9=... --run batch2=... --run batch3=... --sample 1030 --sample-seed 1 --out results/experiment_logs/eda_v1/style_check_n1030_s1.md
```

The notebook checks that every batch's funnel equals `funnel_<batch>.csv` and that the pool is exactly v1.0.
The `v8` run reproduces every batch-1 number of 03.12 (the reference column of `summary_table.md`).
Report TF-IDF-before-the-hook numbers from the "messages only" columns: "A · messages + events" moves by up to
~1.7 points between Windows and Linux (sklearn versions); "messages only" is the same on both.

## Findings

**1. The template habits of batch 1 are gone in the v9 chats.** v9 vs v8 (pool after the judge):

| measure | v8 | v9 | v1.0 |
|---|---|---|---|
| template phrases of 03.12 (scam classes), % of the class | 26-64 | 0-7 | 10-25 |
| phishing opener "added you ... saw" | 36% | 0% | 11% |
| impersonation opener "this is ... support" / "new acc" | 27% / 26% | 9% / 4% | 15% / 11% |
| largest opener family in any class | 73% | 20% | 37% |
| chats copying >= 6 words from their few-shots | 53.9% | 5.0% | 20.2% |
| top-10 TF-IDF terms per class that are leak suspects (of 50) | 38 | 27 | 29 |

In v1.0 as a whole, a third of the chats are batch 1, so its habits are diluted, not removed (for example
"hold it while i" is in 25% of fake_middleman chats: 64% in batch 1, 7% in v9).

**2. Shortcuts that did not change.** Events alone still give macro-F1 0.60 (0.61 in batch 1); a chat without a
trade offer is legit only 12.0% of the time (11.9%). `<USER_2>` is in 99.9% of fake_middleman chats and in 79% of
legit official_middleman chats. The chat-only vs chat + events ablation stays required.

**3. TF-IDF still finds the class before the hook, and the number depends on sample size.** Share of pre-hook
scam prefixes already given the right class (messages only, all scams):

| | v8 | gate_v9 | batch2 + batch3 | v9 | v1.0 |
|---|---|---|---|---|---|
| A: model of batch 1 | 91.1 | 41.2 | 39.8 | 40.0 | 60.8 |
| B: CV inside the run | 81.0 | 28.6 | 51.8 | 55.3 | 67.9 |

The batch-1 habits transfer poorly to v9 (A: 40%), but a model trained on v9 itself still finds v9's own habits
(B: 55%). Impersonation stays the most predictable before the hook (79% in v9, B).

B grows with the number of chats in the run, so runs of different size cannot be compared. Same size, 3 seeds:

| sample size | gate_v9 | batch2 | batch3 |
|---|---|---|---|
| 396 chats | 28.6 | 18.3 / 24.0 / 18.6 | 20.7 / 30.4 / 33.2 |
| 1,030 chats | (396) | 33.2 | 35.5 / 41.3 / 42.5 |
| whole batch | 28.6 (396) | 33.2 (1,030) | 48.9 (2,074) |

Most of the gap between batch2 (33%) and batch3 (49%) is size: at 1,030 chats batch3 is 35-43%. Batch3 stays a
few points above batch2 at both sizes, within about the spread between seeds. The 29% threshold of the generator
comparison was measured on 396 chats, so it applies only to runs of 396 chats.

**4. Length.** v1.0: 31.5% of chats have 1-5 messages, 60.1% 6-20, 8.5% 21+ (batch 1: 0 / 98.8 / 1.2).
11.1% of chats are over 512 DeBERTa-v3 tokens (batch 1: 8.9%). Keeping the last 512 tokens cuts the hook message
out of the last prefix of 85 of 2,981 scam chats (2.9%; batch 1: 12 of 910, 1.3%), mostly long v9 chats.
The hook is earlier (median message 5; v9 batch2/3: 3), and the pre-hook share of scam prefixes falls from 54% to
49% (46% in v9). The judge keeps long chats less often in batch2/3 (67.5% vs 84-89%).

**5. Real vs synthetic.** The real scam chats are as close to the synthetic ones in meaning as before
(SBERT cosine to the nearest synthetic chat, median 0.54 vs 0.51; 10 nearest synthetic chats have the right label
for 76% of real chats, the same as in batch 1). Real chats still have no `[EVENT]` lines.

**6. Too easy? Still yes on synthetic data.** Baselines trained on the v1.0 split:

| run | val chat F1 | val false alarms | real chat F1 | real detected | synthetic_other false alarms |
|---|---|---|---|---|---|
| v1_rules | 0.677 | 19% | 0.267 | 8/21 | 22% |
| v1_tfidf | 0.991 | 17% | 0.407 | 11/21 | 44% |
| v1_tfidf_drop_prehook | 0.994 | 0% | 0.250 | 6/21 | 0% |
| v1_sbert | 0.928 | 46% | 0.505 | 12/21 | 72% |
| batch 1: tfidf | 0.997 | 17% | 0.286 | 9/21 | 28% |
| batch 1: tfidf_drop_prehook | 0.997 | 0% | 0.196 | 5/21 | 0% |

TF-IDF is still above 0.95 on val (too easy), and its real score rose from 0.286 to 0.407. Training without
pre-hook scam prefixes again removes the false alarms and lowers the real score.

**7. Label and defect checks (separate files).** The generator label agrees with both annotators on all 80
checked v9 chats (kappa 0.95 on 150 chats, with the 70 of batch 1), but 23.7% of the checked v9 chats are defective (95% CI 15.8-34.1%;
batch 1: 17.1%), mostly items / game mechanics and prices (`results/metrics/defect_rate_v1.json`).

## Notes

- `distinct-2` in `summary_table.md` is measured on samples the size of the smallest class of each run, so it is
  not comparable between columns.
- SBERT-dedup share is per batch as committed (`<batch>/dedup/dedup_pairs.csv`). Four long batch3 chats reached
  the judge but got no answer; the notebook counts them as removed by the judge.
