"""Compare two generators on the real dev set: same amount of training data, same models.

The question: does training on chats from generator B (e.g. prompt v9 + length bands)
warn about more real scams than training on the same number of chats from
generator A (e.g. prompt v8, batch 1), without more false alarms?

Subcommands (from the repo root, .venv):

    gen-stats   first-attempt rejections by length band and class, hook position,
                chat length and API cost of one generation batch (from its log).
    match       both chat files cut to the same size: for every (split, class) cell
                the larger side is sampled down to the smaller one, so the two
                training sets differ only in where the chats came from.
    configs     baseline and DeBERTa configs for both sides (only splits_dir,
                run_name, seed and epochs differ from configs/baselines.yaml and
                configs/deberta.yaml).
    table       one Markdown table from the metric files of all runs.

Usage:
    python -X utf8 -m src.evaluation.generator_gate gen-stats --batch gate_v9 \
        --log results/experiment_logs/generation_log_gate_v9.jsonl \
        --configs configs/sampled/configs_seed43_n6000.jsonl
    python -X utf8 -m src.evaluation.generator_gate match \
        --a v8=data/processed/batch1_judged.jsonl:configs/sampled/configs_seed42_n6000.jsonl \
        --b v9=data/processed/gate_v9_judged.jsonl:configs/sampled/configs_seed43_n6000.jsonl
    python -X utf8 -m src.evaluation.generator_gate configs
    python -X utf8 -m src.evaluation.generator_gate table
"""

from __future__ import annotations

import argparse
import json
import random
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path

import yaml

from src.data.split import GROUP_MAP, SPLITS, early_ids, group_key, load_jsonl, write_jsonl

LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]
SCAMS = LABELS[1:]
BANDS = ["short", "normal", "long"]
GATE_DIR = Path("results/experiment_logs/gate")
DATA_DIR = Path("data/processed/gate")
CONFIG_DIR = Path("configs/gate")
METRIC_DIR = Path("results/metrics")
SIDES = ("v8", "v9")
DEBERTA_SEEDS = (42, 43, 44)
MODELS = (("tfidf", "TF-IDF + LR"), ("sbert", "MiniLM + LR"), ("deberta", "DeBERTa-v3"))


def pct(a: int, b: int) -> str:
    return f"{100 * a / b:.0f}%" if b else "-"


# ---------------------------------------------------------------- gen-stats

