"""Word files for a lesson quiz and its separate key, and a reader that checks the key against the saved files.

Items come ready-made from core.quizzes.render_items: every choice text and every correct letter was fixed in code
before anything is written, so the writer only lays them out and the checker can compare file against record.
"""

from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.shared import Inches

from engine.exams.docx_writer import CARDINAL, FIGURE_WIDTH_IN, _base_document, _para, _widths
from engine.problems import REGISTRY

LETTERS = "ABCD"
LEVEL_NAMES = {"easy": "Easy", "average": "Average", "difficult": "Difficult"}
_ITEM = re.compile(r"^(\d+)\. \(")
_PART = re.compile(r"^\(([a-z])\) ")
_CHOICE = re.compile(r"^([A-D])\. (.*)$")


def _header(doc, head: dict, key: bool) -> None:
    _para(doc, head["course"], bold=True, size=14, keep=True)
    title = f"Quiz: Week {head['week']}, {head['title']}" + (" (ANSWER KEY)" if key else "")
    _para(doc, title, bold=True, size=13, keep=True, color=CARDINAL if key else None)
    _para(doc, " · ".join(x for x in (head.get("term", ""), head.get("instructor", "")) if x.strip()), keep=True)


def _choices(doc, choices: list[str], last: bool) -> None:
    for i, c in enumerate(choices):
        p = _para(doc, f"{LETTERS[i]}. {c}", keep=not (last and i == len(choices) - 1))
        p.paragraph_format.left_indent = Inches(0.4)
        p.paragraph_format.space_after = 0


def write_quiz(head: dict, items: list[dict], path: Path, work: Path) -> Path:
    doc = _base_document()
    _header(doc, head, key=False)
    _para(doc, "Name: ______________________________   Section: __________   Date: __________   Score: ______")
    total = sum(x["points"] for x in items)
    _para(doc, f"Instructions: Write the letter of the best answer on the line. Time: {head['minutes']} minutes. "
               f"Total: {total:g} points.")
    for item in items:
        pts = f"{item['points']:g} point{'' if item['points'] == 1 else 's'}"
        if item["kind"] == "conceptual":
            _para(doc, f"{item['number']}. ({pts})  {item['stem']}   ______", keep=True)
            _choices(doc, item["choices"], last=True)
        else:
            _para(doc, f"{item['number']}. ({pts})  {item['text']}", keep=True)
            png = REGISTRY[item["template"]].diagram(item["params"], work / f"{item['template']}-{item['seed']}")
            p = doc.add_paragraph()
            p.paragraph_format.keep_with_next = True
            p.add_run().add_picture(str(png), width=Inches(FIGURE_WIDTH_IN))
            for k, part in enumerate(item["parts"]):
                q = _para(doc, f"({part['letter']}) {part['question']}   ______", keep=True)
                q.paragraph_format.left_indent = Inches(0.2)
                _choices(doc, part["choices"], last=k == len(item["parts"]) - 1)
        _para(doc, "")
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(path))
    return path


def tos_rows(items: list[dict]) -> list[dict]:
    rows = []
    for level in LEVEL_NAMES:
        mine = [x for x in items if x["level"] == level]
        if mine:
            rows.append({"level": LEVEL_NAMES[level], "items": len(mine), "points": sum(x["points"] for x in mine),
                         "numbers": ", ".join(str(x["number"]) for x in mine),
                         "kinds": ", ".join(sorted({"conceptual" if x["kind"] == "conceptual" else
                                                    REGISTRY[x["template"]].title for x in mine}))})
    return rows


