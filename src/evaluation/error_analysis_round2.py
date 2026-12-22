"""Error analysis, round 2: the chosen DeBERTa (chat only, lr 2e-5, seeds 42 / 43 / 44).

A chat is an error of one seed when
    - scam chat: the label of the last prefix is not the true type (missed, or wrong type), or
    - legit chat: at least one prefix is labeled as a scam (false alarm).
An error in 2 or 3 seeds is counted as stable; in 1 seed it can be seed noise.

Read by hand and given a category: every error on the dev set, and the stable errors on val and xgen_val.
The categories are in results/error_analysis/round2_categories.csv (edit there, then run again).

It also counts how often some text cues appear in each class of the training chats, to check whether an error
can come from the training data. That is a co-occurrence, not a proof of the cause.

Run (repo root):
    python -m src.evaluation.error_analysis_round2
Output (results/error_analysis/):
    round2_errors.csv       every error chat: label of each seed, first alert, length, truncation, category
    round2_error_table.md   counts per category, confusions, errors by length, cues in train
    round2_chats.md         the text of every chat that was read, with its category
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pandas as pd

RUN = "deberta_v1_lr2e5_noev_s{}"
SEEDS = [42, 43, 44]
SETS = {"dev": "real_test", "xgen_val": "xgen_val", "val": "val"}      # name in the tables -> name of the files
SPLITS = Path("data/processed/splits")
PREDS = Path("results/predictions")
OUT = Path("results/error_analysis")
SHORT = {"legit": "legit", "fake_middleman": "middleman", "fake_payment": "payment", "phishing": "phishing",
         "impersonation": "impersonation"}

CUES = {
    "own account was locked, lost or hacked":
        lambda t: bool(re.search(r"\b(old|main|last)\b[^|]{0,25}\b(acc|account|one)\b[^|]{0,30}"
                                 r"\b(lock|locked|hack|hacked|lost|ban|banned|stolen|disabled)\b"
                                 r"|\b(lost|locked out of)\b[^|]{0,20}\b(old|main)\b", t)),
    "'new acc' / 'new account'": lambda t: bool(re.search(r"\bnew (acc|account)\b|\bfresh acc", t)),
    "the word 'ticket'": lambda t: bool(re.search(r"\btickets?\b", t)),
    "a link": lambda t: "<link" in t,
    "a third person (<USER_2>)": lambda t: "<user_2>" in t,
    "a message that is only a link": lambda t: bool(re.search(r"(?:^| \| )<user_\w+>: *<link\w*> *(?: \| |$)", t)),
    "asks to rate something": lambda t: bool(re.search(r"\brate (my|this|our|it)\b", t)),
    "'verify your' / 'link your' / 'verification'":
        lambda t: bool(re.search(r"\b(verify|link) your\b|\bverification\b", t)),
    "'refund'": lambda t: bool(re.search(r"\brefund", t)),
}


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in open(path, encoding="utf-8")]


def band(n: int) -> str:
    return "1-5" if n <= 5 else "6-20" if n <= 20 else "21+"


def neutral(text: str) -> str:
    return re.sub(r"<LINK_\w+>", "<LINK>", text)        # what the model saw


def errors_of(name: str, files: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    """One row per chat (all chats), and one row per chat x seed."""
    chats = {c["chat_id"]: c for c in read_jsonl(SPLITS / f"{files}_chats.jsonl")}
    last = {}
    for p in read_jsonl(SPLITS / f"{files}_prefixes.jsonl"):
        if p["chat_id"] not in last or p["k"] > last[p["chat_id"]]["k"]:
            last[p["chat_id"]] = p
    per_seed = []
    for s in SEEDS:
        d = pd.read_csv(PREDS / f"{RUN.format(s)}_{files}.csv").sort_values(["chat_id", "k"])
        for cid, g in d.groupby("chat_id"):
            y, final = g["y_true"].iloc[0], g["y_pred"].iloc[-1]
            alert = g[g["y_pred"] != "legit"]
            wrong = len(alert) > 0 if y == "legit" else final != y
            per_seed.append({"set": name, "chat_id": cid, "seed": s, "y_true": y, "final": final, "wrong": wrong,
                             "first_alert": int(alert["k"].iloc[0]) if len(alert) else None,
                             "alert_label": alert["y_pred"].iloc[0] if len(alert) else "none",
                             "n_msgs": len(chats[cid]["messages"])})
    ps = pd.DataFrame(per_seed)
    rows = []
    for cid, g in ps.groupby("chat_id"):
        y, c = g["y_true"].iloc[0], chats[cid]
        row = {"set": name, "chat_id": cid, "y_true": y, "wrong_seeds": int(g["wrong"].sum()),
               "n_msgs": len(c["messages"]), "length": band(len(c["messages"])), "hook_msg": c["hook_msg"],
               "last_input_cut": bool(last[cid]["truncated"])}
        for r in g.itertuples():
            row[f"s{r.seed}"] = (f"{SHORT[r.alert_label]} from msg {int(r.first_alert)}" if r.wrong else "ok") \
                if y == "legit" else SHORT[r.final]
        row["text"] = "\n".join(f"{i}. {neutral(m)}" for i, m in enumerate(c["messages"], 1))
        rows.append(row)
    return pd.DataFrame(rows), ps


def md(df: pd.DataFrame) -> str:
    head = "| " + " | ".join(map(str, df.columns)) + " |\n|" + "---|" * len(df.columns)
    return head + "\n" + "\n".join("| " + " | ".join(map(str, r)) + " |" for r in df.itertuples(index=False))


def main() -> None:
    parts = [errors_of(n, f) for n, f in SETS.items()]
    chats, ps = pd.concat([p[0] for p in parts]), pd.concat([p[1] for p in parts])
    err = chats[chats["wrong_seeds"] > 0]
    cats = pd.read_csv(OUT / "round2_categories.csv")
    need = err[(err["set"] == "dev") | (err["wrong_seeds"] >= 2)]
    a, b = set(zip(need["set"], need["chat_id"])), set(zip(cats["set"], cats["chat_id"]))
    if a != b or cats.duplicated(["set", "chat_id"]).any():
        raise SystemExit(f"round2_categories.csv does not match the errors: missing {a - b}, extra {b - a}")
    err = err.merge(cats, on=["set", "chat_id"], how="left")
    err.drop(columns="text").to_csv(OUT / "round2_errors.csv", index=False, encoding="utf-8")
    read = err[err["category"].notna()]

    out = ["# Error analysis, round 2: the chosen DeBERTa (chat only, 3 seeds)", "",
           "Written by `python -m src.evaluation.error_analysis_round2`. Definitions are in the script. "
           "Dev = 21 real scams + 18 legit chats from other LLMs. The final test set was not used.", "",
           "## How many errors", ""]
    size = []
    for n in SETS:
        for kind, m in (("scam", chats["y_true"] != "legit"), ("legit", chats["y_true"] == "legit")):
            c = chats[(chats["set"] == n) & m]
            w = ps[(ps["set"] == n) & ps["chat_id"].isin(c["chat_id"]) & ps["wrong"]].groupby("seed").size()
            size.append({"set": n, "chats": f"{len(c)} {kind}", "errors per seed (42 / 43 / 44)":
                         " / ".join(str(w.get(s, 0)) for s in SEEDS), "mean": round(w.sum() / 3, 1),
                         "wrong in 3 seeds": int((c["wrong_seeds"] == 3).sum()),
                         "2 seeds": int((c["wrong_seeds"] == 2).sum()), "1 seed": int((c["wrong_seeds"] == 1).sum())})
    out += [md(pd.DataFrame(size)), "", "## Categories of the chats that were read", "",
            "Dev: every error. xgen_val and val: errors in at least 2 of 3 seeds. One category per chat.", ""]
    t = pd.crosstab(read["category"], read["set"]).reindex(columns=list(SETS), fill_value=0)
    t.insert(0, "all", t.sum(axis=1))
    t = t.sort_values("all", ascending=False)
    t.loc["total"] = t.sum()
    out += [md(t.reset_index()), "", "## Dev set, chat by chat", "",
            md(read[read["set"] == "dev"].sort_values(["y_true", "wrong_seeds"], ascending=[True, False])
               [["chat_id", "y_true", "n_msgs", "hook_msg", "s42", "s43", "s44", "last_input_cut", "category", "reason"]]
               .assign(hook_msg=lambda d: d["hook_msg"].map(lambda x: "" if pd.isna(x) else int(x)))), ""]
    out += ["## Which type is confused with which", "", "Scam chats, wrong last label, chat x seed.", ""]
    w = ps[(ps["y_true"] != "legit") & ps["wrong"]]
    conf = w.groupby(["y_true", "final", "set"]).size().unstack(fill_value=0).reindex(columns=list(SETS), fill_value=0)
    out += [md(conf.reset_index().rename(columns={"final": "predicted"})), "", "## By length", "",
            "Share of chat x seed that is wrong.", ""]
    ps["length"] = ps["n_msgs"].map(band)
    ps["kind"] = ps["y_true"].map(lambda y: "legit" if y == "legit" else "scam")
    g = ps.groupby(["set", "kind", "length"])["wrong"].agg(["sum", "size"]).reset_index()
    g["wrong"] = [f"{int(a)}/{b} ({100 * a / b:.0f}%)" for a, b in zip(g["sum"], g["size"])]
    p = g.pivot(index=["set", "kind"], columns="length", values="wrong").reindex(columns=["1-5", "6-20", "21+"])
    out += [md(p.fillna("-").reset_index()), "", "## Cues in the training chats", "",
            "Share of the train chats of each class (3,464 chats) whose text has the cue. Simple patterns, so approximate.", ""]
    train = pd.DataFrame([{"y": c["label"], "t": " | ".join(c["messages"]).lower()}
                          for c in read_jsonl(SPLITS / "train_chats.jsonl")])
    cue = []
    for name, f in CUES.items():
        hit = train["t"].map(f)
        cue.append({"cue": name, **{SHORT[y]: f"{int(hit[train['y'] == y].sum())} ({100 * hit[train['y'] == y].mean():.1f}%)"
                                    for y in SHORT}})
    out += [md(pd.DataFrame(cue)), ""]
    (OUT / "round2_error_table.md").write_text("\n".join(out), encoding="utf-8")

    lines = ["# Error analysis, round 2: the chats that were read", ""]
    for r in read.itertuples():
        cut = r.text.split("\n")
        if len(cut) > 60:
            cut = cut[:50] + [f"... {len(cut) - 60} messages not shown ..."] + cut[-10:]
        lines += [f"## {r.chat_id} ({r.set}), true label: {r.y_true}", "",
                  f"seed 42: {r.s42} · seed 43: {r.s43} · seed 44: {r.s44}", "",
                  f"**{r.category}**: {r.reason}", "", "```", *cut, "```", ""]
    (OUT / "round2_chats.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
