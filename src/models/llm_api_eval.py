"""Run the zero-shot / few-shot LLM baseline through OpenRouter and write the same CSV as the Kaggle notebook.

The Kaggle notebook (notebooks/05_zero_shot_llama.ipynb) ran Llama-3.1-8B-Instruct in 4-bit on a T4.
This script sends the same prompt and the same prefixes to an API provider instead, so the
zero-shot and few-shot runs share one backend. The CSV it writes has the notebook's columns
(set, chat_id, k, y_true, y_pred, hook_msg, source, raw, parsed, sec, prompt_tokens, plus
completion_tokens, cost and provider), so the evaluation is the usual one:

    python -m src.models.zero_shot_eval --kaggle-csv <the CSV> --name <name> --run-json <the run json>

Every answer is appended to results/experiment_logs/llm_api/<name>/answers.jsonl as soon as it
arrives. A stopped run continues where it stopped when the same command is run again.
Needs OPENROUTER_API_KEY and OPENROUTER_BASE_URL in .env (see .env.example).

Run from the repo root (in .venv):
    python -X utf8 -m src.models.llm_api_eval --providers                    # prices + precision, no key needed
    python -X utf8 -m src.models.llm_api_eval --smoke                        # one call: key, provider, prefill
    python -X utf8 -m src.models.llm_api_eval --name llama_zs_v2 --limit 20  # cost probe on 20 val prefixes
    python -X utf8 -m src.models.llm_api_eval --name llama_zs_v2             # full run (val + real_test)
    python -X utf8 -m src.models.llm_api_eval --name llama_fs2_v2 --shots 2  # few-shot, 2 training chats per class
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]
MODEL = "meta-llama/llama-3.1-8b-instruct"
PROVIDER = "deepinfra"
QUANTIZATION = "fp8"
PROMPT = "configs/prompts/zero_shot_prompt_v2.md"
PREFIX_DIR = "data/processed/splits"
FINAL_SETS = {"test", "final_test"}   # opened once, with --final-run
LOG_DIR = ROOT / "results" / "experiment_logs" / "llm_api"
PREFILL = '{"label": "'
MAX_TOKENS = 12
EXAMPLE_SEED = 42
MAX_EXAMPLE_TOKENS = 450          # rough count (characters / 4); keeps the few-shot prompt short
CSV_COLS = ["set", "chat_id", "k", "y_true", "y_pred", "hook_msg", "source", "raw", "parsed",
            "sec", "prompt_tokens", "completion_tokens", "cost", "provider"]
LINK_TYPED = re.compile(r"<LINK_(?:OFFICIAL|LOOKALIKE|CHECK)>")


# ---------- prompt ----------

def read_prompt(path: str | Path, kaggle_parse: bool = False) -> tuple[str, str]:
    """(system, user) from a prompt file.

    Normal: the parts start at the lines that are exactly '===SYSTEM===' and '===USER==='.
    kaggle_parse=True repeats the notebook's text split (split on the first '===SYSTEM===' anywhere
    in the file). In zero_shot_prompt_v1.md the header also contains that string, so on Kaggle the
    system message was the header notes and not the 'You are a safety assistant ...' line. The
    backend check uses it to send exactly what Kaggle sent.
    """
    text = Path(path).read_text(encoding="utf-8")
    if kaggle_parse:
        system = text.split("===SYSTEM===")[1].split("===USER===")[0].strip()
        user = text.split("===USER===")[1].strip()
    else:
        lines = text.splitlines()
        s, u = lines.index("===SYSTEM==="), lines.index("===USER===")
        system = "\n".join(lines[s + 1:u]).strip()
        user = "\n".join(lines[u + 1:]).strip()
    if "{CHAT}" not in user:
        raise ValueError(f"{path}: the user part has no {{CHAT}}")
    return system, user


def rough_tokens(text: str) -> int:
    return len(text) // 4 + 1


def render_example_chat(chat: dict, neutral: bool = True) -> str:
    from src.data.events import render_chat
    msgs = chat["messages"]
    if neutral:
        msgs = [LINK_TYPED.sub("<LINK>", m) for m in msgs]
    return render_chat(msgs, chat.get("events", []))


def pick_examples(train_chats: list[dict], shots: int, seed: int = EXAMPLE_SEED,
                  max_tokens: int = MAX_EXAMPLE_TOKENS) -> list[dict]:
    """`shots` whole training chats per class, the same for every prefix.

    Only chats with split == 'train' and at most `max_tokens` (rough count) are candidates.
    Classes are drawn in a fixed order with one seeded generator; the examples are then shuffled
    with the same generator, so the classes are mixed and the order does not depend on the class.
    """
    rng = random.Random(seed)
    picked = []
    for label in LABELS:
        pool = sorted((c for c in train_chats if c.get("split") == "train" and c["label"] == label
                       and rough_tokens(render_example_chat(c)) <= max_tokens),
                      key=lambda c: c["chat_id"])
        if len(pool) < shots:
            raise SystemExit(f"only {len(pool)} training chats of {label} fit in {max_tokens} tokens")
        picked += rng.sample(pool, shots)
    rng.shuffle(picked)
    return [{"chat_id": c["chat_id"], "label": c["label"], "text": render_example_chat(c)} for c in picked]


def examples_block(examples: list[dict]) -> str:
    if not examples:
        return ""
    parts = ["## Examples",
             "Each example is a whole chat from another conversation, with its correct answer."]
    for i, e in enumerate(examples, start=1):
        parts += ["", f"### Example {i}", e["text"], f'Answer: {{"label": "{e["label"]}"}}']
    return "\n".join(parts) + "\n"


def fill_user(user: str, chat_text: str, examples: list[dict]) -> str:
    if "{EXAMPLES}" in user:
        user = user.replace("{EXAMPLES}\n", examples_block(examples)).replace("{EXAMPLES}", examples_block(examples))
    elif examples:
        raise ValueError("few-shot needs a prompt with an {EXAMPLES} line (zero_shot_prompt_v2.md)")
    return user.replace("{CHAT}", chat_text)


def build_messages(system: str, user: str, chat_text: str, examples: list[dict], prefill: bool) -> list[dict]:
    msgs = [{"role": "system", "content": system},
            {"role": "user", "content": fill_user(user, chat_text, examples)}]
    if prefill:
        msgs.append({"role": "assistant", "content": PREFILL})
    return msgs


# ---------- answers ----------

def parse(raw: str) -> tuple[str, bool]:
    """The notebook's parse, plus: if the provider ignored the prefill and wrote the whole JSON,
    the label is taken from it first. Not readable -> legit, counted as unreadable."""
    m = re.search(r'"label"\s*:\s*"([^"]*)', raw or "")
    s = m.group(1) if m else (raw or "")
    s = s.split('"')[0].strip().lower()
    if s in LABELS:
        return s, True
    hits = [l for l in LABELS if s.startswith(l) or (len(s) >= 4 and l.startswith(s))]
    return (hits[0], True) if len(hits) == 1 else ("legit", False)


# ---------- data ----------

def load_jsonl(path: str | Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_rows(prefix_dir: str | Path, sets: list[str], val_chats: int | None = None,
              limit: int | None = None, final_run: bool = False) -> list[dict]:
    if set(sets) & FINAL_SETS:
        if not final_run:
            raise SystemExit("test and final_test are kept for the final run (--final-run)")
        if limit is not None or set(sets) - FINAL_SETS:
            raise SystemExit("--final-run is one full run on test / final_test only: no --limit, no other sets")
    rows = []
    for s in sets:
        for r in load_jsonl(Path(prefix_dir) / f"{s}_prefixes.jsonl"):
            rows.append({"set": s, "chat_id": r["chat_id"], "k": r["k"], "y_true": r["y_true"],
                         "hook_msg": r["hook_msg"], "source": r["source"], "text": r["text"]})
    if val_chats is not None:                       # same sample rule as the notebook (VAL_CHATS)
        ids = sorted({r["chat_id"] for r in rows if r["set"] == "val"})
        keep = set(random.Random(42).sample(ids, val_chats))
        rows = [r for r in rows if r["set"] != "val" or r["chat_id"] in keep]
    if limit is not None:                           # cost probe: the first prefixes of the first set
        rows = [r for r in rows if r["set"] == sets[0]][:limit]
    return rows


def key(r: dict) -> str:
    return f"{r['set']}|{r['chat_id']}|{r['k']}"


def done_keys(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            a = json.loads(line)
            if a.get("status") == "ok":
                out[a["key"]] = a
    return out


# ---------- API ----------

def client():
    from dotenv import load_dotenv
    from openai import OpenAI
    load_dotenv(ROOT / ".env")
    key_, base = os.getenv("OPENROUTER_API_KEY"), os.getenv("OPENROUTER_BASE_URL")
    if not key_ or not base:
        raise SystemExit("OPENROUTER_API_KEY / OPENROUTER_BASE_URL missing in .env")
    return OpenAI(base_url=base, api_key=key_, max_retries=0, timeout=60)


def provider_block(provider: str, quantization: str | None) -> dict:
    p = {"order": [provider], "allow_fallbacks": False}
    if quantization:
        p["quantizations"] = [quantization]
    return p


def ask(cl, model: str, messages: list[dict], provider: dict, max_tokens: int = MAX_TOKENS,
        tries: int = 6) -> dict:
    """One greedy call. Retries on 429, 5xx and network errors (2, 4, 8 ... s)."""
    from openai import APIConnectionError, APIStatusError, APITimeoutError, RateLimitError
    for attempt in range(1, tries + 1):
        t0 = time.time()
        try:
            resp = cl.chat.completions.create(
                model=model, messages=messages, temperature=0, max_tokens=max_tokens, seed=0,
                extra_body={"provider": provider, "usage": {"include": True}})
        except (RateLimitError, APIConnectionError, APITimeoutError) as e:
            err = e
        except APIStatusError as e:
            if e.status_code < 500:
                raise
            err = e
        else:
            d = resp.model_dump()
            usage = d.get("usage") or {}
            return {"raw": d["choices"][0]["message"]["content"] or "",
                    "finish_reason": d["choices"][0].get("finish_reason"),
                    "provider": d.get("provider"), "prompt_tokens": usage.get("prompt_tokens"),
                    "completion_tokens": usage.get("completion_tokens"), "cost": usage.get("cost"),
                    "sec": round(time.time() - t0, 3), "attempts": attempt}
        if attempt == tries:
            raise err
        time.sleep(2 ** attempt)


def list_providers(model: str) -> None:
    """Endpoints of the model on OpenRouter: provider, precision, price. Public, no key needed."""
    import urllib.request
    url = f"https://openrouter.ai/api/v1/models/{model}/endpoints"
    with urllib.request.urlopen(url, timeout=30) as f:
        data = json.load(f)["data"]
    print(f"{'provider':<18}{'tag':<26}{'precision':<11}{'$ in /1M':>10}{'$ out /1M':>11}")
    for e in data["endpoints"]:
        pr = e.get("pricing", {})
        print(f"{e.get('provider_name', ''):<18}{e.get('tag', ''):<26}{str(e.get('quantization')):<11}"
              f"{float(pr.get('prompt', 0)) * 1e6:>10.3f}{float(pr.get('completion', 0)) * 1e6:>11.3f}")


# ---------- run ----------

def run(args) -> None:
    out_dir = LOG_DIR / args.name
    out_dir.mkdir(parents=True, exist_ok=True)
    answers = out_dir / ("answers_probe.jsonl" if args.limit else "answers.jsonl")

    system, user = read_prompt(ROOT / args.prompt, args.kaggle_parse)
    examples = []
    if args.shots:
        if args.examples_json:                       # the same examples as an earlier run
            examples = json.loads((ROOT / args.examples_json).read_text(encoding="utf-8"))
            if len(examples) != args.shots * len(LABELS):
                raise SystemExit(f"{args.examples_json} has {len(examples)} examples, not {args.shots} per class")
        else:
            examples = pick_examples(load_jsonl(ROOT / args.train_chats), args.shots, args.example_seed,
                                     args.max_example_tokens)
        (out_dir / "examples.json").write_text(json.dumps(examples, indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"{len(examples)} examples from {args.examples_json or args.train_chats}: " + ", ".join(e["chat_id"] for e in examples))

    rows = load_rows(ROOT / args.prefix_dir, args.sets, args.val_chats, args.limit, args.final_run)
    done = done_keys(answers)
    todo = [r for r in rows if key(r) not in done]
    print(f"{len(rows)} prefixes, {len(rows) - len(todo)} already answered, {len(todo)} to send "
          f"({args.workers} in parallel) -> {answers.relative_to(ROOT)}")

    provider = provider_block(args.provider, args.quantization)
    cl, lock = client(), threading.Lock()
    spent, n_ok, n_err, t_start = 0.0, 0, 0, time.time()

    def one(r):
        msgs = build_messages(system, user, r["text"], examples, not args.no_prefill)
        try:
            a = ask(cl, args.model, msgs, provider)
            return {"key": key(r), "status": "ok", **a}
        except Exception as e:                       # logged, not saved as ok: the next run retries it
            return {"key": key(r), "status": f"error: {type(e).__name__}: {str(e)[:200]}"}

    with open(answers, "a", encoding="utf-8") as f, ThreadPoolExecutor(args.workers) as pool:
        futures = [pool.submit(one, r) for r in todo]
        for i, fut in enumerate(as_completed(futures), start=1):
            a = fut.result()
            with lock:
                f.write(json.dumps({**a, "ts": time.strftime("%Y-%m-%dT%H:%M:%S")}, ensure_ascii=False) + "\n")
                f.flush()
                if a["status"] == "ok":
                    n_ok += 1
                    spent += a.get("cost") or 0
                    done[a["key"]] = a
                else:
                    n_err += 1
                    print("  ", a["key"], a["status"])
            if i % 100 == 0 or i == len(futures):
                el = time.time() - t_start
                print(f"{i}/{len(futures)} | errors {n_err} | ${spent:.4f} so far | "
                      f"~{el / i * (len(futures) - i) / 60:.0f} min left", flush=True)

    missing = [r for r in rows if key(r) not in done]
    if missing:
        print(f"\n{len(missing)} prefixes have no answer yet. Run the same command again to send only them.")
        return
    write_outputs(args, rows, done, examples, out_dir)


def write_outputs(args, rows: list[dict], done: dict[str, dict], examples: list[dict], out_dir: Path) -> None:
    import pandas as pd
    recs = []
    for r in rows:
        a = done[key(r)]
        lab, ok = parse(a["raw"])
        recs.append({"set": r["set"], "chat_id": r["chat_id"], "k": r["k"], "y_true": r["y_true"],
                     "y_pred": lab, "hook_msg": r["hook_msg"], "source": r["source"], "raw": a["raw"],
                     "parsed": ok, "sec": a["sec"], "prompt_tokens": a["prompt_tokens"],
                     "completion_tokens": a["completion_tokens"], "cost": a.get("cost"),
                     "provider": a.get("provider")})
    df = pd.DataFrame(recs, columns=CSV_COLS)
    tag = "_probe" if args.limit else ""
    csv_path = out_dir / f"{args.name}{tag}.csv"
    df.to_csv(csv_path, index=False)

    raws = df["raw"].fillna("")
    run_info = {
        "backend": "OpenRouter API",
        "model": args.model,
        "provider_requested": args.provider,
        "providers_answered": sorted(df["provider"].dropna().unique().tolist()),
        "quantization": args.quantization or "not pinned (see the provider page)",
        "decoding": f"greedy (temperature 0), max_tokens {MAX_TOKENS}",
        "prefill": not args.no_prefill,
        "answers_with_full_json": int(raws.str.lstrip().str.startswith("{").sum()),
        "prompt": args.prompt,
        "prompt_parse": "kaggle notebook split" if args.kaggle_parse else "marker lines",
        "prefix_dir": args.prefix_dir,
        "shots_per_class": args.shots,
        "examples": [{"chat_id": e["chat_id"], "label": e["label"]} for e in examples],
        "example_seed": args.example_seed if args.shots else None,
        "examples_from": (args.examples_json or args.train_chats) if args.shots else None,
        "n_prefixes": len(df),
        "cost_usd": round(float(df["cost"].fillna(0).sum()), 6),
        "mean_prompt_tokens": float(df["prompt_tokens"].mean()),
        "sec_per_prefix_api": float(df["sec"].mean()),
        "date": time.strftime("%Y-%m-%d"),
    }
    run_path = out_dir / f"{args.name}{tag}_run.json"
    run_path.write_text(json.dumps(run_info, indent=1, ensure_ascii=False), encoding="utf-8")

    unread = int((~df["parsed"]).sum())
    print(f"\nsaved {csv_path.relative_to(ROOT)} ({len(df)} rows) and {run_path.name}")
    print(f"provider(s) that answered: {run_info['providers_answered']}")
    print(f"not readable: {unread} ({unread / len(df):.1%}) | whole-JSON answers (prefill ignored): "
          f"{run_info['answers_with_full_json']}")
    print(f"cost ${run_info['cost_usd']:.4f} | mean prompt tokens {run_info['mean_prompt_tokens']:.0f} | "
          f"{run_info['sec_per_prefix_api']:.2f} s per call")
    if args.limit:
        per = run_info["cost_usd"] / len(df)
        full = len(load_rows(ROOT / args.prefix_dir, args.sets, args.val_chats))
        print(f"\nESTIMATE for the full run ({full} prefixes, sets {args.sets}): ${per * full:.3f} "
              f"(${per * 1000:.4f} per 1,000 prefixes)")
        print("first answers:", raws.head(5).tolist())


def smoke(args) -> None:
    system, user = read_prompt(ROOT / args.prompt, args.kaggle_parse)
    text = "<USER_1>: hey can u vote for my team pls\n<USER_1>: <LINK>\n<USER_WARN>: ok what do i do"
    a = ask(client(), args.model, build_messages(system, user, text, [], not args.no_prefill),
            provider_block(args.provider, args.quantization))
    print(json.dumps(a, indent=1, ensure_ascii=False))
    print("parsed:", parse(a["raw"]))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--providers", action="store_true", help="print the model's providers, precision and prices")
    ap.add_argument("--smoke", action="store_true", help="one call on a made-up 3-line chat")
    ap.add_argument("--name", default="llama_zs_v2", help="run name (folder and file names)")
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--provider", default=PROVIDER, help="OpenRouter provider slug, e.g. deepinfra or groq")
    ap.add_argument("--quantization", default=QUANTIZATION,
                    help="precision to require from the provider (fp8, bf16 ...); '' = do not filter")
    ap.add_argument("--prompt", default=PROMPT)
    ap.add_argument("--kaggle-parse", action="store_true",
                    help="split the prompt file exactly as the Kaggle notebook did (backend check with v1)")
    ap.add_argument("--prefix-dir", default=PREFIX_DIR)
    ap.add_argument("--sets", nargs="+", default=["val", "real_test"])
    ap.add_argument("--val-chats", type=int, default=None, help="sample of val chats (all their prefixes)")
    ap.add_argument("--limit", type=int, default=None, help="cost probe: only the first N prefixes")
    ap.add_argument("--shots", type=int, default=0, help="training chats per class in the prompt (0 = zero-shot)")
    ap.add_argument("--train-chats", default=f"{PREFIX_DIR}/train_chats.jsonl")
    ap.add_argument("--examples-json", default=None, help="reuse the examples.json of an earlier few-shot run")
    ap.add_argument("--final-run", action="store_true", help="allow the sets test and final_test (once, at the end)")
    ap.add_argument("--example-seed", type=int, default=EXAMPLE_SEED)
    ap.add_argument("--max-example-tokens", type=int, default=MAX_EXAMPLE_TOKENS)
    ap.add_argument("--no-prefill", action="store_true", help="do not start the answer with {\"label\": \"")
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args()

    if args.providers:
        list_providers(args.model)
    elif args.smoke:
        smoke(args)
    else:
        run(args)


if __name__ == "__main__":
    main()
