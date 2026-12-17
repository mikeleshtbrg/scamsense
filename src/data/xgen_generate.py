"""Generate the cross-generator validation set through OpenRouter (4 non-GPT model families).

Every answer is appended to results/experiment_logs/xgen_val/generation_log.jsonl with the
model, the provider that answered, the seed, token counts and the cost reported by OpenRouter.
Calls that already have a good answer in the log are skipped, so the script can be re-run
after an error. src/data/build_xgen_val.py turns the log into data/processed/xgen_val.jsonl.

Needs OPENROUTER_API_KEY and OPENROUTER_BASE_URL in .env (see .env.example).

Run from the repo root:
    python -X utf8 -m src.data.xgen_generate --smoke      # one tiny call: is the key working?
    python -X utf8 -m src.data.xgen_generate --plan       # print the planned calls, no API use
    python -X utf8 -m src.data.xgen_generate --first      # the first call of each model (4 calls)
    python -X utf8 -m src.data.xgen_generate              # all remaining calls
    python -X utf8 -m src.data.xgen_generate --redo gemma_05_phishing ...   # run calls again, new seed
"""

from __future__ import annotations

import argparse
import json
import os
import re
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROMPT_MD = ROOT / "configs" / "prompts" / "xgen_val_prompt.md"
LOG = ROOT / "results" / "experiment_logs" / "xgen_val" / "generation_log.jsonl"

MODELS = [
    "deepseek/deepseek-v3.2",
    "qwen/qwen3-235b-a22b-2507",
    "mistralai/mistral-small-3.2-24b-instruct",
    "google/gemma-3-27b-it",
]
SMOKE_MODEL = "mistralai/mistral-small-3.2-24b-instruct"
SCAMS = ["fake_middleman", "fake_payment", "phishing", "impersonation"]
GAMES = ["CS2", "Dota 2", "TF2", "Rust", "Roblox", "a Discord trading server"]
TEMPERATURE = 0.9
MAX_TOKENS = 4000
SEED0 = 1000
REDO_SEED_STEP = 500
EXTRA_FAKE_PAYMENT = [            # (model, call number, short)
    ("deepseek/deepseek-v3.2", 11, False),
    ("deepseek/deepseek-v3.2", 12, True),
    ("deepseek/deepseek-v3.2", 13, False),
    ("qwen/qwen3-235b-a22b-2507", 11, False),
    ("qwen/qwen3-235b-a22b-2507", 12, True),
]


def model_short(model: str) -> str:
    return model.split("/")[1].split("-")[0]          # deepseek, qwen3, mistral, gemma


def plan() -> list[dict]:
    """45 calls. 10 calls per model: legit regular x2, legit hard x2, every scam type once, two scam
    types a second time (rotating, so each type gets 6 calls in total). 3 calls per model
    ask for very short chats: the second legit-regular call and the two extra scam calls."""
    calls, n = [], 0
    for i, model in enumerate(MODELS):
        extra = [SCAMS[i % 4], SCAMS[(i + 1) % 4]]
        items = [("legit_regular", False), ("legit_hard", False)] + [(s, False) for s in SCAMS] \
            + [("legit_regular", True), ("legit_hard", False)] + [(s, True) for s in extra]
        for j, (cls, short) in enumerate(items, start=1):
            games = [GAMES[(n + g) % 6] for g in range(5)]
            calls.append({
                "call_id": f"{model_short(model)}_{j:02d}_{cls}{'_short' if short else ''}",
                "model": model, "cls": cls, "short": short, "games": games, "seed": SEED0 + n,
            })
            n += 1
    # Added after reading the first 40 calls: fake_payment kept only 13 chats (8% instead of 15%),
    # because the models often swapped the roles or used a fake payment link (= phishing).
    # Extra fake_payment calls go to the two models that wrote it best.
    for model, j, short in EXTRA_FAKE_PAYMENT:
        games = [GAMES[(n + g) % 6] for g in range(5)]
        calls.append({
            "call_id": f"{model_short(model)}_{j:02d}_fake_payment{'_short' if short else ''}",
            "model": model, "cls": "fake_payment", "short": short, "games": games, "seed": SEED0 + n,
        })
        n += 1
    return calls


def load_blocks(path: Path = PROMPT_MD) -> dict[str, str]:
    """The code block under every '### name' heading of the prompt file."""
    blocks, key, buf, inside = {}, None, [], False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("### ") and not inside:
            key = line[4:].strip()
        elif line.startswith("```"):
            if inside and key:
                blocks[key] = "\n".join(buf)
                key = None
            inside, buf = not inside, []
        elif inside:
            buf.append(line)
    return blocks


