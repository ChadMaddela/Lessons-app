"""The local list of open sources: University Physics Volume 1 (Ling, Sanny & Moebs, OpenStax), LibreTexts copy.

That copy is CC BY 4.0. openstax.org itself now shows CC BY-NC-SA 4.0 and forbids putting the book into AI tools
without permission, so nothing is taken from openstax.org. The list is a file in the project
(assets/up1/catalog.json), and matching runs on this PC: no lesson text is sent anywhere to find a source.
"""

from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

CATALOG = Path(__file__).resolve().parent.parent / "assets" / "up1" / "catalog.json"

STOP = frozenset("a an and are as at be by for from how in into is it its of on or the to with what when why "
                 "part using use their this that solve find apply explain describe identify draw determine "
                 "compute calculate state two three one dimensional dimension".split())
# Statics words the physics book calls something else (lesson word -> book words)
SYNONYMS = {
    "resultant": ("vector", "algebra"),
    "rigid": ("static", "equilibrium"), "statics": ("static", "equilibrium"), "truss": ("static", "equilibrium"),
    "frame": ("static", "equilibrium"), "beam": ("static", "equilibrium"), "support": ("static", "equilibrium"),
    "reaction": ("static", "equilibrium"), "particle": ("newton",), "fbd": ("free", "body", "diagram"),
    "centroid": ("center", "mass"), "cable": ("tension", "forces"),
    "pulley": ("tension", "forces"), "spring": ("forces",), "component": ("component", "coordinate"),
    "rectangular": ("component", "coordinate"), "cartesian": ("component", "coordinate"),
    "dot": ("products",), "cross": ("products",), "scalar": ("scalar",), "unit": ("units",),
}
# Statics words that mean something else in the book: replaced, not added to
REPLACE = {"moment": "torque", "couple": "torque"}
PHRASES = (("center of gravity", "center of mass"), ("centre", "center"), ("moment of inertia", "inertia"),
           ("moments of inertia", "inertia"))


def _stem(word: str) -> str:
    word = word.lower()
    for end in ("ies", "es", "s"):
        if len(word) > 4 and word.endswith(end) and not word.endswith("ss"):
            return word[: -len(end)] + ("y" if end == "ies" else "")
    return word


def words(text: str, book_side: bool = False) -> list[str]:
    text = text.lower().replace("’", "'")
    for old, new in PHRASES:
        text = text.replace(old, new)
    raw = [w for w in re.findall(r"[a-z]+", text) if w not in STOP and len(w) > 2]
    out = []
    for w in raw:
        if not book_side and _stem(w) in REPLACE:
            out.append(REPLACE[_stem(w)])
            continue
        out.append(_stem(w))
        if book_side:
            continue
        out += [_stem(s) for s in SYNONYMS.get(_stem(w), SYNONYMS.get(w, ()))]
    return out


@lru_cache(maxsize=1)
def catalog() -> dict:
    return json.loads(CATALOG.read_text(encoding="utf-8"))


def book() -> dict:
    return catalog()["book"]


def chapter(number: int) -> dict:
    return next(c for c in catalog()["chapters"] if c["number"] == number)


def by_id(section_id: str) -> dict:
    return next(s for s in catalog()["sections"] if s["id"] == section_id)


def by_url(url: str) -> dict | None:
    return next((s for s in catalog()["sections"] if s["url"] == url), None)


def match(title: str, subtopics: list[str], limit: int = 6) -> list[dict]:
    """The sections that best fit a lesson, best first. Title words count double; chapter titles count half."""
    want: dict[str, float] = {}
    for w in words(title):
        want[w] = want.get(w, 0) + 2
    for s in subtopics:
        for w in words(s):
            want[w] = want.get(w, 0) + 1
    scored = []
    for sec in catalog()["sections"]:
        own = set(words(sec["title"].replace("(Part 1)", "").replace("(Part 2)", ""), book_side=True))
        chap = set(words(chapter(sec["chapter"])["title"], book_side=True))
        hits = sum(v for w, v in want.items() if w in own)
        score = hits + 0.5 * sum(v for w, v in want.items() if w in chap)
        if hits and score >= 2:
            scored.append((score, sec))
    scored.sort(key=lambda x: (-x[0], [int(p) for p in x[1]["id"].split(".")]))
    return [s for _score, s in scored[:limit]]


def excerpt(section: dict) -> str:
    """What the draft may see of a section: where it sits in the book. No book text is copied."""
    return f"University Physics Volume 1, chapter {section['chapter']} ({chapter(section['chapter'])['title']}), " \
           f"section {section['id']}: {section['title']}."
