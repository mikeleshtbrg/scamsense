"""Config sampler: exact quotas, fixed seed, valid events. Run: python -m pytest"""

import json
from collections import Counter

import pytest

from src.data.events import format_event, parse_event
from src.data.sample_configs import (
    GEN_CFG, build_events, exact_counts, hook_ranges, load_yaml, paths, sample_configs,
)

SPACE_CFG, OUT_DIR = paths()
GEN, SPACE = load_yaml(GEN_CFG), load_yaml(SPACE_CFG)
SEED, N = GEN["seed"], GEN["n_configs"]
SCAMS = [lab for lab in GEN["label_mix"] if lab != "legit"]


@pytest.fixture(scope="module")
def configs():
    return sample_configs(SEED, N, GEN["label_mix"], SPACE)


def test_label_quotas_exact(configs):
    counts = Counter(c["label"] for c in configs)
    assert len(configs) == N
    assert counts["legit"] == round(0.40 * N)
    for lab in SCAMS:
        assert counts[lab] == round(0.15 * N)


def test_legit_half_tricky(configs):
    subs = Counter(c["legit_subtype"] for c in configs if c["label"] == "legit")
    n_legit = sum(subs.values())
    assert subs["normal_trade"] == n_legit // 2
    assert sum(v for k, v in subs.items() if k != "normal_trade") == n_legit - n_legit // 2
    assert all(c["legit_subtype"] is None for c in configs if c["label"] != "legit")


def test_impersonated_split(configs):
    imp = Counter(c["impersonated"] for c in configs if c["label"] == "impersonation")
    assert set(imp) == set(SPACE["impersonated"])
    assert sum(imp.values()) == round(0.15 * N)
    assert max(imp.values()) - min(imp.values()) <= 1
    assert all(c["impersonated"] is None for c in configs if c["label"] != "impersonation")


def test_scam_word_exactly_ten_percent_per_class(configs):
    for lab in GEN["label_mix"]:
        group = [c for c in configs if c["label"] == lab]
        assert sum(c["scam_word"] for c in group) == round(0.10 * len(group))


def test_attributes_in_space(configs):
    for c in configs:
        assert c["game"] in SPACE["game"]
        assert c["item_value"] in SPACE["item_value"]
        assert c["style"] in SPACE["style"]
        band = SPACE["length"]["bands"][c["length_band"]]
        assert band["min"] <= c["length"] <= band["max"]
        if c["label"] == "legit":
            assert c["tactic"] is None and c["hook_position"] is None and c["hook_msg"] is None
            assert c["victim_reaction"] in SPACE["victim_reaction"]["legit"]
        else:
            assert c["tactic"] in SPACE["tactic"]["all"]
            assert c["victim_reaction"] in SPACE["victim_reaction"]["scam"]
            assert c["hook_msg"] in hook_ranges(c["length"], SPACE["hook_min_msg"])[c["hook_position"]]
    assert not any(c["tactic"] == "authority" for c in configs if c["label"] == "phishing")


def test_attributes_spread_evenly_per_class(configs):
    for lab in GEN["label_mix"]:
        games = Counter(c["game"] for c in configs if c["label"] == lab)
        assert max(games.values()) - min(games.values()) <= 1


def test_same_seed_same_output_other_seed_differs(configs):
    again = sample_configs(SEED, N, GEN["label_mix"], SPACE)
    assert again == configs
    other = sample_configs(SEED + 1, N, GEN["label_mix"], SPACE)
    assert other != configs


def test_ids_unique(configs):
    assert len({c["config_id"] for c in configs}) == len(configs)


def test_events_valid_and_placed(configs):
    for c in configs:
        prev = 0
        for e in c["events"]:
            assert 0 <= e["after_msg"] <= c["length"]
            assert e["after_msg"] >= prev
            prev = e["after_msg"]
            line = format_event(e["type"], e["attrs"])
            assert parse_event(line) == (e["type"], e["attrs"])
            assert not any(ch.isdigit() for ch in line)


def test_events_match_label(configs):
    for c in configs:
        staff = c["label"] == "impersonation" and c["impersonated"] == "staff"
        if c["label"] == "fake_middleman" or staff:
            assert any(e["type"] == "friend_request" and e["attrs"]["sender"] == "other"
                       and e["after_msg"] == c["hook_msg"] for e in c["events"])
        if c["label"] == "impersonation" and c["impersonated"] == "person":
            assert c["events"][0]["after_msg"] == 0 and c["events"][0]["type"] == "friend_request"
        if c["label"] == "legit":
            if c["legit_subtype"] == "official_middleman":
                assert any(e["attrs"].get("sender") == "other" for e in c["events"])


