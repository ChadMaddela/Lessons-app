"""Make fake 18-week Statics syllabi for building and testing the syllabus reader (PROMPT section 2 default).

Four layouts, each as .docx and (through Word, if installed) .pdf, plus one image-only PDF:
  obe_table   OBE learning-plan table: merged week cells, an exam row merged across columns, outcome lead-ins
  week_list   no table: "Week N: topic" paragraphs with bulleted subtopics
  two_tables  midterm and final tables, "Time Frame" and "Time Allotment" columns, repeated header rows
  tup_style   state-university OBE plan: letterhead/footer tables, LO codes defined earlier, numbered topics with
              bullets, two topics in one cell, overlapping week ranges (text is made up; only the layout is copied)
truth.json holds the rows each file should give. Usage: .venv\\Scripts\\python scripts\\make_fake_syllabi.py [out-dir]
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from docx import Document
from docx.shared import Pt

# (from, to, kind, topic, subtopics, outcomes, hours)
PLAN = [
    (1, 1, "lesson", "Introduction to Engineering Mechanics",
     ["Basic concepts: space, time, mass and force", "Units of measurement and the SI system",
      "Numerical accuracy and significant figures"],
     ["Explain what statics studies", "Convert quantities between unit systems"], 3),
    (2, 2, "lesson", "Force Vectors",
     ["Scalars and vectors", "Vector addition of forces by the parallelogram law",
      "Addition of a system of coplanar forces"],
     ["Add forces graphically and by components"], 3),
    (3, 3, "lesson", "Cartesian Vectors",
     ["Cartesian vector notation", "Position vectors", "Force vector directed along a line", "Dot product"],
     ["Write a force as a Cartesian vector", "Find the angle between two vectors"], 3),
    (4, 4, "lesson", "Equilibrium of a Particle in Two Dimensions",
     ["Condition for the equilibrium of a particle", "The free-body diagram", "Coplanar force systems"],
     ["Draw the free-body diagram of a particle", "Solve two-dimensional particle equilibrium"], 3),
    (5, 5, "lesson", "Equilibrium of a Particle in Three Dimensions",
     ["Three-dimensional force systems", "Cables and springs in space"],
     ["Solve three-dimensional particle equilibrium"], 3),
    (6, 7, "lesson", "Force System Resultants",
     ["Moment of a force: scalar formulation", "Cross product and the vector formulation",
      "Principle of moments", "Moment of a force about a specified axis", "Moment of a couple",
      "Simplification of a force and couple system"],
     ["Compute the moment of a force about a point and an axis", "Replace a force system by a simpler one"], 6),
    (8, 8, "lesson", "Reduction of a Simple Distributed Loading",
     ["Resultant of a distributed load", "Location of the resultant"],
     ["Replace a distributed load by its resultant"], 3),
    (9, 9, "exam", "Midterm Examination", [], [], 3),
    (10, 10, "lesson", "Equilibrium of a Rigid Body in Two Dimensions",
     ["Conditions for rigid-body equilibrium", "Support reactions", "Two- and three-force members"],
     ["Find support reactions of a rigid body in a plane"], 3),
    (11, 11, "lesson", "Equilibrium of a Rigid Body in Three Dimensions",
     ["Support reactions in three dimensions", "Equations of equilibrium in three dimensions"],
     ["Solve three-dimensional rigid-body equilibrium"], 3),
    (12, 13, "lesson", "Structural Analysis",
     ["Simple trusses", "The method of joints", "Zero-force members", "The method of sections",
      "Frames and machines"],
     ["Find member forces in trusses", "Analyse frames and machines"], 6),
    (14, 15, "lesson", "Friction",
     ["Characteristics of dry friction", "Problems involving dry friction", "Wedges",
      "Frictional forces on flat belts"],
     ["Solve equilibrium problems with dry friction"], 6),
    (16, 16, "lesson", "Center of Gravity and Centroid",
     ["Center of gravity of a body", "Centroids of areas", "Composite bodies"],
     ["Locate the centroid of a composite area"], 3),
    (17, 17, "lesson", "Moments of Inertia",
     ["Moment of inertia of an area", "Parallel-axis theorem", "Composite areas"],
     ["Compute the moment of inertia of a composite area"], 3),
    (18, 18, "exam", "Final Examination", [], [], 3),
]


def _weeks(a: int, b: int, style: str = "plain") -> str:
    if a == b:
        return {"plain": str(a), "word": f"Week {a}"}[style]
    return {"plain": f"{a}-{b}", "word": f"Weeks {a}–{b}"}[style]


def _row(a, b, kind, topic, subs, outs, hours) -> dict:
    return {"week_from": a, "week_to": b, "kind": kind, "topic": topic, "subtopics": subs, "outcomes": outs,
            "hours": float(hours) if hours is not None else None}


def _header(doc: Document, title: str) -> None:
    doc.styles["Normal"].font.name = "Arial"
    doc.styles["Normal"].font.size = Pt(10)
    doc.add_heading("Sample University of Science and Technology", 1)
    doc.add_paragraph("College of Engineering · Department of Civil Engineering")
    doc.add_heading(title, 2)
    doc.add_paragraph("Course title: Engineering Mechanics - Statics (3 units, 3 hours a week)")
    doc.add_paragraph("Course description: forces, moments and the equilibrium of particles and rigid bodies.")


def obe_table(out: Path) -> list[dict]:
    doc = Document()
    _header(doc, "Outcomes-Based Course Syllabus")
    doc.add_paragraph("Course Learning Plan")
    cols = ["Week", "Intended Learning Outcomes (ILO)", "Topics / Content", "Teaching-Learning Activities",
            "Assessment Tasks", "Hours"]
    t = doc.add_table(rows=1, cols=len(cols))
    t.style = "Table Grid"
    for c, h in zip(t.rows[0].cells, cols):
        c.text = h
    truth = []
    for n, (a, b, kind, topic, subs, outs, hours) in enumerate(PLAN, 1):
        if kind == "exam":
            cells = t.add_row().cells
            cells[0].text = _weeks(a, b)
            merged = cells[1].merge(cells[4])
            merged.text = topic.upper()
            cells[5].text = str(hours)
            truth.append(_row(a, b, kind, topic, [], [], hours))
            continue
        if (a, b) == (12, 13):  # two topics in one merged week cell, with one merged outcome cell
            first, second = t.add_row().cells, t.add_row().cells
            wk = first[0].merge(second[0])
            wk.text = _weeks(a, b)
            ilo = first[1].merge(second[1])
            _fill(ilo, ["At the end of the two weeks, students should be able to:", *outs], numbered=True)
            _fill(first[2], ["Trusses", "Simple trusses", "The method of joints", "Zero-force members",
                             "The method of sections"], prefix="12")
            _fill(second[2], ["Frames and Machines", "Free-body diagrams of frame members",
                              "Equilibrium of frames and machines"], prefix="13")
            hr = first[5].merge(second[5])
            hr.text = str(hours)
            for cells in (first, second):
                cells[3].text = "Lecture and worked problems"
                cells[4].text = "Problem set"
            truth.append(_row(a, b, kind, "Trusses", ["Simple trusses", "The method of joints",
                                                      "Zero-force members", "The method of sections"], outs, hours))
            truth.append(_row(a, b, kind, "Frames and Machines", ["Free-body diagrams of frame members",
                                                                  "Equilibrium of frames and machines"], [], None))
            continue
        cells = t.add_row().cells
        cells[0].text = _weeks(a, b)
        _fill(cells[1], ["At the end of the week, students should be able to:", *outs], numbered=True)
        heading = f"Chapter {n}: {topic}" if n % 2 else topic
        _fill(cells[2], [heading, *subs], prefix=str(n))
        cells[3].text = "Lecture, board work and seatwork"
        cells[4].text = "Quiz" if n % 3 else "Problem set"
        cells[5].text = str(hours)
        truth.append(_row(a, b, kind, topic, subs, outs, hours))
    path = out / "obe_table.docx"
    doc.save(path)
    return truth


def _fill(cell, lines: list[str], numbered: bool = False, prefix: str = "") -> None:
    cell.text = ""
    first = True
    for i, line in enumerate(lines):
        if numbered and not line.endswith(":"):
            line = f"{i}. {line}" if not lines[0].endswith(":") else f"{i}. {line}"
        elif prefix and i > 0:
            line = f"{prefix}.{i} {line}"
        if first:
            cell.paragraphs[0].text = line
            first = False
        else:
            cell.add_paragraph(line)


def week_list(out: Path) -> list[dict]:
    doc = Document()
    _header(doc, "Course Syllabus")
    doc.add_heading("Course Outline", 2)
    truth = []
    for a, b, kind, topic, subs, outs, hours in PLAN:
        doc.add_paragraph(f"{_weeks(a, b, 'word')}: {topic}")
        for s in subs:
            doc.add_paragraph(s, style="List Bullet")
        truth.append(_row(a, b, kind, topic, subs, [], None))
    doc.add_heading("Grading System", 2)
    doc.add_paragraph("Quizzes 30%, Problem sets 20%, Midterm 25%, Final 25%")
    path = out / "week_list.docx"
    doc.save(path)
    return truth


def two_tables(out: Path) -> list[dict]:
    doc = Document()
    _header(doc, "Course Syllabus")
    truth = []
    for period, part in (("Midterm period", [p for p in PLAN if p[0] <= 9]),
                         ("Final period", [p for p in PLAN if p[0] > 9])):
        doc.add_paragraph(period)
        t = doc.add_table(rows=1, cols=4)
        t.style = "Table Grid"
        for c, h in zip(t.rows[0].cells, ["Time Frame", "Topics", "Learning Outcomes", "Time Allotment"]):
            c.text = h
        for a, b, kind, topic, subs, outs, hours in part:
            cells = t.add_row().cells
            cells[0].text = _weeks(a, b, "word") if a % 2 else (f"Wk {a}" if a == b else f"Wk {a} – {b}")
            _fill(cells[1], [topic, *[f"• {s}" for s in subs]])
            _fill(cells[2], [f"• {o}" for o in outs] or [""])
            cells[3].text = f"{hours} hrs" if a % 2 else f"{hours} hours"
            truth.append(_row(a, b, kind, topic, subs, outs, hours))
    path = out / "two_tables.docx"
    doc.save(path)
    return truth


LO_TEXT = {
    1: "Describe forces and moments and the way they act on bodies.",
    2: "Apply the equations of equilibrium to particles and rigid bodies.",
    3: "Relate statics to structures and machines met in engineering practice.",
}
# (week cell, outcome cell, topic cell lines); None in the week cell = merged with the row above
TUP_ROWS = [
    ("1 - 2", "LO1", ["1. Introduction to Statics", "• Scalars, vectors and units",
                      "• Idealisations: the particle and the rigid body"]),
    ("2 - 3", "LO1-LO2", ["2. Force Systems", "• Concurrent, parallel and non-concurrent forces in a plane and in space",
                          "• Resolution of a force into components"]),
    (None, None, ["3. Moments", "• Moment of a force about a point", "• Varignon's theorem",
                  "4. Couples and Resultants", "• Moment of a couple", "• Resultant of a coplanar force system"]),
    ("5", "LO2", ["5.Equilibrium of Particles", "• Free-body diagrams",
                  "• Two and three forces acting on a particle in a plane"]),
    ("6", "", ["Preliminary Examination"]),
    ("7", "LO2-LO3", ["6. Trusses", "• Method of joints", "• Method of sections"]),
    ("8", "LO3", ["7. Frames and Machines", "• Members with more than two forces", "• Simple machines"]),
    ("9-11", "LO2, LO3", ["8. Friction", "• Dry friction and the angle of friction", "• Wedges and screws",
                          "• Belt friction"]),
    ("12", "", ["Midterm Examination"]),
    ("13-15", "LO3", ["9. Centroids", "• Centre of gravity of a flat plate", "• Centroids by integration",
                      "• Composite areas"]),
    ("16-17", "LO2-LO3", ["10. Area Moments of Inertia", "• Moment of inertia of an area",
                          "• Parallel-axis theorem", "• Radius of gyration"]),
    ("18", "", ["Final Examination"]),
]


def tup_style(out: Path) -> list[dict]:
    """A state-university OBE layout: letterhead and footer tables on every page, an outcome table early on,
    LO codes in the plan, numbered topics with bullets, two topics in one cell, and week ranges that overlap
    (1-2 then 2-3) and skip a week (4)."""
    doc = Document()
    doc.styles["Normal"].font.name = "Arial"
    doc.styles["Normal"].font.size = Pt(10)
    section = doc.sections[0]
    head = section.header.add_table(rows=2, cols=3, width=section.page_width - section.left_margin * 2)
    head.style = "Table Grid"
    for c, text in zip(head.rows[0].cells, ["SAMPLE STATE UNIVERSITY", "Index No.", "F-SYL-0.0"]):
        c.text = text
    for c, text in zip(head.rows[1].cells, ["College of Engineering", "Issue No.", "01"]):
        c.text = text
    foot = section.footer.add_table(rows=1, cols=4, width=section.page_width - section.left_margin * 2)
    foot.style = "Table Grid"
    for c, text in zip(foot.rows[0].cells, ["Course Title:\nMECH 1-S", "Date Effective:\n2026", "Revision: 02",
                                            "Page 1"]):
        c.text = text
    doc.add_heading("Course Syllabus in Statics of Rigid Bodies", 1)
    doc.add_paragraph("Class schedule: 3 hours a week")
    lo = doc.add_table(rows=1, cols=1)
    lo.style = "Table Grid"
    lo.rows[0].cells[0].text = "Course Learning Outcomes"
    for n, text in LO_TEXT.items():
        lo.add_row().cells[0].text = f"LO{n}: {text}"
    doc.add_page_break()
    doc.add_paragraph("Learning Plan")
    cols = ["Week\nNos.", "Learning\nOutcomes", "Content/ Topics", "Methodologies\n& Strategies", "Assessment\nTools"]
    t = doc.add_table(rows=1, cols=len(cols))
    t.style = "Table Grid"
    for c, h in zip(t.rows[0].cells, cols):
        c.text = h
    prev = None
    for week, outcome, topic in TUP_ROWS:
        cells = t.add_row().cells
        if week is None:
            cells[0].merge(prev[0])
            cells[1].merge(prev[1])
        else:
            cells[0].text, cells[1].text = week, outcome
        _fill(cells[2], topic)
        if len(topic) > 1:
            _fill(cells[3], ["• Lecture", "• Board work"])
            _fill(cells[4], ["• Recitation", "• Quiz"])
        prev = cells
    doc.save(out / "tup_style.docx")
    return _tup_truth()


def _tup_truth() -> list[dict]:
    def outs(cell: str) -> list[str]:
        nums = {"LO1": [1], "LO1-LO2": [1, 2], "LO2": [2], "LO2-LO3": [2, 3], "LO3": [3], "LO2, LO3": [2, 3]}[cell]
        return [f"LO{n}: {LO_TEXT[n]}" for n in nums]

    def lesson(a, b, topic, subs, cell):
        return _row(a, b, "lesson", topic, subs, outs(cell) if cell else [], None)

    def exam(w, topic):
        return _row(w, w, "exam", topic, [], [], None)

    return [
        lesson(1, 2, "Introduction to Statics", ["Scalars, vectors and units",
                                                 "Idealisations: the particle and the rigid body"], "LO1"),
        lesson(2, 3, "Force Systems", ["Concurrent, parallel and non-concurrent forces in a plane and in space",
                                       "Resolution of a force into components"], "LO1-LO2"),
        lesson(2, 3, "Moments", ["Moment of a force about a point", "Varignon's theorem"], None),
        lesson(2, 3, "Couples and Resultants", ["Moment of a couple", "Resultant of a coplanar force system"], None),
        lesson(5, 5, "Equilibrium of Particles", ["Free-body diagrams",
                                                  "Two and three forces acting on a particle in a plane"], "LO2"),
        exam(6, "Preliminary Examination"),
        lesson(7, 7, "Trusses", ["Method of joints", "Method of sections"], "LO2-LO3"),
        lesson(8, 8, "Frames and Machines", ["Members with more than two forces", "Simple machines"], "LO3"),
        lesson(9, 11, "Friction", ["Dry friction and the angle of friction", "Wedges and screws", "Belt friction"],
               "LO2, LO3"),
        exam(12, "Midterm Examination"),
        lesson(13, 15, "Centroids", ["Centre of gravity of a flat plate", "Centroids by integration",
                                     "Composite areas"], "LO3"),
        lesson(16, 17, "Area Moments of Inertia", ["Moment of inertia of an area", "Parallel-axis theorem",
                                                   "Radius of gyration"], "LO2-LO3"),
        exam(18, "Final Examination"),
    ]


def to_pdf(paths: list[Path]) -> list[Path]:
    try:
        import pythoncom
        import win32com.client
    except ImportError:
        return []
    pythoncom.CoInitialize()
    word = win32com.client.DispatchEx("Word.Application")
    word.Visible, word.DisplayAlerts = False, 0
    made = []
    try:
        for p in paths:
            doc = word.Documents.Open(str(p.resolve()), ReadOnly=True)
            pdf = p.with_suffix(".pdf")
            doc.ExportAsFixedFormat(str(pdf.resolve()), 17)
            doc.Close(False)
            made.append(pdf)
    finally:
        word.Quit()
    return made


def scan_pdf(out: Path) -> Path:
    from PIL import Image, ImageDraw

    img = Image.new("RGB", (1240, 1754), "white")
    draw = ImageDraw.Draw(img)
    for i, (a, b, _, topic, *_rest) in enumerate(PLAN):
        draw.text((100, 120 + 40 * i), f"Week {a}: {topic}", fill="black")
    path = out / "scanned.pdf"
    img.save(path, "PDF", resolution=150)
    return path


def main(out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    truth = {"obe_table": obe_table(out), "week_list": week_list(out), "two_tables": two_tables(out),
             "tup_style": tup_style(out)}
    pdfs = to_pdf([out / f"{name}.docx" for name in truth])
    scan_pdf(out)
    (out / "truth.json").write_text(json.dumps(truth, indent=1), encoding="utf-8")
    print(f"wrote {len(truth)} .docx, {len(pdfs)} .pdf and scanned.pdf to {out}")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("dev-data/syllabi"))
