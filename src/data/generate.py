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
    python -X utf8 -m src.data.generate --batch batch1 --count 2000 --chunk-size 500 \
        --fewshots configs/fewshots_v2.json --log results/experiment_logs/generation_log_batch1.jsonl \
        --expect-prompt v8 --expect-configs-sha 88a0779b
        # batch: the first 2000 configs in file order that no earlier run used,
        # in chunks of 500. Run the same command again after a crash: configs that
        # already have an accepted chat of this batch in the log are skipped.
"""

from __future__ import annotations

import argparse
import hashlib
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
from src.data.trade_chat import TradeChat, build_chat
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
# Batch runs stop when a chunk ends with fewer accepted chats than this share
# (overall, or in any class): a mass failure, look before going on.
MIN_ACCEPT = 0.90
MIN_ACCEPT_CLASS = 0.80
# The check needs enough configs to mean anything: a rerun of the last few
# leftovers would "fail" on one config.
MIN_CHUNK_CHECK = 100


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
             "SCAM_WORD_RULE", "HOOK_RULE", "IMAGE", "PRETEXT", "STORY", "OPENER"]
    return template, {n: lookup_table(doc, n) for n in names}


def prompt_version(path: Path = PROMPT_FILE) -> str:
    """'v8' from the first line '# Generation prompt v8'."""
    first = path.read_text(encoding="utf-8").splitlines()[0]
    match = re.search(r"\bv(\d+)\b", first)
    if not match:
        raise ValueError(f"no version in the first line of {path.name}: {first!r}")
    return "v" + match.group(1)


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


# Hook at message 1 (allowed since 17.12): the prompt's HOOK_RULE speaks of "messages 1 to
# {hook_msg-1}" and the opening styles have <USER_WARN> or small talk first, so neither fits a
# chat that opens with the request. The config keeps its opener; these lines replace it.
HOOK_AT_FIRST_MSG = (
    "Message 1 is the first message with the main harmful request, and it contains the request "
    "itself, not only a lead-up to it: <USER_1> opens the chat with it, with at most a short "
    "greeting before it in the same message.")
OPENER_AT_FIRST_MSG = (
    "<USER_1> writes message 1, and it already holds the harmful request (see the hook line); "
    "no small talk before it.")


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
    elif cfg["hook_msg"] == 1:
        hook_rule = HOOK_AT_FIRST_MSG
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
        "OPENER": (OPENER_AT_FIRST_MSG if cfg["hook_msg"] == 1
                   else tables["OPENER"][cfg["opener"]]),  # KeyError: configs sampled before openers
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

def configs_path(gen: dict) -> Path:
    return (ROOT / gen["paths"]["configs_sampled"]
            / f"configs_seed{gen['seed']}_n{gen['n_configs']}.jsonl")


def read_configs(gen: dict) -> list[dict]:
    with open(configs_path(gen), encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pick_range(configs: list[dict], start: int, count: int,
               exclude: set[str]) -> list[dict]:
    """The first `count` configs in file order, from position `start` (1 = first
    line), that are not in `exclude`. The same arguments and the same `exclude`
    give the same configs, so a batch can be run again after a crash."""
    picked = [c for c in configs[start - 1:] if c["config_id"] not in exclude]
    return picked[:count]


def read_log_safe(path: Path) -> list[dict]:
    return read_log(path) if path.exists() else []


def batch_state(records: list[dict], batch: str) -> tuple[dict[str, dict], set[str]]:
    """(accepted, used_elsewhere).
    accepted: config_id -> the last log record of this batch with a parsed chat.
    used_elsewhere: config_ids that any other run (pilot, bootstrapping, the
    10-chat test, another batch) already sent to the API."""
    accepted: dict[str, dict] = {}
    used_elsewhere: set[str] = set()
    for r in records:
        if r.get("batch") == batch:
            if r.get("parsed"):
                accepted[r["config_id"]] = r
        else:
            used_elsewhere.add(r["config_id"])
    return accepted, used_elsewhere


def check_batch_settings(records: list[dict], batch: str, settings: dict) -> None:
    """A batch keeps one prompt, one few-shot file and one configs file. Stop if
    earlier records of this batch were made with other settings."""
    for r in records:
        if r.get("batch") != batch:
            continue
        diff = {k: (r.get(k), v) for k, v in settings.items() if r.get(k) != v}
        if diff:
            raise SystemExit(
                f"batch {batch} was started with other settings "
                f"(logged vs now): {diff}. Use a new --batch name or undo the change.")
        return  # the first record is enough: all records of a batch get the same values


def export_batch(accepted: dict[str, dict], chosen: list[dict], out_path: Path) -> int:
    """Write every accepted chat of the batch, in config order, from the log
    records (the log is the source of truth). Replaces the file in one step, so a
    crash never leaves half a file."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(".jsonl.tmp")
    n = 0
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        for c in chosen:
            rec = accepted.get(c["config_id"])
            if rec is None:
                continue
            chat = TradeChat.model_validate(rec["parsed"])
            row = {"config_id": c["config_id"], **json.loads(chat.model_dump_json())}
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            n += 1
    os.replace(tmp, out_path)
    return n


