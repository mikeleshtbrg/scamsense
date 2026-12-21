"""Fine-tune DeBERTa-v3-base on ScamSense prefixes (5 classes) and evaluate it like the baselines.

Input: data/processed/splits/{train,val,real_test}_prefixes.jsonl (from src/data/split.py).
One example = one prefix; its label is the chat's label.

Writes (run name from the config, e.g. deberta_e1):
    results/predictions/<run>_<set>.csv            chat_id, k, y_true, y_pred, hook_msg, source
    results/metrics/<run>_<set>.json               shared evaluation module + config
    results/metrics/<run>_<set>_per_chat.csv
    results/metrics/<run>_<set>_report.txt         sklearn classification_report (precision / recall / F1)
    results/experiment_logs/deberta/<run>_train_log.json
        - per_epoch: train loss, val loss and val macro-F1 for every epoch, kept separately
        - log_history: every train-loss log and every evaluation (the curve)
        - timing: seconds per epoch, train examples per second, GPU
        - recall: per class, and for impersonation split by truncated / not truncated prefixes

Options in the config (all optional, old configs still run):
    class_weights: true            weighted cross-entropy, weight = n / (n_classes * n_class) on the train prefixes used
    save_checkpoints: true         save at every evaluation (keeps the best and the last), reload the best at the end
    early_stopping_patience: N     stop after N evaluations without a better val chat macro-F1 (needs save_checkpoints)
    save_model: true               keep the best weights in outputs/<run>/final/ (checkpoints are deleted afterwards)
    drop_events: true              remove every [EVENT] line from the train prefixes and from every evaluation set
                                   ("chat only" arm of the events ablation). The prefixes stay the same rows (same
                                   chat_id and k, k never counted events), so alert times stay comparable.

Usage (from the repo root):
    python -m src.training.train_deberta --config configs/deberta.yaml
    python -m src.training.train_deberta --config configs/deberta.yaml --smoke   # tiny run, outputs/smoke/
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import shutil
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
import yaml
from sklearn.metrics import f1_score, recall_score
from transformers import (AutoModelForSequenceClassification, AutoTokenizer, DataCollatorWithPadding,
                          EarlyStoppingCallback, Trainer, TrainingArguments)

from src.data.events import is_event_line
from src.evaluation.evaluate import LABELS, save_metrics
from src.models.baselines import load_split, write_report
from src.utils.seed import set_seed

LABEL2ID = {lab: i for i, lab in enumerate(LABELS)}
COLS = ["chat_id", "k", "y_true", "y_pred", "hook_msg", "source"]


class PrefixDataset(torch.utils.data.Dataset):
    """Tokenized prefixes; padding is done per batch by the collator."""

    def __init__(self, df: pd.DataFrame, tok, max_length: int):
        enc = tok(df["text"].tolist(), truncation=True, max_length=max_length)
        self.input_ids = enc["input_ids"]
        self.attention_mask = enc["attention_mask"]
        self.labels = [LABEL2ID[y] for y in df["y_true"]]

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, i):
        return {"input_ids": self.input_ids[i], "attention_mask": self.attention_mask[i], "labels": self.labels[i]}


class SequentialEvalTrainer(Trainer):
    """Keeps evaluation / prediction in dataset order.

    With group_by_length, transformers 5 also sorts the evaluation batches by length, so the
    predictions come back in a different order than the prefixes. Every metric that joins
    predictions back to chat_id / k (chat-level F1, alert time, the saved CSVs) needs the original order.
    """

    def _get_eval_sampler(self, eval_dataset, *args, **kwargs):
        return torch.utils.data.SequentialSampler(eval_dataset)


class WeightedTrainer(SequentialEvalTrainer):
    """Cross-entropy with one weight per class (rare classes count more in the loss)."""

    def __init__(self, *args, class_weights: torch.Tensor, **kwargs):
        super().__init__(*args, **kwargs)
        self.class_weights = class_weights
        # the loss below is a plain mean per batch, so the Trainer must divide it by the accumulation steps itself
        self.model_accepts_loss_kwargs = False

    def compute_loss(self, model, inputs, return_outputs=False, **kwargs):
        labels = inputs.pop("labels")
        outputs = model(**inputs)
        logits = outputs.logits.float()
        loss = torch.nn.functional.cross_entropy(logits, labels, weight=self.class_weights.to(logits.device))
        return (loss, outputs) if return_outputs else loss


def strip_events(df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """The same prefixes with every [EVENT] line removed; returns the new frame and how many prefixes changed."""
    new = ["\n".join(l for l in t.split("\n") if not is_event_line(l)) for t in df["text"]]
    changed = sum(a != b for a, b in zip(df["text"], new))
    return df.assign(text=new), changed


def class_weight_vector(train: pd.DataFrame) -> torch.Tensor:
    """n / (n_classes * n_class) for every label in LABELS (a class missing from train gets weight 1)."""
    counts = train["y_true"].value_counts()
    n, k = len(train), len(LABELS)
    return torch.tensor([n / (k * counts[l]) if counts.get(l, 0) else 1.0 for l in LABELS], dtype=torch.float32)


def chat_macro_f1(df: pd.DataFrame, y_pred: list[str]) -> float:
    """Macro-F1 on the last prefix of each chat (the headline metric), over classes present in y_true."""
    d = df.assign(y_pred=y_pred).sort_values(["chat_id", "k"]).groupby("chat_id").tail(1)
    present = [l for l in LABELS if l in set(d["y_true"])]
    return float(f1_score(d["y_true"], d["y_pred"], labels=present, average="macro", zero_division=0))


def make_compute_metrics(val_df: pd.DataFrame):
    present = [l for l in LABELS if l in set(val_df["y_true"])]

    def compute(eval_pred):
        logits, labels = eval_pred
        pred = [LABELS[i] for i in np.argmax(logits, axis=-1)]
        gold = [LABELS[i] for i in labels]
        return {
            "prefix_macro_f1": float(f1_score(gold, pred, labels=present, average="macro", zero_division=0)),
            "chat_macro_f1": chat_macro_f1(val_df, pred),
        }
    return compute


def training_args(cfg: dict, out_dir: Path, smoke: bool) -> TrainingArguments:
    """Builds TrainingArguments for transformers 4.4x and 5.x (a few argument names changed)."""
    fields = {f.name for f in dataclasses.fields(TrainingArguments)}
    kw = dict(
        output_dir=str(out_dir), seed=cfg["seed"], learning_rate=cfg["learning_rate"],
        num_train_epochs=cfg["epochs"], per_device_train_batch_size=cfg["per_device_train_batch_size"],
        per_device_eval_batch_size=cfg["per_device_eval_batch_size"],
        gradient_accumulation_steps=cfg["gradient_accumulation_steps"], weight_decay=cfg["weight_decay"],
        lr_scheduler_type=cfg["lr_scheduler_type"], fp16=bool(cfg["fp16"]) and torch.cuda.is_available(),
        logging_steps=1 if smoke else cfg["logging_steps"], eval_strategy="steps",
        eval_steps=cfg["eval_fraction_of_epoch"] / cfg["epochs"],   # a float < 1 = share of all training steps
        save_strategy="no", report_to="none", dataloader_num_workers=2, disable_tqdm=False,
    )
    if smoke:
        kw["max_steps"] = 4
        kw["eval_steps"] = 2                 # two evaluations, so checkpoints / best-model reload are exercised too
    if cfg.get("save_checkpoints"):
        # save at every evaluation, keep the best and the last, reload the best (by val chat macro-F1) at the end
        kw.update(save_strategy="steps", save_steps=kw["eval_steps"], save_total_limit=2,
                  load_best_model_at_end=True, metric_for_best_model="chat_macro_f1", greater_is_better=True)
    if "warmup_ratio" in fields:
        kw["warmup_ratio"] = cfg["warmup_ratio"]
    else:                                    # transformers 5: warmup_steps < 1 is a share of all steps
        kw["warmup_steps"] = cfg["warmup_ratio"]
    if cfg["group_by_length"]:
        if "train_sampling_strategy" in fields:
            kw["train_sampling_strategy"] = "group_by_length"
        else:
            kw["group_by_length"] = True
    return TrainingArguments(**kw)


def per_epoch_table(history: list[dict]) -> list[dict]:
    """Mean train loss of each epoch + the last val evaluation inside that epoch."""
    rows = []
    n_epochs = int(np.ceil(max((h.get("epoch", 0) for h in history), default=0) - 1e-9))
    for e in range(1, max(n_epochs, 1) + 1):
        def in_epoch(h):
            return e - 1 < h.get("epoch", 0) <= e + 1e-9
        train = [h["loss"] for h in history if "loss" in h and in_epoch(h)]
        evals = [h for h in history if "eval_loss" in h and in_epoch(h)]
        last = evals[-1] if evals else {}
        rows.append({"epoch": e,
                     "train_loss_mean": float(np.mean(train)) if train else None,
                     "train_loss_last_log": train[-1] if train else None,
                     "val_loss": last.get("eval_loss"),
                     "val_prefix_macro_f1": last.get("eval_prefix_macro_f1"),
                     "val_chat_macro_f1": last.get("eval_chat_macro_f1")})
    return rows


def recall_summary(df: pd.DataFrame) -> dict:
    """Recall per class (prefix level and chat level) + impersonation recall on truncated vs full prefixes."""
    out = {}
    last = df.sort_values(["chat_id", "k"]).groupby("chat_id").tail(1)
    for level, d in (("chat_level", last), ("prefix_level", df)):
        present = [l for l in LABELS if l in set(d["y_true"])]
        rec = recall_score(d["y_true"], d["y_pred"], labels=present, average=None, zero_division=0)
        out[level] = {lab: {"recall": float(r), "n": int((d["y_true"] == lab).sum())} for lab, r in zip(present, rec)}
    if "truncated" in df.columns:
        imp = df[df["y_true"] == "impersonation"]
        out["impersonation_by_truncated"] = {
            ("truncated" if t else "not_truncated"): {"recall": float((g["y_pred"] == "impersonation").mean()),
                                                      "n": int(len(g))}
            for t, g in imp.groupby("truncated")}
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="Fine-tune DeBERTa-v3 on ScamSense prefixes.")
    ap.add_argument("--config", default="configs/deberta.yaml")
    ap.add_argument("--smoke", action="store_true",
                    help="40 train prefixes, 3 chats per eval set, 4 steps; writes to outputs/smoke/")
    args = ap.parse_args()

    cfg = yaml.safe_load(open(args.config, encoding="utf-8"))
    if "test" in cfg["eval_sets"]:
        raise SystemExit("the synthetic test split is kept for the final run; use val and real_test")
    if cfg.get("early_stopping_patience") and not cfg.get("save_checkpoints"):
        raise SystemExit("early_stopping_patience needs save_checkpoints: true (the best checkpoint is reloaded)")
    if "val" not in cfg["eval_sets"]:
        raise SystemExit("eval_sets must include val (early stopping and the training curve use it)")
    seed = set_seed(cfg["seed"])
    run = cfg["run_name"] + ("_smoke" if args.smoke else "")
    root = Path("outputs/smoke") if args.smoke else Path(".")
    pred_dir, metric_dir = root / "results/predictions", root / "results/metrics"
    log_dir = root / "results/experiment_logs/deberta"
    for d in (pred_dir, metric_dir, log_dir):
        d.mkdir(parents=True, exist_ok=True)

    # ---- data
    train = load_split(cfg["splits_dir"], "train")
    n_all = len(train)
    if cfg["drop_pre_hook_scam_from_train"]:
        train = train[~((train["y_true"] != "legit") & train["pre_hook"])]
    evals = {s: load_split(cfg["splits_dir"], s) for s in cfg["eval_sets"]}
    if args.smoke:
        train = train.sample(40, random_state=seed)
        evals = {s: d[d["chat_id"].isin(d["chat_id"].drop_duplicates().sample(3, random_state=seed))]
                 for s, d in evals.items()}
    events_removed = None
    if cfg.get("drop_events"):
        train, n_tr = strip_events(train)
        events_removed = {"train": n_tr}
        for s in list(evals):
            evals[s], events_removed[s] = strip_events(evals[s])
        print("[EVENT] lines removed; prefixes changed per set:", events_removed)
    print(f"train prefixes: {len(train)} (of {n_all}); per class:", train["y_true"].value_counts().to_dict())

    tok = AutoTokenizer.from_pretrained(cfg["model"])
    tok.truncation_side = cfg["truncation_side"]
    train_ds = PrefixDataset(train, tok, cfg["max_length"])
    eval_ds = {s: PrefixDataset(d, tok, cfg["max_length"]) for s, d in evals.items()}
    n_cut = sum(len(x) >= cfg["max_length"] for x in train_ds.input_ids)
    print(f"train prefixes at the {cfg['max_length']}-token limit after tokenization: {n_cut}")

    # ---- model and trainer
    # Load the weights in float32: fp16 training keeps float32 master weights and only computes in fp16.
    # transformers 5 loads in the checkpoint's own dtype (fp16 for deberta-v3-base), which breaks the fp16 grad scaler.
    import inspect
    dtype_arg = "dtype" if "dtype" in inspect.signature(AutoModelForSequenceClassification.from_pretrained).parameters \
        or int(__import__("transformers").__version__.split(".")[0]) >= 5 else "torch_dtype"
    model = AutoModelForSequenceClassification.from_pretrained(
        cfg["model"], num_labels=len(LABELS), id2label=dict(enumerate(LABELS)), label2id=LABEL2ID,
        **{dtype_arg: torch.float32})
    model.float()
    targs = training_args(cfg, Path("outputs") / run, args.smoke)
    common = dict(model=model, args=targs, train_dataset=train_ds, eval_dataset=eval_ds["val"],
                  data_collator=DataCollatorWithPadding(tok), processing_class=tok,
                  compute_metrics=make_compute_metrics(evals["val"]))
    if cfg.get("early_stopping_patience"):
        common["callbacks"] = [EarlyStoppingCallback(early_stopping_patience=int(cfg["early_stopping_patience"]))]
    weights = class_weight_vector(train) if cfg.get("class_weights") else None
    if weights is not None:
        print("class weights:", {l: round(float(w), 3) for l, w in zip(LABELS, weights)})
        trainer = WeightedTrainer(**common, class_weights=weights)
    else:
        trainer = SequentialEvalTrainer(**common)

    t0 = time.time()
    result = trainer.train()
    train_sec = time.time() - t0
    history = trainer.state.log_history
    best = {"best_val_chat_macro_f1": trainer.state.best_metric,
            "best_checkpoint": trainer.state.best_model_checkpoint,
            "stopped_at_epoch": round(float(trainer.state.epoch or 0), 2),
            "stopped_at_step": int(trainer.state.global_step),
            "early_stopped": bool(cfg.get("early_stopping_patience"))
            and trainer.state.global_step < trainer.state.max_steps}
    print("best model:", best)

    # ---- final predictions on every evaluation set
    summary = {}
    trainer.compute_metrics = None           # the val-bound metric does not fit other sets; evaluate.py does it below
    for set_name, d in evals.items():
        t1 = time.time()
        logits = trainer.predict(eval_ds[set_name]).predictions
        pred_sec = time.time() - t1
        d = d.copy()
        d["y_pred"] = [LABELS[i] for i in np.argmax(logits, axis=-1)]
        name = f"{run}_{set_name}"
        d[COLS].to_csv(pred_dir / f"{name}.csv", index=False)
        config = {"model": cfg["model"], "eval_set": set_name, "seed": seed, **{k: cfg[k] for k in (
            "drop_pre_hook_scam_from_train", "max_length", "truncation_side", "epochs", "learning_rate",
            "class_weights")}, "early_stopping_patience": cfg.get("early_stopping_patience"),
            "best": best, "train_prefixes": int(len(train)), "drop_events": bool(cfg.get("drop_events")),
            "prefixes_changed_by_event_removal": events_removed}
        path = save_metrics(d[COLS], name, metric_dir, config)
        write_report(d[COLS], metric_dir / f"{name}_report.txt")
        m = json.loads(path.read_text(encoding="utf-8"))["metrics"]
        summary[set_name] = {"metrics": m, "recall": recall_summary(d), "predict_sec": round(pred_sec, 1),
                             "n_prefixes": int(len(d))}
        for src, mm in m.items():
            fa = mm["false_alarms"]["chat_rate"]
            at = mm["alert_time"]["exact"]
            print(f"  [{name} / {src}] chat macro-F1 {mm['chat_level']['macro_f1']:.3f} | "
                  f"prefix macro-F1 {mm['prefix_level']['macro_f1']:.3f} | "
                  f"false alarms {'-' if fa is None else f'{fa:.0%}'} | "
                  f"alert time median {at['median']}, detected {at['detected']}/{at['n_chats']}")

    # ---- training log
    eval_sec = sum(h.get("eval_runtime", 0) for h in history)
    pure_sec = max(train_sec - eval_sec, 1e-9)
    gpu = torch.cuda.get_device_name(0) if torch.cuda.is_available() else "cpu"
    log = {
        "run": run, "config": cfg, "transformers": __import__("transformers").__version__,
        "data": {"train_prefixes_all": n_all, "train_prefixes_used": int(len(train)),
                 "train_per_class": train["y_true"].value_counts().to_dict(),
                 "train_at_token_limit": int(n_cut),
                 "drop_events": bool(cfg.get("drop_events")),
                 "prefixes_changed_by_event_removal": events_removed,
                 "eval_prefixes": {s: int(len(d)) for s, d in evals.items()}},
        "timing": {"gpu": gpu, "n_gpu": torch.cuda.device_count(), "train_sec_total": round(train_sec, 1),
                   "train_min_per_epoch": round(train_sec / 60 / max(cfg["epochs"], 1), 1),
                   "val_eval_sec_during_training": round(eval_sec, 1),
                   "train_min_per_epoch_without_eval": round(pure_sec / 60 / max(cfg["epochs"], 1), 1),
                   "train_examples_per_second_without_eval": round(len(train) * cfg["epochs"] / pure_sec, 1)
                   if not args.smoke else None,
                   "train_samples_per_second_trainer": result.metrics.get("train_samples_per_second"),
                   "optimizer_steps": trainer.state.max_steps,
                   "note": "train_sec_total includes the val evaluations during training; *_without_eval subtracts them"},
        "best": best,
        "class_weights": None if weights is None else {l: float(w) for l, w in zip(LABELS, weights)},
        "per_epoch": per_epoch_table(history),
        "final": {s: {"recall": v["recall"], "predict_sec": v["predict_sec"]} for s, v in summary.items()},
        "log_history": history,
    }
    out = log_dir / f"{run}_train_log.json"
    out.write_text(json.dumps(log, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    print(f"\ntraining: {train_sec / 60:.1f} min on {gpu} x{torch.cuda.device_count()}, "
          f"{log['timing']['train_min_per_epoch_without_eval']} min/epoch without val evals, "
          f"{log['timing']['train_examples_per_second_without_eval']} train examples/s")
    print("per epoch:", json.dumps(log["per_epoch"], indent=1))
    print("saved", out)

    if cfg.get("save_model") and not args.smoke:
        final = Path("outputs") / run / "final"
        trainer.save_model(str(final))       # the best weights when save_checkpoints is on
        print("saved model", final)
    if cfg.get("save_checkpoints"):
        for ckpt in (Path("outputs") / run).glob("checkpoint-*"):
            shutil.rmtree(ckpt, ignore_errors=True)   # optimizer states are large; the best weights are in final/


if __name__ == "__main__":
    main()
