"""API for the Lesson draft review, Sources and Outgoing log screens."""

from __future__ import annotations

from django.shortcuts import get_object_or_404
from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response

from core import drafting
from core.models import Draft, Lesson, Source
from core.views import _valid
from lessons_site.config import env_value
from privacy_gate import gate
from privacy_gate.models import OutgoingLog

RATE_LIMIT_PAGE = "https://aistudio.google.com/rate-limit?timeRange=last-28-days"


def source_row(s: Source) -> dict:
    return {"id": s.pk, "url": s.url, "domain": s.domain, "title": s.title, "publisher": s.publisher,
            "licence": s.licence, "licence_note": s.licence_note, "credit": s.credit, "noncommercial": s.noncommercial,
            "label": s.label, "excerpt": s.excerpt, "retrieved_at": s.retrieved_at.isoformat()}


def draft_row(d: Draft) -> dict:
    return {"id": d.pk, "status": d.status, "message": d.message, "requests_used": d.requests_used,
            "max_requests": drafting.MAX_REQUESTS, "parts_done": d.parts_done, "parts_total": d.parts_total,
            "data": {k: d.data.get(k, []) for k in ("slides", "claims", "summary")}, "flags": d.flags,
            "revision": d.revision, "sources": [source_row(s) for s in d.sources.all()],
            "created_at": d.created_at.isoformat(), "approved_at": d.approved_at and d.approved_at.isoformat(),
            "spec_version": d.spec_version}


def budget() -> dict:
    return {"gemini_used_today": gate.gemini_used_today(), "gemini_daily_limit": gate.gemini_daily_limit(),
            "tavily_used_month": gate.tavily_used_this_month(), "tavily_monthly_limit": gate.tavily_monthly_limit(),
            "gemini_key_set": bool(env_value("GEMINI_API_KEY")), "tavily_key_set": bool(env_value("TAVILY_API_KEY")),
            "rate_limit_page": RATE_LIMIT_PAGE}


def draft_page(lesson: Lesson) -> dict:
    job = lesson.jobs.filter(kind="draft_lesson", status__in=["queued", "running", "waiting"]).first()
    draft = lesson.drafts.first()
    return {"lesson": {"id": lesson.pk, "week": lesson.week, "title": lesson.title, "course_id": lesson.course_id,
                       "for_sale": lesson.for_sale, "spec_version": lesson.spec_version},
            "release": drafting.release_state(lesson), "draft": draft and draft_row(draft),
            "job": job and {"id": job.pk, "status": job.status, "run_after": job.run_after and job.run_after.isoformat(),
                            "error": job.error},
            "budget": budget()}


@api_view(["GET", "POST"])
def lesson_draft(request, pk: int):
    """GET the draft screen; POST starts a draft (the outline must be released)."""
    lesson = get_object_or_404(Lesson, pk=pk)
    if request.method == "POST":
        drafting.start(lesson)
    return Response(draft_page(lesson))


class ReleaseIn(serializers.Serializer):
    ok_to_send = serializers.BooleanField()


@api_view(["POST", "DELETE"])
def lesson_release(request, pk: int):
    lesson = get_object_or_404(Lesson, pk=pk)
    if request.method == "DELETE":
        drafting.revoke(lesson)
    else:
        body = _valid(ReleaseIn, request.data)
        if not body["ok_to_send"]:
            raise drafting.SafeError("Tick “OK to send” to release this outline.")
        drafting.release(lesson)
    return Response(draft_page(lesson))


class ForSaleIn(serializers.Serializer):
    for_sale = serializers.BooleanField()


@api_view(["POST"])
def lesson_for_sale(request, pk: int):
    lesson = get_object_or_404(Lesson, pk=pk)
    lesson.for_sale = _valid(ForSaleIn, request.data)["for_sale"]
    lesson.save(update_fields=["for_sale", "updated_at"])
    for d in lesson.drafts.filter(status="ready"):
        d.flags = drafting.review_flags(d)
        d.save(update_fields=["flags"])
    return Response(draft_page(lesson))


class DraftIn(serializers.Serializer):
    revision = serializers.IntegerField(min_value=0)
    data = serializers.DictField()


@api_view(["PUT"])
def draft_detail(request, pk: int):
    draft = get_object_or_404(Draft, pk=pk)
    body = _valid(DraftIn, request.data)
    drafting.save_review(draft, body["data"], body["revision"])
    return Response(draft_page(draft.lesson))


@api_view(["POST"])
def draft_approve(request, pk: int):
    draft = get_object_or_404(Draft.objects.select_related("lesson", "lesson__course"), pk=pk)
    drafting.approve(draft)
    return Response(draft_page(draft.lesson))


@api_view(["GET"])
def sources(request):
    return Response({"sources": [source_row(s) for s in Source.objects.all()]})


@api_view(["GET"])
def outgoing(request):
    rows = OutgoingLog.objects.all()[:300]
    return Response({"budget": budget(), "rows": [
        {"id": r.pk, "created_at": r.created_at.isoformat(), "service": r.service, "kind": r.kind,
         "lesson_id": r.lesson_id, "status": r.status, "reason": r.reason, "fields": r.fields,
         "bytes_out": r.bytes_out, "bytes_in": r.bytes_in, "http_status": r.http_status, "model": r.model}
        for r in rows]})
