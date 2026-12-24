#!/usr/bin/env bash
# Clean environment check: clone, install, evaluate, rebuild the dataset, run the baselines again, short DeBERTa run, tests.
# Used on Kaggle (GPU T4, internet on): bash clean_env_check.sh 2>&1 | tee clean_env_log.txt
# Clones the repo into /tmp/scamsense. It does not repeat the final run and calls no API model.

set -u -o pipefail
export CUDA_VISIBLE_DEVICES=0   # one GPU, as in the saved runs
S42=configs/sampled/configs_seed42_n6000.jsonl
S43=configs/sampled/configs_seed43_n6000.jsonl
S44=configs/sampled/configs_seed44_n6000.jsonl
FAILED=""
step() { echo; echo "===== $1"; }
check() { if [ "$1" -eq 0 ]; then echo "[PASS] $2"; else echo "[FAIL] $2"; FAILED="$FAILED | $2"; fi; }
clean() { local s; s=$(git status --porcelain); [ -z "$s" ]; local r=$?; echo "$s"; check $r "$1"; }

step "1. Clone"
rm -rf /tmp/scamsense
cd /tmp && git clone -q https://github.com/mikeleshtbrg/scamsense.git && cd scamsense || { echo "[FAIL] clone"; exit 1; }
echo "date: $(date -u '+%Y-%m-%d %H:%M UTC') | commit: $(git log -1 --format='%h %s')"

step "2. Install requirements.txt"
pip install -q -r requirements.txt; check $? "pip install"
python - <<'PY'
import platform, numpy, pandas, sklearn, torch, transformers
print("python", platform.python_version(), "| numpy", numpy.__version__, "| pandas", pandas.__version__,
      "| scikit-learn", sklearn.__version__, "| torch", torch.__version__, "| transformers", transformers.__version__)
print("GPU:", torch.cuda.get_device_name(0) if torch.cuda.is_available() else "none")
PY

step "3. Evaluation command from the README (expected: chat macro-F1 0.843)"
N=deberta_v1_lr2e5_noev_s42_xgen_val
python -m src.evaluation.evaluate --preds results/predictions/$N.csv --name $N --out results/check | tee /tmp/ev.txt
grep -q "chat macro-F1 0.843" /tmp/ev.txt; check $? "README evaluation command gives 0.843"

step "4. Every committed predictions file: metrics computed again and compared with results/metrics"
python - <<'PY'
import json, math, sys
from pathlib import Path
import pandas as pd
from src.evaluation.evaluate import evaluate_all

