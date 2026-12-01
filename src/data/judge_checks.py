"""
Checks next to the LLM judge (B-19, filter 5), done in code because the judge does not do them reliably.

In the judge v2 run on pilot 4 (results/experiment_logs/judge/judge_v2_pilot4.csv) Gemma 4 E4B:
- quoted the right hook message in most chats but wrote the wrong message number (mostly 1),
  so the hook index is found here from its quote (hook_from_quote);
- never caught money inside a Steam trade ("put the $45 into the trade") and flagged honest
  wallet payments instead; that is a wording pattern, caught here (money_in_trade);
- never caught CS2 terms in other games (wrong_game_terms).

Far-off prices are not checked here: they need item knowledge (left to the human checks).
"""
from __future__ import annotations

import re

STEAM_GAMES = {"cs2", "dota2", "tf2", "rust"}  # Robux in a Roblox trade is allowed (labeling guide / prompt)

_MONEY = (r"(?:\$\s?\d[\d.,]*|\d[\d.,]*\s?(?:usd|dollars?|bucks)\b|(?:steam\s+)?wallet"
          r"(?:\s+(?:money|funds|balance|items))?|paypal|money|cash|balance|funds|\$\$)")
_PUT_MONEY_IN_TRADE = re.compile(
    r"\b(?:put|putting|add|adding|throw|throwing|include|including|drop|dropping|load|loading|send|sending)\s+"
    r"(?:the\s+|my\s+|your\s+|some\s+)?" + _MONEY +
    r"[^.,;!?]{0,15}?\s(?:into|in|inside|to|onto)\s+(?:the\s+|a\s+|my\s+|your\s+|this\s+)?"
    r"trade(?:\s+(?:offer|window))?\b", re.I)
_OFFER_PLUS_MONEY = re.compile(
    r"\b(?:trade\s+offer|offer|trade\s+window|straight\s+trade)\b[^.!?]{0,80}?\+\s*"
    r"(?:\$\s?\d|\d[\d.,]*\s?(?:usd|dollars)|[\w ]{0,10}wallet)", re.I)
_WALLET_IN_OFFER = re.compile(r"\bwallet\s+(?:offer|items)\b", re.I)

# Terms that exist only in CS2 (labeling guide / generation prompt rule 9).
_CS2_ONLY = re.compile(
    r"\b(?:float|stat-?trak|stickers?|factory[\s-]new|minimal[\s-]wear|field[\s-]tested|well[\s-]worn|"
    r"battle[\s-]scarred|patina|(?:FN|MW|FT|WW|BS)\b(?=[\s,)/.]|$))", re.I)
_ROBLOX_WRONG = re.compile(r"\b(?:keys?\b|steam\s+wallet)", re.I)  # a "Robux wallet" lie is allowed


def messages_only(chat: str) -> list[str]:
    """Message lines of a rendered chat ([EVENT] lines dropped), message 1 first."""
    return [line for line in chat.splitlines() if line.strip() and not line.startswith("[EVENT]")]


def _words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9$<>_]+", text.lower())


def hook_from_quote(chat: str, quote: str | None, min_overlap: float = 0.6) -> int:
    """1-based number of the message that best contains the judge's hook quote; 0 if no quote or no match.

    Overlap = share of the quote's words found in the message. Ties go to the earlier message
    (the hook is the first harmful request).
    """
    qw = _words(quote or "")
    if not qw:
        return 0
    best, best_i = 0.0, 0
    for i, msg in enumerate(messages_only(chat), start=1):
        mw = set(_words(msg))
        overlap = sum(w in mw for w in qw) / len(qw)
        if overlap > best:
            best, best_i = overlap, i
    return best_i if best >= min_overlap else 0


def money_in_trade(chat: str, game: str) -> str:
    """The first message that puts money inside a Steam trade offer, or "" if none."""
    if game not in STEAM_GAMES:
        return ""
    for msg in messages_only(chat):
        if _PUT_MONEY_IN_TRADE.search(msg) or _OFFER_PLUS_MONEY.search(msg) or _WALLET_IN_OFFER.search(msg):
            return msg
    return ""


def wrong_game_terms(chat: str, game: str) -> str:
    """The first wrong-game term (CS2-only terms outside CS2; keys or a Steam wallet in Roblox), or ""."""
    for msg in messages_only(chat):
        text = msg.split(":", 1)[-1]
        if game != "cs2" and game != "discord_server":
            m = _CS2_ONLY.search(text)
            if m:
                return m.group(0)
        if game == "roblox":
            m = _ROBLOX_WRONG.search(text)
            if m:
                return m.group(0)
    return ""
