"""API for the Syllabus review and Outline review screens, and the course's class plan."""

from __future__ import annotations

from django.shortcuts import get_object_or_404
from rest_framework import serializers, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from core import syllabus as sy
from core.models import Course, Lesson, SyllabusImport
from core.safe_errors import SafeError
from core.views import _valid

# ---------- shapes ----------


def course_plan(c: Course) -> dict:
    return {"id": c.pk, "name": c.name, "term": c.term, "weeks": c.weeks, "minutes_per_class": c.minutes_per_class,
            "split": sy.course_split(c), "problems": sy.problems_in(sy.course_split(c))}


def import_detail(imp: SyllabusImport) -> dict:
    plan, flags = sy.plan_for(imp)
    return {
        "id": imp.pk, "version": imp.version, "file_type": imp.file_type, "filename": imp.filename,
        "label": imp.label, "notes": imp.notes, "rows": imp.rows, "revision": imp.revision,
        "read_rows": len(imp.parsed), "corrections": sy.corrections(imp.parsed, imp.rows),
        "plan": plan, "flags": flags, "approval": sy.approval_state(imp),
        "approved_at": imp.approved_at and imp.approved_at.isoformat(), "applied": imp.applied,
        "created_at": imp.created_at.isoformat(),
    }


def syllabus_page(course: Course, imp: SyllabusImport | None) -> dict:
    return {"course": course_plan(course), "current": imp and import_detail(imp),
            "versions": [{"id": s.pk, "version": s.version, "file_type": s.file_type,
                          "created_at": s.created_at.isoformat(), "approved_at": s.approved_at and
                          s.approved_at.isoformat()} for s in course.syllabi.all()]}


# ---------- course plan ----------


class PartIn(serializers.Serializer):
    part = serializers.CharField(max_length=60)
    minutes = serializers.IntegerField(min_value=0, max_value=600)
    slides = serializers.IntegerField(min_value=0, max_value=80)


class PlanIn(serializers.Serializer):
    weeks = serializers.IntegerField(min_value=1, max_value=18)
    minutes_per_class = serializers.IntegerField(min_value=30, max_value=600)
    split = PartIn(many=True, allow_empty=False, max_length=12)


@api_view(["GET", "PUT"])
def course_plan_view(request, pk: int):
    course = get_object_or_404(Course, pk=pk)
    if request.method == "PUT":
        data = _valid(PlanIn, request.data)
        split = [dict(p) for p in data["split"]]
        if data["minutes_per_class"] != course.minutes_per_class and split == sy.course_split(course):
            split = sy.default_split(data["minutes_per_class"])  # class length changed, split untouched: rescale
        sy.check_split(split, data["minutes_per_class"])
        course.weeks, course.minutes_per_class, course.split = data["weeks"], data["minutes_per_class"], split
        course.save(update_fields=["weeks", "minutes_per_class", "split"])
    return Response(course_plan(course))


# ---------- syllabus ----------


@api_view(["GET", "POST"])
def course_syllabus(request, pk: int):
    course = get_object_or_404(Course, pk=pk)
    if request.method == "GET":
        return Response(syllabus_page(course, course.syllabi.first()))
    upload = request.FILES.get("file")
    if upload is not None:
        imp = sy.import_upload(course, upload)
    elif request.data.get("manual") is True:
        imp = sy.start_by_hand(course)
    else:
        raise SafeError("Choose a syllabus file (.docx or .pdf).")
    return Response(syllabus_page(course, imp), status=status.HTTP_201_CREATED)


class RowIn(serializers.Serializer):
    id = serializers.CharField(max_length=24, allow_blank=True)
    week_from = serializers.IntegerField(min_value=1, max_value=30, allow_null=True)
    week_to = serializers.IntegerField(min_value=1, max_value=30, allow_null=True)
    kind = serializers.ChoiceField(choices=["lesson", "exam", "other"],  # never echo what was typed
                                   error_messages={"invalid_choice": "Choose lesson, exam or other."})
    topic = serializers.CharField(max_length=300, allow_blank=True)
    subtopics = serializers.ListField(child=serializers.CharField(max_length=300), max_length=40)
    outcomes = serializers.ListField(child=serializers.CharField(max_length=400), max_length=30)
    hours = serializers.FloatField(min_value=0, max_value=100, allow_null=True)


class RowsIn(serializers.Serializer):
    rows = RowIn(many=True, max_length=80)
    revision = serializers.IntegerField(min_value=0)


@api_view(["GET", "PUT"])
def syllabus_detail(request, pk: int):
    imp = get_object_or_404(SyllabusImport.objects.select_related("course"), pk=pk)
    if request.method == "PUT":
        data = _valid(RowsIn, request.data)
        imp = sy.save_rows(imp, [dict(r) for r in data["rows"]], data["revision"])
    return Response(syllabus_page(imp.course, imp))


@api_view(["POST"])
def syllabus_approve(request, pk: int):
    imp = get_object_or_404(SyllabusImport.objects.select_related("course"), pk=pk)
    if request.data.get("revision") != imp.revision:
        raise SafeError("This table was changed in another window. Reload it before approving.")
    sy.approve(imp)
    imp.refresh_from_db()
    return Response(syllabus_page(imp.course, imp))


# ---------- outlines ----------


def outline_row(lesson: Lesson) -> dict:
    return {"id": lesson.pk, "week": lesson.week, "title": lesson.title, "has_spec": lesson.spec_version > 0,
            "outline": lesson.outline, "revision": lesson.outline_revision, "state": sy.outline_state(lesson),
            "approved_at": lesson.outline_approved_at and lesson.outline_approved_at.isoformat()}


@api_view(["GET"])
def course_outlines(request, pk: int):
    course = get_object_or_404(Course, pk=pk)
    return Response({"course": course_plan(course), "lessons": [outline_row(x) for x in course.lessons.all()]})


class OutlineBody(serializers.Serializer):
    outcomes = serializers.ListField(child=serializers.CharField(max_length=400), max_length=30)
    subtopics = serializers.ListField(child=serializers.CharField(max_length=300), max_length=40)
    sections = PartIn(many=True, allow_empty=False, max_length=12)
    problems = serializers.IntegerField(min_value=0, max_value=20)


class OutlineIn(serializers.Serializer):
    title = serializers.CharField(max_length=200)
    outline = OutlineBody()
    revision = serializers.IntegerField(min_value=0)


@api_view(["PUT"])
def lesson_outline(request, pk: int):
    lesson = get_object_or_404(Lesson.objects.select_related("course"), pk=pk)
    data = _valid(OutlineIn, request.data)
    body = data["outline"]
    outline = {"outcomes": list(body["outcomes"]), "subtopics": list(body["subtopics"]),
               "sections": [dict(p) for p in body["sections"]], "problems": body["problems"]}
    return Response(outline_row(sy.save_outline(lesson, data["title"], outline, data["revision"])))


@api_view(["POST"])
def lesson_outline_approve(request, pk: int):
    lesson = get_object_or_404(Lesson.objects.select_related("course"), pk=pk)
    if request.data.get("revision") != lesson.outline_revision:
        raise SafeError("This outline was changed in another window. Reload it before approving.")
    return Response(outline_row(sy.approve_outline(lesson)))
