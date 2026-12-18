"""Freeze a dataset version: join the judged chats of several batches into one file
and write a manifest with counts per class, per batch and per generator, and hashes.

Run from the repo root, after src.data.rebuild_batch wrote data/processed/<batch>_judged.jsonl
for every batch:
    python -m src.data.freeze_dataset --version v1.0 \
        --batch batch1:v8:configs/sampled/configs_seed42_n6000.jsonl \
        --batch gate_v9:v9:configs/sampled/configs_seed43_n6000.jsonl \
        --batch batch2:v9:configs/sampled/configs_seed44_n6000.jsonl \
        --batch batch3:v9:configs/sampled/configs_seed44_n6000.jsonl
Writes data/processed/<version>/chats.jsonl and manifest.json, and a copy of the manifest
to results/experiment_logs/datasets/ (data/processed is not committed). Then:
    python -m src.data.split --chats data/processed/<version>/chats.jsonl --configs <the configs files>
"""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def freeze(version: str, specs: list[str], root: Path = Path(".")) -> dict:
    out_dir = root / "data" / "processed" / version
    out_dir.mkdir(parents=True, exist_ok=True)
    rows, seen, batches = [], set(), []
    for spec in specs:
        name, prompt, configs = spec.split(":", 2)
        path = root / "data" / "processed" / f"{name}_judged.jsonl"
        chats = read_jsonl(path)
        cfg = {c["config_id"]: c for c in read_jsonl(root / configs)}
        unknown = [c["config_id"] for c in chats if c["config_id"] not in cfg]
        if unknown:
            raise SystemExit(f"{len(unknown)} chats of {name} have no config in {configs}, e.g. {unknown[:3]}")
        dup = [c["config_id"] for c in chats if c["config_id"] in seen]
        if dup:
            raise SystemExit(f"{len(dup)} chats of {name} are already in an earlier batch, e.g. {dup[:3]}")
        seen.update(c["config_id"] for c in chats)
        rows += chats
        per = Counter(c["label"] for c in chats)
        bands = Counter(cfg[c["config_id"]].get("length_band") or "6-20 (one range)" for c in chats)
        batches.append({"batch": name, "prompt_version": prompt, "configs_file": configs,
                        "configs_sha256": sha256(root / configs), "chats": len(chats),
                        "per_class": {lab: per[lab] for lab in LABELS},
                        "per_length_band": dict(sorted(bands.items())),
                        "judged_file_sha256": sha256(path)})

    out = out_dir / "chats.jsonl"
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    per = Counter(r["label"] for r in rows)
    by_prompt, by_band = Counter(), Counter()
    for b in batches:
        by_prompt[b["prompt_version"]] += b["chats"]
        by_band.update(b["per_length_band"])
    manifest = {
        "version": version,
        "created_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "chats_file": out.relative_to(root).as_posix(),
        "chats_sha256": sha256(out),
        "n_chats": len(rows),
        "per_class": {lab: per[lab] for lab in LABELS},
        "per_class_share": {lab: round(per[lab] / len(rows), 3) for lab in LABELS},
        "per_prompt_version": dict(by_prompt),
        "per_length_band": dict(sorted(by_band.items())),
        "batches": batches,
        "rule": "Frozen: do not edit these chats. A changed dataset gets a new version.",
    }
    text = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    (out_dir / "manifest.json").write_text(text, encoding="utf-8")
    logged = root / "results" / "experiment_logs" / "datasets" / f"manifest_{version}.json"
    logged.parent.mkdir(parents=True, exist_ok=True)
    logged.write_text(text, encoding="utf-8")
    return manifest


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Join judged batches into one frozen dataset + manifest")
    ap.add_argument("--version", required=True, help="e.g. v1.0")
    ap.add_argument("--batch", action="append", required=True,
                    help="name:prompt_version:configs_file, in the order to write them")
    args = ap.parse_args(argv)
    m = freeze(args.version, args.batch)
    print(f"{m['n_chats']} chats -> {m['chats_file']} (sha256 {m['chats_sha256'][:8]})")
    print("per class:", m["per_class"])
    print("per generator:", m["per_prompt_version"], "| per length band:", m["per_length_band"])
    print(f"manifest -> data/processed/{m['version']}/manifest.json and "
          f"results/experiment_logs/datasets/manifest_{m['version']}.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
