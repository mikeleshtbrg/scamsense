"""Zip what the DeBERTa notebook needs on Kaggle into outputs/kaggle/scamsense_deberta_upload.zip.

Code (src/, configs/), the train / val / xgen_val / real_test prefixes of dataset v1.0 and the Llama zero-shot v2
reference results. The synthetic test split is left out on purpose.

Usage (repo root):  python -m src.utils.make_kaggle_upload
"""

from __future__ import annotations

import zipfile
from pathlib import Path

SPLITS = ["train", "val", "xgen_val", "real_test"]
OUT = Path("outputs/kaggle/scamsense_deberta_upload.zip")


def files() -> list[Path]:
    out = [p for p in Path("src").rglob("*") if p.is_file() and "__pycache__" not in p.parts]
    out += [p for p in Path("configs").rglob("*") if p.is_file()]
    out += [Path("requirements.txt")]
    out += [Path(f"data/processed/splits/{s}_prefixes.jsonl") for s in SPLITS]
    out += sorted(Path("results/metrics").glob("llama_zs_v2_*"))
    out += sorted(Path("results/predictions").glob("llama_zs_v2_*.csv"))
    return out


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fs = files()
    missing = [p for p in fs if not p.exists()]
    if missing:
        raise SystemExit(f"missing: {missing}")
    assert not any(p.parent.name == "splits" and p.name.startswith("test_") for p in fs), "the synthetic test split must not be uploaded"
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for p in fs:
            z.write(p, Path("scamsense") / p)
    print(f"{OUT}: {len(fs)} files, {OUT.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
