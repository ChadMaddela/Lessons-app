"""Re-check the saved Word files: every keyed answer must match a fresh solve, and its letter must point to it.

This reads what was actually written to disk (not the objects used to write it), so a writer bug cannot hide.
"""

from __future__ import annotations

import re
from pathlib import Path

from docx import Document

from engine.particle import sig
from engine.problems import REGISTRY

ITEM_RE = re.compile(r"^(\d+)\. \((\d+) points\)")
PART_RE = re.compile(r"^\(([a-z])\) ")
CHOICE_RE = re.compile(r"^([A-Z])\. (.+)$")


def read_exam(path: Path) -> dict[tuple[int, str], dict[str, str]]:
    """(item, part) -> {letter: choice text}. Parts without choices map to {}."""
    found: dict[tuple[int, str], dict[str, str]] = {}
    item, part = None, None
    for p in Document(str(path)).paragraphs:
        text = p.text.strip()
        if m := ITEM_RE.match(text):
            item, part = int(m.group(1)), None
        elif (m := PART_RE.match(text)) and item is not None:
            part = m.group(1)
            found[(item, part)] = {}
        elif item is not None and part is not None and text.startswith("A. "):
            for chunk in p.text.split("\t"):
                if m := CHOICE_RE.match(chunk.strip()):
                    found[(item, part)][m.group(1)] = m.group(2).strip()
    return found


def read_key(path: Path) -> dict[tuple[int, str], tuple[str, str]]:
    """(item, part) -> (letter, value text), from the key's answers table."""
    doc = Document(str(path))
    table = next(t for t in doc.tables if [c.text for c in t.rows[0].cells] == ["Item", "Part", "Answer", "Value"])
    return {(int(r.cells[0].text), r.cells[1].text): (r.cells[2].text, r.cells[3].text) for r in table.rows[1:]}


def expected_text(template: str, params: dict, target: str) -> str:
    t = REGISTRY[template]
    value = t.solve(params)[target]  # a fresh solve from the stored parameters
    unit = next(x.unit for x in t.targets if x.key == target)
    return f"{sig(value)} {unit}".strip()


def verify_set(record: list[dict], exam_path: Path, key_path: Path, fmt: str) -> list[str]:
    """Problems found; an empty list means the key is right. Messages hold item numbers and values only."""
    exam, key = read_exam(exam_path), read_key(key_path)
    problems = []
    expected_parts = {(it["number"], pt["letter"]) for it in record for pt in it["parts"]}
    if set(key) != expected_parts:
        problems.append("the key's answer table does not list exactly the exam's parts")
    if set(exam) != expected_parts:
        problems.append("the exam does not show exactly the expected parts")
    for it in record:
        for pt in it["parts"]:
            where = f"item {it['number']}({pt['letter']})"
            want = expected_text(it["template"], it["params"], pt["target"])
            letter, value = key.get((it["number"], pt["letter"]), ("", ""))
            if value != want:
                problems.append(f"{where}: key value {value!r}, fresh solve gives {want!r}")
            if fmt != "mc":
                continue
            choices = exam.get((it["number"], pt["letter"]), {})
            if sorted(choices) != ["A", "B", "C", "D"]:
                problems.append(f"{where}: expected choices A to D, found {sorted(choices)}")
            if choices.get(letter) != want:
                problems.append(f"{where}: key letter {letter!r} points to {choices.get(letter)!r}, not {want!r}")
            if list(choices.values()).count(want) != 1:
                problems.append(f"{where}: the correct value appears {list(choices.values()).count(want)} times")
    return problems
