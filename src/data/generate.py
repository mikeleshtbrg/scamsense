"""Generate synthetic chats with Bespoke Curator and Azure OpenAI.

config -> prompt() -> API -> parse() -> TradeChat, one log record per API response.

Usage (from the repo root):
    python -X utf8 -m src.data.generate --dry-run    # show the prompt, no API call
    python -X utf8 -m src.data.generate              # 10 chats, 2 per class
    python -X utf8 -m src.data.generate --ids s42_00001 s42_00004
    python -X utf8 -m src.data.generate --round 1 --fewshots configs/fewshots/round1.json
        # bootstrapping round 1: 10 chats per class, with few-shot examples
    python -X utf8 -m src.data.generate --pilot --fewshots configs/fewshots_v1.json
        # pilot: 50 chats, 10 per class from the first 100 configs of each class
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import sys
import types
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv

from src.data.fewshots import examples_for, load_fewshots, render_examples
from src.data.sample_configs import GEN_CFG, ROOT, load_yaml
from src.data.trade_chat import build_chat
from src.utils.log import log_sample, read_log
from src.utils.seed import set_seed

PROMPT_FILE = ROOT / "configs" / "prompts" / "generation_prompt.md"

# Chat Completions parameters (Curator does not use the Responses API).
# max_completion_tokens includes the hidden reasoning tokens.
REASONING_EFFORT = "low"
MAX_COMPLETION_TOKENS = 6000
# Rate limits for Curator. Keep them below the quota of the Azure deployment.
MAX_REQUESTS_PER_MINUTE = 20
MAX_TOKENS_PER_MINUTE = 200_000
# Bootstrapping rounds take configs after the first ones of each class, so they
# do not reuse the configs of the 10-chat test and the pilot.
BOOTSTRAP_SKIP = 100
PILOT_PER_CLASS = 10
LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]


# ---------------------------------------------------------------- prompt

def lookup_table(doc: str, name: str) -> dict[str, str]:
    """The '- key: value' lines under '### name' in the prompt file."""
    match = re.search(rf"^### {name}\b.*?\n(.*?)(?=^### |\Z)", doc, re.M | re.S)
    if not match:
        raise ValueError(f"table {name} not found in {PROMPT_FILE.name}")
    table = {}
    for line in match.group(1).splitlines():
        if line.startswith("- ") and ": " in line:
            key, value = line[2:].split(": ", 1)
            table[key.removesuffix(" (legit)").strip()] = value.strip()
    return table


def load_prompt_file(path: Path = PROMPT_FILE) -> tuple[str, dict]:
    """(template, lookup tables). The .md file is the single source of truth."""
    doc = path.read_text(encoding="utf-8")
    template = doc.split("---PROMPT START---")[1].split("---PROMPT END---")[0].strip()
    names = ["GAME", "SITUATION", "VARIANT", "TACTIC", "REACTION", "STYLE",
             "SCAM_WORD_RULE", "HOOK_RULE", "IMAGE", "PRETEXT", "STORY"]
    return template, {n: lookup_table(doc, n) for n in names}


def event_sentence(event: dict, cfg: dict) -> str:
    """One event in words. Mirrors the EVENTS table in the prompt file."""
    attrs, kind = event["attrs"], event["type"]
    if kind == "friend_request":
        age = "newly created" if attrs["account_age"] == "new" else "old"
        if attrs["sender"] == "partner":
            text = f"<USER_1> sends <USER_WARN> a friend request (account looks {age})."
        else:
            if cfg["label"] == "fake_middleman" or cfg["legit_subtype"] == "official_middleman":
                role = "the middleman"
            elif cfg["impersonated"] == "staff":
                role = 'the "staff member"'
            else:
                role = "a third account"
            text = f"<USER_2> ({role}) sends <USER_WARN> a friend request (account looks {age})."
    elif kind == "trade_offer":
        who, other = "<USER_1>", "opens a trade offer"
        if attrs["sender"] == "warn":
            who, other = "<USER_WARN>", "sends a trade offer"
        text = f"{who} {other} with items of {attrs['value']} value."
    elif kind == "trade_offer_changed":
        text = (f"The items in the trade offer change from {attrs['old_value']} value "
                f"to {attrs['new_value']} value.")
    else:
        raise ValueError(f"unknown event type: {kind}")
    n = event["after_msg"]
    when = "Before message 1" if n == 0 else f"After message {n}"
    return f"{when}: {text}"


def build_prompt(cfg: dict, template: str, tables: dict,
                 examples: list[dict] | None = None) -> str:
    label = cfg["label"]
    legit = label == "legit"
    situation = tables["SITUATION"][f"legit / {cfg['legit_subtype']}" if legit else label]
    if label == "impersonation":
        situation = situation.replace("{VARIANT}", tables["VARIANT"][cfg["impersonated"]])
        if cfg["impersonated"] == "person":  # KeyError: configs sampled before stories
            situation = situation.replace("{STORY}", tables["STORY"][cfg["account_story"]])
    if label == "phishing":  # KeyError: configs sampled before pretexts
        situation = situation.replace("{PRETEXT}", tables["PRETEXT"][cfg["pretext"]])
    if legit:
        hook_rule = tables["HOOK_RULE"]["legit"]
    else:
        hook_rule = (tables["HOOK_RULE"]["scam classes"]
                     .replace("{hook_msg-1}", str(cfg["hook_msg"] - 1))
                     .replace("{hook_msg}", str(cfg["hook_msg"])))
    events = " ".join(event_sentence(e, cfg) for e in cfg["events"]) or "none."

    if examples:
        template = template.replace("{FEW_SHOTS}", render_examples(examples))
    else:  # no examples: remove the whole section
        start = template.index("## Example chats")
        template = template[:start] + template[template.index("## This chat"):]
    values = {
        "GAME": tables["GAME"][cfg["game"]],
        "SITUATION": situation,
        "TACTIC": "plays it straight" if legit else tables["TACTIC"][cfg["tactic"]],
        "REACTION": tables["REACTION"][cfg["victim_reaction"]],
        "ITEM_VALUE": cfg["item_value"],
        "LENGTH": str(cfg["length"]),
        "STYLE": tables["STYLE"][cfg["style"]],
        "SCAM_WORD_RULE": tables["SCAM_WORD_RULE"][f"scam_word={str(cfg['scam_word']).lower()}"],
        "HOOK_RULE": hook_rule,
        "EVENTS": events,
        "IMAGE": tables["IMAGE"][cfg["image"]],  # KeyError: configs sampled before images
    }
    # str.format would break on the JSON braces in the template, so replace by name.
    for key, value in values.items():
        template = template.replace("{" + key + "}", value)
    if not legit:  # SITUATION may name the hook message too
        template = template.replace("{hook_msg}", str(cfg["hook_msg"]))
    # Only our field names: the template also shows "{item}" as a forbidden example.
    left = [k for k in [*values, "VARIANT", "PRETEXT", "STORY", "FEW_SHOTS", "hook_msg", "hook_msg-1"]
            if "{" + k + "}" in template]
    if left:
        raise ValueError(f"unfilled fields in prompt: {left}")
    return template


# ---------------------------------------------------------------- configs

def read_configs(gen: dict) -> list[dict]:
    path = (ROOT / gen["paths"]["configs_sampled"]
            / f"configs_seed{gen['seed']}_n{gen['n_configs']}.jsonl")
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def pick_ten(configs: list[dict]) -> list[dict]:
    """The first matching configs in file order: 2 per class, with both
    impersonation targets and two different legit subtypes."""
    wanted = [
        ("legit", "normal_trade", None, 1),
        ("legit", "official_middleman", None, 1),
        ("fake_middleman", None, None, 2),
        ("fake_payment", None, None, 2),
        ("phishing", None, None, 2),
        ("impersonation", None, "person", 1),
        ("impersonation", None, "staff", 1),
    ]
    chosen = []
    for label, subtype, target, k in wanted:
        match = [c for c in configs
                 if c["label"] == label and c["legit_subtype"] == subtype
                 and c["impersonated"] == target]
        chosen.extend(match[:k])
    return chosen


def pick_pilot(configs: list[dict], seed: int, per_class: int = PILOT_PER_CLASS) -> list[dict]:
    """The pilot: per class per_class configs drawn at random (fixed seed) from the
    first BOOTSTRAP_SKIP of that class, so they never overlap the bootstrapping rounds.
    Split evenly over the legit subtypes and the impersonation targets."""
    rng = random.Random(f"pilot-{seed}")
    chosen = []
    for label in LABELS:
        pool = [c for c in configs if c["label"] == label][:BOOTSTRAP_SKIP]
        groups: dict[str | None, list[dict]] = {}
        for c in pool:
            groups.setdefault(c["legit_subtype"] or c["impersonated"], []).append(c)
        keys = sorted(groups, key=str)
        picked = []
        for i, key in enumerate(keys):
            k = per_class // len(keys) + (1 if i < per_class % len(keys) else 0)
            picked.extend(rng.sample(groups[key], k))
        chosen.extend(sorted(picked, key=lambda c: c["config_id"]))
    return chosen


def pick_round(configs: list[dict], rnd: int, per_class: int) -> list[dict]:
    """Bootstrapping round rnd (1, 2, 3): per class the next per_class configs in
    file order after BOOTSTRAP_SKIP, so every round gets new configs."""
    start = BOOTSTRAP_SKIP + (rnd - 1) * per_class
    chosen = []
    for label in LABELS:
        chosen.extend([c for c in configs if c["label"] == label][start:start + per_class])
    return chosen


# ---------------------------------------------------------------- curator

def import_curator():
    """Set Curator's environment, then import it (order matters)."""
    os.environ.setdefault("CURATOR_DISABLE_CACHE", "1")  # every run calls the API again
    os.environ.setdefault("CURATOR_CACHE_DIR", str(ROOT / ".curator"))  # gitignored
    os.environ.setdefault("TELEMETRY_ENABLED", "false")
    if sys.platform == "win32":
        # Curator 0.1.31 imports the Unix-only module "resource", only to raise the
        # open-files limit. On Windows a stand-in that does nothing is enough.
        stub = types.ModuleType("resource")
        stub.RLIMIT_NOFILE = 0
        stub.getrlimit = lambda _limit: (512, 512)
        stub.setrlimit = lambda _limit, _values: None
        sys.modules.setdefault("resource", stub)
    from bespokelabs import curator

    return curator