def write_key(head: dict, items: list[dict], path: Path) -> Path:
    doc = _base_document()
    _header(doc, head, key=True)
    _para(doc, "Keep this file separate from the quiz. Conceptual keys were confirmed by the teacher; problem answers "
               "were computed and checked in code.")
    _para(doc, "Table of specifications", bold=True, size=12, keep=True)
    total_items = len(items)
    total_points = sum(x["points"] for x in items) or 1
    table = doc.add_table(rows=1, cols=6)
    table.style = "Table Grid"
    for cell, text in zip(table.rows[0].cells, ["Topic", "Difficulty", "Item type", "Items", "Points", "Item numbers"]):
        cell.text = text
        cell.paragraphs[0].runs[0].bold = True
    for r in tos_rows(items):
        cells = table.add_row().cells
        for cell, v in zip(cells, [head["title"], r["level"], r["kinds"], r["items"], f"{r['points']:g}",
                                   r["numbers"]]):
            cell.text = str(v)
    cells = table.add_row().cells
    for cell, v in zip(cells, ["Total", "", "", total_items, f"{total_points:g}", ""]):
        cell.text = str(v)
    _widths(table, [1.7, 0.9, 1.6, 0.6, 0.6, 1.5])
    _para(doc, "")
    _para(doc, "Answers", bold=True, size=12, keep=True)
    answers = doc.add_table(rows=1, cols=4)
    answers.style = "Table Grid"
    for cell, text in zip(answers.rows[0].cells, ["Item", "Part", "Answer", "Choice"]):
        cell.text = text
        cell.paragraphs[0].runs[0].bold = True
    for item in items:
        parts = [{"letter": "", **item}] if item["kind"] == "conceptual" else item["parts"]
        for part in parts:
            cells = answers.add_row().cells
            cells[0].text, cells[1].text = str(item["number"]), part["letter"] or "-"
            cells[2].text = LETTERS[part["answer"]]
            cells[3].text = part["choices"][part["answer"]]
    _widths(answers, [0.6, 0.6, 0.8, 4.8])
    worked = [x for x in items if x["kind"] == "problem"]
    if worked:
        _para(doc, "")
        _para(doc, "Worked solutions", bold=True, size=12, keep=True)
        for item in worked:
            _para(doc, f"Item {item['number']}: {REGISTRY[item['template']].title}", bold=True, keep=True)
            for part in item["parts"]:
                _para(doc, f"({part['letter']}) {part['question']}", keep=True)
                for line in part["work"]:
                    p = _para(doc, line)
                    p.paragraph_format.left_indent = Inches(0.3)
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(path))
    return path


def read_quiz(path: Path) -> dict[tuple[int, str], list[str]]:
    """(item number, part letter or "") -> the choice texts printed under it, from the saved quiz file."""
    out: dict[tuple[int, str], list[str]] = {}
    item, part = None, ""
    for p in Document(str(path)).paragraphs:
        text = p.text.strip()
        if m := _ITEM.match(text):
            item, part = int(m.group(1)), ""
            out.setdefault((item, part), [])
        elif item is not None and (m := _PART.match(text)):
            part = m.group(1)
            out[(item, part)] = []
        elif item is not None and (m := _CHOICE.match(text)):
            out.setdefault((item, part), []).append(m.group(2))
    return {k: v for k, v in out.items() if v}


def read_key(path: Path) -> dict[tuple[int, str], tuple[str, str]]:
    """(item, part) -> (letter, choice text) from the key's answers table."""
    tables = Document(str(path)).tables
    out = {}
    for row in tables[1].rows[1:]:
        c = [cell.text.strip() for cell in row.cells]
        out[(int(c[0]), "" if c[1] == "-" else c[1])] = (c[2], c[3])
    return out


def verify(items: list[dict], quiz_path: Path, key_path: Path) -> list[str]:
    """Problems found by reading both saved files back: empty means every key letter points at the right choice."""
    printed, keyed = read_quiz(quiz_path), read_key(key_path)
    problems = []
    for item in items:
        parts = [{"letter": "", **item}] if item["kind"] == "conceptual" else item["parts"]
        for part in parts:
            where = (item["number"], part["letter"])
            right = part["choices"][part["answer"]]
            choices = printed.get(where)
            if not choices or len(choices) != 4:
                problems.append(f"item {where[0]}{where[1]}: choices not found in the quiz file")
                continue
            if where not in keyed:
                problems.append(f"item {where[0]}{where[1]}: missing from the key")
                continue
            letter, text = keyed[where]
            if letter not in LETTERS or choices[LETTERS.index(letter)] != right or text != right:
                problems.append(f"item {where[0]}{where[1]}: key does not point at the right choice")
    return problems
