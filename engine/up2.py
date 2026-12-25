"""The local list for University Physics Volume 2 (OpenStax), LibreTexts copy, CC BY 4.0.

Same rules as engine/up1.py: nothing is taken from openstax.org, and the list is a file in the project
(assets/up2/catalog.json). Used only to build the section decks; the app's source matching uses Volume 1.
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

CATALOG = Path(__file__).resolve().parent.parent / "assets" / "up2" / "catalog.json"


@lru_cache(maxsize=1)
def catalog() -> dict:
    return json.loads(CATALOG.read_text(encoding="utf-8"))


def book() -> dict:
    return catalog()["book"]


def chapter(number: int) -> dict:
    return next(c for c in catalog()["chapters"] if c["number"] == number)


def by_id(section_id: str) -> dict:
    return next(s for s in catalog()["sections"] if s["id"] == section_id)
