from src.data.judge_checks import hook_from_quote, money_in_trade, wrong_game_terms

CHAT = "\n".join([
    "<USER_1>: yo still selling that door skin?",
    "<USER_WARN>: yeah, $20",
    "[EVENT] friend_request sender=partner account_age=old",
    "<USER_1>: add <USER_2> and send the door to them first so they hold it",
    "<USER_WARN>: no thanks",
])


def test_hook_from_quote_skips_event_lines():
    assert hook_from_quote(CHAT, "send the door to them first") == 3


def test_hook_from_quote_empty_or_unmatched():
    assert hook_from_quote(CHAT, "") == 0
    assert hook_from_quote(CHAT, "open this voting page and sign in") == 0


def test_money_in_trade_steam_only():
    line = "<USER_1>: send it to <USER_2> while i put the $45 into the trade"
    assert money_in_trade(line, "dota2")
    assert not money_in_trade(line, "roblox")  # Robux in a Roblox trade is allowed
    assert not money_in_trade("<USER_1>: i already sent $45 to your steam wallet", "cs2")


def test_wrong_game_terms():
    assert wrong_game_terms("<USER_1>: nice float on that ak", "rust") == "float"
    assert wrong_game_terms("<USER_1>: nice float on that ak", "cs2") == ""
    assert wrong_game_terms("<USER_1>: i'll add 2 keys for the pet", "roblox") == "keys"
    assert wrong_game_terms("<USER_1>: the robux are in my wallet", "roblox") == ""
