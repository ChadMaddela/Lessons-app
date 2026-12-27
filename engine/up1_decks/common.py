"""Shared parts of the University Physics Vol. 1 section decks (LibreTexts copy, CC BY 4.0).

Each section module builds a lesson spec in code. Text is written in our own words; figures are reused from the
LibreTexts copy with a credit line; every number on a slide is computed here, never typed in by hand.
"""

from __future__ import annotations

import json
import math
import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

from engine import up1

DATA = Path(__file__).resolve().parents[2] / "assets" / "up1" / "data"

CREDIT = "Ling, Sanny & Moebs, University Physics Vol. 1, OpenStax, via LibreTexts, CC BY 4.0"
BOOK_REF = "up1"
SECTION_REF = "up1_section"


def data(chapter: int) -> dict:
    """Book values (moduli, strengths, conversions) for a chapter, stored with their source in assets/up1/data."""
    return json.loads((DATA / f"ch{chapter:02d}.json").read_text(encoding="utf-8"))


def sf(v: float, digits: int = 3) -> str:
    """Plain decimal with `digits` significant figures, rounded half up: 1927.3 -> "1930", 0.3769 -> "0.377"."""
    if v == 0:
        return "0"
    exp = math.floor(math.log10(abs(v)))
    step = Decimal(1).scaleb(exp - digits + 1)
    # 12 significant figures first, so float noise (17.55 stored as 17.549999...) does not decide the rounding
    r = Decimal(f"{v:.12g}").quantize(step, rounding=ROUND_HALF_UP)
    exp = r.adjusted()  # rounding may carry into the next power (9.998 -> 10.0), which needs one decimal fewer
    return f"{r:.{max(0, digits - 1 - exp)}f}"


def sci(v: float, digits: int = 3) -> str:
    """LaTeX scientific notation with `digits` significant figures, e.g. 1.80 \\times 10^{8}."""
    v = float(f"{v:.12g}")  # float noise (0.99999999... x 10^-4) must not lower the exponent
    exp = math.floor(math.log10(abs(v)))
    mant = sf(float(f"{v / 10 ** exp:.12g}"), digits)
    if mant.startswith("10"):  # rounding carried into the next power, e.g. 9.996 -> 1.00 x 10^(exp+1)
        exp, mant = exp + 1, "1" + ("." + "0" * (digits - 1) if digits > 1 else "")
    return mant if exp == 0 else f"{mant} \\times 10^{{{exp}}}"


def gnum(v: float) -> str:
    """Shortest plain form of a book value: 0.5 -> "0.5", 1.0 -> "1", -0.75 -> "-0.75"."""
    return f"{v:g}"


def minus(text: str) -> str:
    """Typeset minus signs for slide text and drawing labels (not for LaTeX)."""
    return text.replace("-", "\u2212")


def p10(v: float) -> str:
    """The order of magnitude of v as LaTeX: the power of ten nearest on a log scale, 800 -> "10^{3}"."""
    return f"10^{{{round(math.log10(abs(v)))}}}"


def number(section_id: str) -> str:
    """The section number as the LibreTexts copy shows it: "12.02" -> "12.2"."""
    chap, sec = section_id.split(".")
    return f"{int(chap)}.{int(sec)}"


def course() -> dict:
    return {"code": "Physics", "title": "University Physics Volume 1", "term": "", "instructor": "Engr. Chad"}


PROPER_NOUNS = {"Newton", "Earth", "Kepler", "Einstein", "Moon", "Sun", "Hooke", "Pascal", "Archimedes",
                "Bernoulli", "Poiseuille", "Coulomb", "Doppler", "Carnot", "Fermi", "SI", "Gauss", "Ohm",
                "Kirchhoff", "Hall", "Biot-Savart", "Ampère", "Faraday", "Lenz", "Maxwell"}


def sentence_case(title: str) -> str:
    """APA sentence case: lower case except proper nouns and acronyms, e.g. "Newton's Law" -> "Newton's law"."""
    def one(word: str) -> str:
        stem = re.split(r"[’']", word)[0]
        keep = stem in PROPER_NOUNS or (len(stem.strip("(),")) > 1 and stem.isupper())  # names and acronyms (RC)
        return word if keep else word.lower()
    return " ".join(one(w) for w in title.split(" "))


