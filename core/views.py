"""JSON API for the Courses and Lesson screens, and the page that loads the React app."""

from __future__ import annotations

import json
import os

from django.conf import settings
from django.db import IntegrityError
from django.http import FileResponse, HttpResponse
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.views.decorators.csrf import ensure_csrf_cookie
from rest_framework import serializers, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from core import folders, jobs
from core.models import Course, Job, Lesson, OutputFile
from core.safe_errors import SafeError
from core.specs import save_spec
from core.syllabus import outline_state
from core.versioning import output_path, sha256_file

# ---------- shapes sent to the screens ----------


def course_row(c: Course) -> dict:
    return {"id": c.pk, "name": c.name, "code": c.code, "term": c.term, "minutes_per_class": c.minutes_per_class,
            "folder": c.folder, "lesson_count": c.lessons.count(), "instructor": c.instructor, "weeks": c.weeks}


def output_row(o: OutputFile) -> dict:
    path = output_path(o)
    current = sha256_file(path) if path.is_file() else None
    state = "missing" if current is None else ("unchanged" if current == o.sha256 else "edited")
    approval = None
    if o.approved_at:
        approval = "as approved" if current == o.approved_sha256 else "changed since approval"
    return {"id": o.pk, "kind": o.kind, "version": o.version, "filename": o.filename, "state": state,
            "spec_version": o.spec_version, "slide_count": o.slide_count, "checks": o.checks,
            "created_at": o.created_at.isoformat(), "approved_at": o.approved_at and o.approved_at.isoformat(),
            "approval": approval}

def job_row(j: Job) -> dict:
    return {"id": j.pk, "kind": j.kind, "status": j.status, "result": j.result, "error": j.error,
            "created_at": j.created_at.isoformat(), "finished_at": j.finished_at and j.finished_at.isoformat()}


def lesson_row(lesson: Lesson) -> dict:
    latest = lesson.outputs.filter(kind="slides").order_by("-version").first()
    return {"id": lesson.pk, "week": lesson.week, "title": lesson.title, "label": lesson.label,
            "spec_version": lesson.spec_version, "folder": lesson.folder,
            "latest_slides": latest and {"version": latest.version, "approved": bool(latest.approved_at)},
            "outline_state": outline_state(lesson)}


# ---------- courses ----------


class CourseIn(serializers.Serializer):
    name = serializers.CharField(max_length=120)
    code = serializers.CharField(max_length=40, required=False, allow_blank=True, default="")
    term = serializers.CharField(max_length=60)
    minutes_per_class = serializers.IntegerField(min_value=30, max_value=600, default=180)
    instructor = serializers.CharField(max_length=120, required=False, allow_blank=True, default="")


@api_view(["GET", "POST"])
def courses(request):
    if request.method == "GET":
        return Response([course_row(c) for c in Course.objects.all()])
    data = _valid(CourseIn, request.data)
    rel = folders.course_folder(data["name"], data["term"])
    try:
        course = Course.objects.create(folder=rel, **data)
    except IntegrityError:
        raise SafeError("A course with this name and term (or the same folder name) already exists.") from None
    folders.make_course_tree(rel)
    return Response(course_row(course), status=status.HTTP_201_CREATED)


class LessonIn(serializers.Serializer):
    week = serializers.IntegerField(min_value=1, max_value=18)
    title = serializers.CharField(max_length=200)


@api_view(["GET"])
def course_detail(request, pk: int):
    course = get_object_or_404(Course, pk=pk)
    exams = []
    for e in course.exams.all():
        latest = e.outputs.order_by("-version").first()
        exams.append({"id": e.pk, "name": e.name, "kind": e.kind, "title": e.title,
                      "latest_version": latest.version if latest else None})
    return Response({**course_row(course), "lessons": [lesson_row(x) for x in course.lessons.all()], "exams": exams})


@api_view(["POST"])
def course_lessons(request, pk: int):
    course = get_object_or_404(Course, pk=pk)
    data = _valid(LessonIn, request.data)
    rel = folders.lesson_folder(course.folder, data["week"], data["title"])
    try:
        lesson = Lesson.objects.create(course=course, folder=rel, **data)
    except IntegrityError:
        raise SafeError(f"Week {data['week']} already has a lesson in this course.") from None
    folders.make_lesson_folder(rel)
    return Response(lesson_row(lesson), status=status.HTTP_201_CREATED)


# ---------- lessons ----------


