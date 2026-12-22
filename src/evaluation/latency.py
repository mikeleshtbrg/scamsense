"""Response time and cost of every model, on the same 200 val prefixes.

Two timings per model, tokenization included, model loading not included:
    one at a time   one prefix per call: what a player waits for after a new message (mean, median, p95)
    batches of 32   200 prefixes in batches: the throughput when many chats are served together

Cost of 1,000 chats = prefixes per chat (val of dataset v1.0) x 1,000 x time per prefix x price of a T4 machine.
A model that warns early reads the chat again after every message, so one chat is several prefixes.

Two steps:
    measure   (GPU) time the models, one JSON per model: results/experiment_logs/latency/<model>.json
    table     (CPU) join them with the Llama API runs: latency_table.csv and latency_table.md

Llama-3.1-8B is not timed here: it runs through an API, so its time per call and its cost come from
results/experiment_logs/llm_api/<run>/<run>_run.json.

Usage (repo root):
    python -m src.evaluation.latency measure --models rules tfidf sbert deberta qwen --weights-root /kaggle/input
    python -m src.evaluation.latency table
"""

from __future__ import annotations

import argparse
import contextlib
import glob
import io
import json
import os
import time
import traceback
from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path("results/experiment_logs/latency")
API = Path("results/experiment_logs/llm_api")
SPLITS = "data/processed/splits"
N_PREFIXES = 200
SEED = 42
WARMUP = 10
BATCH = 32
T4_USD_PER_HOUR = 0.526      # AWS g4dn.xlarge (one T4, 4 vCPUs, 16 GB), on demand, us-east-1, checked 2026-12-22

BASELINES_CONFIG = "configs/baselines_v1.yaml"
SBERT_CONFIG = "configs/baselines.yaml"
DEBERTA_RUN = "deberta_v1_lr2e5_s42"          # same architecture and input length as the chat-only runs
QWEN_CONFIG = "configs/qwen_lora/qwen25_05b_lora_noev_s42.yaml"
MODELS = ["rules", "tfidf", "sbert", "deberta", "qwen"]
NAMES = {"rules": "Keyword rules", "tfidf": "TF-IDF + LR", "sbert": "MiniLM embeddings + LR",
         "deberta": "DeBERTa-v3-base (fine-tuned)", "qwen": "Qwen2.5-0.5B + LoRA (fine-tuned)"}
LLAMA = {"llama_zs_v2": "Llama-3.1-8B zero-shot", "llama_fs1_v2": "Llama-3.1-8B few-shot (1 per class)",
         "llama_fs2_v2": "Llama-3.1-8B few-shot (2 per class)"}


class MissingWeights(Exception):
    pass


# ---------------------------------------------------------------- models: each returns texts -> labels

def _yaml(path: str) -> dict:
    import yaml
    return yaml.safe_load(open(path, encoding="utf-8"))


def _find(root: str, pattern: str, what: str) -> str:
    hits = sorted(glob.glob(f"{root}/**/{pattern}", recursive=True))
    if not hits:
        raise MissingWeights(f"no {what} under {root} (looked for {pattern})")
    return os.path.dirname(hits[0])


def _train() -> pd.DataFrame:
    from src.models.baselines import load_split
    train = load_split(SPLITS, "train")
    return train[~((train["y_true"] != "legit") & train["pre_hook"])]


def load_rules(root: str):
    from src.models.baselines import predict_rules
    return predict_rules, "CPU"


def load_tfidf(root: str):
    from src.models.baselines import fit_tfidf
    cfg = _yaml(BASELINES_CONFIG)
    return fit_tfidf(_train(), cfg["tfidf"], cfg["seed"])[0], "CPU"


def load_sbert(root: str):
    import torch
    from sentence_transformers import SentenceTransformer

    from src.models.baselines import fit_sbert
    original = SentenceTransformer.encode

    def quiet(self, *args, **kwargs):          # a progress bar per call would be timed too
        kwargs["show_progress_bar"] = False
        return original(self, *args, **kwargs)
    SentenceTransformer.encode = quiet
    cfg = _yaml(SBERT_CONFIG)
    return fit_sbert(_train(), cfg["sbert"], cfg["seed"])[0], "GPU" if torch.cuda.is_available() else "CPU"