def gen_stats(log: Path, batch: str, configs_path: Path, price_in: float, price_out: float) -> str:
    cfg = {c["config_id"]: c for c in load_jsonl(configs_path)}
    recs = [r for r in load_jsonl(log) if r.get("batch") == batch]
    if not recs:
        raise SystemExit(f"no records of batch {batch} in {log}")
    missing = {r["config_id"] for r in recs} - set(cfg)
    if missing:
        raise SystemExit(f"{len(missing)} config ids of the log are not in {configs_path}, "
                         f"e.g. {sorted(missing)[:3]}: wrong --configs file?")
    ids_file = Path("results/experiment_logs") / batch / "config_ids.txt"
    ids = ids_file.read_text(encoding="utf-8").split() if ids_file.exists() else sorted({r["config_id"] for r in recs})
    first = {r["config_id"]: r for r in recs if r.get("attempt") == 1}
    accepted = {r["config_id"]: r for r in recs if r.get("parsed") and not r.get("reject_reasons")}

    def band(cid: str) -> str:
        return cfg[cid].get("length_band") or "none"

    out = [f"# {batch}: generation check", "",
           f"- log: `{log.as_posix()}`, configs: `{configs_path.as_posix()}`",
           f"- configs in the batch: {len(ids)}, accepted: {len(set(ids) & set(accepted))}, "
           f"API requests: {len(recs)}", ""]

    # (1) first-attempt rejections by length band, then by class x band
    out += ["## Rejected on the first attempt, by length band", "",
            "| length band | configs | rejected on attempt 1 | accepted in the end |", "|---|---:|---:|---:|"]
    for b in BANDS + ["none"]:
        cids = [c for c in ids if band(c) == b]
        if not cids:
            continue
        rej = sum(1 for c in cids if c in first and not (first[c].get("parsed") and not first[c].get("reject_reasons")))
        out.append(f"| {b} | {len(cids)} | {rej} ({pct(rej, len(cids))}) | {sum(c in accepted for c in cids)} |")
    rej_all = sum(1 for c in ids if c in first and not (first[c].get("parsed") and not first[c].get("reject_reasons")))
    out.append(f"| all | {len(ids)} | {rej_all} ({pct(rej_all, len(ids))}) | {len(set(ids) & set(accepted))} |")

    out += ["", "| class | " + " | ".join(BANDS) + " |", "|---|" + "---:|" * len(BANDS)]
    for lab in LABELS:
        cells = []
        for b in BANDS:
            cids = [c for c in ids if cfg[c]["label"] == lab and band(c) == b]
            rej = sum(1 for c in cids if c in first and not (first[c].get("parsed") and not first[c].get("reject_reasons")))
            cells.append(f"{rej}/{len(cids)}")
        out.append(f"| {lab} | " + " | ".join(cells) + " |")
    out.append("")
    out.append("Cells: rejected on attempt 1 / configs.")

    reasons = defaultdict(Counter)
    for c in ids:
        r = first.get(c)
        if r is None or (r.get("parsed") and not r.get("reject_reasons")):
            continue
        for why in r.get("reject_reasons") or ["bad output (no parsed chat)"]:
            reasons[band(c)][re.sub(r"\d+", "N", str(why).split(":")[0])[:60]] += 1
    out += ["", "Most common first-attempt reasons per band:", ""]
    for b in BANDS:
        top = ", ".join(f"{w} ({n})" for w, n in reasons[b].most_common(4)) or "none"
        out.append(f"- {b}: {top}")

    # (2) hook position among accepted scam chats
    scam = [c for c in ids if c in accepted and cfg[c]["label"] != "legit"]
    hook1 = [c for c in scam if cfg[c]["hook_msg"] == 1]
    short = [c for c in scam if band(c) == "short"]
    out += ["", "## Hook in message 1 (accepted scam chats)", "",
            f"- all scam chats: {len(hook1)}/{len(scam)} ({pct(len(hook1), len(scam))})",
            f"- short chats (1-5 messages): {sum(cfg[c]['hook_msg'] == 1 for c in short)}/{len(short)} "
            f"({pct(sum(cfg[c]['hook_msg'] == 1 for c in short), len(short))})",
            "- real dev set for comparison: 9/21 (43%)"]

    # (3) length and cost
    lens = [len(accepted[c]["parsed"]["messages"]) for c in ids if c in accepted]
    tin = sum((r.get("usage") or {}).get("input_tokens") or 0 for r in recs)
    tout = sum((r.get("usage") or {}).get("output_tokens") or 0 for r in recs)
    cost = tin / 1e6 * price_in + tout / 1e6 * price_out
    out += ["", "## Length and cost", "",
            f"- messages per accepted chat: mean {statistics.mean(lens):.1f}, median {statistics.median(lens)}",
            f"- tokens: input {tin:,}, output {tout:,} -> about ${cost:.2f} "
            f"at ${price_in}/${price_out} per million (check the real price in Azure Cost Management)", ""]
    return "\n".join(out)


# ---------------------------------------------------------------- match

def parse_side(spec: str) -> tuple[str, Path, Path]:
    if "=" not in spec or ":" not in spec:
        raise SystemExit(f"--a/--b must be name=chats.jsonl:configs.jsonl, got {spec}")
    name, rest = spec.split("=", 1)
    chats, configs = rest.rsplit(":", 1)
    return name, Path(chats), Path(configs)


def cells(chats: list[dict], configs: dict[str, dict], mapping: dict[str, str],
          skip: set[str]) -> dict[tuple[str, str], list[dict]]:
    """(split, label) -> chats, in file order. Chats used before the batches are left out, as in split.py."""
    out = defaultdict(list)
    for c in chats:
        if c["config_id"] in skip:
            continue
        cfg = configs[c["config_id"]]
        out[(mapping[group_key(cfg)], c["label"])].append(c)
    return out


def match(a: list[dict], b: list[dict], a_cfg: dict, b_cfg: dict, mapping: dict,
          seed: int = 42, skip: set[str] | None = None) -> tuple[list[dict], list[dict], str]:
    """Sample both sides down to the same count in every (split, label) cell."""
    skip = skip or set()
    ca, cb = cells(a, a_cfg, mapping, skip), cells(b, b_cfg, mapping, skip)
    rng = random.Random(seed)
    keep_a, keep_b, rows = set(), set(), []
    for s in SPLITS:
        for lab in LABELS:
            xa, xb = ca.get((s, lab), []), cb.get((s, lab), [])
            n = min(len(xa), len(xb))
            keep_a |= {c["config_id"] for c in (xa if len(xa) == n else rng.sample(xa, n))}
            keep_b |= {c["config_id"] for c in (xb if len(xb) == n else rng.sample(xb, n))}
            rows.append((s, lab, len(xa), len(xb), n))
    out_a = [c for c in a if c["config_id"] in keep_a]       # file order kept
    out_b = [c for c in b if c["config_id"] in keep_b]
    md = ["| split | class | side A before | side B before | both after |", "|---|---|---:|---:|---:|"]
    md += [f"| {s} | {lab} | {na} | {nb} | {n} |" for s, lab, na, nb, n in rows]
    for s in SPLITS:
        md.append(f"| {s} | all | {sum(r[2] for r in rows if r[0] == s)} | "
                  f"{sum(r[3] for r in rows if r[0] == s)} | {sum(r[4] for r in rows if r[0] == s)} |")
    return out_a, out_b, "\n".join(md)