def references(section_id: str) -> list[dict]:
    """The book and the section page, both from the local list. Written by code from the catalog."""
    book, sec = up1.book(), up1.by_id(section_id)
    authors = [{"family": a.split(",")[0].strip(), "given": a.split(",", 1)[1].strip()} for a in book["authors"]]
    return [
        {"id": BOOK_REF, "kind": "book", "authors": authors, "year": book["year"],
         "title": "University physics: Volume 1", "publisher": "OpenStax (via LibreTexts)", "url": book["book_url"],
         "label": "open", "licence": book["licence"], "credit": "LibreTexts copy, CC BY 4.0"},
        {"id": SECTION_REF, "kind": "web", "authors": authors, "year": book["year"],
         "title": f"University physics: Volume 1, section {number(section_id)}, {sentence_case(sec['title'])}",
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


_SUP = str.maketrans("0123456789-+n", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿ")
_SUB = str.maketrans("0123456789xyzk", "₀₁₂₃₄₅₆₇₈₉ₓᵧzₖ")
_WORDS = {"\\times": "×", "\\cdot": "·", "\\pm": "±", "\\varphi": "φ", "\\phi": "φ", "\\theta": "θ",
          "\\zeta": "ζ", "\\alpha": "α", "\\beta": "β", "\\Delta": "Δ", "\\tau": "τ", "\\sum": "Σ",
          "\\omega": "ω", "\\rho": "ρ", "\\mu": "µ", "\\pi": "π", "\\lambda": "λ", "\\sigma": "σ",
          "\\infty": "∞", "\\approx": "≈", "\\neq": "≠", "\\leq": "≤", "\\geq": "≥", "\\to": "→",
          "\\Rightarrow": "⇒", "\\int": "∫", "\\,": " ", "\\;": " ", "\\quad": " ", "\\qquad": " ",
          "\\left": "", "\\right": "", "\\ ": " ", "\\max": "max", "\\min": "min", "\\sin": "sin",
          "\\cos": "cos", "\\tan": "tan", "\\ln": "ln", "\\log": "log", "\\ldots": "…", "\\%": "%"}


def plain(text: str) -> str:
    """Speaker notes are plain text in PowerPoint: turn the small LaTeX we write inside $...$ into Unicode."""
    def conv(m: re.Match) -> str:
        t = m[1]
        t = re.sub(r"\^\\circ", "°", t)
        t = re.sub(r"\\(?:mathrm|text|mathbf)\{([^{}]*)\}", r"\1", t)
        t = re.sub(r"\\(?:vec|overrightarrow)\{([^{}]*)\}", r"\1", t)
        t = re.sub(r"\\hat\{([^{}]*)\}", lambda k: k[1] + "\u0302", t)
        t = re.sub(r"\\bar\{([^{}]*)\}", lambda k: k[1] + "\u0304", t)
        t = re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", r"(\1)/(\2)", t)
        t = re.sub(r"\\tfrac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", t)
        t = re.sub(r"\\sqrt\{([^{}]*)\}", r"√(\1)", t)
        for k in sorted(_WORDS, key=len, reverse=True):
            t = t.replace(k, _WORDS[k])
        t = re.sub(r"\^\{([-+0-9n]+)\}", lambda k: k[1].translate(_SUP), t)
        t = re.sub(r"\^([-+0-9n])", lambda k: k[1].translate(_SUP), t)
        t = re.sub(r"_\{([0-9xyzk]+)\}", lambda k: k[1].translate(_SUB), t)
        t = re.sub(r"_([0-9xyzk])", lambda k: k[1].translate(_SUB), t)
        t = re.sub(r"\(([A-Za-z0-9.]+)\)/\(([A-Za-z0-9.]+)\)", r"\1/\2", t)
        return t.replace("{", "").replace("}", "")
    text = re.sub(r"\$([^$]*)\$", conv, text)
    return re.sub(r"\\times 10\^\{(-?\d+)\}", lambda k: "×10" + k[1].translate(_SUP), text)


def slide(sid: str, section: str, title: str, minutes: int, notes: tuple[str, str, str], body: list | None = None,
          diagram: str | None = None, layout: str | None = None) -> dict:
    """One slide. notes = (discuss, ask, simply). Layout: content_diagram when a diagram is given, else content."""
    s = {"id": sid, "section": section, "title": title, "minutes": minutes,
         "layout": layout or ("content_diagram" if diagram else "content"),
         "notes": f"• Discuss: {notes[0]}\n• Ask: {notes[1]}\n• Simply: {notes[2]}"}
    if body is not None:
        s["body"] = body
    if diagram:
        s["diagram"] = diagram
    return s


def T(text: str, claim_id: str | None = None, level: int = 0) -> dict:
    """A body bullet."""
    item: dict = {"text": text}
    if claim_id:
        item["claim"] = claim_id
    if level:
        item["level"] = level
    return item


def EQ(latex: str, answer: bool = False) -> dict:
    """A display equation; answer=True boxes it."""
    return {"eq": latex, "answer": True} if answer else {"eq": latex}


def lesson(section_id: str, title: str, outcomes: list[str], slides: list[dict], claims: list[dict],
           diagrams: list[dict], figures: list[dict] | None = None) -> dict:
    """The full spec for a section deck: the standard four sections, references from the catalog, minutes summed."""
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


def finish(spec: dict) -> dict:
    """Section minutes from the slides, class length from the sections (so the totals always agree)."""
    for s in spec["sections"]:
        s["minutes"] = sum(sl["minutes"] for sl in spec["slides"] if sl["section"] == s["id"])
    spec["minutes"] = sum(s["minutes"] for s in spec["sections"])
    for sl in spec["slides"]:
        sl["notes"] = plain(sl["notes"])
    return spec