def load_deberta(root: str):
    import torch
    from transformers import AutoModelForSequenceClassification, AutoTokenizer

    cfg = _yaml(f"configs/deberta_v1/{DEBERTA_RUN}.yaml")
    wdir = _find(root, f"{DEBERTA_RUN}/final/config.json", "DeBERTa weights")
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    try:
        tok = AutoTokenizer.from_pretrained(wdir)
    except Exception:                          # tokenizer not saved with the weights
        tok = AutoTokenizer.from_pretrained(cfg["model"])
    tok.truncation_side = cfg["truncation_side"]
    model = AutoModelForSequenceClassification.from_pretrained(wdir).to(dev).eval()

    @torch.no_grad()
    def predict(texts):
        enc = tok(texts, truncation=True, max_length=cfg["max_length"], padding=True, return_tensors="pt").to(dev)
        with torch.autocast("cuda", dtype=torch.float16, enabled=dev == "cuda"):
            ids = model(**enc).logits.argmax(-1).cpu().tolist()      # .cpu() waits for the GPU to finish
        return [model.config.id2label[i] for i in ids]
    return predict, "GPU" if dev == "cuda" else "CPU"


def load_qwen(root: str):
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from transformers import __version__ as tf_version

    cfg = _yaml(QWEN_CONFIG)
    adapter = _find(root, f"{cfg['run_name']}/adapter/adapter_config.json", "Qwen LoRA adapter")
    import torch
    from peft import PeftModel

    from src.training.train_qwen_lora import PromptBuilder, generate_labels, load_prompt, parse_answer
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    tok = AutoTokenizer.from_pretrained(cfg["model"])
    end_id = tok.convert_tokens_to_ids("<|im_end|>")
    dtype_arg = "dtype" if int(tf_version.split(".")[0]) >= 5 else "torch_dtype"
    model = AutoModelForCausalLM.from_pretrained(cfg["model"], **{dtype_arg: torch.float32})
    model = PeftModel.from_pretrained(model, adapter).to(dev).eval()
    build = PromptBuilder(tok, *load_prompt(cfg["prompt"]), cfg["max_chat_tokens"])

    def predict(texts):                        # the same code that produced the saved predictions
        with contextlib.redirect_stdout(io.StringIO()):
            raw = generate_labels(model, tok, build, list(texts), BATCH, cfg["max_new_tokens"], end_id)
        return [parse_answer(r) or "unreadable" for r in raw]
    return predict, "GPU" if dev == "cuda" else "CPU"


LOADERS = {"rules": load_rules, "tfidf": load_tfidf, "sbert": load_sbert, "deberta": load_deberta, "qwen": load_qwen}


# ---------------------------------------------------------------- timing

def sample_prefixes(n: int = N_PREFIXES) -> tuple[pd.DataFrame, float]:
    """n random val prefixes without [EVENT] lines, and the mean number of prefixes per val chat."""
    val = pd.read_json(Path(SPLITS) / "val_prefixes.jsonl", lines=True)
    per_chat = len(val) / val["chat_id"].nunique()
    d = val.sample(n, random_state=SEED).reset_index(drop=True)
    d["text"] = ["\n".join(l for l in t.split("\n") if not l.startswith("[EVENT]")) for t in d["text"]]
    return d, per_chat


def time_model(predict, texts: list[str], repeats: int = 3) -> dict:
    predict(texts[:BATCH])                                           # warm-up: the first GPU calls are slower
    for t in texts[:WARMUP]:
        predict([t])
    single, labels = [], []
    for t in texts:
        t0 = time.perf_counter()
        labels += predict([t])
        single.append((time.perf_counter() - t0) * 1000)
    batched = []
    for _ in range(repeats):
        t0 = time.perf_counter()
        for i in range(0, len(texts), BATCH):
            predict(texts[i:i + BATCH])
        batched.append((time.perf_counter() - t0) * 1000 / len(texts))
    return {"ms_mean": float(np.mean(single)), "ms_median": float(np.median(single)),
            "ms_p95": float(np.percentile(single, 95)), "ms_batched": float(np.median(batched)),
            "ms_single_all": [round(x, 3) for x in single], "labels": labels}


def measure(models: list[str], root: str) -> None:
    import platform

    import torch
    OUT.mkdir(parents=True, exist_ok=True)
    d, per_chat = sample_prefixes()
    texts = d["text"].tolist()
    gpu = torch.cuda.get_device_name(0) if torch.cuda.is_available() else None
    print(f"{len(texts)} val prefixes, {per_chat:.2f} prefixes per chat | GPU: {gpu}")
    skipped = []
    for m in models:
        try:
            predict, device = LOADERS[m](root)
        except MissingWeights as e:
            print(f"SKIPPED {m}: {e}")
            skipped.append(m)
            continue
        except Exception:                      # one broken model must not lose the timings of the others
            print(f"FAILED {m}:\n{traceback.format_exc()[-3000:]}")
            skipped.append(m)
            continue
        r = time_model(predict, texts)
        agree = float(np.mean([a == b for a, b in zip(r["labels"], d["y_true"])]))
        r = {"model": m, "device": device, "gpu": gpu, "n_prefixes": len(texts), "batch_size": BATCH,
             "prefixes_per_chat": per_chat, "share_labels_equal_gold": agree, "torch": torch.__version__,
             "python": platform.python_version(), "date": time.strftime("%Y-%m-%d"), **r}
        (OUT / f"{m}.json").write_text(json.dumps(r, indent=1), encoding="utf-8")
        print(f"{m:8s} {device} | one at a time: mean {r['ms_mean']:.2f} ms, median {r['ms_median']:.2f}, "
              f"p95 {r['ms_p95']:.2f} | batches of {BATCH}: {r['ms_batched']:.2f} ms per prefix | "
              f"labels equal to gold {agree:.0%}", flush=True)
        del predict
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
    print("measured:", [m for m in models if m not in skipped], "| skipped:", skipped)