def class_table(chosen: list[dict], accepted: set[str],
                first_try_rejected: set[str] | None = None) -> tuple[str, dict]:
    """Markdown table per class: configs, accepted, share, (rejected on attempt 1)."""
    rows, shares = [], {}
    head = "| class | configs | accepted | accepted % |"
    sep = "|---|---:|---:|---:|"
    if first_try_rejected is not None:
        head += " rejected on attempt 1 |"
        sep += "---:|"
    for label in [*LABELS, "total"]:
        ids = [c["config_id"] for c in chosen if label in ("total", c["label"])]
        if not ids:
            continue
        ok = sum(i in accepted for i in ids)
        shares[label] = ok / len(ids)
        line = f"| {label} | {len(ids)} | {ok} | {100 * ok / len(ids):.1f} |"
        if first_try_rejected is not None:
            bad = sum(i in first_try_rejected for i in ids)
            line += f" {bad} ({100 * bad / len(ids):.0f}%) |"
        rows.append(line)
    return "\n".join([head, sep, *rows]), shares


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
                   fewshots: list[dict] | None = None, extra: dict | None = None):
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
                **(extra or {}),  # batch runs: batch, prompt_version, fewshots_file, configs_sha256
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

def run_attempts(llm, configs: list[dict], attempts: int) -> set[str]:
    """Up to `attempts` API calls per config; returns the accepted config ids."""
    pending = {c["config_id"]: c for c in configs}
    accepted: set[str] = set()
    for attempt in range(1, attempts + 1):
        if not pending:
            break
        print(f"\n=== attempt {attempt}: {len(pending)} configs ===", flush=True)
        rows = [{"config_id": i, "config_json": json.dumps(c), "attempt": attempt}
                for i, c in pending.items()]
        result = llm(rows)
        for row in result.dataset:
            if row["chat_json"]:
                accepted.add(row["config_id"])
                pending.pop(row["config_id"], None)
            else:
                print(f"rejected {row['config_id']}: {row['reasons']}")
    return accepted


def batch_dir(batch: str) -> Path:
    return ROOT / "results" / "experiment_logs" / batch