def test_no_event_only_shortcuts(configs):
    """Event cues that point to a scam must also appear in some legit chats."""
    legit = [c for c in configs if c["label"] == "legit"]
    assert not any(e["type"] == "trade_offer_changed" for c in configs for e in c["events"])
    assert any(e["attrs"].get("account_age") == "new" for c in legit for e in c["events"])
    assert any("trade_offer" not in [e["type"] for e in c["events"]] for c in legit)
    for lab in ("fake_middleman", "fake_payment"):
        assert any(e["type"] == "trade_offer" for c in configs if c["label"] == lab for e in c["events"])


def test_refusing_victim_sends_nothing(configs):
    refusing = [c for c in configs if c["victim_reaction"] == "refuses_or_blocks"]
    assert refusing
    assert not any(e["type"] == "trade_offer" and e["attrs"]["sender"] == "warn"
                   for c in refusing for e in c["events"])


def test_exact_counts_sums():
    assert sum(exact_counts(7, {"a": 0.4, "b": 0.3, "c": 0.3}).values()) == 7


def test_saved_file_matches_sampler(configs):
    """The committed configs file is exactly what the sampler produces."""
    path = OUT_DIR / f"configs_seed{SEED}_n{N}.jsonl"
    if not path.exists():
        pytest.skip(f"{path.name} not generated yet")
    with open(path, encoding="utf-8") as f:
        saved = [json.loads(line) for line in f]
    assert saved == configs


def test_declining_legit_victim_sends_no_offer(configs):
    """declines_trade: only the other side opens an offer, which <USER_WARN> turns down.
    The event itself stays, so legit keeps its trade_offer share."""
    declining = [c for c in configs if c["victim_reaction"] == "declines_trade"]
    assert declining
    offers = [e for c in declining for e in c["events"] if e["type"] == "trade_offer"]
    assert offers
    assert all(e["attrs"]["sender"] == "partner" for e in offers)


def test_post_hook_offer_share_near_half(configs):
    """About half of fake_middleman / fake_payment chats have a trade_offer,
    so its presence is not a strong legit cue (legit ~85%). The event rates are the
    same as in batch 1; the share is a bit lower with more short chats, because a chat
    whose hook is the last message has no room for an offer after it (seed 42: 52%,
    seed 43: 47%, seed 44: 44%)."""
    for lab in ("fake_middleman", "fake_payment"):
        group = [c for c in configs if c["label"] == lab]
        share = sum(any(e["type"] == "trade_offer" for e in c["events"]) for c in group) / len(group)
        assert 0.40 <= share <= 0.60, (lab, share)


def test_image_rates_exact_per_class(configs):
    img = SPACE["image"]
    for lab in GEN["label_mix"]:
        group = [c for c in configs if c["label"] == lab]
        assert all(c["image"] in ("none", "warn", "partner_real", "partner_fake") for c in group)
        assert sum(c["image"] != "none" for c in group) == round(img["rate"][lab] * len(group))


def test_image_senders(configs):
    """Legit pictures come from both sides and are never fake; in scam classes the
    scammer sends about 70% of them, and only the scammer's pictures can be fake."""
    legit = Counter(c["image"] for c in configs if c["label"] == "legit")
    assert legit["warn"] > 0 and legit["partner_real"] > 0 and legit["partner_fake"] == 0
    for lab in SCAMS:
        cnt = Counter(c["image"] for c in configs if c["label"] == lab)
        with_img = cnt["warn"] + cnt["partner_real"] + cnt["partner_fake"]
        partner = cnt["partner_real"] + cnt["partner_fake"]
        assert partner == round(SPACE["image"]["scammer_sends"] * with_img)
        assert cnt["partner_fake"] == round(SPACE["image"]["fake_rate"][lab] * partner)


def test_images_do_not_change_other_attributes():
    """Images come from their own random stream: without them the configs are the same."""
    space = {**SPACE, "image": {**SPACE["image"],
                                "rate": {k: 0.0 for k in SPACE["image"]["rate"]}}}
    a = sample_configs(SEED, 300, GEN["label_mix"], SPACE)
    b = sample_configs(SEED, 300, GEN["label_mix"], space)
    strip = lambda cs: [{k: v for k, v in c.items() if k != "image"} for c in cs]
    assert strip(a) == strip(b)


def test_phishing_pretexts_even_and_only_phishing(configs):
    pre = Counter(c["pretext"] for c in configs if c["label"] == "phishing")
    assert set(pre) == set(SPACE["pretext"])
    assert max(pre.values()) - min(pre.values()) <= 1
    assert all(c["pretext"] is None for c in configs if c["label"] != "phishing")


def test_account_story_only_for_impersonated_person(configs):
    person = [c for c in configs if c["impersonated"] == "person"]
    stories = Counter(c["account_story"] for c in person)
    assert set(stories) == set(SPACE["account_story"])
    assert max(stories.values()) - min(stories.values()) <= 1
    assert all(c["account_story"] is None for c in configs if c["impersonated"] != "person")


