"""API for conceptual questions: draft them for a lesson (offline model), and rate them one by one."""

from __future__ import annotations

from django.conf import settings
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404
from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response

from core import conceptual, jobs
from core.models import ConceptQuestion, Lesson
from core.safe_errors import SafeError
from core.views import _valid, job_row
from privacy_gate import local_ai

NOT_ALLOWED = {"invalid_choice": "Not an allowed value."}


def question_row(q: ConceptQuestion) -> dict:
    return {"id": q.pk, "lesson_id": q.lesson_id, "stem": q.stem, "choices": q.choices, "proposed": q.proposed,
            "why": q.why, "answer": q.answer, "status": q.status, "reason": q.reason, "label": q.label,
            "model": q.model, "created_at": q.created_at.isoformat(),
            "decided_at": q.decided_at and q.decided_at.isoformat()}


def _ollama() -> dict:
    model = settings.LOCAL_MODELS["conceptual"]
    return {"model": model, "ready": model in local_ai.models_available()}


class DraftIn(serializers.Serializer):
    count = serializers.IntegerField(min_value=1, max_value=conceptual.MAX_PER_REQUEST, required=False, default=10)


@api_view(["GET", "POST"])
def lesson_questions(request, pk: int):
    lesson = get_object_or_404(Lesson.objects.select_related("course"), pk=pk)
    if request.method == "POST":
        from core.syllabus import lesson_label

        if lesson_label(lesson) == "no_ai":
            raise SafeError("This lesson is labelled no_ai, so no AI may read it.")
        body = _valid(DraftIn, request.data)
        job = jobs.active_job(lesson, "draft_questions") or jobs.enqueue(
            "draft_questions", {"lesson_id": lesson.pk, "count": body["count"]}, lesson=lesson)
        return Response(job_row(job))
    job = lesson.jobs.filter(kind="draft_questions").order_by("-created_at").first()
    return Response({"lesson": {"id": lesson.pk, "week": lesson.week, "title": lesson.title, "label": lesson.label,
                                "course_id": lesson.course_id, "course": lesson.course.name,
                                "has_text": len(conceptual.material(lesson)) >= 80},
                     "questions": [question_row(q) for q in lesson.concept_questions.all()],
                     "job": job and job_row(job), "ollama": _ollama()})


class DecideIn(serializers.Serializer):
    status = serializers.ChoiceField(choices=["draft", "kept", "rejected"], error_messages=NOT_ALLOWED)
    answer = serializers.IntegerField(min_value=0, max_value=3, required=False, allow_null=True)
    reason = serializers.ChoiceField(choices=[r for r, _ in ConceptQuestion.REASONS], required=False,
                                     allow_blank=True, error_messages=NOT_ALLOWED)


@api_view(["PUT"])
def question(request, pk: int):
    q = get_object_or_404(ConceptQuestion, pk=pk)
    body = _valid(DecideIn, request.data)
    conceptual.decide(q, body["status"], body.get("answer"), body.get("reason", ""))
    return Response({"question": question_row(q), "stats": conceptual.stats()})


@api_view(["GET"])
def rate(request):
    """The next draft to rate (optionally from one lesson), the running totals, and lessons that have drafts."""
    lesson_id = request.query_params.get("lesson")
    drafts = ConceptQuestion.objects.filter(status="draft").select_related("lesson")
    if lesson_id and lesson_id.isdigit():
        drafts = drafts.filter(lesson_id=int(lesson_id))
    nxt = drafts.order_by("lesson__course__name", "lesson__week", "id").first()
    lessons = (Lesson.objects.annotate(n_drafts=Count("concept_questions", filter=Q(concept_questions__status="draft")),
                                       n_kept=Count("concept_questions", filter=Q(concept_questions__status="kept")),
                                       n_total=Count("concept_questions"))
               .filter(n_total__gt=0).select_related("course").order_by("course__name", "week"))
    last = ConceptQuestion.objects.exclude(status="draft").order_by("-decided_at").first()
    return Response({"next": nxt and {**question_row(nxt), "lesson_title": nxt.lesson.title,
                                      "course": nxt.lesson.course.name, "week": nxt.lesson.week},
                     "last": last and question_row(last), "left": drafts.count(), "stats": conceptual.stats(),
                     "lessons": [{"id": x.pk, "title": x.title, "course": x.course.name, "week": x.week,
                                  "drafts": x.n_drafts, "kept": x.n_kept, "total": x.n_total} for x in lessons],
                     "ollama": _ollama()})