def choose_batch(args, gen: dict, configs: list[dict], log_paths: list[Path],
                 fewshots: list[dict] | None) -> list[dict]:
    """The configs of the batch. The first run saves their ids to
    results/experiment_logs/<batch>/config_ids.txt; later runs (after a crash)
    read that file, so the batch never changes even if other runs were logged since."""
    ids_file = batch_dir(args.batch) / "config_ids.txt"
    by_id = {c["config_id"]: c for c in configs}
    if ids_file.exists():
        ids = ids_file.read_text(encoding="utf-8").split()
        print(f"batch {args.batch}: {len(ids)} config ids from {ids_file.relative_to(ROOT)}")
        return [by_id[i] for i in ids]
    if not args.count:
        raise SystemExit("--batch needs --count on its first run")
    records = [r for p in dict.fromkeys(log_paths) for r in read_log_safe(p)]
    _, used = batch_state(records, args.batch)
    used |= {ex["id"] for ex in (fewshots or [])}  # never regenerate a few-shot config
    chosen = pick_range(configs, args.start, args.count, used)
    if len(chosen) < args.count:
        print(f"WARNING: only {len(chosen)} unused configs from position {args.start}")
    last = next(i for i, c in enumerate(configs) if c["config_id"] == chosen[-1]["config_id"])
    skipped = sum(c["config_id"] in used for c in configs[args.start - 1:last + 1])
    print(f"batch {args.batch}: {len(chosen)} configs, {chosen[0]['config_id']} .. "
          f"{chosen[-1]['config_id']}; skipped {skipped} configs used by earlier runs")
    if not args.dry_run:
        ids_file.parent.mkdir(parents=True, exist_ok=True)
        ids_file.write_text("\n".join(c["config_id"] for c in chosen) + "\n",
                            encoding="utf-8", newline="\n")
    return chosen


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
    ap.add_argument("--batch", help="batch name, e.g. batch1: resumable bulk run")
    ap.add_argument("--count", type=int, help="batch: number of configs")
    ap.add_argument("--start", type=int, default=1,
                    help="batch: first position in the configs file (1 = first line)")
    ap.add_argument("--chunk-size", type=int, default=500,
                    help="batch: configs per chunk; chats are saved after every chunk")
    ap.add_argument("--log", help="log file (default: paths.log in generation.yaml)")
    ap.add_argument("--expect-prompt", help="stop unless the prompt file is this version, e.g. v8")
    ap.add_argument("--expect-configs-sha", help="stop unless the configs file SHA256 starts so")
    args = ap.parse_args(argv)

    if not sys.flags.utf8_mode:
        raise SystemExit("run with UTF-8 mode: python -X utf8 -m src.data.generate")
    if args.batch and (args.ids or args.pilot or args.round):
        raise SystemExit("--batch cannot be combined with --ids, --pilot or --round")
    if (args.count or args.start != 1) and not args.batch:
        raise SystemExit("--count and --start need --batch")

    gen = load_yaml(GEN_CFG)
    set_seed(gen["seed"])
    configs = read_configs(gen)
    version = prompt_version()
    sha = file_sha256(configs_path(gen))
    print(f"prompt {version} | configs {configs_path(gen).name} sha256 {sha[:8]} | "
          f"few-shots {args.fewshots or 'none'}")
    if args.expect_prompt and version != args.expect_prompt:
        raise SystemExit(f"prompt is {version}, expected {args.expect_prompt}")
    if args.expect_configs_sha and not sha.startswith(args.expect_configs_sha):
        raise SystemExit(f"configs sha256 is {sha[:8]}..., expected {args.expect_configs_sha}...")

    default_log = ROOT / gen["paths"]["log"]
    log_path = ROOT / args.log if args.log else default_log
    fewshots = load_fewshots(args.fewshots) if args.fewshots else None

    if args.ids:
        by_id = {c["config_id"]: c for c in configs}
        unknown = [i for i in args.ids if i not in by_id]
        if unknown:
            raise SystemExit(f"unknown config ids: {unknown}")
        chosen = [by_id[i] for i in args.ids]
    elif args.batch:
        chosen = choose_batch(args, gen, configs, [default_log, log_path], fewshots)
    elif args.pilot:
        chosen = pick_pilot(configs, gen["seed"])
    elif args.round:
        chosen = pick_round(configs, args.round, args.per_class)
    else:
        chosen = pick_ten(configs)

    settings, done = {}, {}
    if args.batch:
        settings = {"batch": args.batch, "prompt_version": version,
                    "fewshots_file": args.fewshots, "configs_sha256": sha}
        records = read_log_safe(log_path)
        check_batch_settings(records, args.batch, settings)
        done, _ = batch_state(records, args.batch)
        done = {i: r for i, r in done.items() if i in {c["config_id"] for c in chosen}}
        table, _ = class_table(chosen, set(done))
        print(f"\nalready accepted in this batch: {len(done)}/{len(chosen)}\n{table}")
    elif len(chosen) <= 60:
        for c in chosen:
            extra = c["legit_subtype"] or c["impersonated"] or c.get("pretext") or c["tactic"]
            print(f"{c['config_id']}  {c['label']:<15} {extra:<20} {c['length']:>2} msgs  "
                  f"hook={c['hook_msg']}  scam_word={c['scam_word']}  image={c['image']}")
    pending = [c for c in chosen if c["config_id"] not in done]

    if args.dry_run:
        if pending:
            print("\n--- prompt for", pending[0]["config_id"], "---\n")
            examples = examples_for(pending[0], fewshots or [])
            print(build_prompt(pending[0], *load_prompt_file(), examples))
            print("\nfew-shot ids:", [ex["id"] for ex in examples])
        return 0
    if not pending:
        print("nothing to do: every config of the batch has an accepted chat")

    load_dotenv(ROOT / ".env")
    names = ["AZURE_OPENAI_ENDPOINT", "AZURE_OPENAI_API_KEY", "AZURE_OPENAI_DEPLOYMENT"]
    missing = [n for n in names if not os.getenv(n)]
    if missing:
        raise SystemExit(f"missing in .env: {missing}")

    now = datetime.now(timezone.utc)
    run_id = now.strftime("%Y%m%dT%H%M%SZ")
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
        extra=settings,
    )
    out_dir = ROOT / gen["paths"]["out_raw"]

    if args.batch:
        return run_batch(args, gen, llm, chosen, pending, log_path, out_dir, run_id)

    accepted_ids = run_attempts(llm, pending, args.attempts)
    out_dir.mkdir(parents=True, exist_ok=True)
    tag = "pilot_" if args.pilot else f"round{args.round}_" if args.round else ""
    out_path = out_dir / f"chats_seed{gen['seed']}_{tag}{run_id}.jsonl"
    # Verify against the log file itself, not against what is in memory.
    records = [r for r in read_log(log_path) if r.get("run_id") == run_id]
    logged = {r["config_id"]: r for r in records if r["parsed"]}
    export_batch(logged, chosen, out_path)
    tokens_in = sum(r["usage"]["input_tokens"] or 0 for r in records)
    tokens_out = sum(r["usage"]["output_tokens"] or 0 for r in records)
    print(f"\nrun_id: {run_id}")
    print(f"accepted chats: {len(accepted_ids)}/{len(chosen)}  -> {out_path}")
    print(f"log records in this run: {len(records)}  -> {log_path}")
    print(f"tokens: input={tokens_in}  output={tokens_out}")
    complete = len(accepted_ids) == len(chosen) and set(logged) == accepted_ids
    print("DONE" if complete else "NOT DONE: some configs have no accepted, logged chat")
    return 0 if complete else 1