# ---------------------------------------------------------------- configs

def write_configs(epochs: int, seeds=DEBERTA_SEEDS) -> list[Path]:
    base = yaml.safe_load(Path("configs/baselines.yaml").read_text(encoding="utf-8"))
    deb = yaml.safe_load(Path("configs/deberta.yaml").read_text(encoding="utf-8"))
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    written = []
    for side in SIDES:
        splits = (DATA_DIR / side / "splits").as_posix()
        p = CONFIG_DIR / f"baselines_{side}.yaml"
        p.write_text("# Generator comparison: same settings as configs/baselines.yaml, other data.\n"
                     + yaml.safe_dump({**base, "splits_dir": splits}, sort_keys=False), encoding="utf-8")
        written.append(p)
        for seed in seeds:
            p = CONFIG_DIR / f"deberta_{side}_s{seed}.yaml"
            cfg = {**deb, "run_name": f"gate_{side}_deberta_s{seed}", "seed": seed,
                   "splits_dir": splits, "epochs": epochs}
            p.write_text("# Generator comparison: configs/deberta.yaml with other data, seed and epochs.\n"
                         + yaml.safe_dump(cfg, sort_keys=False), encoding="utf-8")
            written.append(p)
    return written


# ---------------------------------------------------------------- table

def read_run(name: str) -> dict | None:
    real, val = METRIC_DIR / f"{name}_real_test.json", METRIC_DIR / f"{name}_val.json"
    if not real.exists():
        return None
    m = json.loads(real.read_text(encoding="utf-8"))["metrics"]
    r, other = m["real"], m.get("synthetic_other", {})
    fa = other.get("false_alarms", {})
    out = {
        "type": r["alert_time"]["exact"]["detected"], "any": r["alert_time"]["any_scam"]["detected"],
        "n": r["alert_time"]["exact"]["n_chats"], "f1": r["chat_level"]["macro_f1"],
        "fa": round((fa.get("chat_rate") or 0) * (fa.get("n_legit_chats") or 0)), "fa_n": fa.get("n_legit_chats") or 0,
        "timely": r["alert_time"]["exact"]["detected"] * (r["alert_time"]["exact"]["share_at_or_before_hook"] or 0),
    }
    per = r["alert_time"].get("exact_per_class", {})
    for lab in ("phishing", "impersonation", "fake_middleman"):
        out[f"type_{lab}"] = (per.get(lab) or {}).get("detected") or 0
        out[f"n_{lab}"] = (per.get(lab) or {}).get("n_chats") or 0
    if val.exists():
        v = json.loads(val.read_text(encoding="utf-8"))["metrics"]["all"]
        out["val_fa"] = v["false_alarms"]["chat_rate"]
        out["val_f1"] = v["chat_level"]["macro_f1"]
    return out


def mean_runs(runs: list[dict]) -> dict:
    keys = ["type", "any", "f1", "fa", "timely", "val_fa", "val_f1",
            "type_phishing", "type_impersonation", "type_fake_middleman"]
    out = {k: statistics.mean(r[k] for r in runs) for k in keys if all(k in r for r in runs)}
    for k in ("n", "fa_n", "n_phishing", "n_impersonation", "n_fake_middleman"):
        out[k] = runs[0][k]
    out["sd_type"] = statistics.pstdev(r["type"] for r in runs) if len(runs) > 1 else 0.0
    return out


def fmt(x, digits=0) -> str:
    return f"{x:.{digits}f}" if isinstance(x, float) else str(x)


