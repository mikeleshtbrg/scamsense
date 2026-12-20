"""Style check on toy chats. Run: python -X utf8 -m pytest"""

import pandas as pd

from src.evaluation.style_check import (
    as_text, opener_table, prefixes, prehook_counts, sample_chats, top_class_ngrams, words,
)


def toy() -> pd.DataFrame:
    rows = []
    for i in range(5):
        rows.append({"chat_id": f"p{i}", "label": "phishing", "hook_msg": 3, "events": [],
                     "messages": ["<USER_1>: hey added you, saw your knife", "<USER_WARN>: ok",
                                  "<USER_1>: open this and sign in <LINK_LOOKALIKE>"]})
        rows.append({"chat_id": f"l{i}", "label": "legit", "hook_msg": None, "events": [],
                     "messages": [f"<USER_1>: knife for {i} keys?", "<USER_WARN>: deal", "<USER_1>: sending"]})
    df = pd.DataFrame(rows)
    df["words"] = df["messages"].apply(words)
    df["clean"] = df["words"].apply(as_text)
    df["first"] = df["words"].apply(lambda c: " ".join(c[0]))
    return df


def test_cleaning_drops_speaker_and_keeps_placeholders():
    assert words(["<USER_1>: Open THIS <LINK_LOOKALIKE>"]) == [["open", "this", "<link_lookalike>"]]


def test_opener_family_found():
    t = opener_table(toy())
    assert t.loc["phishing", "added you ... saw"] == 100.0
    assert t.loc["phishing", f"over 20%"]


def test_class_specific_ngram():
    t = top_class_ngrams(toy())
    assert t.loc["phishing", "max %"] == 100.0
    assert "(100%)" in t.loc["phishing", "top class-specific 4-grams"]
    assert not t.loc["legit", "over 30%"]


def test_prehook_counts():
    df = toy()
    pref = prefixes(df)
    assert len(pref) == 30 and pref["pre_hook"].sum() == 10      # k = 1, 2 of every phishing chat
    pred = ["phishing" if y == "phishing" and k == 2 else "legit" for y, k in zip(pref["y_true"], pref["k"])]
    t = prehook_counts(pref, pred)
    assert t.loc["phishing", "pre-hook prefixes"] == 10
    assert t.loc["phishing", "given the right class"] == 5
    assert t.loc["phishing", "%"] == 50.0


def test_sample_keeps_class_shares_and_size():
    df = pd.concat([toy()] * 10, ignore_index=True)            # 100 chats, 50 / 50
    df["chat_id"] = [f"c{i}" for i in range(len(df))]
    s = sample_chats(df, 21, seed=1)
    assert len(s) == 21 and s["chat_id"].is_unique
    assert sorted(s["label"].value_counts().tolist()) == [10, 11]
    assert s.equals(sample_chats(df, 21, seed=1))               # same seed, same sample
    assert sample_chats(df, 500, seed=1) is df                  # a run not larger than n is kept whole
