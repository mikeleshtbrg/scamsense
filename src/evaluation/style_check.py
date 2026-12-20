"""Does the generator's style give the label away? Before/after numbers for a generation run.

For each run (a pilot run from the generation log, or a whole batch) and each class:
1. openers: share of chats whose first message falls into a repeated opener family
   (the families counted on batch 1), and the most common first three words;
2. template phrases: share of chats with each known class-specific phrase;
3. the most frequent class-specific 4-gram (in >= 3x more chats of the class than of the others);
4. copying from the few-shot file the run used: share of chats with a run of >= 4 / >= 6 words
   from a few-shot message;
5. game terms: chats with CS2-only terms in other games or money inside a Steam trade offer
   (the code checks the judge uses);
6. TF-IDF before the hook, two ways:
   (A) "old cues": TF-IDF + logistic regression trained on the batch-1 train prefixes
       (same settings as the tfidf baseline), applied to the run's prefixes;
   (B) "any cues": 5-fold cross-validation inside the run itself (train on 4/5 of the chats,
       predict the prefixes of the rest), so cues that are new in this run are found too.
   For every scam class: how many prefixes before the hook are already given the right class.

The cleaning, opener families and phrases are the same as in notebooks/01_data_exploration.ipynb
(sections 8, 13-16), so batch-1 numbers can be reproduced with --run batch1=batch1.

Usage (from the repo root, .venv):
    python -X utf8 -m src.evaluation.style_check \
        --run v8=20261201T132244Z:configs/fewshots_v2.json \
        --run v9=<run_id>:configs/fewshots_v3.json \
        --out results/experiment_logs/prompt_v9/style_check_pilot.md \
        --dump-chats v9 results/experiment_logs/prompt_v9/pilot_v9_chats.md
    # batch 1 (all accepted chats, or only the training pool with --keep):
    python -X utf8 -m src.evaluation.style_check \
        --run batch1=batch1:configs/fewshots_v2.json \
        --batch-log results/experiment_logs/generation_log_batch1.jsonl \
        --keep batch1=results/experiment_logs/batch1/kept_12b_batch1.csv --no-transfer
    # dataset v1.0 (several batches, configs of three seeds; --judged keeps only the chats
    # the judge kept, i.e. the chats in data/processed/v1.0/chats.jsonl):
    python -X utf8 -m src.evaluation.style_check --judged \
        --batch-log results/experiment_logs/generation_log_batch1.jsonl \
                    results/experiment_logs/generation_log_gate_v9.jsonl \
                    results/experiment_logs/generation_log_batch2.jsonl \
                    results/experiment_logs/generation_log_batch3.jsonl \
        --configs configs/sampled/configs_seed42_n6000.jsonl configs/sampled/configs_seed43_n6000.jsonl \
                  configs/sampled/configs_seed44_n6000.jsonl \
        --run v8=batch1:configs/fewshots_v2.json --run v9=gate_v9+batch2+batch3:configs/fewshots_v3.json \
        --run v1.0=batch1+gate_v9+batch2+batch3:configs/fewshots_v2.json+configs/fewshots_v3.json
    # same size for every run (chats sampled per class, same shares as the run): --sample 1030 --sample-seed 1
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
import yaml
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold

from src.data.events import render_chat
from src.data.judge_checks import money_in_trade, wrong_game_terms
from src.data.split import group_key

ROOT = Path(__file__).resolve().parents[2]
LABELS = ["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]
SCAMS = LABELS[1:]
OPENER_LIMIT = 20      # % of a class: no opener family / first-3-words above this
NGRAM_LIMIT = 30       # % of a class: no class-specific 4-gram above this

# Same cleaning as notebook section 8 / 11
SPEAKER = re.compile(r"^<[A-Z_0-9]+>:\s*")
WORD = re.compile(r"<[a-z_0-9]+>|\[[a-z_ ]+\]|[a-z0-9$]+(?:'[a-z]+)?|[^\w\s]")
REAL_ONLY = {"<redacted>", "<link_check>"}

# Notebook section 15 (opener families seen in batch 1)
OPENERS = {
    "added you / added u": r"\badded (?:you|u|ya)\b",
    "added you ... saw": r"\badded (?:you|u|ya)\b.*\bsaw\b",
    "thanks for the add / adding / accepting": r"\b(?:thanks|thx|ty) for (?:the )?(?:add|adding|accepting)",
    "saw your / ur": r"\bsaw (?:your|ur)\b",
    "still selling / trading / got / up": r"\bstill (?:selling|trading|got|have|up|available)\b|\byou still\b|\bu still\b",
    "it's <name> + new / temp acc": r"\b(?:it'?s|its) [a-z0-9_]+\b.*\b(?:new|temp|alt|second) (?:acc|account)\b|\b(?:new|temp|alt) (?:acc|account)\b",
    "this is ... support / team / mod": r"\bthis is\b.*\b(?:support|team|mod|moderator|staff)\b|\b(?:support|staff) team\b",
}
# Notebook sections 8 and 14 (template phrases of batch 1), plus the other top TF-IDF habits
PHRASES = [
    ("fake_middleman", "hold it while i"),
    ("fake_middleman", "add <user_2> and send"),
    ("fake_middleman", "so they can hold"),
    ("fake_middleman", "to them first"),
    ("fake_payment", "i don't see anything"),
    ("fake_payment", "completed"),
    ("fake_payment", "receipt"),
    ("fake_payment", "i'll confirm"),
    ("fake_payment", "to your steam wallet"),
    ("fake_middleman", "<user_2> will hold"),
    ("impersonation", "friend request"),
    ("phishing", "open this and sign in"),
    ("phishing", "sign in"),
    ("phishing", "added you"),
    ("phishing", "saw your"),
    ("impersonation", "sent you a friend request"),
    ("impersonation", "new acc"),
    ("impersonation", "support"),
    ("legit", "thanks for"),
    ("legit", "opening the trade offer"),
    ("legit", "offer received"),
    ("legit", "trade window"),
]


# ---------------------------------------------------------------- data

def words(messages: list[str]) -> list[list[str]]:
    return [[w for w in WORD.findall(SPEAKER.sub("", m).lower()) if w not in REAL_ONLY] for m in messages]


def as_text(chat_words: list[list[str]]) -> str:
    return " ".join(" ".join(ws) for ws in chat_words)


def read_jsonl(path: Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_run(source: str, logs: list[Path], configs: dict[str, dict]) -> pd.DataFrame:
    """Accepted chats of one run: `source` is a run_id (pilot / round runs) or a batch name;
    several joined by '+' (a pilot and its rerun of the missing configs).
    If a config was accepted twice, the last record wins."""
    sources = set(source.split("+"))
    chats: dict[str, dict] = {}
    for log in logs:
        if not log.exists():
            continue
        for r in read_jsonl(log):
            if not r.get("parsed") or r.get("reject_reasons"):
                continue
            if r.get("run_id") in sources or r.get("batch") in sources:
                chats[r["config_id"]] = r
    if not chats:
        raise SystemExit(f"no accepted chats for run {source!r} in {[str(p) for p in logs]}")
    rows = []
    for cid, r in chats.items():
        p, cfg = r["parsed"], configs[cid]
        rows.append({"chat_id": cid, "label": p["label"], "hook_msg": p["hook_msg"],
                     "messages": p["messages"], "events": p["events"], "game": cfg["game"],
                     "opener_cfg": cfg.get("opener"), "tactic": cfg.get("tactic"),
                     "variant": cfg.get("legit_subtype") or cfg.get("impersonated") or cfg.get("pretext")})
    df = pd.DataFrame(rows).sort_values("chat_id").reset_index(drop=True)
    df["words"] = df["messages"].apply(words)
    df["clean"] = df["words"].apply(as_text)
    df["first"] = df["words"].apply(lambda c: " ".join(c[0]) if c else "")
    return df


def prefixes(df: pd.DataFrame, events: bool = True) -> pd.DataFrame:
    """One row per prefix k = 1..n messages, with the [EVENT] lines up to k (as split.py does,
    without the 512-token cut). events=False: message lines only, so only the wording counts."""
    rows = []
    for r in df.itertuples():
        for k in range(1, len(r.messages) + 1):
            evs = [e for e in r.events if e["after_msg"] <= k] if events else []
            rows.append({"chat_id": r.chat_id, "k": k, "text": render_chat(r.messages[:k], evs),
                         "y_true": r.label, "pre_hook": r.hook_msg is not None and k < r.hook_msg})
    return pd.DataFrame(rows)


def batch1_train(logs: list[Path], configs: dict[str, dict], keep_csv: Path, split_map: Path) -> pd.DataFrame:
    """The batch-1 chats the tfidf baseline was trained on: kept by the judge and in the
    train split of the saved group mapping."""
    df = load_run("batch1", logs, configs)
    kept = set(pd.read_csv(keep_csv)["config_id"])
    groups = json.load(open(split_map, encoding="utf-8"))["groups"]
    split = [groups.get(group_key(configs[c])) for c in df["chat_id"]]
    return df[df["chat_id"].isin(kept) & (pd.Series(split, index=df.index) == "train")].reset_index(drop=True)


def sample_chats(df: pd.DataFrame, n: int, seed: int) -> pd.DataFrame:
    """n chats, drawn per class in proportion to the run's own class shares (largest remainder),
    so runs of different size can be compared at the same size. A run with <= n chats is kept whole."""
    if len(df) <= n:
        return df
    share = df["label"].value_counts() / len(df) * n
    take = share.astype(int)
    for lab in (share - take).sort_values(ascending=False).index[: n - take.sum()]:
        take[lab] += 1
    rng = np.random.default_rng(seed)
    idx = [i for lab, k in take.items() for i in rng.choice(np.flatnonzero(df["label"].values == lab), k, replace=False)]
    return df.iloc[sorted(idx)].reset_index(drop=True)


def judged_ids(batches: list[str]) -> set[str]:
    """config_ids the LLM judge kept in these batches (results/experiment_logs/<batch>/kept_12b_<batch>.csv)."""
    out = set()
    for b in batches:
        out |= set(pd.read_csv(ROOT / "results" / "experiment_logs" / b / f"kept_12b_{b}.csv")["config_id"])
    return out


# ---------------------------------------------------------------- measures

def has(texts: pd.Series, phrase: str) -> np.ndarray:
    pat = re.compile(r"(?:^|\s)" + re.escape(phrase) + r"(?:\s|$)")
    return np.array([bool(pat.search(t)) for t in texts])


def pct(x) -> float:
    return round(float(np.mean(x)) * 100, 1) if len(x) else float("nan")


def opener_table(df: pd.DataFrame) -> pd.DataFrame:
    out = {}
    for lab in LABELS:
        first = df.loc[df["label"] == lab, "first"]
        row = {name: pct(first.str.contains(rx)) for name, rx in OPENERS.items()}
        f3 = first.str.split().str[:3].str.join(" ")
        vc = f3.value_counts()
        row["top first-3-words"] = f"{vc.index[0]} ({vc.iloc[0] / len(f3) * 100:.0f}%)" if len(vc) else ""
        row["max %"] = max([row[n] for n in OPENERS] + [vc.iloc[0] / len(f3) * 100 if len(vc) else 0])
        row[f"over {OPENER_LIMIT}%"] = row["max %"] > OPENER_LIMIT
        out[lab] = row
    return pd.DataFrame(out).T


def phrase_table(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for lab, p in PHRASES:
        rows.append({"class": lab, "phrase": p,
                     "% class": pct(has(df.loc[df["label"] == lab, "clean"], p)),
                     "% other classes": pct(has(df.loc[df["label"] != lab, "clean"], p))})
    return pd.DataFrame(rows)


def ngram_df(chat_words: list, n: int) -> Counter:
    c = Counter()
    for chat in chat_words:
        c.update({tuple(ws[i:i + n]) for ws in chat for i in range(len(ws) - n + 1)})
    return c


def top_class_ngrams(df: pd.DataFrame, n: int = 4, k: int = 3) -> pd.DataFrame:
    """Per class, the 4-grams in the most chats of the class that are >= 3x rarer elsewhere."""
    rows = []
    for lab in LABELS:
        inside, outside = df[df["label"] == lab], df[df["label"] != lab]
        cin, cout = ngram_df(inside["words"], n), ngram_df(outside["words"], n)
        found = []
        for g, c in sorted(cin.items(), key=lambda x: (-x[1], x[0])):  # ties: alphabetical, same every run
            share_in = c / len(inside) * 100
            share_out = cout.get(g, 0) / max(len(outside), 1) * 100
            if share_in >= 3 * share_out:
                found.append(f"{' '.join(g)} ({share_in:.0f}%)")
                if len(found) == 1:
                    top = share_in
            if len(found) == k:
                break
        rows.append({"class": lab, "top class-specific 4-grams": " · ".join(found),
                     "max %": round(top, 1) if found else 0.0,
                     f"over {NGRAM_LIMIT}%": bool(found) and top > NGRAM_LIMIT})
    return pd.DataFrame(rows).set_index("class")


def copy_table(df: pd.DataFrame, fewshot_files: list[Path]) -> pd.DataFrame:
    """Several files (a run that joins batches with different few-shot files): the union of their
    examples, so a chat counts as copying if it shares a run with any of them."""
    fs = [e for f in fewshot_files for e in json.load(open(f, encoding="utf-8"))["examples"]]
    fs_words = [words(e["messages"]) for e in fs]
    grams = {n: set().union(*[{tuple(ws[i:i + n]) for ws in c for i in range(len(ws) - n + 1)}
                              for c in fs_words]) for n in (4, 6)}

    def copies(chat, n):
        return any(tuple(ws[i:i + n]) in grams[n] for ws in chat for i in range(len(ws) - n + 1))

    t = pd.DataFrame({f">= {n} words %": df.groupby("label")["words"].apply(
        lambda s: pct(s.apply(copies, n=n))) for n in (4, 6)}).reindex(LABELS)
    t.loc["all"] = [pct(df["words"].apply(copies, n=n)) for n in (4, 6)]
    cnt = Counter()
    for c in df["words"]:
        cnt.update({tuple(ws[i:i + 6]) for ws in c for i in range(len(ws) - 5)} & grams[6])
    t.attrs["most copied"] = [(" ".join(g), n) for g, n in cnt.most_common(5)]
    return t


def game_table(df: pd.DataFrame) -> pd.DataFrame:
    text = df["messages"].str.join("\n")
    wrong = [bool(wrong_game_terms(t, g)) for t, g in zip(text, df["game"])]
    money = [bool(money_in_trade(t, g)) for t, g in zip(text, df["game"])]
    t = pd.DataFrame({"game": df["game"], "wrong game terms": wrong, "money in trade": money})
    out = t.groupby("game").agg(chats=("game", "size"), **{
        "terms from another game": ("wrong game terms", "sum"),
        "money in trade offer": ("money in trade", "sum")})
    out.loc["all"] = out.sum()
    return out


def prehook_counts(pref: pd.DataFrame, pred: list[str]) -> pd.DataFrame:
    p = pref.assign(y_pred=pred)
    pre = p[p["pre_hook"]]
    rows = {}
    for lab in SCAMS:
        g = pre[pre["y_true"] == lab]
        right = int((g["y_pred"] == lab).sum())
        rows[lab] = {"pre-hook prefixes": len(g), "given the right class": right,
                     "%": round(right / len(g) * 100, 1) if len(g) else float("nan"),
                     "predicted legit": int((g["y_pred"] == "legit").sum())}
    out = pd.DataFrame(rows).T
    tot = out[["pre-hook prefixes", "given the right class", "predicted legit"]].sum()
    out.loc["all scams"] = [tot.iloc[0], tot.iloc[1], round(tot.iloc[1] / max(tot.iloc[0], 1) * 100, 1), tot.iloc[2]]
    for c in ["pre-hook prefixes", "given the right class", "predicted legit"]:
        out[c] = out[c].astype(int)
    last = p.groupby("chat_id").tail(1)
    out.attrs["chat accuracy (last prefix)"] = round(float((last["y_true"] == last["y_pred"]).mean()) * 100, 1)
    return out


def fit_tfidf(texts, labels, cfg: dict, seed: int):
    vec = TfidfVectorizer(ngram_range=tuple(cfg["ngram_range"]), min_df=cfg["min_df"],
                          sublinear_tf=cfg["sublinear_tf"], max_features=cfg["max_features"])
    clf = LogisticRegression(C=cfg["C"], max_iter=cfg["max_iter"], random_state=seed)
    clf.fit(vec.fit_transform(texts), labels)
    return lambda t: clf.predict(vec.transform(t)).tolist()


def transfer_check(pref: pd.DataFrame, train: pd.DataFrame, cfg: dict, seed: int) -> pd.DataFrame:
    predict = fit_tfidf(train["text"], train["y_true"], cfg, seed)
    return prehook_counts(pref, predict(pref["text"].tolist()))


def cv_check(df: pd.DataFrame, pref: pd.DataFrame, cfg: dict, seed: int, folds: int = 5) -> pd.DataFrame:
    """5-fold CV over chats inside one run; min_df 1 because a pilot is tiny."""
    cfg = {**cfg, "min_df": 1}
    pred = pd.Series(index=pref.index, dtype=object)
    skf = StratifiedKFold(n_splits=folds, shuffle=True, random_state=seed)
    for tr, te in skf.split(df["chat_id"], df["label"]):
        tr_ids, te_ids = set(df["chat_id"].iloc[tr]), set(df["chat_id"].iloc[te])
        a, b = pref[pref["chat_id"].isin(tr_ids)], pref[pref["chat_id"].isin(te_ids)]
        predict = fit_tfidf(a["text"], a["y_true"], cfg, seed)
        pred[b.index] = predict(b["text"].tolist())
    return prehook_counts(pref, pred.tolist())


# ---------------------------------------------------------------- report

def dump_chats(df: pd.DataFrame, path: Path) -> None:
    """All chats of a run as readable Markdown, by class, for reading them one by one."""
    lines = ["# Chats for reading", ""]
    for lab in LABELS:
        lines += [f"## {lab}", ""]
        for r in df[df["label"] == lab].itertuples():
            hook = "-" if pd.isna(r.hook_msg) else int(r.hook_msg)
            lines += [f"### {r.chat_id} · {r.game} · {r.variant or r.tactic or ''} · opener (config) {r.opener_cfg}"
                      f" · hook {hook}", "", "```", render_chat(r.messages, r.events), "```", ""]
            wrong, money = wrong_game_terms("\n".join(r.messages), r.game), money_in_trade("\n".join(r.messages), r.game)
            if wrong or money:
                lines += [f"code checks: wrong game term {wrong!r} · money in trade {money!r}", ""]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def md(df: pd.DataFrame) -> str:
    d = df.copy()
    d.index = [" · ".join(map(str, i)) if isinstance(i, tuple) else str(i) for i in d.index]
    cols = [str(c) for c in d.columns]
    lines = ["| | " + " | ".join(cols) + " |", "|---" * (len(cols) + 1) + "|"]
    for idx, row in d.iterrows():
        vals = [int(v) if isinstance(v, float) and v.is_integer() else v for v in row.tolist()]
        lines.append(f"| {idx} | " + " | ".join(str(v) for v in vals) + " |")
    return "\n".join(lines)


def side_by_side(tables: dict[str, pd.DataFrame], col: str) -> pd.DataFrame:
    return pd.DataFrame({name: t[col] for name, t in tables.items()})


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--run", action="append", required=True,
                    help="name=run_id_or_batch:fewshots_file, e.g. v9=20261206T101010Z:configs/fewshots_v3.json")
    ap.add_argument("--log", default="results/experiment_logs/generation_log.jsonl")
    ap.add_argument("--batch-log", nargs="+", default=["results/experiment_logs/generation_log_batch1.jsonl"],
                    help="one or more batch generation logs")
    ap.add_argument("--configs", nargs="+", default=["configs/sampled/configs_seed42_n6000.jsonl"],
                    help="one or more sampled-configs files (several seeds are joined)")
    ap.add_argument("--keep", action="append", default=[],
                    help="name=csv: for that run keep only the config_ids in the csv (e.g. the judge's kept list)")
    ap.add_argument("--judged", action="store_true",
                    help="every run whose source is batch names: keep only the chats the judge kept "
                         "(results/experiment_logs/<batch>/kept_12b_<batch>.csv)")
    ap.add_argument("--sample", type=int, default=0,
                    help="compare at the same size: draw this many chats from every larger run, per class")
    ap.add_argument("--sample-seed", type=int, default=1)
    ap.add_argument("--kept", default="results/experiment_logs/batch1/kept_12b_batch1.csv",
                    help="check (A): batch-1 chats the judge kept")
    ap.add_argument("--split-map", default="configs/splits/group_split_seed42.json",
                    help="check (A): group -> split mapping (train chats only)")
    ap.add_argument("--no-transfer", action="store_true", help="skip check (A)")
    ap.add_argument("--baselines", default="configs/baselines.yaml")
    ap.add_argument("--out", help="write the Markdown report here too")
    ap.add_argument("--dump-chats", nargs=2, metavar=("RUN_NAME", "FILE"),
                    help="also write every chat of that run as readable Markdown")
    args = ap.parse_args(argv)

    configs = {c["config_id"]: c for f in args.configs for c in read_jsonl(ROOT / f)}
    bcfg = yaml.safe_load(open(ROOT / args.baselines, encoding="utf-8"))
    seed, tcfg = bcfg["seed"], bcfg["tfidf"]
    logs = [ROOT / args.log] + [ROOT / f for f in args.batch_log]
    keep = {n: set(pd.read_csv(ROOT / f)["config_id"]) for n, f in (k.split("=", 1) for k in args.keep)}

    runs = {}
    for spec in args.run:
        name, rest = spec.split("=", 1)
        source, fewshots = rest.split(":", 1)
        df = load_run(source, logs, configs)
        if name in keep:
            df = df[df["chat_id"].isin(keep[name])].reset_index(drop=True)
        if args.judged:
            df = df[df["chat_id"].isin(judged_ids(source.split("+")))].reset_index(drop=True)
        if args.sample:
            df = sample_chats(df, args.sample, args.sample_seed)
        runs[name] = (df, [ROOT / f for f in fewshots.split("+")])

    if args.dump_chats:
        name, path = args.dump_chats
        dump_chats(runs[name][0], ROOT / path)
        print(f"wrote {ROOT / path}", file=sys.stderr)

    train = None
    if not args.no_transfer:
        tr = batch1_train(logs, configs, ROOT / args.kept, ROOT / args.split_map)
        train = {ev: prefixes(tr, events=ev) for ev in (True, False)}
        print(f"check (A): trained on {len(tr)} batch-1 train chats", file=sys.stderr)

    out = ["# Style check: openers, template phrases, few-shot copying, TF-IDF before the hook", ""]
    out.append("Runs: " + "; ".join(f"**{n}** = {len(df)} chats ({', '.join(f'{lab} {k}' for lab, k in df['label'].value_counts().reindex(LABELS).fillna(0).astype(int).items())}), few-shots {' + '.join(f'`{f.relative_to(ROOT).as_posix()}`' for f in fs)}"
                                    for n, (df, fs) in runs.items()))
    out.append("")
    if args.judged:
        out += ["Only the chats the LLM judge kept (the chats of the dataset).", ""]
    if args.sample:
        out += [f"Every run with more than {args.sample} chats is a sample of {args.sample} chats "
                f"(per class, same class shares as the run; seed {args.sample_seed}).", ""]
    op, ng, cp, gm, ta, cv = {}, {}, {}, {}, {}, {}
    for name, (df, fs) in runs.items():
        op[name], ng[name], cp[name], gm[name] = opener_table(df), top_class_ngrams(df), copy_table(df, fs), game_table(df)
        for ev in (True, False):
            pref = prefixes(df, events=ev)
            if train is not None:
                ta[(name, ev)] = transfer_check(pref, train[ev], tcfg, seed)
            cv[(name, ev)] = cv_check(df, pref, tcfg, seed)

    out += ["## 1. Openers (first message)", "",
            f"Largest opener family or first-3-words share per class (target: none above {OPENER_LIMIT}%):", "",
            md(side_by_side(op, "max %")), ""]
    for name, t in op.items():
        out += [f"**{name}** by family (% of the class):", "", md(t), ""]
    out += ["## 2. Template phrases (% of chats of the class)", ""]
    ph = {n: phrase_table(df) for n, (df, _) in runs.items()}
    first = next(iter(ph.values()))[["class", "phrase"]]
    out += [md(pd.concat([first] + [t[["% class"]].rename(columns={"% class": n}) for n, t in ph.items()], axis=1)
               .set_index(["class", "phrase"])), ""]
    out += [f"## 3. Most frequent class-specific 4-grams (target: none above ~{NGRAM_LIMIT}%)", "",
            md(side_by_side(ng, "max %")), ""]
    for name, t in ng.items():
        out += [f"**{name}**:", "", md(t[["top class-specific 4-grams"]]), ""]
    out += ["## 4. Copying from the few-shot file (target: >= 6 words below ~20% of all chats)", ""]
    for name, t in cp.items():
        out += [f"**{name}**:", "", md(t), "", "most copied 6-grams: " +
                ("; ".join(f"\"{g}\" ({n})" for g, n in t.attrs["most copied"]) or "none"), ""]
    out += ["## 5. Game terms (code checks of the judge)", ""]
    for name, t in gm.items():
        out += [f"**{name}**:", "", md(t), ""]
    out += ["## 6. TF-IDF before the hook", "",
            "Scam prefixes that end before the hook message, and how many of them TF-IDF already gives the right class. "
            "Batch-1 val with the tfidf baseline: impersonation 313/318, phishing 301/364, fake_payment 134/179, "
            "fake_middleman 64/164.", ""]
    out += ["Each check is run twice: on the prefix as the classifier sees it (messages + [EVENT] lines), and on "
            "the message lines only. The second one is the test for the wording; the events are a separate, "
            "known shortcut (reported through the chat-only vs chat + events ablation).", ""]
    summary = {}
    for title, res in [("A", ta), ("B", cv)]:
        for (name, ev), t in res.items():
            summary[(title, "messages + events" if ev else "messages only")] = summary.get(
                (title, "messages + events" if ev else "messages only"), {})
            summary[(title, "messages + events" if ev else "messages only")][name] = t["%"]
    if summary:
        out += ["**Summary: % of pre-hook scam prefixes given the right class**", ""]
        out += [md(pd.DataFrame({f"{k[0]} · {k[1]} · {n}": v for k, d in summary.items() for n, v in d.items()})), ""]
    if ta:
        out += ["### (A) model trained on the batch-1 train chats (the generator habits of batch 1)", ""]
        for (name, ev), t in ta.items():
            out += [f"**{name}, {'messages + events' if ev else 'messages only'}** "
                    f"(chat accuracy on the last prefix: {t.attrs['chat accuracy (last prefix)']}%):", "", md(t), ""]
    out += ["### (B) 5-fold cross-validation inside the run (any habit of this run)", ""]
    for (name, ev), t in cv.items():
        out += [f"**{name}, {'messages + events' if ev else 'messages only'}** "
                f"(chat accuracy on the last prefix: {t.attrs['chat accuracy (last prefix)']}%):", "", md(t), ""]
    report = "\n".join(out)
    print(report)
    if args.out:
        p = ROOT / args.out
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(report + "\n", encoding="utf-8", newline="\n")
        print(f"\nwrote {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
