"""API for a lesson's YouTube suggestions: confirm search words (queued for the main worker), accept or reject."""

from __future__ import annotations

from django.shortcuts import get_object_or_404
from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response

from core import jobs, videos
from core.models import Lesson, VideoSuggestion
from core.safe_errors import SafeError
from core.views import _valid, job_row
from lessons_site.config import env_value
from privacy_gate import youtube


def video_row(v: VideoSuggestion) -> dict:
    if videos.stale(v):  # API terms: no details older than 30 days
        return {"id": v.pk, "video_id": v.video_id, "title": "(details are being refreshed)", "channel": "",
                "seconds": 0, "length": "", "url": videos.url(v.video_id), "embeddable": v.embeddable,
                "status": v.status, "fetched_at": v.fetched_at.isoformat()}
    return {"id": v.pk, "video_id": v.video_id, "title": v.title, "channel": v.channel, "seconds": v.seconds,
            "length": videos.length(v.seconds), "url": videos.url(v.video_id), "embeddable": v.embeddable,
            "status": v.status, "fetched_at": v.fetched_at.isoformat()}


class SearchIn(serializers.Serializer):
    query = serializers.CharField(max_length=youtube.MAX_QUERY, trim_whitespace=True)
    confirm = serializers.BooleanField()


class DecideIn(serializers.Serializer):
    status = serializers.ChoiceField(choices=["suggested", "accepted", "rejected"])


@api_view(["GET", "POST"])
def lesson_videos(request, pk: int):
    lesson = get_object_or_404(Lesson.objects.select_related("course"), pk=pk)
    if request.method == "POST":
        body = _valid(SearchIn, request.data)
        if not body["confirm"]:
            raise SafeError("Tick the box to confirm these words may be sent to YouTube.")
        search = videos.request_search(lesson, body["query"])
        return Response(job_row(lesson.jobs.filter(kind="search_videos", payload__search_id=search.pk).get()))
    videos.purge()
    if videos.needs_refresh(lesson) and env_value(youtube.KEY_NAME) and not jobs.active_job(lesson, "refresh_videos"):
        jobs.enqueue("refresh_videos", {"lesson_id": lesson.pk}, lesson=lesson)
    job = lesson.jobs.filter(kind="search_videos").order_by("-created_at").first()
    files = lesson.outputs.filter(kind="videos").order_by("-version")
    return Response({
        "lesson": {"id": lesson.pk, "week": lesson.week, "title": lesson.title, "course_id": lesson.course_id,
                   "course": lesson.course.name},
        "default_query": videos.default_query(lesson),
        "searches": [{"query": s.query, "created_at": s.created_at.isoformat(), "sent": s.sent_at is not None}
                     for s in lesson.video_searches.all()[:5]],
        "videos": [video_row(v) for v in lesson.videos.all()],
        "files": [{"id": o.pk, "filename": o.filename, "version": o.version} for o in files],
        "key_set": bool(env_value(youtube.KEY_NAME)),
        "searches_today": youtube.used_today("YouTubeSearch"), "search_limit": youtube.search_daily_limit(),
        "terms_url": videos.YOUTUBE_TERMS,
        "job": job and job_row(job),
    })


@api_view(["PUT"])
def video_decide(request, pk: int):
    row = get_object_or_404(VideoSuggestion.objects.select_related("lesson__course"), pk=pk)
    out = videos.decide(row, _valid(DecideIn, request.data)["status"])
    return Response({**video_row(row), **out})