def make_generator(curator, *, gen: dict, run_id: str, deployment: str,
                   base_url: str, api_key: str, log_path: Path,
                   fewshots: list[dict] | None = None):
    template, tables = load_prompt_file()
    pool = fewshots or []
    generation_params = {
        "temperature": gen["temperature"],
        "reasoning_effort": REASONING_EFFORT,
        "max_completion_tokens": MAX_COMPLETION_TOKENS,
        "response_format": {"type": "json_object"},
    }

    logged: set[str] = set()  # API response ids already written to the log

    class TradeChatGenerator(curator.LLM):
        # parse() gets the whole API response (text, model, token usage).
        return_completions_object = True

        def prompt(self, input: dict) -> str:
            cfg = json.loads(input["config_json"])
            return build_prompt(cfg, template, tables, examples_for(cfg, pool))

        def parse(self, input: dict, response: dict) -> dict:
            cfg = json.loads(input["config_json"])
            choice = response["choices"][0]
            raw_output = choice["message"].get("content") or ""
            chat, reasons = build_chat(raw_output, cfg)
            usage = response.get("usage") or {}
            row = {
                "config_id": cfg["config_id"],
                # JSON text: events have different keys, which Curator's table
                # cannot hold in one nested column.
                "chat_json": chat.model_dump_json() if chat else "",
                "reasons": "; ".join(reasons),
            }
            # Curator 0.1.31 calls parse() twice for every response: when it arrives
            # and again when it builds the dataset. Log only the first time.
            if response["id"] in logged:
                return row
            log_sample(
                log_path,
                config_id=cfg["config_id"],
                prompt=self.prompt(input),
                model=response.get("model") or deployment,
                raw_output=raw_output,
                seed=gen["seed"],
                params=generation_params,
                label=cfg["label"],
                hook_msg=cfg["hook_msg"],
                few_shot_ids=[ex["id"] for ex in examples_for(cfg, pool)],
                parsed=chat.model_dump() if chat else None,
                usage={
                    "input_tokens": usage.get("prompt_tokens"),
                    "output_tokens": usage.get("completion_tokens"),
                    "total_tokens": usage.get("total_tokens"),
                    "details": usage.get("completion_tokens_details"),
                },
                finish_reason=choice.get("finish_reason"),
                reject_reasons=reasons,
                run_id=run_id,
                response_id=response["id"],
                attempt=input["attempt"],
            )
            logged.add(response["id"])
            return row

    return TradeChatGenerator(
        model_name=deployment,
        backend="openai",  # Azure's v1 endpoint speaks the OpenAI protocol
        generation_params=generation_params,
        backend_params={
            "base_url": base_url,
            "api_key": api_key,
            "max_requests_per_minute": MAX_REQUESTS_PER_MINUTE,
            "max_tokens_per_minute": MAX_TOKENS_PER_MINUTE,
            "max_retries": 3,
            "require_all_responses": False,
            "invalid_finish_reasons": [],  # parse() sees and logs cut-off answers too
        },
    )


