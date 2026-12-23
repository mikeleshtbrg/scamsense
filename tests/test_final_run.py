"""The final run on toy data: the dev check guards the final sets, files are frozen and never replaced."""
import json

import pandas as pd
import pytest

from src.evaluation import final_run as f
from src.models.llm_api_eval import load_rows


def prefixes(cid, y, hook, n, source="real"):
    return [{"chat_id": cid, "k": k, "text": f"m{k}", "y_true": y, "hook_msg": hook, "source": source}
            for k in range(1, n + 1)]


@pytest.fixture
def repo(tmp_path, monkeypatch):
    for name in ("SPLITS", "PREDS", "METRICS", "LOGS"):
        monkeypatch.setattr(f, name, tmp_path / name)
        (tmp_path / name).mkdir()
    rows = prefixes("a", "fake_middleman", 2, 3) + prefixes("b", "legit", None, 2)
    for s in (f.DEV, *f.FINAL_SETS):
        (f.SPLITS / f"{s}_prefixes.jsonl").write_text("\n".join(map(json.dumps, rows)), encoding="utf-8")
    monkeypatch.setattr(f, "loader", lambda run: lambda r, root: (lambda texts, y: list(y), {"model": "toy"}))
    return pd.DataFrame(rows)


def save_dev(rows, labels):
    rows.assign(y_pred=labels)[f.COLS].to_csv(f.PREDS / f"v1_rules_{f.DEV}.csv", index=False)


def test_run_freezes_once(repo):
    save_dev(repo, repo["y_true"])
    assert f.execute(["v1_rules"], "", f.FINAL_SETS) == []
    assert len(list(f.PREDS.glob("final_*_final_test.csv"))) == 1 + len(f.VARIANTS)      # original + variants
    res = json.loads((f.METRICS / "final_v1_rules_final_test.json").read_text(encoding="utf-8"))
    assert res["frozen"] is True and res["config"]["base_run"] == "v1_rules"
    before = (f.PREDS / "final_v1_rules_final_test.csv").read_bytes()
    assert f.execute(["v1_rules"], "", f.FINAL_SETS) == ["v1_rules"]                 # second run is refused
    assert (f.PREDS / "final_v1_rules_final_test.csv").read_bytes() == before
    assert "| Keyword rules | 1 / 1 | 1 / 1 | 0 / 1 | 0 / 1 | -1.0 | 1.000 |" in f.make_table()


def test_failed_check_keeps_the_final_sets_closed(repo):
    save_dev(repo, "legit")
    assert f.execute(["v1_rules"], "", f.FINAL_SETS) == ["v1_rules"]
    assert not list(f.PREDS.glob("final_*"))


def test_check_only_writes_nothing(repo):
    save_dev(repo, repo["y_true"])
    assert f.execute(["v1_rules"], "", []) == []
    assert not list(f.PREDS.glob("final_*"))


def test_llama_answers(repo, tmp_path):
    csv = tmp_path / "x.csv"
    d = repo.assign(set="final_test", y_pred=repo["y_true"], parsed=True, cost=0.001)
    d.iloc[:-1].to_csv(csv, index=False)
    with pytest.raises(SystemExit, match="exactly"):
        f.from_llama("llama_zs_v2", csv, None)
    d.to_csv(csv, index=False)
    f.from_llama("llama_zs_v2", csv, None)
    assert (f.PREDS / "final_llama_zs_v2_final_test.csv").exists()


def test_api_script_keeps_the_final_sets_closed(repo):
    for sets, kw in ((["final_test"], {}), (["test"], {}), (["test"], {"final_run": True, "limit": 5}),
                     (["val", "test"], {"final_run": True})):
        with pytest.raises(SystemExit):
            load_rows(f.SPLITS, sets, **kw)
    assert len(load_rows(f.SPLITS, ["final_test"], final_run=True)) == 5