def same(a, b):
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(map(same, a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
    return a == b

ok, bad = 0, []
for m in sorted(Path("results/metrics").glob("*.json")):
    p = Path("results/predictions") / f"{m.stem}.csv"
    saved = json.loads(m.read_text(encoding="utf-8"))
    if not p.exists() or "metrics" not in saved:
        continue
    new = json.loads(json.dumps(evaluate_all(pd.read_csv(p))))
    if same(new, saved["metrics"]):
        ok += 1
    else:
        bad.append(m.stem)
print(f"{ok} metric files identical, {len(bad)} different", bad)
sys.exit(bool(bad) or ok == 0)
PY
check $? "all metric files identical"

step "5. Alert threshold tables (expected real F1 / found / legit alerts: argmax 0.553, 14.3, 3.7; threshold 0.537, 13.7, 3.7)"
python -m src.evaluation.deberta_threshold analyze --tag noev --runs deberta_v1_lr2e5_noev_s42 deberta_v1_lr2e5_noev_s43 deberta_v1_lr2e5_noev_s44 | tee /tmp/thr.txt
grep -E "^\| argmax .*0\.553 .*14\.3 .*3\.7 " /tmp/thr.txt > /dev/null && grep -E "^\| threshold .*0\.537 .*13\.7 .*3\.7 " /tmp/thr.txt > /dev/null
check $? "threshold numbers"
clean "git status clean after the threshold tables"

step "6. Final results table, rebuilt from the saved predictions"
python -X utf8 -m src.evaluation.final_run table > /tmp/final.txt; check $? "final_run table"
clean "git status clean after the final table"

step "7. Rebuild dataset v1.0 (expected: 5,081 chats, sha256 starts with 3cc477a1)"
python -m src.data.rebuild_batch \
&& python -m src.data.rebuild_batch --batch gate_v9 --configs $S43 \
&& python -m src.data.rebuild_batch --batch batch2 --configs $S44 \
&& python -m src.data.rebuild_batch --batch batch3 --configs $S44 \
&& python -m src.data.freeze_dataset --version v1.0 --batch batch1:v8:$S42 --batch gate_v9:v9:$S43 --batch batch2:v9:$S44 --batch batch3:v9:$S44 \
&& python -m src.data.split --chats data/processed/v1.0/chats.jsonl --configs $S42 $S43 $S44 --sizes-md results/experiment_logs/splits/split_sizes_v1.0.md \
&& python -X utf8 -m src.data.build_xgen_val
check $? "rebuild commands"
sha256sum data/processed/v1.0/chats.jsonl | tee /tmp/sha.txt
grep -q "^3cc477a1" /tmp/sha.txt; check $? "dataset hash"
echo "changed lines in the manifest (only created_utc is expected):"
git diff -U0 results/experiment_logs/datasets/manifest_v1.0.json | grep -E '^[-+] '
git checkout -q -- results/experiment_logs/datasets/manifest_v1.0.json
clean "git status clean after the rebuild (creation time put back)"

step "8. Models run again: keyword rules (no training) and TF-IDF (trained from zero)"
python -m src.models.baselines --model rules --name clean_rules && python -m src.models.baselines --model tfidf --config configs/baselines_v1.yaml --name clean_tfidf
check $? "baseline commands"
python - <<'PY'
import json, sys
import pandas as pd
bad = False
for new, old, sets, limit in [("clean_rules", "v1_rules", ["val", "real_test"], 0.0),
                              ("clean_tfidf", "tfidf_v1", ["val", "xgen_val", "real_test"], 0.02)]:
    for s in sets:
        a, b = (pd.read_csv(f"results/predictions/{n}_{s}.csv") for n in (new, old))
        m = a.merge(b, on=["chat_id", "k"], suffixes=("_new", "_old"))
        diff = int((m.y_pred_new != m.y_pred_old).sum())
        f = [json.load(open(f"results/metrics/{n}_{s}.json"))["metrics"]["all"]["chat_level"]["macro_f1"] for n in (new, old)]
        ok = len(m) == len(a) == len(b) and diff / max(len(m), 1) <= limit
        bad |= not ok
        print(f"{old} {s}: {diff} of {len(m)} prefixes differ | chat macro-F1 now {f[0]:.3f}, saved {f[1]:.3f}")
sys.exit(bad)
PY
check $? "rules identical, TF-IDF within 2% of the prefixes"
rm -f results/predictions/clean_* results/metrics/clean_*

step "9. DeBERTa training command, short run (4 steps, to check that it works; its scores mean nothing)"
if nvidia-smi > /dev/null 2>&1; then
  python -m src.training.train_deberta --config configs/deberta_v1/deberta_v1_lr2e5_noev_s42.yaml --smoke > /tmp/smoke.txt 2>&1; R=$?
  tr '\r' '\n' < /tmp/smoke.txt | grep -vE "it/s|s/it|%\|" | tail -n 25
  check $R "DeBERTa training command"
else
  false; check $? "DeBERTa training command (no GPU: Settings > Accelerator > GPU T4 x2)"
fi
clean "git status clean after the training check"

step "10. Unit tests"
python -m pytest -q 2>&1 | tail -n 15; check $? "pytest"

echo; echo "=================================================="
if [ -z "$FAILED" ]; then echo "RESULT: ALL CHECKS PASSED"; else echo "RESULT: FAILED$FAILED"; fi
