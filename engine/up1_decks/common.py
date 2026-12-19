"""Shared parts of the University Physics Vol. 1 section decks (LibreTexts copy, CC BY 4.0).

Each section module builds a lesson spec in code. Text is written in our own words; figures are reused from the
LibreTexts copy with a credit line; every number on a slide is computed here, never typed in by hand.
"""

from __future__ import annotations

from engine import up1

CREDIT = "Ling, Sanny & Moebs, University Physics Vol. 1, OpenStax, via LibreTexts, CC BY 4.0"
BOOK_REF = "up1"
SECTION_REF = "up1_section"


def number(section_id: str) -> str:
    """The section number as the LibreTexts copy shows it: "12.02" -> "12.2"."""
    chap, sec = section_id.split(".")
    return f"{int(chap)}.{int(sec)}"


def course() -> dict:
    return {"code": "Physics", "title": "University Physics Volume 1", "term": "", "instructor": "Engr. Chad"}


def references(section_id: str) -> list[dict]:
    """The book and the section page, both from the local list. Written by code from the catalog."""
    book, sec = up1.book(), up1.by_id(section_id)
    authors = [{"family": a.split(",")[0].strip(), "given": a.split(",", 1)[1].strip()} for a in book["authors"]]
    return [
        {"id": BOOK_REF, "kind": "book", "authors": authors, "year": book["year"],
         "title": "University physics: Volume 1", "publisher": "OpenStax (via LibreTexts)", "url": book["book_url"],
         "label": "open", "licence": book["licence"], "credit": "LibreTexts copy, CC BY 4.0"},
        {"id": SECTION_REF, "kind": "web", "authors": authors, "year": book["year"],
         "title": f"University physics: Volume 1, section {number(section_id)}, {sec['title'].lower()}",
         "publisher": "OpenStax (via LibreTexts, CC BY 4.0)", "url": sec["url"],
         "label": "open", "licence": book["licence"], "credit": "LibreTexts copy, CC BY 4.0"},
    ]


def figure(fig_id: str, section_id: str, file: str, caption: str, number: str, changes: str = "enlarged") -> dict:
    """A reused book figure. The credit names the figure, what we changed, the authors and the licence (CC BY)."""
    return {"id": fig_id, "kind": f"image:up1/figures/{section_id}/{file}", "caption": caption,
            "credit": f"Figure {number} ({changes}): {CREDIT}"}


def drawing(fig_id: str, name: str, caption: str, **params) -> dict:
    """A diagram drawn in code (our own); params are values computed in code."""
    return {"id": fig_id, "kind": f"concept:{name}", "caption": caption, "params": params}


def claim(cid: str, text: str) -> dict:
    return {"id": cid, "text": text, "sources": [SECTION_REF], "status": "suggested"}


def finish(spec: dict) -> dict:
    """Section minutes from the slides, class length from the sections (so the totals always agree)."""
    for s in spec["sections"]:
        s["minutes"] = sum(sl["minutes"] for sl in spec["slides"] if sl["section"] == s["id"])
    spec["minutes"] = sum(s["minutes"] for s in spec["sections"])
    return spec
