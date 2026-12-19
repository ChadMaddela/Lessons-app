"""Labelled text: every piece of text that may leave the PC says what it is and where it came from."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from typing import Literal

Label = Literal["open", "private", "no_ai"]
LABELS = ("open", "private", "no_ai")


@dataclass(frozen=True)
class Text:
    """value: the text. label: open / private / no_ai. origin: "app" (written by this app), "source:<id>" (an open
    source record) or "lesson:<id>" (Chad's material for that lesson, private until he releases it)."""

    value: str
    label: Label
    origin: str

    def __post_init__(self) -> None:
        if self.label not in LABELS:
            raise ValueError("unknown label")
        if not isinstance(self.value, str):
            raise TypeError("Text.value must be a string")


def app_text(value: str) -> Text:
    """Text this app wrote itself (instructions, fixed words): open."""
    return Text(value, "open", "app")


def text_hash(value: str) -> str:
    return hashlib.sha256(value.strip().encode("utf-8")).hexdigest()


def strictest(*labels: str) -> str:
    """A derived item takes the strictest label of what it came from."""
    for label in ("no_ai", "private", "open"):
        if label in labels:
            return label
    return "private"  # nothing known: private, by default
