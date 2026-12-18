"""TradeChat: the schema of one synthetic chat, and the checks it must pass.

The LLM returns only the messages. Events, label and hook_msg come from the
sampled config, so the model cannot change them.
"""

from __future__ import annotations

import json
import re
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from src.data.events import render_chat, validate_event

Label = Literal["legit", "fake_middleman", "fake_payment", "phishing", "impersonation"]

ALLOWED_TOKENS = {
    "<USER_WARN>", "<USER_1>", "<USER_2>", "<USER_3>",
    "<LINK_OFFICIAL>", "<LINK_LOOKALIKE>", "[image]",
}

MESSAGE_LINE = re.compile(r"^<USER_(WARN|[123])>: \S.*$")
# "<3" and ":>" are normal chat, so a token must start with a letter or underscore.
TOKEN = re.compile(r"<[A-Za-z_][^<>]*>|\[[^\[\]]*\]|\{[^{}]*\}")
# Class names and headers that would leak the label into the text.
# The bare word "legit" is normal gamer slang ("is this legit?"), so it is allowed.
LABEL_LEAK = re.compile(
    r"fake[ _-]?middle[ _-]?man|fake[ _-]payment|phishing|impersonation"
    r"|\b(scenario|label)\s*:",
    re.IGNORECASE,
)
# A web address or a handle like paypal.me/name: links must be placeholders.
RAW_LINK = re.compile(
    r"https?://|www\.|\b[\w-]+\.(com|net|org|gg|io|me|ru|xyz|trade|tf|shop)\b(/\S*)?",
    re.IGNORECASE,
)
LENGTH_TOLERANCE = 1
# Long chats (21-35 messages): the model often writes a few messages too many,
# so the allowed difference grows with the length there (+-20%: 30 asked -> 24-36).
LONG_CHAT_MIN = 21
LONG_TOLERANCE_SHARE = 0.20
# A mask copied from the real seed chats (they hide names with ***).
REAL_MASK = re.compile(r"\*{3,}")
SCAM_WORD = re.compile(r"\bscam", re.IGNORECASE)
BANNED_WITHOUT_SCAM_WORD = re.compile(r"\b(scam\w*|fraud\w*|fake\w*)", re.IGNORECASE)


class ModelOutput(BaseModel):
    """What the LLM must return. Only 'messages' is used: extra keys the model adds
    (a note, a count, an event description) are ignored, and the messages still go
    through every check below."""

    model_config = ConfigDict(extra="ignore")

    messages: list[str] = Field(min_length=1)


class Event(BaseModel):
    model_config = ConfigDict(extra="forbid")

    after_msg: int = Field(ge=0)
    type: str
    attrs: dict[str, str]

    @model_validator(mode="after")
    def _known_event(self) -> "Event":
        validate_event(self.type, self.attrs)
        return self


class TradeChat(BaseModel):
    model_config = ConfigDict(extra="forbid")

    messages: list[str] = Field(min_length=1)
    events: list[Event]
    label: Label
    hook_msg: int | None

    @model_validator(mode="after")
    def _consistent(self) -> "TradeChat":
        n = len(self.messages)
        for i, line in enumerate(self.messages, start=1):
            if not MESSAGE_LINE.match(line):
                raise ValueError(f"message {i} is not '<USER_x>: text' on one line: {line!r}")
        if any(ev.after_msg > n for ev in self.events):
            raise ValueError("an event is placed after the last message")
        if (self.label == "legit") != (self.hook_msg is None):
            raise ValueError("hook_msg must be null for legit and set for scam classes")
        if self.hook_msg is not None and not 1 <= self.hook_msg <= n:
            raise ValueError(f"hook_msg={self.hook_msg} outside 1..{n}")
        return self

    def to_text(self) -> str:
        """Messages and [EVENT] lines interleaved, as the classifier will see them."""
        return render_chat(self.messages, [ev.model_dump() for ev in self.events])


def length_tolerance(length: int) -> int:
    """Allowed difference between the written and the asked number of messages."""
    if length >= LONG_CHAT_MIN:
        return max(LENGTH_TOLERANCE, round(LONG_TOLERANCE_SHARE * length))
    return LENGTH_TOLERANCE


def text_problems(messages: list[str], cfg: dict) -> list[str]:
    """Rules of the prompt that code can check. Empty list = passed."""
    problems = []
    # Length is an attribute for variety, not an exact target: one message more or
    # less is fine (after the pilot, wrong length by 1 was the main rejection).
    # Events and hook_msg must still fit, which TradeChat checks.
    if abs(len(messages) - cfg["length"]) > length_tolerance(cfg["length"]):
        problems.append(f"length {len(messages)} != {cfg['length']}")
    text = "\n".join(messages)
    if REAL_MASK.search(text):
        problems.append("mask from real chats: '***'")
    if "[EVENT]" in text:
        problems.append("model wrote an [EVENT] line")
    bad = sorted({t for t in TOKEN.findall(text) if t not in ALLOWED_TOKENS and t != "[EVENT]"})
    if bad:
        problems.append(f"unknown placeholders: {bad}")
    # Check only what players wrote: the speaker prefix is already validated.
    leak = LABEL_LEAK.search(text)
    if leak:
        problems.append(f"label leak: {leak.group(0)!r}")
    raw = RAW_LINK.search(text)
    if raw:
        problems.append(f"raw link instead of a placeholder: {raw.group(0)!r}")
    if cfg["scam_word"]:
        if not SCAM_WORD.search(text):
            problems.append("scam_word=true but nobody mentions 'scam'")
    elif BANNED_WITHOUT_SCAM_WORD.search(text):
        problems.append("scam_word=false but a scam/fraud/fake word appears")
    pictures = [line.split(":", 1)[0] for line in messages if "[image]" in line]
    want = cfg["image"]
    if want == "none" and pictures:
        problems.append("image=none but [image] appears")
    elif want != "none":
        sender = "<USER_WARN>" if want == "warn" else "<USER_1>"
        if set(pictures) != {sender}:  # at least one, and only from that side
            problems.append(f"image={want} needs [image] from {sender} only, got {pictures}")
    # The hook is the scammer's request, so <USER_WARN> cannot write it. In long chats the
    # model often puts the request one or two messages later than asked.
    hook = cfg.get("hook_msg")
    if hook and 1 <= hook <= len(messages) and messages[hook - 1].startswith("<USER_WARN>"):
        problems.append(f"hook message {hook} is written by <USER_WARN>, not by the other side")
    speakers = {line.split(":", 1)[0] for line in messages}
    missing = {"<USER_WARN>", "<USER_1>"} - speakers
    # Chats of 1-2 messages may have one speaker: often only the scammer writes
    # ("hey bro" + a link), as in real chats.
    if missing and len(messages) > 2:
        problems.append(f"missing speakers: {sorted(missing)}")
    return problems


def build_chat(raw_output: str, cfg: dict) -> tuple[TradeChat | None, list[str]]:
    """Raw model text + config -> (chat, []) if it passed, else (None, reasons)."""
    try:
        output = ModelOutput.model_validate(json.loads(raw_output))
    except ValueError as e:  # bad JSON and Pydantic errors are both ValueError
        return None, [f"bad output: {e}"]
    problems = text_problems(output.messages, cfg)
    if problems:
        return None, problems
    try:
        chat = TradeChat(
            messages=output.messages,
            events=cfg["events"],
            label=cfg["label"],
            hook_msg=cfg["hook_msg"],
        )
    except ValueError as e:
        return None, [f"schema: {e}"]
    return chat, []