def table(seeds=DEBERTA_SEEDS) -> str:
    rows, found = [], 0
    for key, title in MODELS:
        per_side = {}
        for side in SIDES:
            if key == "deberta":
                runs = [r for s in seeds if (r := read_run(f"gate_{side}_deberta_s{s}"))]
                per_side[side] = (mean_runs(runs), len(runs)) if runs else (None, 0)
            else:
                r = read_run(f"gate_{side}_{key}")
                per_side[side] = (r, 1) if r else (None, 0)
        for side in SIDES:
            r, k = per_side[side]
            if r is None:
                rows.append(f"| {title} | {side} | missing | | | | | | |")
                continue
            found += 1
            d = 1 if k > 1 else 0
            sd = f" (sd {r['sd_type']:.1f})" if k > 1 else ""
            val_fa = f"{100 * r['val_fa']:.0f}%" if "val_fa" in r else "-"
            by_class = " · ".join(f"{fmt(r['type_' + lab], d)}/{r['n_' + lab]}"
                                  for lab in ("phishing", "impersonation", "fake_middleman"))
            rows.append(f"| {title}{f' · mean of {k} seeds' if k > 1 else ''} | {side} | "
                        f"{fmt(r['type'], d)}/{r['n']}{sd} | {by_class} | {fmt(r['any'], d)}/{r['n']} | {r['f1']:.3f} | "
                        f"{fmt(r['fa'], d)}/{r['fa_n']} | {fmt(r['timely'], d)}/{r['n']} | {val_fa} |")
    head = ["| Model | Trained on | Real scams, right type | Right type: phishing · impersonation · middleman | "
            "Real scams, warned (any type) | "
            "Macro-F1 real (3 types) | False alarms, other-LLM legit | Right type at or before the hook | "
            "False alarms, own val legit |", "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    if not found:
        raise SystemExit("no metric files found: run the baselines and DeBERTa first")
    return "\n".join(head + rows)


# ---------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    g = sub.add_parser("gen-stats", help="rejections by length band, hook position, cost")
    g.add_argument("--batch", required=True)
    g.add_argument("--log", required=True)
    g.add_argument("--configs", required=True)
    g.add_argument("--price-in", type=float, default=0.25, help="$ per million input tokens")
    g.add_argument("--price-out", type=float, default=2.00, help="$ per million output tokens")
    g.add_argument("--out", default=None, help="default: results/experiment_logs/<batch>/generation_check.md")

    m = sub.add_parser("match", help="cut both chat files to the same size per split and class")
    m.add_argument("--a", required=True, help="name=chats.jsonl:configs.jsonl (e.g. the old generator)")
    m.add_argument("--b", required=True, help="name=chats.jsonl:configs.jsonl (e.g. the new generator)")
    m.add_argument("--group-map", default=GROUP_MAP)
    m.add_argument("--seed", type=int, default=42)

    c = sub.add_parser("configs", help="baseline and DeBERTa configs for both sides")
    c.add_argument("--epochs", type=int, default=3)

    sub.add_parser("table", help="Markdown table from the metric files")
    args = ap.parse_args(argv)

    if args.cmd == "gen-stats":
        md = gen_stats(Path(args.log), args.batch, Path(args.configs), args.price_in, args.price_out)
        out = Path(args.out or f"results/experiment_logs/{args.batch}/generation_check.md")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(md, encoding="utf-8", newline="\n")
        print(md + f"\n-> {out}")
    elif args.cmd == "match":
        mapping = json.loads(Path(args.group_map).read_text(encoding="utf-8"))["groups"]
        sides = []
        for spec in (args.a, args.b):
            name, chats, cfg_path = parse_side(spec)
            sides.append((name, load_jsonl(chats), {x["config_id"]: x for x in load_jsonl(cfg_path)}, chats))
        (na, a, a_cfg, pa), (nb, b, b_cfg, pb) = sides
        out_a, out_b, md = match(a, b, a_cfg, b_cfg, mapping, args.seed, early_ids())
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        for name, rows in ((na, out_a), (nb, out_b)):
            write_jsonl(rows, DATA_DIR / f"{name}_matched.jsonl")
            print(f"{name}: {len(rows)} chats -> {DATA_DIR / f'{name}_matched.jsonl'}", Counter(r['label'] for r in rows))
        GATE_DIR.mkdir(parents=True, exist_ok=True)
        report = (f"# Matched training data\n\n- A = {na}: `{pa.as_posix()}`\n- B = {nb}: `{pb.as_posix()}`\n"
                  f"- seed {args.seed}; in every (split, class) cell the larger side is sampled down\n\n"
                  + md.replace("side A", na).replace("side B", nb) + "\n")
        (GATE_DIR / "matched_sizes.md").write_text(report, encoding="utf-8", newline="\n")
        print("\n" + report + f"-> {GATE_DIR / 'matched_sizes.md'}")
    elif args.cmd == "configs":
        for p in write_configs(args.epochs):
            print("wrote", p.as_posix())
    else:
        md = table()
        GATE_DIR.mkdir(parents=True, exist_ok=True)
        out = GATE_DIR / "gate_table.md"
        out.write_text("# Old vs new generator on the real dev set\n\n" + md + "\n", encoding="utf-8", newline="\n")
        print(md + f"\n-> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
