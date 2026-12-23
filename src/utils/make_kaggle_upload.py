"""Zip what the DeBERTa notebook needs on Kaggle into outputs/kaggle/scamsense_deberta_upload.zip.

Code (src/, configs/), the train / val / xgen_val / real_test prefixes of dataset v1.0 and the Llama zero-shot v2
reference results. The synthetic test split is left out on purpose.

Usage (repo root):
    python -m src.utils.make_kaggle_upload
    python -m src.utils.make_kaggle_upload --include-runs deberta_v1_lr2e5_cw_s42 deberta_v1_lr2e5_s42
        also packs the metrics, predictions and training logs of runs already trained (for a mean over seeds)
    python -m src.utils.make_kaggle_upload --out outputs/kaggle/scamsense_qwen_upload.zip
        the same content under another name (the Qwen + LoRA notebook)
    python -m src.utils.make_kaggle_upload --final --out outputs/kaggle/scamsense_final_upload.zip
        for the final run: also final_test, the synthetic test split, the saved dev predictions of every model and
        the Qwen LoRA adapter (QWEN_ADAPTER, or --qwen-adapter)
"""

from __future__ import annotations

import argparse
import zipfile
from pathlib import Path

SPLITS = ["train", "val", "xgen_val", "real_test"]
OUT = Path("outputs/kaggle/scamsense_deberta_upload.zip")


QWEN_ADAPTER = Path("outputs/qwen25_05b_lora_noev_s42/adapter")


def final_files() -> list[Path]:
    from src.evaluation.final_run import DEV, FINAL_SETS, RUNS
    return [Path(f"data/processed/splits/{s}_prefixes.jsonl") for s in FINAL_SETS] + \
           [Path(f"results/predictions/{r}_{DEV}.csv") for r in RUNS]


def files(include_runs: list[str]) -> list[Path]:
    out = [p for p in Path("src").rglob("*") if p.is_file() and "__pycache__" not in p.parts]
    out += [p for p in Path("configs").rglob("*") if p.is_file()]
    out += [Path("requirements.txt")]
    out += [Path(f"data/processed/splits/{s}_prefixes.jsonl") for s in SPLITS]
    out += sorted(Path("results/metrics").glob("llama_zs_v2_*"))
    out += sorted(Path("results/predictions").glob("llama_zs_v2_*.csv"))
    for run in include_runs:
        found = sorted(Path("results/metrics").glob(f"{run}_*")) + sorted(Path("results/predictions").glob(f"{run}_*.csv"))
        found += [Path(f"results/experiment_logs/deberta/{run}_train_log.json")]
        if len(found) < 4:
            raise SystemExit(f"no results for {run}")
        out += found
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--include-runs", nargs="*", default=[])
    ap.add_argument("--out", type=Path, default=OUT)
    ap.add_argument("--final", action="store_true", help="the zip of the final run (the only one with the test sets)")
    ap.add_argument("--qwen-adapter", type=Path, default=QWEN_ADAPTER)
    args = ap.parse_args()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    fs = files(args.include_runs) + (final_files() if args.final else [])
    missing = [p for p in fs if not p.exists()]
    if missing:
        raise SystemExit(f"missing: {missing}")
    adapter = sorted(args.qwen_adapter.glob("adapter_*")) if args.final else []
    if args.final and len(adapter) < 2:
        raise SystemExit(f"no Qwen adapter (adapter_config.json + weights) in {args.qwen_adapter}")
    assert args.final or not any(p.parent.name == "splits" and p.name.startswith(("test_", "final_test_")) for p in fs), "the test sets are uploaded only for the final run (--final)"
    with zipfile.ZipFile(args.out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in fs:
            z.write(p, Path("scamsense") / p)
        for p in adapter:
            z.write(p, Path("scamsense") / QWEN_ADAPTER / p.name)
    print(f"{args.out}: {len(fs) + len(adapter)} files, {args.out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
