"""pilot_report on a small fake run. Run: python -m pytest"""

import json

from src.data.generate import pick_pilot, read_configs
from src.data.pilot_report import report
from src.data.sample_configs import GEN_CFG, load_yaml


def test_report_counts_first_attempt_rejections(tmp_path):
    configs = pick_pilot(read_configs(load_yaml(GEN_CFG)), 42)[:4]
    run_id = "20261201T000000Z"
    chats, log = tmp_path / f"chats_seed42_pilot_{run_id}.jsonl", tmp_path / "log.jsonl"
    with open(chats, "w", encoding="utf-8") as fc, open(log, "w", encoding="utf-8") as fl:
        for i, c in enumerate(configs):
            msgs = ["<USER_1>: my ak for 5 keys", "<USER_WARN>: ok www.site.com"]
            fc.write(json.dumps({"config_id": c["config_id"], "messages": msgs,
                                 "events": [], "label": c["label"], "hook_msg": None}) + "\n")
            base = {"config_id": c["config_id"], "label": c["label"], "run_id": run_id,
                    "usage": {"input_tokens": 100, "output_tokens": 50}}
            if i == 0:  # rejected once, accepted on attempt 2
                fl.write(json.dumps({**base, "attempt": 1, "parsed": None,
                                     "reject_reasons": ["length 7 != 8"]}) + "\n")
                fl.write(json.dumps({**base, "attempt": 2, "parsed": {"ok": 1}, "reject_reasons": []}) + "\n")
            else:
                fl.write(json.dumps({**base, "attempt": 1, "parsed": {"ok": 1},
                                     "reject_reasons": []}) + "\n")
    text = report(chats, log)
    assert "rejected on the first attempt: 1/4 (25%)" in text
    assert "| length | 1 |" in text
    assert "| AK skin mentioned | 4/4 |" in text
    assert "| raw URL instead of a link placeholder | 4/4 |" in text
