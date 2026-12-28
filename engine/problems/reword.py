"""Check an AI rewording of a problem's scenario. Code decides; the model only proposes.

A rewording is accepted only if every quantity (number and unit), every point or member label (A, B, AB) and every
physical given (smooth, rough, pin, roller, uniform, left, up...) is exactly the same set as in the original text,
and nothing is added. Otherwise the original text is used.
"""

from __future__ import annotations

import re
from collections import Counter

UNITS = r"(?:kN/m|N/m|kN·m|N·m|kN|N|mm|cm|km|m/s²|m/s\^2|m/s|m|kg|g|s|°|deg|degrees|rad|%|J|W|Pa|kPa|MPa)"
_QTY = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?)\s*(" + UNITS + r")?(?![\w/])")
_LABEL = re.compile(r"\b[A-H]{1,2}\b")
# words that change the physics if they change (each group is one given; any word in it counts as that given)
GIVENS = {
    "smooth": ("smooth", "frictionless"),
    "rough": ("rough",),
    "pin": ("pin", "pinned", "hinge", "hinged"),
    "roller": ("roller",),
    "fixed": ("fixed", "built-in", "cantilever"),
    "uniform": ("uniform", "uniformly", "evenly distributed", "distributed evenly"),
    "left": ("left",),
    "right": ("right",),
    "up": ("up", "upward", "upwards"),
    "down": ("down", "downward", "downwards"),
    "horizontal": ("horizontal", "horizontally"),
    "vertical": ("vertical", "vertically"),
    "clockwise": ("clockwise",),
    "counterclockwise": ("counterclockwise", "anticlockwise", "counter-clockwise"),
    "equilibrium": ("equilibrium", "at rest", "balanced"),
    "slip": ("slip", "slipping", "slide", "sliding"),
    "ignore weight": ("ignore the weight", "neglect the weight", "do not include the weight", "weightless",
                      "massless"),
}
_DEG = {"deg": "°", "degrees": "°"}


# unit words the model may write out, and the symbol each means (longer phrases first)
_UNIT_WORDS = [
    (r"(?:kilonewtons?|kN) per met(?:er|re)", "kN/m"), (r"(?:newtons?|N) per met(?:er|re)", "N/m"),
    (r"kilonewtons?", "kN"), (r"newtons?", "N"), (r"millimet(?:er|re)s?", "mm"), (r"centimet(?:er|re)s?", "cm"),
    (r"kilomet(?:er|re)s?", "km"), (r"met(?:er|re)s?", "m"), (r"kilograms?", "kg"), (r"seconds?", "s"),
]


def _unit_words(text: str) -> str:
    for words, unit in _UNIT_WORDS:
        text = re.sub(r"(?<=\d)\s*(?:" + words + r")\b", " " + unit, text, flags=re.I)
    return text


def quantities(text: str) -> Counter:
    """Every number with its unit, normalised: "30°" and "30 degrees" are the same; "5.50" equals "5.5"; "3 meters"
    equals "3 m"."""
    out: Counter = Counter()
    for num, unit in _QTY.findall(_unit_words(text)):
        out[(float(num), _DEG.get(unit or "", unit or ""))] += 1
    return out


def labels(text: str) -> set[str]:
    """Point and member labels (A, B, AB). "A" opening a sentence ("A 500 N weight...") is the article."""
    no_articles = re.sub(r"(^|[.!?]\s+)A(?=\s)", r"\1", text)
    return set(_LABEL.findall(no_articles))


def givens(text: str) -> set[str]:
    low = re.sub(r"\s+", " ", text.lower())
    low = re.sub(r"counter-?clockwise|anticlockwise", " ccw ", low)
    found = set()
    for name, words in GIVENS.items():
        probes = ("ccw",) if name == "counterclockwise" else words
        if any(re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", low) for w in probes):
            found.add(name)
    return found


def bindings(text: str) -> set[tuple[str, str]]:
    """Which label each quantity and given appears with, sentence by sentence: catches "AB at 65°, AC at 60°"
    turned into "AB at 60°, AC at 65°". Strict on purpose: a rewording that merges or splits sentences around
    labels is rejected, and the original text is used."""
    out = set()
    for sentence in re.split(r"(?<=[.!?])\s+", text.strip()):
        items = [f"{v:g}{u}" for v, u in quantities(sentence)] + sorted(givens(sentence))
        for label in labels(sentence) or {""}:
            out |= {(label, item) for item in items}
    return out


def check_reword(original: str, reworded: str) -> list[str]:
    """Reasons to reject the rewording; empty means it keeps every number, unit, label and given."""
    if not isinstance(reworded, str) or not reworded.strip():
        return ["The rewording is empty."]
    problems = []
    if not 0.5 <= len(reworded) / max(len(original), 1) <= 2.0:
        problems.append("The rewording is much shorter or longer than the original.")
    q0, q1 = quantities(original), quantities(reworded)
    if q0 != q1:
        lost = [f"{v:g}{(' ' + u) if u and u != '°' else u}" for v, u in (q0 - q1).elements()]
        added = [f"{v:g}{(' ' + u) if u and u != '°' else u}" for v, u in (q1 - q0).elements()]
        if lost:
            problems.append("Quantities lost or changed: " + ", ".join(lost) + ".")
        if added:
            problems.append("Quantities added: " + ", ".join(added) + ".")
    l0, l1 = labels(original), labels(reworded)
    if l0 != l1:
        problems.append("Labels changed: " + ", ".join(sorted(l0 ^ l1)) + ".")
    g0, g1 = givens(original), givens(reworded)
    if g0 - g1:
        problems.append("Givens lost: " + ", ".join(sorted(g0 - g1)) + ".")
    if g1 - g0:
        problems.append("Givens added: " + ", ".join(sorted(g1 - g0)) + ".")
    if not problems and bindings(original) != bindings(reworded):
        problems.append("A quantity or given now goes with a different label.")
    return problems
