"""Equal input: TF-IDF + LR and MiniLM + LR trained on the same input as the chosen DeBERTa.

The baselines in the main tables were trained with [EVENT] lines and with every scam prefix, also the ones before the
hook. The chosen DeBERTa was trained without both. Here both baselines are trained again on the chat only:
    noev          no [EVENT] lines in train and in the evaluation sets, all scam prefixes in train
    noev_posthook no [EVENT] lines, scam prefixes before the hook removed from train (the same input as DeBERTa)
Same splits, settings (configs/baselines.yaml), seed and scoring code (src/evaluation/evaluate.py). As in the DeBERTa
events ablation, the lines are removed from the saved prefixes, which split.py had cut to 512 tokens with the events.

Descriptive, added after the final run. Scored on val, xgen_val (other LLMs) and real_test (the dev set) only. The
final set and the synthetic test split are not read, and no model choice depends on it.

`with_events` trains the committed baseline again as a check against its saved predictions.

Usage (repo root, needs data/processed/splits; MiniLM takes a while on a CPU):
    python -X utf8 -m src.evaluation.equal_input_baselines --model tfidf
    python -X utf8 -m src.evaluation.equal_input_baselines --model sbert
    python -X utf8 -m src.evaluation.equal_input_baselines --table
Output:
    results/predictions/equal_<model>_<variant>_<set>.csv, results/metrics/equal_<model>_<variant>_<set>.json
    results/experiment_logs/equal_input/equal_input.md and .csv
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import yaml
from sklearn.linear_model import LogisticRegression

from src.data.events import is_event_line
from src.evaluation.evaluate import evaluate, save_metrics, per_chat_table
from src.models.baselines import METRIC_DIR, PRED_DIR, fit_tfidf, load_split
from src.utils.seed import set_seed

SETS = ["val", "xgen_val", "real_test"]
OUT = Path("results/experiment_logs/equal_input")
COLS = ["chat_id", "k", "y_true", "y_pred", "hook_msg", "source"]
VARIANTS = {"with_events": (True, False), "noev": (False, False), "noev_posthook": (False, True)}
SAVED = {"tfidf": "v1_tfidf", "sbert": "v1_sbert"}
NAMES = {"tfidf": "TF-IDF + LR", "sbert": "MiniLM + LR"}


def chat_only(text: str) -> str:
    return "\n".join(l for l in text.splitlines() if not is_event_line(l))


class Embedder:
    """MiniLM embeddings with the same steps as baselines.fit_sbert; each text is embedded once."""

    def __init__(self, cfg: dict):
        from sentence_transformers import SentenceTransformer
        self.cfg, self.done = cfg, {}
        self.model = SentenceTransformer(cfg["model"])
        self.model.max_seq_length = cfg["max_seq_length"]

    def __call__(self, texts: list[str]) -> np.ndarray:
        new = [t for t in dict.fromkeys(texts) if t not in self.done]
        if new:
            tok, limit = self.model.tokenizer, self.cfg["max_seq_length"] - 2
            kept = []
            for t in new:
                ids = tok(t, add_special_tokens=False)["input_ids"]
                kept.append(t if len(ids) <= limit else tok.decode(ids[-limit:]))
            emb = self.model.encode(kept, batch_size=self.cfg["batch_size"], normalize_embeddings=True)
            self.done.update(zip(new, emb))
        return np.stack([self.done[t] for t in texts])


def run(model: str, variants: list[str], sbert_path: str | None = None) -> None:
    cfg = yaml.safe_load(open("configs/baselines.yaml", encoding="utf-8"))
    seed = set_seed(cfg["seed"])
    full = load_split(cfg["splits_dir"], "train")
    evals = {s: load_split(cfg["splits_dir"], s) for s in SETS}
    embed = Embedder({**cfg["sbert"], "model": sbert_path or cfg["sbert"]["model"]}) if model == "sbert" else None
    for variant in variants:
        events, drop = VARIANTS[variant]
        clean = (lambda t: t) if events else chat_only
        train = full[~((full["y_true"] != "legit") & full["pre_hook"])] if drop else full
        train = train.assign(text=train["text"].map(clean))
        if model == "tfidf":
            predict, _ = fit_tfidf(train, cfg["tfidf"], seed)
        else:
            c = cfg["sbert"]
            clf = LogisticRegression(C=c["C"], max_iter=c["max_iter"], random_state=seed)
            clf.fit(embed(train["text"].tolist()), train["y_true"])
            predict = lambda texts: clf.predict(embed(texts)).tolist()
        for s, df in evals.items():
            preds = df.assign(y_pred=predict(df["text"].map(clean).tolist()))[COLS]
            if variant == "with_events":
                old = pd.read_csv(PRED_DIR / f"{SAVED[model]}_{s}.csv")[["chat_id", "k", "y_pred"]]
                m = preds.merge(old, on=["chat_id", "k"], suffixes=("", "_old"))
                print(f"{model} check {s}: {(m.y_pred != m.y_pred_old).sum()} of {len(m)} differ from the saved run")
                continue
            name = f"equal_{model}_{variant}_{s}"
            preds.to_csv(PRED_DIR / f"{name}.csv", index=False)
            save_metrics(preds, name, METRIC_DIR, {"model": model, "variant": variant, "eval_set": s, "seed": seed,
                         "train_prefixes": len(train), "events": events, "drop_pre_hook_scam_from_train": drop,
                         "note": "descriptive, added after the final run", model: cfg[model]})
            print("saved", name, flush=True)


def row(runs: list[str]) -> dict:
    """The numbers of one table row, mean over runs."""
    rows = []
    for r in runs:
        d = {s: pd.read_csv(PRED_DIR / f"{r}_{s}.csv") for s in SETS}
        val, xg, dev = (evaluate(d[s]) for s in SETS)
        scams = evaluate(d["real_test"][d["real_test"]["source"] == "real"])
        fa = lambda e: round(e["false_alarms"]["chat_rate"] * e["false_alarms"]["n_legit_chats"])
        rows.append({"val F1": val["chat_level"]["macro_f1"], "val false alarms /259": fa(val),
                     "other LLMs F1": xg["chat_level"]["macro_f1"], "other LLMs false alarms /55": fa(xg),
                     "dev right type /21": dev["alert_time"]["exact"]["detected"],
                     "dev any warning /21": dev["alert_time"]["any_scam"]["detected"],
                     "dev false alarms /18": fa(dev), "dev F1 real scams": scams["chat_level"]["macro_f1"],
                     "dev F1 all 39 chats": dev["chat_level"]["macro_f1"]})
    return pd.DataFrame(rows).mean().to_dict()


def paired(run: str) -> list[str]:
    """Chosen DeBERTa minus one baseline on the dev set, bootstrap over chats (same draws for both): a table row."""
    def load(runs, col):
        ts = [per_chat_table(pd.read_csv(PRED_DIR / f"{r}_real_test.csv")).sort_values("chat_id") for r in runs]
        y = ts[0]["y_true"].to_numpy()
        if col == "right":
            return y, np.mean([t["final_pred"].to_numpy() == y for t in ts], 0)
        return y, np.mean([t["false_alarm"].fillna(False).astype(bool).to_numpy() for t in ts], 0)

    ours, out, rng = [f"deberta_v1_lr2e5_noev_s{s}" for s in (42, 43, 44)], [], np.random.default_rng(42)
    for col in ("right", "alarm"):
        (y, a), (_, b) = load(ours, col), load([run], col)
        ix = np.flatnonzero((y != "legit") if col == "right" else (y == "legit"))
        d = (a - b)[rng.choice(ix, (10_000, len(ix)))].sum(1)
        lo, hi = np.percentile(d, [2.5, 97.5])
        out.append(f"{(a - b)[ix].sum():+.1f} [{lo:+.1f}, {hi:+.1f}]")
    return out


def table() -> None:
    deb = lambda n: [f"deberta_v1_lr2e5_{n}s{s}" for s in (42, 43, 44)]
    plan = []
    for m, saved in SAVED.items():
        plan += [(NAMES[m], "chat + events", "all", [saved]),
                 (NAMES[m], "chat only", "all", [f"equal_{m}_noev"]),
                 (NAMES[m], "chat only", "from the hook on", [f"equal_{m}_noev_posthook"])]
        if m == "tfidf":
            plan.insert(1, (NAMES[m], "chat + events", "from the hook on", ["tfidf_v1"]))
    plan += [("DeBERTa-v3 (3 seeds)", "chat + events", "from the hook on", deb("")),
             ("**DeBERTa-v3 (3 seeds, chosen)**", "chat only", "from the hook on", deb("noev_"))]
    df = pd.DataFrame([{"model": a, "input": b, "scam prefixes in train": c, **row(r)} for a, b, c, r in plan])
    OUT.mkdir(parents=True, exist_ok=True)
    df.round(4).to_csv(OUT / "equal_input.csv", index=False)
    lines = ["# Equal input: the baselines on the same input as the chosen DeBERTa", "",
             "Descriptive, added after the final run. Val, other-LLM and dev chats only; the final set was not used.",
             "Script: `src/evaluation/equal_input_baselines.py`. DeBERTa: mean of 3 seeds. One seed for the others.", "",
             "| " + " | ".join(df.columns) + " |", "|" + "---|" * len(df.columns)]
    for _, r in df.iterrows():
        cells = [r[c] if isinstance(r[c], str) else f"{r[c]:.3f}" if "F1" in c else f"{r[c]:.1f}".removesuffix(".0")
                 for c in df.columns]
        lines.append("| " + " | ".join(cells) + " |")
    lines += ["", "DeBERTa (chosen) minus the baseline on dev, in chats, with a 95% bootstrap interval over chats:", "",
              "| baseline, chat only | scam prefixes in train | right type | false alarms |", "|---|---|---|---|"]
    for m in SAVED:
        for v, what in (("noev", "all"), ("noev_posthook", "from the hook on")):
            lines.append(f"| {NAMES[m]} | {what} | " + " | ".join(paired(f"equal_{m}_{v}")) + " |")
    (OUT / "equal_input.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", choices=["tfidf", "sbert"])
    ap.add_argument("--variants", nargs="+", default=list(VARIANTS), choices=list(VARIANTS))
    ap.add_argument("--sbert-path", help="local folder with the same MiniLM weights (no download)")
    ap.add_argument("--table", action="store_true")
    a = ap.parse_args()
    if a.model:
        run(a.model, a.variants, a.sbert_path)
    if a.table:
        table()
