"""API for lesson quizzes and course tables of specifications."""

from __future__ import annotations

import re

from django.shortcuts import get_object_or_404
from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response

from core import folders, jobs
from core.models import Course, Lesson, TableOfSpecs
from core.problem_templates import is_approved
from core.quizzes import quiz_minutes, release_preview, release_quiz, render_items, set_quiz
from core.safe_errors import SafeError
from core.versioning import file_state, sha256_file
from core.views import _valid, job_row
from core.views_questions import question_row
from engine import tos as tos_engine
from engine.problems import REGISTRY

DEFAULT_HOURS = 3.0


def _templates() -> list[dict]:
    return [{"id": t.id, "title": t.title, "topic": t.topic, "difficulty": t.difficulty, "approved": is_approved(t.id)}
            for t in REGISTRY.values()]


def quiz_view(lesson: Lesson) -> dict:
    items = (lesson.spec or {}).get("quiz_items") or []
    outs = lesson.outputs.filter(kind__in=["quiz", "quiz_key", "moodle", "forms"]).order_by("-version", "kind")
    job = lesson.jobs.filter(kind="build_quiz").order_by("-created_at").first()
    return {"lesson": {"id": lesson.pk, "week": lesson.week, "title": lesson.title, "label": lesson.label,
                       "course_id": lesson.course_id, "course": lesson.course.name,
                       "spec_version": lesson.spec_version, "has_spec": bool(lesson.spec),
                       "minutes": quiz_minutes(lesson)},
            "kept": [question_row(q) for q in lesson.concept_questions.filter(status="kept")],
            "items": [{k: v for k, v in x.items() if k not in ("params", "work")} for x in render_items(items)],
            "in_quiz": [x["question_id"] for x in items if x.get("kind") == "conceptual"],
            "templates": _templates(),
            "files": [{"id": o.pk, "kind": o.kind, "version": o.version, "filename": o.filename,
                       "state": file_state(o), "created_at": o.created_at.isoformat(),
                       "released_at": o.released_at and o.released_at.isoformat()} for o in outs],
            "job": job and job_row(job)}


class BuildIn(serializers.Serializer):
    reword = serializers.BooleanField(default=False)


class ProblemIn(serializers.Serializer):
    template = serializers.CharField(max_length=60)
    count = serializers.IntegerField(min_value=1, max_value=5)


class QuizIn(serializers.Serializer):
    question_ids = serializers.ListField(child=serializers.IntegerField(), max_length=40)
    problems = ProblemIn(many=True, required=False)
    points_conceptual = serializers.FloatField(min_value=0.5, max_value=20, required=False, default=1)
    points_problem = serializers.FloatField(min_value=0.5, max_value=50, required=False, default=5)


@api_view(["GET", "PUT"])
def lesson_quiz(request, pk: int):
    lesson = get_object_or_404(Lesson.objects.select_related("course"), pk=pk)
    if request.method == "PUT":
        body = _valid(QuizIn, request.data)
        set_quiz(lesson, body["question_ids"], body.get("problems", []), body["points_conceptual"],
                 body["points_problem"])
        lesson.refresh_from_db()
    return Response(quiz_view(lesson))


@api_view(["POST"])
def lesson_quiz_build(request, pk: int):
    lesson = get_object_or_404(Lesson, pk=pk)
    if not (lesson.spec or {}).get("quiz_items"):
        raise SafeError("Save the quiz items first.")
    body = _valid(BuildIn, request.data)
    job = jobs.active_job(lesson, "build_quiz") or jobs.enqueue(
        "build_quiz", {"lesson_id": lesson.pk, "reword": body["reword"]}, lesson=lesson)
    return Response(job_row(job))


class ReleaseIn(serializers.Serializer):
    confirm = serializers.BooleanField()


@api_view(["GET", "POST"])
def quiz_release(request, pk: int):
    """GET: exactly what Google Forms would hold. POST {confirm: true}: mark OK to release, write the script."""
    if request.method == "GET":
        return Response(release_preview(pk))
    if not _valid(ReleaseIn, request.data)["confirm"]:
        raise SafeError("Tick the box to confirm this quiz may leave the PC for Google Forms.")
    return Response(release_quiz(pk))


# ---------- table of specifications ----------


class TopicIn(serializers.Serializer):
    lesson_id = serializers.IntegerField()
    hours = serializers.FloatField(min_value=0.25, max_value=200)


class TosIn(serializers.Serializer):
    name = serializers.CharField(max_length=80)
    topics = TopicIn(many=True, min_length=1, max_length=40)
    total_items = serializers.IntegerField(min_value=1, max_value=300)
    total_points = serializers.FloatField(min_value=1, max_value=1000)
    easy = serializers.FloatField(min_value=0, max_value=100)
    average = serializers.FloatField(min_value=0, max_value=100)
    difficult = serializers.FloatField(min_value=0, max_value=100)


