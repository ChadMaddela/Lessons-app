"""Word files for an exam set and its separate answer key (python-docx)."""

from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.shared import Inches, Pt, RGBColor

from engine import design as d
from engine.exams.sets import ExamSpec, SetItem
from engine.problems import REGISTRY

BODY_FONT = "Segoe UI"
CHOICE_TAB_IN = [0.3, 1.95, 3.6, 5.25]  # four choices across the page
FIGURE_WIDTH_IN = 3.2
TOS_WIDTHS_IN = [1.5, 1.8, 0.8, 0.5, 0.6, 0.6, 0.5, 0.6]
ANSWER_WIDTHS_IN = [0.7, 0.7, 0.9, 1.5]
SUBSCRIPT = re.compile(r"(?<![A-Za-z])([A-Za-zμ])_([A-Za-z0-9]+)")  # T_AB -> T with subscript AB
CARDINAL = RGBColor.from_string(d.CARDINAL)


def _base_document() -> Document:
    doc = Document()
    for s in doc.sections:
        s.left_margin = s.right_margin = Inches(0.8)
        s.top_margin = s.bottom_margin = Inches(0.7)
    normal = doc.styles["Normal"]
    normal.font.name = BODY_FONT
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(4)
    return doc


def _runs(p, text: str):
    """Add text to a paragraph, turning T_AB-style symbols into real subscripts. Returns the runs."""
    runs, pos = [], 0
    for m in SUBSCRIPT.finditer(text):
        runs.append(p.add_run(text[pos:m.start()] + m.group(1)))
        sub = p.add_run(m.group(2))
        sub.font.subscript = True
        runs.append(sub)
        pos = m.end()
    runs.append(p.add_run(text[pos:]))
    return runs


def _para(doc, text: str = "", bold: bool = False, size: float | None = None, keep: bool = False, color=None,
          italic: bool = False):
    p = doc.add_paragraph()
    for run in _runs(p, text) if text else []:
        run.bold, run.italic = bold, italic
        if size:
            run.font.size = Pt(size)
        if color is not None:
            run.font.color.rgb = color
    p.paragraph_format.keep_with_next = keep
    return p


def _widths(table, inches: list[float]) -> None:
    table.autofit = False
    for row in table.rows:
        for cell, w in zip(row.cells, inches):
            cell.width = Inches(w)


def _header(doc, spec: ExamSpec, label: str, key: bool) -> None:
    _para(doc, spec.course, bold=True, size=14, keep=True)
    title = f"{spec.title}, Set {label}" + (" (ANSWER KEY)" if key else "")
    _para(doc, title, bold=True, size=13, keep=True, color=CARDINAL if key else None)
    _para(doc, " · ".join(x for x in (spec.term, spec.instructor) if x.strip()), keep=True)


def _figure(doc, item: SetItem, work: Path) -> None:
    png = REGISTRY[item.template].diagram(item.problem.params, work / f"{item.template}-{item.seed}")
    p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(png), width=Inches(FIGURE_WIDTH_IN))


def write_exam(spec: ExamSpec, label: str, items: list[SetItem], path: Path, work: Path) -> Path:
    doc = _base_document()
    _header(doc, spec, label, key=False)
    _para(doc, "Name: ______________________________   Section: __________   Date: __________   Score: ______")
    total = sum(x.points for x in items)
    if spec.fmt == "mc":
        rule = "For each part, write the letter of the correct answer on the line. Use the given values."
    else:
        rule = "Show your free-body diagram and all equations. Box each final answer with its unit."
    _para(doc, f"Instructions: {rule} Total: {total} points.")
    for item in items:
        _para(doc, f"{item.number}. ({item.points} points)  {item.problem.text}", keep=True)
        _figure(doc, item, work)
        for k, part in enumerate(item.parts):
            last = k == len(item.parts) - 1
            q = _para(doc, f"({part.letter}) {part.question}" + ("   ______" if spec.fmt == "mc" else ""),
                      keep=not last or bool(part.choices))
            q.paragraph_format.left_indent = Inches(0.3)
            if part.choices:
                p = doc.add_paragraph()
                p.paragraph_format.keep_with_next = not last
                for x in CHOICE_TAB_IN[1:]:
                    p.paragraph_format.tab_stops.add_tab_stop(Inches(x), WD_TAB_ALIGNMENT.LEFT)
                p.paragraph_format.left_indent = Inches(CHOICE_TAB_IN[0])
                p.add_run("\t".join(f"{chr(65 + i)}. {c.text}" for i, c in enumerate(part.choices)))
            else:
                for _ in range(4):
                    _para(doc, "")
        _para(doc, "")
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(path))
    return path


def write_key(spec: ExamSpec, label: str, items: list[SetItem], tos: list[dict], path: Path) -> Path:
    doc = _base_document()
    _header(doc, spec, label, key=True)
    _para(doc, "Keep this file separate from the exam. Every value below was computed and checked in code.")

    _para(doc, "Table of specifications", bold=True, size=12, keep=True)
    cols = ["Topic", "Problem type", "Difficulty", "Items", "Points each", "Points", "%", f"Set {label} items"]
    table = doc.add_table(rows=1, cols=len(cols))
    table.style = "Table Grid"
    for cell, text in zip(table.rows[0].cells, cols):
        cell.text = text
        cell.paragraphs[0].runs[0].bold = True
    for r in tos:
        cells = table.add_row().cells
        values = [r["topic"], r["template"], r["difficulty"], r["items"], r["points_each"], r["points"],
                  r["percent"], ", ".join(map(str, r["numbers"][label]))]
        for cell, v in zip(cells, values):
            cell.text = str(v)
    _widths(table, TOS_WIDTHS_IN)
    _para(doc, "")

    _para(doc, "Answers", bold=True, size=12, keep=True)
    answers = doc.add_table(rows=1, cols=4)
    answers.style = "Table Grid"
    for cell, text in zip(answers.rows[0].cells, ["Item", "Part", "Answer", "Value"]):
        cell.text = text
        cell.paragraphs[0].runs[0].bold = True
    for item in items:
        for part in item.parts:
            cells = answers.add_row().cells
            cells[0].text, cells[1].text = str(item.number), part.letter
            cells[2].text = part.correct_letter or "-"
            cells[3].text = item.problem.show(part.target)
    _widths(answers, ANSWER_WIDTHS_IN)
    _para(doc, "")

    _para(doc, "Worked solutions", bold=True, size=12, keep=True)
    for item in items:
        t = REGISTRY[item.template]
        given = ", ".join(f"{prm.label} = {item.problem.params[prm.name]:g} {prm.unit}".replace(" °", "°")
                          for prm in t.params)
        _para(doc, f"Item {item.number} ({item.points} points): {t.title}", bold=True, keep=True)
        _para(doc, f"Given: {given}", keep=True)
        for part, stage in zip(item.parts, item.problem.stages):
            _para(doc, f"({part.letter}) {part.question}", keep=True)
            for line in stage.work:
                p = _para(doc, line)
                p.paragraph_format.left_indent = Inches(0.3)
            if part.choices:
                wrong = "; ".join(f"{chr(65 + i)}: {c.why}" for i, c in enumerate(part.choices) if not c.correct)
                p = _para(doc, f"Answer {part.correct_letter}. Wrong choices come from: {wrong}.", italic=True)
                p.paragraph_format.left_indent = Inches(0.3)
        for line in item.problem.check:
            _para(doc, line)
        _para(doc, "")
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(path))
    return path
