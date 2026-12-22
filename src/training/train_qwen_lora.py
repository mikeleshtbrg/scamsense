"""Fine-tune Qwen2.5-0.5B-Instruct with LoRA to answer with the class name, and evaluate it like the other models.

DeBERTa puts a classification head on top of the text. Here the model stays a text generator: the input is an
instruction + the chat prefix, and the training target is the label written as text ("phishing").

    LoRA             the original weights are frozen; two small matrices (rank r) are trained next to each
                     attention projection (q_proj, k_proj, v_proj, o_proj)
    prompt masking   the loss is computed on the answer tokens only (label + end-of-turn). The prompt tokens are
                     input, not target, otherwise the model would mostly learn to write chats
    parsing          the generated text must be one of the 5 labels. Anything else is unreadable and counts as an
                     error: "legit" on a scam chat (a miss), a scam label on a legit chat (a false alarm)

Input: data/processed/splits/{train,val,xgen_val,real_test}_prefixes.jsonl (from src/data/split.py).

Writes (run name from the config):
    results/predictions/<run>_<set>.csv            chat_id, k, y_true, y_pred, hook_msg, source
    results/predictions/<run>_<set>_raw.csv        the same + the generated text and whether it was readable
    results/metrics/<run>_<set>.json, _per_chat.csv, _report.txt      shared evaluation module
    results/experiment_logs/qwen_lora/<run>_train_log.json            loss curve, timing, memory, unreadable answers
    outputs/<run>/adapter/                         the LoRA weights only (a few MB)

--speed-test trains on 200 prefixes and predicts about 200, prints the time a full run would take, and writes to
outputs/speed/ (never into results/).

Usage (from the repo root):
    python -m src.training.train_qwen_lora --config configs/qwen_lora/qwen25_05b_lora_noev_s42.yaml --speed-test
    python -m src.training.train_qwen_lora --config configs/qwen_lora/qwen25_05b_lora_noev_s42.yaml
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import math
import re
import time
from pathlib import Path

import pandas as pd
import torch
import yaml
from transformers import AutoModelForCausalLM, AutoTokenizer, Trainer, TrainingArguments
from transformers import __version__ as TF_VERSION

from src.data.events import is_event_line
from src.evaluation.evaluate import LABELS, save_metrics
from src.models.baselines import load_split, write_report
from src.utils.seed import set_seed

COLS = ["chat_id", "k", "y_true", "y_pred", "hook_msg", "source"]
SPEED_PREFIXES = 200
IGNORE = -100          # the label value that cross-entropy skips


# ---------------------------------------------------------------- data

def strip_events(df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """The same prefixes with every [EVENT] line removed (as in the chat-only DeBERTa); also how many changed."""
    new = ["\n".join(l for l in t.split("\n") if not is_event_line(l)) for t in df["text"]]
    changed = sum(a != b for a, b in zip(df["text"], new))
    return df.assign(text=new), changed


def after_hook_only(df: pd.DataFrame) -> pd.DataFrame:
    return df[~((df["y_true"] != "legit") & df["pre_hook"])]


def load_prompt(path: str) -> tuple[str, str]:
    text = Path(path).read_text(encoding="utf-8")
    system, user = text.split("\n===SYSTEM===\n", 1)[1].split("\n===USER===\n", 1)
    if user.count("{CHAT}") != 1:
        raise ValueError(f"{path}: the user part needs {{CHAT}} exactly once")
    return system.strip(), user.strip()


class PromptBuilder:
    """Chat prefix -> token ids of the full prompt, up to the point where the model starts to answer."""

    def __init__(self, tok, system: str, user: str, max_chat_tokens: int):
        self.tok, self.max_chat_tokens = tok, max_chat_tokens
        mark = "@@CHAT@@"
        full = tok.apply_chat_template(
            [{"role": "system", "content": system}, {"role": "user", "content": user.replace("{CHAT}", mark)}],
            tokenize=False, add_generation_prompt=True)
        before, after = full.split(mark)
        self.before = tok(before, add_special_tokens=False)["input_ids"]
        self.after = tok(after, add_special_tokens=False)["input_ids"]
        self.n_cut = 0

    def __call__(self, chat: str) -> list[int]:
        ids = self.tok(chat, add_special_tokens=False)["input_ids"]
        if len(ids) > self.max_chat_tokens:            # keep the newest messages, never cut the instruction
            ids = ids[-self.max_chat_tokens:]
            self.n_cut += 1
        return self.before + ids + self.after


def answer_ids(tok, end_id: int) -> dict[str, list[int]]:
    """Token ids of every label, with the end-of-turn token: the model also learns to stop."""
    return {lab: tok(lab, add_special_tokens=False)["input_ids"] + [end_id] for lab in LABELS}


class SFTDataset(torch.utils.data.Dataset):
    """prompt + answer; labels are IGNORE on the prompt (prompt masking)."""

    def __init__(self, df: pd.DataFrame, build: PromptBuilder, answers: dict[str, list[int]]):
        self.rows = []
        for text, y in zip(df["text"], df["y_true"]):
            p, a = build(text), answers[y]
            self.rows.append({"input_ids": p + a, "labels": [IGNORE] * len(p) + a})

    def __len__(self):
        return len(self.rows)

    def __getitem__(self, i):
        return self.rows[i]


def left_pad(seqs: list[list[int]], value: int) -> torch.Tensor:
    n = max(map(len, seqs))
    return torch.tensor([[value] * (n - len(s)) + s for s in seqs])


class LeftPadCollator:
    """Pads on the left, so the answers of a batch are all at the end of the sequence."""

    def __init__(self, pad_id: int):
        self.pad_id = pad_id

    def __call__(self, rows):
        ids = [r["input_ids"] for r in rows]
        return {"input_ids": left_pad(ids, self.pad_id),
                "attention_mask": left_pad([[1] * len(s) for s in ids], 0),
                "labels": left_pad([r["labels"] for r in rows], IGNORE)}


# ---------------------------------------------------------------- training

def answer_loss(model, inputs):
    """Cross-entropy on the answer tokens. The vocabulary has about 150K entries, so logits are computed only for
    the last positions (where the answers are); the value equals the usual loss with masked labels."""
    labels = inputs["labels"]
    n_answer = int((labels != IGNORE).sum(dim=1).max())
    mask = inputs["attention_mask"]
    out = model(input_ids=inputs["input_ids"], attention_mask=mask,
                position_ids=(mask.cumsum(-1) - 1).clamp(min=0), logits_to_keep=n_answer + 1, use_cache=False)
    logits = out.logits[:, :-1].float()                # position t predicts token t + 1
    target = labels[:, -n_answer:]
    loss = torch.nn.functional.cross_entropy(logits.reshape(-1, logits.size(-1)), target.reshape(-1),
                                             ignore_index=IGNORE)
    return loss, out


class AnswerOnlyTrainer(Trainer):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.model_accepts_loss_kwargs = False         # the loss is a mean per batch: divide it by the accumulation

    def compute_loss(self, model, inputs, return_outputs=False, **kwargs):
        loss, out = answer_loss(model, inputs)
        return (loss, out) if return_outputs else loss

    def prediction_step(self, model, inputs, prediction_loss_only, ignore_keys=None):
        with torch.no_grad(), self.compute_loss_context_manager():
            loss, _ = answer_loss(model, self._prepare_inputs(inputs))
        return loss.detach(), None, None


def training_args(cfg: dict, out_dir: Path, n_train: int, speed: bool) -> TrainingArguments:
    """TrainingArguments for transformers 4.4x and 5.x (a few argument names changed)."""
    fields = {f.name for f in dataclasses.fields(TrainingArguments)}
    batch = cfg["per_device_train_batch_size"]
    steps = max(1, math.ceil(math.ceil(n_train / batch) / cfg["gradient_accumulation_steps"]) * cfg["epochs"])
    kw = dict(
        output_dir=str(out_dir), seed=cfg["seed"], learning_rate=cfg["learning_rate"], num_train_epochs=cfg["epochs"],
        per_device_train_batch_size=batch, per_device_eval_batch_size=batch,
        gradient_accumulation_steps=cfg["gradient_accumulation_steps"], weight_decay=cfg["weight_decay"],
        lr_scheduler_type=cfg["lr_scheduler_type"], warmup_steps=int(steps * cfg["warmup_ratio"]),
        fp16=bool(cfg["fp16"]) and torch.cuda.is_available(), logging_steps=1 if speed else cfg["logging_steps"],
        eval_strategy="no" if speed else "steps", eval_steps=max(1, steps // 4), prediction_loss_only=True,
        save_strategy="no", report_to="none", remove_unused_columns=False, dataloader_num_workers=2,
    )
    if "train_sampling_strategy" in fields:
        kw["train_sampling_strategy"] = "group_by_length"
    else:
        kw["group_by_length"] = True
    return TrainingArguments(**kw)


# ---------------------------------------------------------------- prediction

def parse_answer(raw: str) -> str | None:
    """The label the model wrote, or None. Only an exact label counts (case, spaces and punctuation around it are
    ignored); nothing is guessed from a partial label."""
    s = re.sub(r"^\W+|\W+$", "", raw.strip().lower())
    return s if s in LABELS else None


def wrong_label(y_true: str) -> str:
    """What an unreadable answer is scored as: always an error, whatever the gold label is."""
    return "phishing" if y_true == "legit" else "legit"


@torch.no_grad()
def generate_labels(model, tok, build: PromptBuilder, texts: list[str], batch_size: int, max_new_tokens: int,
                    end_id: int) -> list[str]:
    """Greedy generation, longest prompts first (little padding, and an out-of-memory error shows up at once)."""
    model.eval()
    prompts = [build(t) for t in texts]
    order = sorted(range(len(prompts)), key=lambda i: -len(prompts[i]))
    out = [""] * len(prompts)
    use_amp = torch.cuda.is_available()
    for b in range(0, len(order), batch_size):
        idx = order[b:b + batch_size]
        ids = left_pad([prompts[i] for i in idx], tok.pad_token_id).to(model.device)
        mask = left_pad([[1] * len(prompts[i]) for i in idx], 0).to(model.device)
        with torch.autocast("cuda", dtype=torch.float16, enabled=use_amp):
            gen = model.generate(input_ids=ids, attention_mask=mask, max_new_tokens=max_new_tokens, do_sample=False,
                                 temperature=None, top_p=None, top_k=None, repetition_penalty=1.0,
                                 pad_token_id=tok.pad_token_id, eos_token_id=end_id, use_cache=True)
        for i, g in zip(idx, gen[:, ids.shape[1]:]):
            out[i] = tok.decode(g, skip_special_tokens=True)
        if (b // batch_size) % 50 == 0:
            print(f"  predicted {min(b + batch_size, len(order))}/{len(order)}", flush=True)
    return out


# ---------------------------------------------------------------- main

def whole_chats(df: pd.DataFrame, n_prefixes: int, seed: int) -> pd.DataFrame:
    """Random whole chats, about n_prefixes prefixes (the evaluation needs every prefix of a chat)."""
    sizes = df.groupby("chat_id").size().sample(frac=1, random_state=seed)
    keep = sizes[sizes.cumsum().shift(fill_value=0) < n_prefixes].index
    return df[df["chat_id"].isin(keep)]


def main() -> None:
    ap = argparse.ArgumentParser(description="Fine-tune Qwen2.5 with LoRA to write the class name.")
    ap.add_argument("--config", required=True)
    ap.add_argument("--speed-test", action="store_true", help="200 train prefixes, about 200 predictions, time estimate")
    args = ap.parse_args()
    from peft import LoraConfig, get_peft_model

    cfg = yaml.safe_load(open(args.config, encoding="utf-8"))
    if "test" in cfg["eval_sets"]:
        raise SystemExit("the synthetic test split is kept for the final run")
    speed = args.speed_test
    seed = set_seed(cfg["seed"])
    run = cfg["run_name"]
    root = Path("outputs/speed") if speed else Path(".")
    pred_dir, metric_dir = root / "results/predictions", root / "results/metrics"
    log_dir = root / "results/experiment_logs/qwen_lora"
    for d in (pred_dir, metric_dir, log_dir):
        d.mkdir(parents=True, exist_ok=True)
    cuda = torch.cuda.is_available()

    # ---- data
    train = load_split(cfg["splits_dir"], "train")
    n_all = len(train)
    if cfg["drop_pre_hook_scam_from_train"]:
        train = after_hook_only(train)
    n_usable = len(train)
    evals = {s: load_split(cfg["splits_dir"], s) for s in cfg["eval_sets"]}
    n_eval_full = sum(map(len, evals.values()))
    if cfg["drop_events"]:
        removed = {}
        train, removed["train"] = strip_events(train)
        for s in evals:
            evals[s], removed[s] = strip_events(evals[s])
        print("[EVENT] lines removed; prefixes changed per set:", removed)
    if cfg["train_sample"] < len(train):
        train = train.sample(cfg["train_sample"], random_state=seed)
    n_train_full = len(train)
    if speed:                       # the 16 longest prefixes are in, so the memory peak is close to the real one
        longest = train.loc[train["text"].str.len().sort_values(ascending=False).index[:16]]
        rest = train.drop(longest.index).sample(SPEED_PREFIXES - 16, random_state=seed)
        train = pd.concat([longest, rest])
        evals = {s: whole_chats(d, SPEED_PREFIXES // len(evals), seed) for s, d in evals.items()}
    print(f"train prefixes: {len(train)} (usable {n_usable} of {n_all}); per class:",
          train["y_true"].value_counts().to_dict())

    tok = AutoTokenizer.from_pretrained(cfg["model"])
    end_id = tok.convert_tokens_to_ids("<|im_end|>")
    if tok.pad_token_id is None or tok.pad_token_id == end_id:
        raise SystemExit("the padding token must exist and differ from <|im_end|>")
    answers = answer_ids(tok, end_id)
    print("answer tokens per label:", {l: len(a) for l, a in answers.items()})
    if max(map(len, answers.values())) > cfg["max_new_tokens"]:
        raise SystemExit("max_new_tokens is shorter than the longest label")
    build = PromptBuilder(tok, *load_prompt(cfg["prompt"]), cfg["max_chat_tokens"])
    train_ds = SFTDataset(train, build, answers)
    n_cut = build.n_cut
    lengths = sorted(len(r["input_ids"]) for r in train_ds.rows)
    print(f"tokens per example: median {lengths[len(lengths) // 2]}, max {lengths[-1]}; chats cut: {n_cut}")
    row = train_ds.rows[0]
    print("---- one training example, what the model reads:\n" + tok.decode(row["input_ids"]))
    print("---- the part that enters the loss:", repr(tok.decode([t for t in row["labels"] if t != IGNORE])))
    val_loss = after_hook_only(evals["val"]) if "val" in evals else None
    val_ds = None
    if val_loss is not None and not speed:
        val_ds = SFTDataset(val_loss.sample(min(cfg["val_loss_prefixes"], len(val_loss)), random_state=seed),
                            build, answers)

    # ---- model: float32 weights, fp16 only inside autocast (trainable fp16 weights break the gradient scaler)
    dtype_arg = "dtype" if int(TF_VERSION.split(".")[0]) >= 5 else "torch_dtype"
    model = AutoModelForCausalLM.from_pretrained(cfg["model"], **{dtype_arg: torch.float32})
    model = get_peft_model(model, LoraConfig(
        r=cfg["lora_r"], lora_alpha=cfg["lora_alpha"], lora_dropout=cfg["lora_dropout"],
        target_modules=cfg["lora_target_modules"], bias="none", task_type="CAUSAL_LM"))
    n_lora = sum(p.numel() for p in model.parameters() if p.requires_grad)
    n_total = sum(p.numel() for p in model.parameters())
    print(f"trainable (LoRA) parameters: {n_lora:,} of {n_total:,} ({n_lora / n_total:.2%})")

    trainer = AnswerOnlyTrainer(model=model, args=training_args(cfg, Path("outputs") / run, len(train), speed),
                                train_dataset=train_ds, eval_dataset=val_ds,
                                data_collator=LeftPadCollator(tok.pad_token_id))
    if cuda:
        torch.cuda.reset_peak_memory_stats()
    t0 = time.time()
    trainer.train()
    train_sec = time.time() - t0
    history = trainer.state.log_history
    eval_sec = sum(h.get("eval_runtime", 0) for h in history)
    train_mem = torch.cuda.max_memory_allocated() / 1e9 if cuda else None
    losses = [h["loss"] for h in history if "loss" in h]
    if not losses or not all(math.isfinite(x) for x in losses):
        raise SystemExit(f"the training loss is not a finite number: {losses[-5:]}")
    print(f"train loss: first log {losses[0]:.3f}, last log {losses[-1]:.3f}")
    if not speed:
        model.save_pretrained(str(Path("outputs") / run / "adapter"))    # saved before prediction, so it is never lost

    # ---- predictions and metrics
    summary, pred_sec_total = {}, 0.0
    for set_name, d in evals.items():
        print(f"predicting {set_name}: {len(d)} prefixes")
        t1 = time.time()
        raw = generate_labels(model, tok, build, d["text"].tolist(), cfg["predict_batch_size"], cfg["max_new_tokens"],
                              end_id)
        sec = time.time() - t1
        pred_sec_total += sec
        parsed = [parse_answer(r) for r in raw]
        d = d.assign(raw=raw, parsed=[p is not None for p in parsed],
                     y_pred=[p or wrong_label(y) for p, y in zip(parsed, d["y_true"])])
        unreadable = int((~d["parsed"]).sum())
        name = f"{run}_{set_name}"
        d[COLS].to_csv(pred_dir / f"{name}.csv", index=False)
        d[COLS + ["raw", "parsed"]].to_csv(pred_dir / f"{name}_raw.csv", index=False)
        config = {"eval_set": set_name, "decoding": "greedy", "unreadable_answers": unreadable,
                  "unreadable_rate": unreadable / len(d),
                  "unreadable_mapped_to": "an error: legit on scam chats, phishing on legit chats",
                  "sec_per_prefix_gpu_batched": sec / len(d), "train_prefixes": len(train),
                  **{k: v for k, v in cfg.items() if k not in ("run_name", "eval_sets")}}
        path = save_metrics(d[COLS], name, metric_dir, config)
        write_report(d[COLS], metric_dir / f"{name}_report.txt")
        metrics = json.loads(path.read_text(encoding="utf-8"))["metrics"]
        summary[set_name] = {"n_prefixes": len(d), "predict_sec": round(sec, 1), "unreadable": unreadable,
                             "unreadable_examples": d.loc[~d["parsed"], "raw"].unique()[:10].tolist()}
        for src, m in metrics.items():
            fa, at = m["false_alarms"], m["alert_time"]["exact"]
            alarms = "-" if fa["chat_rate"] is None else f"{round(fa['chat_rate'] * fa['n_legit_chats'])}/{fa['n_legit_chats']}"
            print(f"  [{name} / {src}] chat macro-F1 {m['chat_level']['macro_f1']:.3f} | prefix macro-F1 "
                  f"{m['prefix_level']['macro_f1']:.3f} | legit chats flagged {alarms} | right type "
                  f"{at['detected']}/{at['n_chats']} | unreadable {unreadable}/{len(d)}")

    # ---- log
    gpu = torch.cuda.get_device_name(0) if cuda else "cpu"
    n_pred = sum(v["n_prefixes"] for v in summary.values())
    timing = {"gpu": gpu, "train_sec_total": round(train_sec, 1), "val_loss_sec": round(eval_sec, 1),
              "train_prefixes_per_sec": round(len(train) * cfg["epochs"] / max(train_sec - eval_sec, 1e-9), 2),
              "predict_sec_total": round(pred_sec_total, 1),
              "predict_prefixes_per_sec": round(n_pred / max(pred_sec_total, 1e-9), 2),
              "train_peak_memory_gb": None if train_mem is None else round(train_mem, 2)}
    log = {"run": run, "speed_test": speed, "config": cfg, "transformers": TF_VERSION, "peft": __import__("peft").__version__,
           "data": {"train_prefixes_all": n_all, "train_prefixes_usable": n_usable, "train_prefixes_used": len(train),
                    "train_per_class": train["y_true"].value_counts().to_dict(), "train_chats_cut": n_cut,
                    "tokens_median": lengths[len(lengths) // 2], "tokens_max": lengths[-1]},
           "lora_parameters": n_lora, "all_parameters": n_total, "timing": timing, "sets": summary,
           "log_history": history}
    if speed:
        est_train = n_train_full * cfg["epochs"] / timing["train_prefixes_per_sec"] / 60
        est_pred = n_eval_full / timing["predict_prefixes_per_sec"] / 60
        log["estimate_full_run_min"] = {"train": round(est_train, 1), "predict": round(est_pred, 1),
                                        "total": round(est_train + est_pred, 1)}
        print(f"\nSPEED: {timing['train_prefixes_per_sec']} train prefixes/s, {timing['predict_prefixes_per_sec']} "
              f"predictions/s, peak training memory {timing['train_peak_memory_gb']} GB on {gpu}")
        print(f"ESTIMATE for {n_train_full} train prefixes and {n_eval_full} predictions: "
              f"{est_train:.0f} + {est_pred:.0f} = {est_train + est_pred:.0f} minutes")
    out = log_dir / f"{run}_{'speed' if speed else 'train_log'}.json"
    out.write_text(json.dumps(log, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    print("timing:", timing)
    print("saved", out)


if __name__ == "__main__":
    main()