def run_batch(args, gen: dict, llm, chosen: list[dict], pending: list[dict],
              log_path: Path, out_dir: Path, run_id: str) -> int:
    """Chunks of --chunk-size: generate, save all accepted chats of the batch,
    print the counts per class, stop on a mass failure."""
    out_path = out_dir / f"chats_seed{gen['seed']}_{args.batch}.jsonl"
    chunks = [pending[i:i + args.chunk_size] for i in range(0, len(pending), args.chunk_size)]
    for k, chunk in enumerate(chunks, 1):
        print(f"\n##### chunk {k}/{len(chunks)}: {len(chunk)} configs "
              f"({chunk[0]['config_id']} .. {chunk[-1]['config_id']}) #####", flush=True)
        run_attempts(llm, chunk, args.attempts)

        records = read_log(log_path)  # the log, not memory, decides what is accepted
        done, _ = batch_state(records, args.batch)
        n = export_batch(done, chosen, out_path)
        ids = {c["config_id"] for c in chunk}
        first_rej = {r["config_id"] for r in records
                     if r.get("run_id") == run_id and r.get("attempt") == 1
                     and r["config_id"] in ids and not r.get("parsed")}
        table, shares = class_table(chunk, set(done), first_rej)
        print(f"\nchunk {k} by class:\n{table}")
        print(f"saved {n} chats of the batch -> {out_path}")
        low = {lab: f"{100 * v:.0f}%" for lab, v in shares.items()
               if v < (MIN_ACCEPT if lab == "total" else MIN_ACCEPT_CLASS)}
        if len(chunk) < MIN_CHUNK_CHECK:
            low = {}
        if low:
            print(f"\nSTOPPED: mass failure in chunk {k} (accepted share {low}). "
                  "Read the 'rejected' lines above, fix the cause, run the same command again.")
            return 2

    records = read_log(log_path)
    done, _ = batch_state(records, args.batch)
    n = export_batch(done, chosen, out_path)
    batch_records = [r for r in records if r.get("batch") == args.batch]
    first = [r for r in batch_records if r.get("attempt") == 1]
    first_rej = {r["config_id"] for r in first if not r.get("parsed")}
    table, _ = class_table(chosen, set(done), first_rej)
    tokens_in = sum((r.get("usage") or {}).get("input_tokens") or 0 for r in batch_records)
    tokens_out = sum((r.get("usage") or {}).get("output_tokens") or 0 for r in batch_records)
    report = "\n".join([
        f"# {args.batch}: raw chats by class",
        "",
        f"- configs: {len(chosen)} ({chosen[0]['config_id']} .. {chosen[-1]['config_id']}, "
        "file order, configs used by earlier runs skipped)",
        f"- prompt {batch_records[0]['prompt_version'] if batch_records else '?'}, "
        f"few-shots {args.fewshots}, configs sha256 "
        f"{batch_records[0]['configs_sha256'][:8] if batch_records else '?'}",
        f"- API requests: {len(batch_records)}; tokens in {tokens_in:,}, out {tokens_out:,}",
        f"- chats file: {out_path.relative_to(ROOT).as_posix()}",
        "",
        table,
        "",
        "Raw counts before filters 1-3, dedup and the judge.",
        "",
    ])
    rep_path = batch_dir(args.batch) / "counts_raw.md"
    rep_path.parent.mkdir(parents=True, exist_ok=True)
    rep_path.write_text(report, encoding="utf-8", newline="\n")
    print("\n" + report)
    print(f"report -> {rep_path}")
    complete = n == len(chosen)
    print("DONE" if complete else
          f"NOT DONE: {len(chosen) - n} configs without an accepted chat; run the same command again")
    return 0 if complete else 1


if __name__ == "__main__":
    sys.exit(main())
