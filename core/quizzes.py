"""Lesson quizzes: Chad picks kept conceptual questions (and, if he likes, signed-off problem types); they go into the
lesson spec as quiz items (a new spec version), and the quiz and its separate key are built from the spec.

Each choice order is fixed when the item enters the spec, so a rebuild prints the same quiz. Both files are read
back from disk and the key is checked against the record before they are kept; no file is ever overwritten.
"""

from __future__ import annotations

import os
import random
import re
from pathlib import Path

from django.db.models import Max

from core import folders
from core.models import ConceptQuestion, Lesson, OutputFile
from core.problem_templates import is_approved
from core.rewording import reword, summary
from core.safe_errors import SafeError
from core.specs import save_spec
from core.versioning import sha256_file
from engine.problems import REGISTRY
from engine.quiz_docx import verify, write_key, write_quiz
from lessons_site.config import app_dir

MAX_ITEMS = 40
QUIZ_NAME = re.compile(r"^Quiz(?: Key)? v(\d+)\.docx$", re.I)


def quiz_minutes(lesson: Lesson) -> int:
    for part in lesson.course.split or []:
        if str(part.get("part", "")).lower().startswith("quiz"):
            return int(part.get("minutes") or 15)
    return 15


def set_quiz(lesson: Lesson, question_ids: list[int], problems: list[dict], points_conceptual: float = 1,
             points_problem: float = 5) -> dict:
    """Put the chosen items into a new spec version as quiz_items. Returns {"spec_version", "items"}."""
    if not lesson.spec:
        raise SafeError("This lesson has no spec yet, so a quiz cannot be saved into it.")
    if not question_ids and not problems:
        raise SafeError("Choose at least one question or problem.")
    questions = {q.pk: q for q in ConceptQuestion.objects.filter(pk__in=question_ids, lesson=lesson, status="kept")}
    missing = [i for i in question_ids if i not in questions]
    if missing:
        raise SafeError("Only questions you kept for this lesson can go in its quiz.")
    rng = random.Random(random.SystemRandom().randrange(1, 10**12))
    items: list[dict] = []
    for qid in question_ids:
        q = questions[qid]
        order = list(range(4))
        rng.shuffle(order)  # a fresh letter order for the quiz; the key follows the choice, not the letter
        items.append({"kind": "conceptual", "question_id": q.pk, "stem": q.stem,
                      "choices": [q.choices[i] for i in order], "answer": order.index(q.answer),
                      "points": points_conceptual, "level": "easy"})
    for p in problems:
        template = str(p.get("template", ""))
        if template not in REGISTRY or not is_approved(template):
            raise SafeError("Only signed-off problem types can go in a quiz.")
        for _ in range(max(1, min(int(p.get("count", 1)), 5))):
            items.append({"kind": "problem", "template": template, "seed": rng.randrange(1, 10**9),
                          "points": points_problem, "level": REGISTRY[template].difficulty})
    if len(items) > MAX_ITEMS:
        raise SafeError(f"A quiz can hold at most {MAX_ITEMS} items.")
    spec = {**lesson.spec, "quiz_items": items}  # questions carry the lesson's own label: nothing new mixes in
    save_spec(lesson.pk, spec, note=f"quiz: {len(items)} item(s)")
    lesson.refresh_from_db()
    return {"spec_version": lesson.spec_version, "items": len(items)}


def render_items(quiz_items: list[dict]) -> list[dict]:
    """Numbered items with every choice and correct letter fixed (problem parts solved in code)."""
    out = []
    for n, it in enumerate(quiz_items, 1):
        if it["kind"] == "conceptual":
            out.append({**it, "number": n})
            continue
        problem = REGISTRY[it["template"]].generate(it["seed"])
        rng = random.Random(it["seed"])
        parts = []
        for k, stage in enumerate(problem.stages):
            choices = problem.choices(stage.target, rng)
            parts.append({"letter": "abcdefgh"[k], "question": stage.question, "work": stage.work,
                          "choices": [c.text for c in choices],
                          "answer": next(i for i, c in enumerate(choices) if c.correct)})
        out.append({**it, "number": n, "text": problem.text, "params": problem.params, "parts": parts})
    return out


def next_version(lesson: Lesson, folder: Path) -> int:
    recorded = lesson.outputs.filter(kind__in=["quiz", "quiz_key"]).aggregate(m=Max("version"))["m"] or 0
    on_disk = [int(m.group(1)) for p in folder.iterdir() if (m := QUIZ_NAME.match(p.name))] if folder.is_dir() else []
    return max([recorded, *on_disk]) + 1


def build_quiz(lesson_id: int, reworded: bool = False) -> dict:
    lesson = Lesson.objects.select_related("course").get(pk=lesson_id)
    quiz_items = (lesson.spec or {}).get("quiz_items") or []
    if not quiz_items:
        raise SafeError("This lesson's spec has no quiz items yet. Choose them on the Quiz screen first.")
    for it in quiz_items:
        if it["kind"] == "problem" and not is_approved(it["template"]):
            raise SafeError("A problem type in this quiz is no longer signed off; choose the items again.")
    items = render_items(quiz_items)
    wording = []
    if reworded:
        from core.syllabus import lesson_label

        label = lesson_label(lesson)
        for it in items:
            if it["kind"] == "problem":
                r = reword(it["text"], label, it["seed"], lesson_id=lesson.pk)
                it["text"] = r.text
                wording.append(r)
    head = {"course": lesson.course.name, "week": lesson.week, "title": lesson.title, "term": lesson.course.term,
            "instructor": lesson.course.instructor, "minutes": quiz_minutes(lesson)}
    folder = folders.make_lesson_folder(lesson.folder)
    work = app_dir(folders.root()) / "work" / f"quiz-{lesson.pk}"
    work.mkdir(parents=True, exist_ok=True)
    quiz_tmp = write_quiz(head, items, work / "quiz.docx", work / "figures")
    key_tmp = write_key(head, items, work / "key.docx")
    problems = verify(items, quiz_tmp, key_tmp)
    if problems:
        raise SafeError("The answer-key check failed, so nothing was saved: " + "; ".join(problems[:5]))
    version = next_version(lesson, folder)
    while (folder / f"Quiz v{version}.docx").exists() or (folder / f"Quiz Key v{version}.docx").exists():
        version += 1
    made = []
    for kind, tmp, name in (("quiz", quiz_tmp, f"Quiz v{version}.docx"), ("quiz_key", key_tmp,
                                                                       f"Quiz Key v{version}.docx")):
        final = folder / name
        os.rename(tmp, final)  # refuses to replace an existing file on Windows
        made.append(OutputFile.objects.create(lesson=lesson, kind=kind, version=version, filename=name,
                                              sha256=sha256_file(final), size=final.stat().st_size,
                                              spec_version=lesson.spec_version, slide_count=0, checks=[]))
    return {"skipped": False, "version": version, "files": [o.filename for o in made],
            "message": f"Built Quiz v{version} and its key ({len(items)} items). The key was re-checked from the "
                       "saved files." + summary(wording)}