# ---------------------------------------------------------------- table

def gpu_cost(ms: float, per_chat: float) -> float:
    """USD for 1,000 chats on one T4 machine that is busy all the time."""
    return ms / 1000 * per_chat * 1000 / 3600 * T4_USD_PER_HOUR


def table() -> None:
    rows, per_chat = [], None
    for m in MODELS:
        p = OUT / f"{m}.json"
        if not p.exists():
            print("not measured yet:", m)
            continue
        r = json.loads(p.read_text(encoding="utf-8"))
        per_chat = r["prefixes_per_chat"]
        rows.append({"model": NAMES[m], "measured_on": f"Kaggle {r['gpu'] or ''} machine, {r['device']}",
                     "ms_mean": r["ms_mean"], "ms_median": r["ms_median"], "ms_p95": r["ms_p95"],
                     "ms_batched": r["ms_batched"], "usd_1000_chats": gpu_cost(r["ms_mean"], per_chat),
                     "usd_1000_chats_batched": gpu_cost(r["ms_batched"], per_chat)})
    if per_chat is None:
        raise SystemExit(f"nothing measured in {OUT}: run the measure step first")
    for run, name in LLAMA.items():
        r = json.loads((API / run / f"{run}_run.json").read_text(encoding="utf-8"))
        rows.append({"model": name, "measured_on": f"API ({r['providers_answered'][0]}, {r['quantization']})",
                     "ms_mean": r["sec_per_prefix_api"] * 1000, "ms_median": None, "ms_p95": None, "ms_batched": None,
                     "usd_1000_chats": r["cost_usd"] / r["n_prefixes"] * per_chat * 1000,
                     "usd_1000_chats_batched": None})
    df = pd.DataFrame(rows)
    df.round(4).to_csv(OUT / "latency_table.csv", index=False)

    def f(x, digits):
        return "–" if x is None or pd.isna(x) else f"{x:,.{digits}f}"
    lines = ["| model | measured on | ms per prefix, mean | median | p95 | ms per prefix in batches of 32 | "
             "$ per 1,000 chats, one at a time | $ per 1,000 chats, batches |", "|---|---|---:|---:|---:|---:|---:|---:|"]
    for r in rows:
        lines.append(f"| {r['model']} | {r['measured_on']} | {f(r['ms_mean'], 1)} | {f(r['ms_median'], 1)} | "
                     f"{f(r['ms_p95'], 1)} | {f(r['ms_batched'], 1)} | {f(r['usd_1000_chats'], 4)} | "
                     f"{f(r['usd_1000_chats_batched'], 4)} |")
    notes = f"""
- {N_PREFIXES} random val prefixes of dataset v1.0 (seed {SEED}), `[EVENT]` lines removed, the same prefixes for every model
  except Llama. Tokenization is included, model loading is not.
- One chat = {per_chat:.2f} prefixes on average (val of v1.0): the model reads the chat again after every message.
- Cost on the T4: time x ${T4_USD_PER_HOUR} per hour (AWS g4dn.xlarge on demand, us-east-1, checked 2026-12-22), for a machine that
  is busy all the time. Kaggle itself is free. Keyword rules and TF-IDF use only the CPU, so for them it is an upper bound.
- Llama ran through an API: its time is the response time of one call, network included, with 6 calls in parallel, and its cost is
  what the API charged. Its prefixes are those of the API runs, so the times are not one-to-one with the T4 rows.
"""
    (OUT / "latency_table.md").write_text("# Response time and cost per model\n\n" + "\n".join(lines) + "\n" + notes,
                                          encoding="utf-8")
    print("\n".join(lines))
    print("saved", OUT / "latency_table.md")


def main() -> None:
    ap = argparse.ArgumentParser(description="Response time and cost of every model.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("measure")
    p.add_argument("--models", nargs="+", choices=MODELS, default=MODELS)
    p.add_argument("--weights-root", default="/kaggle/input")
    sub.add_parser("table")
    args = ap.parse_args()
    if args.cmd == "measure":
        measure(args.models, args.weights_root)
    else:
        table()


if __name__ == "__main__":
    main()
