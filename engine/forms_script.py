"""A Google Apps Script that makes a graded Google Forms quiz from a released quiz record.

Chad pastes the file at script.google.com and runs it; the app itself never signs in to Google or goes online for
this. Every item becomes a multiple-choice question with its correct choice marked and its points set (Forms quiz
points are whole numbers). A problem's text and figure come first as an image item; each part follows as its own
question. The data sits in one JSON block between two marker lines, so the app can read the file back and check it.
Methods used (FormApp reference): create, setIsQuiz, setDescription, setCollectEmail, addImageItem().setImage,
addMultipleChoiceItem, createChoice(value, isCorrect), setChoices, setPoints, setRequired, getEditUrl,
getPublishedUrl; Utilities.base64Decode and Utilities.newBlob.
"""

from __future__ import annotations

import base64
import json
from pathlib import Path

from engine.problems import REGISTRY
from engine.tos import largest_remainder

class FormsError(ValueError):
    """A quiz Google Forms cannot hold as it is (the message is app text, safe to show)."""


BEGIN, END = "// ---- quiz data (do not edit) ----", "// ---- end of quiz data ----"

SCRIPT = """// Google Forms quiz made by the Lessons app from a quiz marked "OK to release".
// How to use: open script.google.com, New project, paste this whole file over the sample code, Save, then Run
// (function makeQuiz). Allow access the first time. The log (Execution log) shows the quiz's edit and student links.
// Check the form once in Google Forms (Settings > Quizzes) before sharing the student link.

{begin}
const QUIZ = {data};
{end}

function makeQuiz() {{
  const form = FormApp.create(QUIZ.title);
  form.setIsQuiz(true);
  form.setDescription(QUIZ.description);
  form.setCollectEmail(true);
  for (const item of QUIZ.items) {{
    if (item.image) {{
      const blob = Utilities.newBlob(Utilities.base64Decode(item.image), 'image/png', item.imageName);
      form.addImageItem().setImage(blob).setTitle(item.imageTitle).setHelpText(item.imageText);
    }}
    const q = form.addMultipleChoiceItem();
    q.setTitle(item.title);
    q.setChoices(item.choices.map(function (c, i) {{ return q.createChoice(c, i === item.answer); }}));
    q.setPoints(item.points);
    q.setRequired(true);
  }}
  Logger.log('Edit the quiz: ' + form.getEditUrl());
  Logger.log('Student link: ' + form.getPublishedUrl());
}}
"""


def _whole(points: float, where: str) -> int:
    if points != int(points) or points < 1:
        raise FormsError(f"Google Forms gives whole points only; {where} has {points:g}. Change its points first.")
    return int(points)


def form_items(record: dict, work: Path) -> list[dict]:
    """The questions as Google Forms will hold them (choices, key index, whole points, figure)."""
    out = []
    for item in record["items"]:
        n = item["number"]
        if item["kind"] == "conceptual":
            out.append({"title": f"{n}. {item['stem']}", "choices": item["choices"], "answer": item["answer"],
                        "points": _whole(item["points"], f"item {n}")})
            continue
        total = _whole(item["points"], f"item {n}")
        if total < len(item["parts"]):
            raise FormsError(f"Item {n} needs at least one point per part for Google Forms.")
        shares = largest_remainder(total, [1.0] * len(item["parts"]))
        png = REGISTRY[item["template"]].diagram(item["params"], work / f"forms-{item['template']}-{item['seed']}")
        for k, (part, pts) in enumerate(zip(item["parts"], shares)):
            q = {"title": f"{n}({part['letter']}) {part['question']}", "choices": part["choices"],
                 "answer": part["answer"], "points": int(pts)}
            if k == 0:
                q.update(image=base64.b64encode(Path(png).read_bytes()).decode("ascii"), imageName=f"item{n}.png",
                         imageTitle=f"Item {n}", imageText=item["text"])
            out.append(q)
    return out


def write_forms_script(record: dict, path: Path, work: Path) -> Path:
    head = record["head"]
    total = sum(x["points"] for x in record["items"])
    data = {"title": f"{head['course']} - Week {head['week']} Quiz: {head['title']}",
            "description": f"{head['minutes']} minutes. {total:g} points. Choose the best answer for each item.",
            "items": form_items(record, work)}
    text = SCRIPT.format(begin=BEGIN, end=END, data=json.dumps(data, ensure_ascii=False, indent=1))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def read_forms_script(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    block = text.split(BEGIN, 1)[1].split(END, 1)[0].strip()
    return json.loads(block.removeprefix("const QUIZ =").strip().removesuffix(";"))


def verify(record: dict, path: Path) -> list[str]:
    """Each question in the saved script against the record: same choices, same right choice, points add up."""
    try:
        items = read_forms_script(path)["items"]
    except (IndexError, ValueError, KeyError):
        return ["The script's quiz data could not be read back."]
    expected = []
    for it in record["items"]:
        if it["kind"] == "conceptual":
            expected.append((f"item {it['number']}", it["choices"], it["answer"]))
        else:
            expected += [(f"item {it['number']}({p['letter']})", p["choices"], p["answer"]) for p in it["parts"]]
    if len(items) != len(expected):
        return [f"The script has {len(items)} questions; the quiz has {len(expected)}."]
    problems = [f"{where}: the right choice in the script is not the key" for (where, choices, answer), q
                in zip(expected, items) if q["choices"] != choices or q["answer"] != answer]
    if sum(q["points"] for q in items) != sum(it["points"] for it in record["items"]):
        problems.append("The points in the script do not add up to the quiz total.")
    return problems
