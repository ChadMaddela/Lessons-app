"""API for the Problem templates and Exam builder screens."""

from __future__ import annotations

import random

from django.db import IntegrityError
from django.http import FileResponse
from django.shortcuts import get_object_or_404
from rest_framework import serializers, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from core import folders, jobs
from core.exam_build import spec_for
from core.models import Course, Exam, Job
from core.problem_templates import approve, get_template, self_test, withdraw
from core.problem_templates import status as template_status
from core.safe_errors import SafeError
from core.views import _valid, job_row, output_row
from engine.exams.sets import table_of_specifications
from engine.problems import REGISTRY
from lessons_site.config import app_dir

# ---------- problem templates ----------


def template_row(t) -> dict:
    return {"id": t.id, "title": t.title, "topic": t.topic, "difficulty": t.difficulty, **template_status(t.id),
            "hand_ok": all(r["ok"] for r in t.hand_check())}


@api_view(["GET"])
def templates(request):
    return Response([template_row(t) for t in REGISTRY.values()])


def _seed(request) -> int:
    try:
        return max(1, min(10**9, int(request.query_params.get("seed", 1))))
    except ValueError:
        raise SafeError("The sample number must be a whole number.") from None


@api_view(["GET"])
def template_detail(request, tid: str):
    t = get_template(tid)
    seed = _seed(request)
    problem = t.generate(seed)
    rng = random.Random(seed)
    sample = problem.to_dict()
    for stage in sample["stages"]:
        stage["choices"] = [{"text": c.text, "correct": c.correct, "why": c.why}
                            for c in problem.choices(stage["target"], rng)]
    return Response({
        **template_row(t),
        "params": [{"name": p.name, "label": p.label, "unit": p.unit, "lo": p.lo, "hi": p.hi, "step": p.step}
                   for p in t.params],
        "hand": {"params": t.hand_example.params, "results": t.hand_check(),
                 "units": {x.key: x.unit for x in t.targets}},
        "limits": t.limiting_results(),
        "self_test": self_test(tid),
        "seed": seed,
        "sample": sample,
    })


@api_view(["GET"])
def template_diagram(request, tid: str):
    t = get_template(tid)
    seed = _seed(request)
    params = t.hand_example.params if request.query_params.get("hand") else t.generate(seed).params
    stem = app_dir(folders.root()) / "work" / "templates" / f"{tid}-{'hand' if request.query_params.get('hand') else seed}"
    png = t.diagram(params, stem)
    return FileResponse(png.open("rb"), content_type="image/png")


@api_view(["POST"])
def template_approve(request, tid: str):
    return Response(approve(tid))


@api_view(["POST"])
def template_withdraw(request, tid: str):
    return Response(withdraw(tid))


# ---------- exams ----------


class ItemIn(serializers.Serializer):
    template = serializers.ChoiceField(choices=sorted(REGISTRY))
    count = serializers.IntegerField(min_value=1, max_value=20)
    points = serializers.IntegerField(min_value=1, max_value=100)


class ExamBuildIn(serializers.Serializer):
    new_numbers = serializers.BooleanField(default=False)
    reword = serializers.BooleanField(default=False)


class ExamIn(serializers.Serializer):
    name = serializers.CharField(max_length=80)
    kind = serializers.ChoiceField(choices=[k for k, _ in Exam.KINDS])
    title = serializers.CharField(max_length=120)
    fmt = serializers.ChoiceField(choices=[k for k, _ in Exam.FORMATS], default="mc")
    items = ItemIn(many=True, allow_empty=False)


def exam_row(e: Exam) -> dict:
    latest = e.outputs.order_by("-version").first()
    return {"id": e.pk, "name": e.name, "kind": e.kind, "title": e.title, "fmt": e.fmt, "items": e.items,
            "folder": e.folder, "latest_version": latest and latest.version, "created_at": e.created_at.isoformat()}


@api_view(["GET", "POST"])
def course_exams(request, pk: int):
    course = get_object_or_404(Course, pk=pk)
    if request.method == "GET":
        return Response([exam_row(e) for e in course.exams.all()])
    data = _valid(ExamIn, request.data)
    items = [dict(i) for i in data.pop("items")]
    if len({i["template"] for i in items}) != len(items):
        raise SafeError("List each problem template once; use its count for more items.")
    folder = f"{course.folder}/02 Exams/{data['kind']}"
    try:
        exam = Exam.objects.create(course=course, items=items, folder=folder,
                                   seed=random.SystemRandom().randrange(1, 10**12), **data)
    except IntegrityError:
        raise SafeError("This course already has an exam with that name.") from None
    folders.resolve(folder).mkdir(parents=True, exist_ok=True)
    return Response(exam_row(exam), status=status.HTTP_201_CREATED)


@api_view(["GET"])
def exam_detail(request, pk: int):
    exam = get_object_or_404(Exam.objects.select_related("course"), pk=pk)
    spec = spec_for(exam)
    tos = table_of_specifications(spec, {k: [] for k in exam.sets} or {"A": [], "B": []})
    numbers = {label: {} for label in exam.sets}
    for label, items in exam.sets.items():
        for it in items:
            numbers[label].setdefault(it["template"], []).append(it["number"])
    for row, item in zip(tos, exam.items):
        row["numbers"] = {label: numbers[label].get(item["template"], []) for label in numbers}
        row["status"] = template_status(item["template"])["status"]
    job_list = Job.objects.filter(kind="build_exam", payload__exam_id=exam.pk).order_by("-created_at")[:5]
    return Response({
        **exam_row(exam),
        "course": {"id": exam.course.pk, "name": exam.course.name, "term": exam.course.term},
        "tos": tos,
        "total_points": sum(i["count"] * i["points"] for i in exam.items),
        "sets": {label: [{"number": it["number"], "template": REGISTRY[it["template"]].title, "params": it["params"]}
                         for it in items] for label, items in exam.sets.items()},
        "outputs": [output_row(o) for o in exam.outputs.order_by("-version", "set_label", "kind")],
        "jobs": [job_row(j) for j in job_list],
    })


@api_view(["POST"])
def exam_build(request, pk: int):
    exam = get_object_or_404(Exam, pk=pk)
    body = _valid(ExamBuildIn, request.data)
    job = jobs.active_exam_job(exam.pk) or jobs.enqueue(
        "build_exam", {"exam_id": exam.pk, "new_numbers": body["new_numbers"], "reword": body["reword"]})
    return Response(job_row(job), status=status.HTTP_202_ACCEPTED)