# ---------------------------------------------------------------- main

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ids", nargs="+", help="config ids (default: 10 chosen configs)")
    ap.add_argument("--attempts", type=int, default=3, help="max tries per config")
    ap.add_argument("--dry-run", action="store_true", help="print the first prompt only")
    ap.add_argument("--fewshots", help="few-shot file, e.g. configs/fewshots/round1.json")
    ap.add_argument("--round", type=int, choices=[1, 2, 3],
                    help="bootstrapping round: --per-class new configs per class")
    ap.add_argument("--per-class", type=int, default=10)
    ap.add_argument("--pilot", action="store_true",
                    help="pilot: 10 random configs per class from the first 100 of each class")
    args = ap.parse_args(argv)

    if not sys.flags.utf8_mode:
        raise SystemExit("run with UTF-8 mode: python -X utf8 -m src.data.generate")

    gen = load_yaml(GEN_CFG)
    set_seed(gen["seed"])
    configs = read_configs(gen)
    if args.ids:
        by_id = {c["config_id"]: c for c in configs}
        unknown = [i for i in args.ids if i not in by_id]
        if unknown:
            raise SystemExit(f"unknown config ids: {unknown}")
        chosen = [by_id[i] for i in args.ids]
    elif args.pilot:
        chosen = pick_pilot(configs, gen["seed"])
    elif args.round:
        chosen = pick_round(configs, args.round, args.per_class)
    else:
        chosen = pick_ten(configs)
    fewshots = load_fewshots(args.fewshots) if args.fewshots else None

    for c in chosen:
        extra = c["legit_subtype"] or c["impersonated"] or c.get("pretext") or c["tactic"]
        print(f"{c['config_id']}  {c['label']:<15} {extra:<20} {c['length']:>2} msgs  "
              f"hook={c['hook_msg']}  scam_word={c['scam_word']}  image={c['image']}")
    if args.dry_run:
        print("\n--- prompt for", chosen[0]["config_id"], "---\n")
        examples = examples_for(chosen[0], fewshots or [])
        print(build_prompt(chosen[0], *load_prompt_file(), examples))
        print("\nfew-shot ids:", [ex["id"] for ex in examples])
        return 0

    load_dotenv(ROOT / ".env")
    names = ["AZURE_OPENAI_ENDPOINT", "AZURE_OPENAI_API_KEY", "AZURE_OPENAI_DEPLOYMENT"]
    missing = [n for n in names if not os.getenv(n)]
    if missing:
        raise SystemExit(f"missing in .env: {missing}")

    now = datetime.now(timezone.utc)
    run_id = now.strftime("%Y%m%dT%H%M%SZ")
    log_path = ROOT / gen["paths"]["log"]
    curator = import_curator()
    llm = make_generator(
        curator,
        gen=gen,
        run_id=run_id,
        deployment=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        base_url=os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/") + "/openai/v1",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
        log_path=log_path,
        fewshots=fewshots,
    )

    pending = {c["config_id"]: c for c in chosen}
    accepted: dict[str, str] = {}
    for attempt in range(1, args.attempts + 1):
        if not pending:
            break
        print(f"\n=== attempt {attempt}: {len(pending)} configs ===")
        rows = [{"config_id": i, "config_json": json.dumps(c), "attempt": attempt}
                for i, c in pending.items()]
        result = llm(rows)
        for row in result.dataset:
            if row["chat_json"]:
                accepted[row["config_id"]] = row["chat_json"]
                pending.pop(row["config_id"], None)
            else:
                print(f"rejected {row['config_id']}: {row['reasons']}")

    out_dir = ROOT / gen["paths"]["out_raw"]
    out_dir.mkdir(parents=True, exist_ok=True)
    tag = "pilot_" if args.pilot else f"round{args.round}_" if args.round else ""
    out_path = out_dir / f"chats_seed{gen['seed']}_{tag}{run_id}.jsonl"
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        for c in chosen:
            if c["config_id"] in accepted:
                row = {"config_id": c["config_id"], **json.loads(accepted[c["config_id"]])}
                f.write(json.dumps(row, ensure_ascii=False) + "\n")

    # Verify against the log file itself, not against what is in memory.
    records = [r for r in read_log(log_path) if r.get("run_id") == run_id]
    logged_ok = {r["config_id"] for r in records if r["parsed"]}
    tokens_in = sum(r["usage"]["input_tokens"] or 0 for r in records)
    tokens_out = sum(r["usage"]["output_tokens"] or 0 for r in records)
    print(f"\nrun_id: {run_id}")
    print(f"accepted chats: {len(accepted)}/{len(chosen)}  -> {out_path}")
    print(f"log records in this run: {len(records)}  -> {log_path}")
    print(f"tokens: input={tokens_in}  output={tokens_out}")
    complete = len(accepted) == len(chosen) and logged_ok == set(accepted)
    print("DONE" if complete else "NOT DONE: some configs have no accepted, logged chat")
    return 0 if complete else 1


if __name__ == "__main__":
    sys.exit(main())
