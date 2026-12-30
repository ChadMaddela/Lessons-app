"""Moodle XML for a lesson quiz, and a reader that checks the file against the record it came from.

Format checked against Moodle's importer (question/format/xml/format.php, 4.5): one category question first; a
conceptual item is a single-answer `multichoice` (fraction 100 on the right choice, 0 on the others); each part of
a problem is a `numerical` question whose `<tolerance>` sits inside the `<answer>` and is absolute (answer ± tol).
Figures travel inside the file as `<file name=... path="/" encoding="base64">` next to the text, referenced as
`@@PLUGINFILE@@/name`. Every number comes from code (core.quizzes.render_items); this module only lays them out.
"""

from __future__ import annotations

import base64
import html
import math
import xml.etree.ElementTree as ET
from pathlib import Path

from engine.problems import REGISTRY
from engine.tos import largest_remainder

REL_TOL = 0.01  # a typed answer within 1% is right: rounding to 3 significant figures always passes, and every
# coded wrong answer differs from the right one by more than 2% (Problem.choices), so none of them passes


def tolerance(value: float) -> float:
    return float(f"{abs(value) * REL_TOL:.2g}") if value else 0.0


def split_points(points: float, parts: int) -> list[float]:
    """Whole points per part that add up exactly when possible (as Google Forms needs), else equal shares."""
    if points == int(points) and points >= parts:
        return [float(x) for x in largest_remainder(int(points), [1.0] * parts)]
    return [round(points / parts, 4)] * (parts - 1) + [round(points - round(points / parts, 4) * (parts - 1), 4)]


def _text(parent: ET.Element, tag: str, value: str, fmt: str = "html", files: list[tuple[str, bytes]] = ()):
    el = ET.SubElement(parent, tag, {"format": fmt})
    ET.SubElement(el, "text").text = value
    for name, data in files:
        f = ET.SubElement(el, "file", {"name": name, "path": "/", "encoding": "base64"})
        f.text = base64.b64encode(data).decode("ascii")
    return el


def _header(q: ET.Element, name: str, text_html: str, points: float, files=()) -> None:
    ET.SubElement(ET.SubElement(q, "name"), "text").text = name
    _text(q, "questiontext", text_html, files=files)
    _text(q, "generalfeedback", "")
    ET.SubElement(q, "defaultgrade").text = f"{points:g}"
    ET.SubElement(q, "penalty").text = "0"


def _p(text: str) -> str:
    return f"<p>{html.escape(text)}</p>"


def build(head: dict, items: list[dict], work: Path) -> ET.Element:
    quiz = ET.Element("quiz")
    cat = ET.SubElement(quiz, "question", {"type": "category"})
    category = f"$course$/{head['course']}/Week {head['week']:02d} Quiz v{head['version']}"
    ET.SubElement(ET.SubElement(cat, "category"), "text").text = category
    for item in items:
        n = item["number"]
        if item["kind"] == "conceptual":
            q = ET.SubElement(quiz, "question", {"type": "multichoice"})
            _header(q, f"Q{n:02d} {item['stem'][:60]}", _p(item["stem"]), item["points"])
            ET.SubElement(q, "single").text = "true"
            ET.SubElement(q, "shuffleanswers").text = "1"
            ET.SubElement(q, "answernumbering").text = "ABCD"
            for i, choice in enumerate(item["choices"]):
                a = ET.SubElement(q, "answer", {"fraction": "100" if i == item["answer"] else "0", "format": "html"})
                ET.SubElement(a, "text").text = html.escape(choice)
                _text(a, "feedback", "")
            continue
        png = REGISTRY[item["template"]].diagram(item["params"], work / f"moodle-{item['template']}-{item['seed']}")
        figure = (f"q{n:02d}.png", Path(png).read_bytes())
        for part, each in zip(item["parts"], split_points(item["points"], len(item["parts"]))):
            unit = part["unit"]
            ask = part["question"] + (f" Give the answer in {unit}." if unit else "")
            body = (_p(item["text"]) + f'<p><img src="@@PLUGINFILE@@/{figure[0]}" alt="Figure for item {n}"></p>'
                    + _p(f"({part['letter']}) {ask}"))
            q = ET.SubElement(quiz, "question", {"type": "numerical"})
            _header(q, f"Q{n:02d}{part['letter']} {item.get('title', item['template'])}"[:80], body, each,
                    files=[figure])
            a = ET.SubElement(q, "answer", {"fraction": "100", "format": "moodle_auto_format"})
            ET.SubElement(a, "text").text = repr(float(part["value"]))
            _text(a, "feedback", "")
            ET.SubElement(a, "tolerance").text = repr(tolerance(part["value"]))
            ET.SubElement(q, "showunits").text = "3"  # no unit box: the unit is asked for in the question text
    return quiz


def write_moodle(head: dict, items: list[dict], path: Path, work: Path) -> Path:
    tree = ET.ElementTree(build(head, items, work))
    ET.indent(tree)
    path.parent.mkdir(parents=True, exist_ok=True)
    tree.write(path, encoding="UTF-8", xml_declaration=True)
    return path


def read_moodle(path: Path) -> list[dict]:
    """Each question as {type, name, points, right (choice text or number), tolerance, choices}."""
    out = []
    for q in ET.parse(path).getroot().findall("question"):
        kind = q.get("type")
        if kind == "category":
            continue
        rec = {"type": kind, "name": q.findtext("name/text"), "points": float(q.findtext("defaultgrade"))}
        answers = q.findall("answer")
        if kind == "multichoice":
            rec["choices"] = [html.unescape(a.findtext("text")) for a in answers]
            rec["right"] = [html.unescape(a.findtext("text")) for a in answers if a.get("fraction") == "100"]
        else:
            rec["right"] = float(answers[0].findtext("text"))
            rec["tolerance"] = float(answers[0].findtext("tolerance"))
            rec["has_figure"] = q.find("questiontext/file") is not None
        out.append(rec)
    return out


def verify(items: list[dict], path: Path) -> list[str]:
    """Compare the saved file with the record. Empty means every key in the file is right."""
    expected = []
    for it in items:
        if it["kind"] == "conceptual":
            expected.append(("multichoice", it, None))
        else:
            expected += [("numerical", it, part) for part in it["parts"]]
    got = read_moodle(path)
    if len(got) != len(expected):
        return [f"The file has {len(got)} questions; the quiz has {len(expected)}."]
    problems = []
    for (kind, it, part), rec in zip(expected, got):
        where = f"item {it['number']}" + (f"({part['letter']})" if part else "")
        if rec["type"] != kind:
            problems.append(f"{where}: wrong question type")
        elif kind == "multichoice":
            if rec["choices"] != it["choices"] or rec["right"] != [it["choices"][it["answer"]]]:
                problems.append(f"{where}: the right choice in the file is not the key")
        else:
            value = float(part["value"])
            if not math.isclose(rec["right"], value, rel_tol=1e-12) or not rec["has_figure"]:
                problems.append(f"{where}: the number or figure in the file is not the key")
            elif not 0 < rec["tolerance"] < 0.02 * abs(value):
                problems.append(f"{where}: the tolerance would accept a wrong choice")
    return problems