def _fill(course: Course, body: dict) -> tuple[dict, list[dict]]:
    lessons = {x.pk: x for x in course.lessons.all()}
    topics = []
    for t in body["topics"]:
        if t["lesson_id"] not in lessons:
            raise SafeError("A topic is not a lesson of this course.")
        topics.append({"lesson_id": t["lesson_id"], "name": f"Week {lessons[t['lesson_id']].week}: "
                                                            f"{lessons[t['lesson_id']].title}", "hours": t["hours"]})
    split = {lv: body[lv] for lv in tos_engine.LEVELS}
    try:
        table = tos_engine.fill([tos_engine.Topic(str(t["lesson_id"]), t["name"], t["hours"]) for t in topics],
                                body["total_items"], split, body["total_points"])
    except ValueError as exc:
        raise SafeError(f"The table cannot be filled: {exc}.") from None
    return table, topics


def _table_json(course: Course, table: dict) -> dict:
    """The filled table, with how many usable items exist for each cell (to warn before building a test)."""
    kept = {}
    for lid in [int(r.key) for r in table["rows"]]:
        kept[lid] = Lesson.objects.get(pk=lid).concept_questions.filter(status="kept").count()
    approved = {lv: [t["title"] for t in _templates() if t["approved"] and t["difficulty"] == lv]
                for lv in tos_engine.LEVELS}
    rows = []
    for r in table["rows"]:
        rows.append({"lesson_id": int(r.key), "name": r.name, "hours": r.hours, "percent": r.percent,
                     "items": r.items, "cells": r.cells, "points": r.points,
                     "numbers": {lv: tos_engine._ranges(r.numbers[lv]) for lv in tos_engine.LEVELS},
                     "kept_questions": kept[int(r.key)]})
    return {"rows": rows, "columns": table["columns"], "total_items": table["total_items"],
            "total_hours": table["total_hours"], "total_points": table["total_points"],
            "points_each": table["points_each"], "approved_problem_types": approved}


@api_view(["GET"])
def course_tos(request, pk: int):
    course = get_object_or_404(Course, pk=pk)
    hours = round((course.minutes_per_class or 180) / 60, 2) or DEFAULT_HOURS
    saved = []
    for t in course.tables_of_specs.all():
        table, _ = _fill(course, {"topics": t.topics, "total_items": t.total_items, "total_points": t.total_points,
                                  **t.split})
        saved.append({"id": t.pk, "name": t.name, "topics": t.topics, "total_items": t.total_items,
                      "total_points": t.total_points, "split": t.split, "files": t.files,
                      "table": _table_json(course, table)})
    return Response({"course": {"id": course.pk, "name": course.name, "term": course.term},
                     "lessons": [{"id": x.pk, "week": x.week, "title": x.title, "hours": hours,
                                  "kept_questions": x.concept_questions.filter(status="kept").count()}
                                 for x in course.lessons.all()],
                     "saved": saved, "default_split": tos_engine.DEFAULT_SPLIT})


@api_view(["POST"])
def course_tos_fill(request, pk: int):
    """Fill the table without saving (live preview while Chad edits)."""
    course = get_object_or_404(Course, pk=pk)
    body = _valid(TosIn, request.data)
    table, _ = _fill(course, body)
    return Response({"table": _table_json(course, table)})


@api_view(["POST"])
def course_tos_save(request, pk: int):
    """Save the inputs and write the next Word copy into the course's exams folder."""
    course = get_object_or_404(Course, pk=pk)
    body = _valid(TosIn, request.data)
    table, topics = _fill(course, body)
    split = {lv: body[lv] for lv in tos_engine.LEVELS}
    row, _ = TableOfSpecs.objects.update_or_create(
        course=course, name=body["name"].strip(),
        defaults={"topics": topics, "total_items": body["total_items"], "total_points": body["total_points"],
                  "split": split})
    folder = folders.resolve(course.folder) / "02 Exams"
    folder.mkdir(parents=True, exist_ok=True)
    stem = f"Table of Specifications - {folders.safe_name(row.name, 40)}"
    pattern = re.compile(rf"^{re.escape(stem)} v(\d+)\.docx$", re.I)
    on_disk = [int(m.group(1)) for p in folder.iterdir() if (m := pattern.match(p.name))]
    version = max([0, *on_disk, *(f["version"] for f in row.files)]) + 1
    path = folder / f"{stem} v{version}.docx"
    tmp = path.with_suffix(".part")
    tos_engine.write_docx({"course": course.name, "name": row.name, "term": course.term,
                           "instructor": course.instructor}, table, tmp)
    tmp.rename(path)  # refuses to replace an existing file on Windows
    row.files = [*row.files, {"version": version, "filename": path.name, "sha256": sha256_file(path)}]
    row.save(update_fields=["files", "updated_at"])
    return Response({"id": row.pk, "filename": path.name, "version": version, "table": _table_json(course, table)})