@api_view(["GET"])
def lesson_detail(request, pk: int):
    lesson = get_object_or_404(Lesson.objects.select_related("course"), pk=pk)
    return Response({
        **lesson_row(lesson),
        "course": {"id": lesson.course.pk, "name": lesson.course.name, "term": lesson.course.term},
        "spec": lesson.spec,
        "spec_versions": [{"version": v.version, "note": v.note, "created_at": v.created_at.isoformat()}
                          for v in lesson.spec_versions.all()[:30]],
        "outputs": [output_row(o) for o in lesson.outputs.all()],
        "jobs": [job_row(j) for j in lesson.jobs.all()[:5]],
    })


class SpecIn(serializers.Serializer):
    spec = serializers.JSONField()
    base_version = serializers.IntegerField(min_value=0)
    note = serializers.CharField(max_length=120, required=False, default="edited in the app")


@api_view(["PUT"])
def lesson_spec(request, pk: int):
    get_object_or_404(Lesson, pk=pk)
    data = _valid(SpecIn, request.data)
    row = save_spec(pk, data["spec"], data["note"], base_version=data["base_version"])
    return Response({"spec_version": row.version})


@api_view(["POST"])
def lesson_import(request, pk: int):
    get_object_or_404(Lesson, pk=pk)
    upload = request.FILES.get("file")
    if upload is None:
        raise SafeError("Choose a lesson spec file (.json).")
    if not upload.name.lower().endswith(".json"):
        raise SafeError("Only .json lesson spec files can be imported.")
    if upload.size > settings.SPEC_UPLOAD_MAX_BYTES:
        raise SafeError(f"The file is larger than {settings.SPEC_UPLOAD_MAX_BYTES // (1024 * 1024)} MB.")
    try:
        data = json.loads(upload.read().decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise SafeError("The file is not readable JSON (UTF-8).") from None
    row = save_spec(pk, data, "imported from a file")
    return Response({"spec_version": row.version}, status=status.HTTP_201_CREATED)


@api_view(["POST"])
def lesson_build(request, pk: int):
    lesson = get_object_or_404(Lesson, pk=pk)
    if not lesson.spec:
        raise SafeError("This lesson has no spec yet. Import one first.")
    job = jobs.active_job(lesson, "build_slides") or jobs.enqueue(
        "build_slides", {"lesson_id": lesson.pk, "force": bool(request.data.get("force", False))}, lesson)
    return Response(job_row(job), status=status.HTTP_202_ACCEPTED)


@api_view(["POST"])
def lesson_open_folder(request, pk: int):
    lesson = get_object_or_404(Lesson, pk=pk)
    _open(folders.make_lesson_folder(lesson.folder))
    return Response({"opened": True})


# ---------- jobs and outputs ----------


@api_view(["GET"])
def job_detail(request, pk: int):
    return Response(job_row(get_object_or_404(Job, pk=pk)))


@api_view(["POST"])
def output_approve(request, pk: int):
    out = get_object_or_404(OutputFile.objects.select_related("lesson"), pk=pk)
    path = output_path(out)
    if not path.is_file():
        raise SafeError("This file is missing from the lesson folder, so it cannot be approved.")
    out.approved_at, out.approved_sha256 = timezone.now(), sha256_file(path)
    out.save(update_fields=["approved_at", "approved_sha256"])
    return Response(output_row(out))


@api_view(["POST"])
def output_open(request, pk: int):
    out = get_object_or_404(OutputFile.objects.select_related("lesson"), pk=pk)
    path = output_path(out)
    if not path.is_file():
        raise SafeError("This file is missing from the lesson folder.")
    _open(path)
    return Response({"opened": True})


@api_view(["GET"])
def output_download(request, pk: int):
    out = get_object_or_404(OutputFile.objects.select_related("lesson"), pk=pk)
    path = output_path(out)
    if not path.is_file():
        raise SafeError("This file is missing from the lesson folder.")
    return FileResponse(path.open("rb"), as_attachment=True, filename=out.filename)


# ---------- helpers and the app page ----------


def _valid(serializer_class, data) -> dict:
    s = serializer_class(data=data)
    s.is_valid(raise_exception=True)
    return dict(s.validated_data)


def _open(path) -> None:
    """Open a file or folder on this PC with its usual program (PowerPoint, Explorer)."""
    if not hasattr(os, "startfile"):
        raise SafeError("Opening files is only available on Windows.")
    os.startfile(path)  # noqa: S606 - path is resolved inside the teaching root


@ensure_csrf_cookie
def app_page(request):
    index = settings.FRONTEND_DIST / "index.html"
    if not index.is_file():
        return HttpResponse("The screens are not built yet. Run: cd frontend, npm install, npm run build.",
                            content_type="text/plain", status=503)
    return HttpResponse(index.read_text(encoding="utf-8"))