def build_prompt(call: dict, blocks: dict[str, str]) -> str:
    cls, scam = call["cls"], not call["cls"].startswith("legit")
    length = blocks["length_short" if call["short"] else "length_normal"]
    if scam:
        length += "\n" + blocks["hook_short" if call["short"] else "hook_normal"]
    after = blocks["after_impersonation"] if cls == "impersonation" else blocks["after_scam"] if scam else ""
    text = blocks["template"]
    for k, v in {"{CLASS_TEXT}": blocks[cls], "{GAMES}": ", ".join(call["games"]),
                 "{LENGTH_TEXT}": length, "{AFTER_TEXT}": after}.items():
        text = text.replace(k, v)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def client():
    from dotenv import load_dotenv
    from openai import OpenAI
    load_dotenv(ROOT / ".env")
    key, base = os.getenv("OPENROUTER_API_KEY"), os.getenv("OPENROUTER_BASE_URL")
    if not key or not base:
        raise SystemExit("OPENROUTER_API_KEY / OPENROUTER_BASE_URL missing in .env")
    return OpenAI(base_url=base, api_key=key)


def ask(cl, model: str, prompt: str, seed: int, max_tokens: int = MAX_TOKENS) -> dict:
    extra = {"usage": {"include": True}}
    if model.startswith("deepseek/"):
        extra["reasoning"] = {"enabled": False}        # thinking tokens are billed as output
    t0 = time.time()
    resp = cl.chat.completions.create(
        model=model, messages=[{"role": "user", "content": prompt}], temperature=TEMPERATURE,
        max_tokens=max_tokens, seed=seed, extra_body=extra)
    d = resp.model_dump()
    usage = d.get("usage") or {}
    details = usage.get("completion_tokens_details") or {}
    return {
        "provider": d.get("provider"), "model_answered": d.get("model"),
        "finish_reason": d["choices"][0].get("finish_reason"),
        "prompt_tokens": usage.get("prompt_tokens"), "completion_tokens": usage.get("completion_tokens"),
        "reasoning_tokens": details.get("reasoning_tokens"), "cost": usage.get("cost"),
        "seconds": round(time.time() - t0, 1), "output": d["choices"][0]["message"]["content"] or "",
    }


def done_ids() -> set[str]:
    if not LOG.exists():
        return set()
    rows = [json.loads(l) for l in LOG.read_text(encoding="utf-8").splitlines() if l.strip()]
    return {r["call_id"] for r in rows if r.get("status") == "ok"}


def log(rec: dict) -> None:
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--smoke", action="store_true", help="one tiny call to check the key")
    ap.add_argument("--plan", action="store_true", help="print the plan and the first prompt, no API use")
    ap.add_argument("--first", action="store_true", help="only the first call of each model")
    ap.add_argument("--model", default=None, help="only calls of this model (slug)")
    ap.add_argument("--redo", nargs="+", default=None, metavar="CALL_ID",
                    help="run these calls again with a new seed; the build uses the newest good answer")
    args = ap.parse_args()

    if args.smoke:
        r = ask(client(), SMOKE_MODEL, "Reply with one short sentence: what is a trade chat?", SEED0, 60)
        print(r["output"].strip())
        print({k: r[k] for k in ("provider", "prompt_tokens", "completion_tokens", "cost")})
        return

    calls, blocks = plan(), load_blocks()
    if args.plan:
        for c in calls:
            print(f"{c['call_id']:<40} seed={c['seed']}  games={', '.join(c['games'])}")
        print(f"\n{len(calls)} calls. First prompt:\n\n{build_prompt(calls[0], blocks)}")
        return
    if args.model:
        calls = [c for c in calls if c["model"] == args.model]
    if args.first:
        calls = [c for c in calls if c["call_id"].split("_")[1] == "01"]
    if args.redo:
        unknown = set(args.redo) - {c["call_id"] for c in calls}
        if unknown:
            raise SystemExit(f"unknown call ids: {sorted(unknown)}")
        todo = [{**c, "seed": c["seed"] + REDO_SEED_STEP} for c in calls if c["call_id"] in args.redo]
        skip = set()
    else:
        skip = done_ids()
        todo = [c for c in calls if c["call_id"] not in skip]
    print(f"{len(todo)} calls to run ({len(calls) - len(todo)} already in the log)")

    cl, total = client(), 0.0
    for c in todo:
        prompt = build_prompt(c, blocks)
        base = {"redo": bool(args.redo), "call_id": c["call_id"], "model": c["model"], "cls": c["cls"], "short": c["short"],
                "games": c["games"], "seed": c["seed"], "temperature": TEMPERATURE,
                "prompt_file": "configs/prompts/xgen_val_prompt.md", "prompt": prompt}
        for attempt in (1, 2):
            rec = {**base, "ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "attempt": attempt}
            try:
                r = ask(cl, c["model"], prompt, c["seed"])
                ok = r["finish_reason"] == "stop" and "### chat" in r["output"]
                rec.update(r, status="ok" if ok else f"bad_output ({r['finish_reason']})")
            except Exception as e:  # network / provider error: log it and try once more
                rec["status"] = f"error: {type(e).__name__}: {str(e)[:200]}"
            log(rec)
            total += rec.get("cost") or 0
            print(f"{c['call_id']:<40} {rec['status']:<22} cost=${rec.get('cost') or 0:.4f}  "
                  f"tokens in/out={rec.get('prompt_tokens')}/{rec.get('completion_tokens')}")
            if rec["status"] == "ok":
                break
    print(f"total cost of this run: ${total:.4f}")


if __name__ == "__main__":
    main()
