"""Shared parts of the University Physics Vol. 2 section decks (LibreTexts copy, CC BY 4.0).

Everything is the Volume 1 toolkit (engine/up1_decks/common.py) except what names the book: the data folder,
the course line, the references (written by code from assets/up2/catalog.json), figure credits and claims.
"""

from __future__ import annotations

import json
from pathlib import Path

from engine import up2
from engine.up1_decks.common import (EQ, T, drawing, finish, gnum, minus, number, p10, plain, sci,  # noqa: F401
                                     sentence_case, sf, slide)

DATA = Path(__file__).resolve().parents[2] / "assets" / "up2" / "data"

CREDIT = "OpenStax, University Physics Vol. 2, via LibreTexts, CC BY 4.0"
BOOK_REF = "up2"
SECTION_REF = "up2_section"


def data(chapter: int) -> dict:
    """Book values for a chapter, stored with their source in assets/up2/data."""
    return json.loads((DATA / f"ch{chapter:02d}.json").read_text(encoding="utf-8"))


def course() -> dict:
    return {"code": "Physics", "title": "University Physics Volume 2", "term": "", "instructor": "Engr. Chad"}


def references(section_id: str) -> list[dict]:
    """The book and the section page, both from the local list. The LibreTexts copy credits OpenStax and prints no
    author list or year, so the authors list is empty (OpenStax stands as group author) and there is no year."""
    book, sec = up2.book(), up2.by_id(section_id)
    authors = [{"family": a.split(",")[0].strip(), "given": a.split(",", 1)[1].strip()} for a in book["authors"]]
    return [
        {"id": BOOK_REF, "kind": "book", "authors": authors, "year": book["year"],
         "title": "University physics: Volume 2", "publisher": book["publisher"], "url": book["book_url"],
         "label": "open", "licence": book["licence"], "credit": "LibreTexts copy, CC BY 4.0"},
        {"id": SECTION_REF, "kind": "web", "authors": authors, "year": book["year"],
         "title": f"University physics: Volume 2, section {number(section_id)}, {sentence_case(sec['title'])}",
         "publisher": book["publisher"], "url": sec["url"],
         "label": "open", "licence": book["licence"], "credit": "LibreTexts copy, CC BY 4.0"},
    ]


def figure(fig_id: str, section_id: str, file: str, caption: str, fig_number: str, changes: str = "enlarged") -> dict:
    """A reused book figure with its credit line (CC BY)."""
    return {"id": fig_id, "kind": f"image:up2/figures/{section_id}/{file}", "caption": caption,
            "credit": f"Figure {fig_number} ({changes}): {CREDIT}"}


def claim(cid: str, text: str) -> dict:
    return {"id": cid, "text": text, "sources": [SECTION_REF], "status": "suggested"}


def lesson(section_id: str, title: str, outcomes: list[str], slides: list[dict], claims: list[dict],
           diagrams: list[dict], figures: list[dict] | None = None) -> dict:
    """The full spec for a section deck, as for Volume 1, with this book's course line and references."""
    return finish({
        "schema_version": 1, "spec_version": 1, "course": course(), "week": int(section_id.split(".")[0]),
        "tag": f"Section {number(section_id)}", "title": title, "minutes": 0, "outcomes": outcomes,
        "sections": [{"id": "intro", "title": "Title and outcomes", "minutes": 0},
                     {"id": "concepts", "title": "Concepts", "minutes": 0},
                     {"id": "example", "title": "Worked examples and practice", "minutes": 0},
                     {"id": "close", "title": "Summary and references", "minutes": 0}],
        "slides": slides, "claims": claims, "diagrams": diagrams + (figures or []),
        "references": references(section_id),
    })