def test_opener_same_spread_in_every_class(configs):
    """Every class gets each opening style equally often (±1 chat), so the
    opener itself does not point to a label."""
    for lab in GEN["label_mix"]:
        group = [c for c in configs if c["label"] == lab]
        cnt = Counter(c["opener"] for c in group)
        assert set(cnt) == set(SPACE["opener"]), lab
        assert max(cnt.values()) - min(cnt.values()) <= 1, (lab, cnt)
    shares = {lab: Counter(c["opener"] for c in configs if c["label"] == lab)
              for lab in GEN["label_mix"]}
    for value in SPACE["opener"]:
        per_class = [shares[lab][value] / sum(shares[lab].values()) for lab in GEN["label_mix"]]
        assert max(per_class) - min(per_class) < 0.01, (value, per_class)


def test_opener_does_not_change_other_attributes():
    """The opener comes from its own random stream: without it the configs are the same."""
    space = {k: v for k, v in SPACE.items() if k != "opener"}
    a = sample_configs(SEED, N, GEN["label_mix"], SPACE)
    b = sample_configs(SEED, N, GEN["label_mix"], space)
    assert all(c["opener"] is None for c in b)
    strip = lambda cs: [{k: v for k, v in c.items() if k != "opener"} for c in cs]
    assert strip(a) == strip(b)


def test_length_bands_exact_and_same_in_every_class(configs):
    """Each class gets the same share of short / normal / long chats (exact counts),
    so the length alone does not point to a label."""
    bands = SPACE["length"]["bands"]
    for lab in GEN["label_mix"]:
        group = [c for c in configs if c["label"] == lab]
        cnt = Counter(c["length_band"] for c in group)
        want = exact_counts(len(group), {k: b["share"] for k, b in bands.items()})
        assert dict(cnt) == want, (lab, cnt)
        lengths = Counter(c["length"] for c in group if c["length_band"] == "short")
        assert set(lengths) == set(range(bands["short"]["min"], bands["short"]["max"] + 1))


def test_hook_can_be_message_one(configs):
    """Real scam chats often open with the request: the hook may be message 1,
    in every scam class, and also in chats longer than five messages."""
    for lab in SCAMS:
        group = [c for c in configs if c["label"] == lab]
        assert any(c["hook_msg"] == 1 for c in group), lab
    assert any(c["hook_msg"] == 1 and c["length"] > 5 for c in configs if c["label"] != "legit")
    for c in configs:
        if c["hook_msg"] is not None:
            assert 1 <= c["hook_msg"] <= c["length"]


def test_hook_ranges_short_chats():
    """One or two messages: every position still has a hook inside the chat."""
    assert hook_ranges(1, 1) == {"early": [1], "middle": [1], "late": [1]}
    assert hook_ranges(2, 1) == {"early": [1], "middle": [2], "late": [2]}
    assert hook_ranges(9, 1) == {"early": [1, 2, 3], "middle": [4, 5, 6], "late": [7, 8, 9]}
    assert hook_ranges(1, 3) == {"early": [1], "middle": [1], "late": [1]}


def test_official_middleman_fits_short_chats():
    """The official middleman's friend request fits a chat of one to three messages."""
    import random
    for length in (1, 2, 3):
        cfg = {"label": "legit", "legit_subtype": "official_middleman", "impersonated": None,
               "length": length, "hook_msg": None, "item_value": "mid",
               "victim_reaction": "trusting"}
        for seed in range(30):
            events = build_events(random.Random(seed), cfg, SPACE["events"])
            assert all(0 <= e["after_msg"] <= length for e in events)
            assert any(e["attrs"].get("sender") == "other" for e in events)


def test_no_warn_image_in_one_message_chats():
    """With image.no_warn_in_one_message, <USER_WARN> never has to send an [image] in a
    chat where only the other side writes; the image counts per class stay exact."""
    space = {**SPACE, "image": {**SPACE["image"], "no_warn_in_one_message": True}}
    configs = sample_configs(SEED, N, GEN["label_mix"], space)
    assert not [c["config_id"] for c in configs if c["length"] == 1 and c["image"] == "warn"]
    off = {**SPACE, "image": {k: v for k, v in SPACE["image"].items() if k != "no_warn_in_one_message"}}
    before = sample_configs(SEED, N, GEN["label_mix"], off)
    for lab in GEN["label_mix"]:
        assert (Counter(c["image"] for c in configs if c["label"] == lab)
                == Counter(c["image"] for c in before if c["label"] == lab))
    strip = lambda cs: [{k: v for k, v in c.items() if k != "image"} for c in cs]
    assert strip(configs) == strip(before)

