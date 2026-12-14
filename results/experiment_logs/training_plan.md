# Encoder training plan (DeBERTa-v3-base)

All runs: train prefixes from `data/processed/splits/`, scam prefixes before the hook removed from train (`drop_pre_hook_scam_from_train: true`); val and the real test set keep every prefix. Evaluation with `src/evaluation/evaluate.py` (chat-level macro-F1 is the headline). The synthetic test split is opened once, at the final run.

Bar on the real test set (set 14.12, after the baselines and the link-neutral re-scoring): the best baseline that flags at most 8 of 81 val legit and 2 of 18 other-LLM legit, today Llama-3.1-8B zero-shot: 10 of 21 real scams with the right type, macro-F1 0.418 (link types in its prompt; rerun with a neutral `<LINK>` planned). Earlier reference numbers, link type given (chat macro-F1): keyword rules 0.541 · MiniLM + LR 0.488 · TF-IDF 0.286 (0.196 with the pre-hook filter); neutral link: rules 0.267 · MiniLM 0.445 · TF-IDF without pre-hook prefixes 0.208 (`results/metrics/bootstrap_real_dev_stratified.json`).

Command (one GPU): `CUDA_VISIBLE_DEVICES=0 python -m src.training.train_deberta --config configs/deberta.yaml`. Every run writes `results/experiment_logs/deberta/<run>_train_log.json` with train loss, val loss and val macro-F1 per epoch.

| run | data | settings | status | time / epoch | val chat macro-F1 | real chat macro-F1 | notes |
|---|---|---|---|---|---|---|---|
| deberta_e1 | batch 1, 9,890 train prefixes | lr 2e-5, 1 epoch, max_length 512 (left truncation), fp16, no class weights, seed 42, one T4, effective batch 16 | done (2026-12-03) | 4.2 min (7.4 with 4 val evaluations) | 0.922 | 0.286 | val chat recall: fake_middleman 0.70, other classes 0.98–1.00. Real: impersonation 9/10, phishing 0/9, fake_middleman 0/2. Impersonation recall is not lower on truncated prefixes (val 1.00 vs 0.77, real 0.56 vs 0.53). Val loss rises 2.07 → 2.28 while train loss falls, because val keeps the scam prefixes before the hook |
| deberta_main | full dataset (v1.0) | as deberta_e1, 3 epochs, best epoch by val macro-F1 | planned | — | — | — | class weights or more fake_middleman data: val fake_middleman chat recall was 0.70 in deberta_e1 (fake_payment 1.00); train on one GPU (two GPUs with DataParallel doubled the logged loss) |
| deberta_seeds | full dataset (v1.0) | deberta_main with 2 more seeds | planned | — | — | — | mean ± std |
| ablations | full dataset (v1.0) | without [EVENT] lines; with pre-hook scam prefixes in train | planned | — | — | — | |
| minilm_ft | full dataset (v1.0) | all-MiniLM-L6-v2 fine-tuned, same settings | planned | — | — | — | smaller encoder for comparison |
