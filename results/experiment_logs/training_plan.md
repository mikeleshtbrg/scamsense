# Encoder training plan (DeBERTa-v3-base)

All runs: train prefixes from `data/processed/splits/`, scam prefixes before the hook removed from train (`drop_pre_hook_scam_from_train: true`); val and the real test set keep every prefix. Evaluation with `src/evaluation/evaluate.py` (chat-level macro-F1 is the headline). The synthetic test split is opened once, at the final run.

Bars to beat on the real test set (chat macro-F1): keyword rules 0.541 · Llama-3.1-8B zero-shot 0.418 · MiniLM + LR 0.488 · TF-IDF 0.286 (0.196 with the pre-hook filter).

Command: `python -m src.training.train_deberta --config configs/deberta.yaml`. Every run writes `results/experiment_logs/deberta/<run>_train_log.json` with train loss, val loss and val macro-F1 per epoch.

| run | data | settings | status | time / epoch | val chat macro-F1 | real chat macro-F1 | notes |
|---|---|---|---|---|---|---|---|
| deberta_e1 | batch 1, 9,890 train prefixes | lr 2e-5, 1 epoch, max_length 512 (left truncation), fp16, no class weights, seed 42 | planned | — | — | — | first run: measure time per epoch and examples/s; check recall of fake_middleman / fake_payment and impersonation recall on truncated prefixes |
| deberta_main | full dataset (v1.0) | as deberta_e1, 3 epochs, best epoch by val macro-F1 | planned | — | — | — | class weights if fake_middleman / fake_payment recall is clearly lower than the other classes |
| deberta_seeds | full dataset (v1.0) | deberta_main with 2 more seeds | planned | — | — | — | mean ± std |
| ablations | full dataset (v1.0) | without [EVENT] lines; with pre-hook scam prefixes in train | planned | — | — | — | |
| minilm_ft | full dataset (v1.0) | all-MiniLM-L6-v2 fine-tuned, same settings | planned | — | — | — | smaller encoder for comparison |
