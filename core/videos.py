"""YouTube suggestions for a lesson: Chad confirms the search words, the main worker searches (privacy_gate.youtube),
and Chad accepts or rejects each video by its title, channel and length. Accepted videos go into the lesson spec
(a new version) and into Videos.html in the lesson folder (never overwriting a file he edited).

YouTube API terms: API data is kept at most 30 days unless refreshed. Suggestions not accepted are deleted after 30
days; the details of accepted videos are refreshed by the next search for the lesson once they are 25 days old.
"""

from __future__ import annotations

import html
import os
import re
from datetime import timedelta

from django.db import transaction
from django.db.models import Max
from django.utils import timezone

from core import folders, jobs
from core.models import Lesson, OutputFile, VideoSearch, VideoSuggestion
from core.safe_errors import SafeError
from core.specs import save_spec
from core.versioning import file_state, sha256_file
from privacy_gate import youtube
from privacy_gate.labels import Text
from privacy_gate.requests import YouTubeDetails, YouTubeSearch

KEEP_DAYS, REFRESH_DAYS = 30, 25
RESULTS = 10
VIDEOS_NAME = re.compile(r"^Videos(?: v(\d+))?\.html$", re.I)
YOUTUBE_TERMS = "https://www.youtube.com/t/terms"


def default_query(lesson: Lesson) -> str:
    """The lesson title without its section number, as a starting point Chad edits before anything is sent."""
    title = re.sub(r"^\s*\d+(\.\d+)*\s*", "", lesson.title)
    title = re.sub(r"\s*\(Part \d+\)\s*$", "", title, flags=re.I)
    return title.strip()[:youtube.MAX_QUERY]


def purge() -> int:
    """Delete API data older than 30 days that Chad has not accepted (accepted ones are refreshed instead)."""
    old = timezone.now() - timedelta(days=KEEP_DAYS)
    n, _ = VideoSuggestion.objects.filter(fetched_at__lt=old).exclude(status="accepted").delete()
    return n


def request_search(lesson: Lesson, query: str) -> VideoSearch:
    """Chad confirmed these words on the screen: store them and queue the search (main worker, online)."""
    query = " ".join(query.split())
    if not query or len(query) > youtube.MAX_QUERY or not youtube.plain(query):
        raise SafeError(f"Give search words of 1 to {youtube.MAX_QUERY} plain characters.")
    search = VideoSearch.objects.create(lesson=lesson, query=query)
    jobs.enqueue("search_videos", {"search_id": search.pk}, lesson=lesson)
    return search


def run_search(search_id: int) -> dict:
    search = VideoSearch.objects.select_related("lesson").get(pk=search_id)
    lesson = search.lesson
    purge()
    if search.sent_at is not None and search.found is not None:  # resumed after a quota wait: do not search again
        found = list(search.found)
    else:
        found = youtube.send(YouTubeSearch(lesson_id=lesson.pk, search_id=search.pk,
                                           query=Text(search.query, "private", f"search:{search.pk}"),
                                           max_results=RESULTS))["video_ids"]
    stale = list(lesson.videos.filter(status="accepted", fetched_at__lt=timezone.now() - timedelta(days=REFRESH_DAYS))
                 .values_list("video_id", flat=True))
    ids = list(dict.fromkeys(found + stale))[:50]
    details = youtube.send(YouTubeDetails(lesson_id=lesson.pk, video_ids=tuple(ids)))["videos"] if ids else []
    now, new = timezone.now(), 0
    by_id = {v["video_id"]: v for v in details}
    with transaction.atomic():
        for vid in ids:
            v = by_id.get(vid)
            if v is None or not v["public"]:  # gone or private: an accepted one stays listed, marked unavailable
                continue
            row, created = VideoSuggestion.objects.get_or_create(
                lesson=lesson, video_id=vid,
                defaults={"search": search, "title": v["title"], "channel": v["channel"], "seconds": v["seconds"],
                          "embeddable": v["embeddable"], "fetched_at": now})
            if not created:  # refresh the details; Chad's decision stays
                row.title, row.channel, row.seconds, row.embeddable, row.fetched_at = (
                    v["title"], v["channel"], v["seconds"], v["embeddable"], now)
                row.save(update_fields=["title", "channel", "seconds", "embeddable", "fetched_at"])
            new += created
    if stale:
        write_videos(lesson)  # refreshed titles go into the page
    return {"found": len(found), "new": new,
            "message": f"YouTube found {len(found)} video(s); {new} new to rate."}


def refresh(lesson_id: int) -> dict:
    """Fresh details for the lesson's accepted videos (YouTube API terms: refresh within 30 days)."""
    lesson = Lesson.objects.get(pk=lesson_id)
    ids = list(lesson.videos.filter(status="accepted").values_list("video_id", flat=True))[:50]
    if not ids:
        return {"message": "No accepted videos to refresh."}
    by_id = {v["video_id"]: v for v in youtube.send(YouTubeDetails(lesson_id=lesson.pk, video_ids=tuple(ids)))["videos"]}
    now = timezone.now()
    for row in lesson.videos.filter(status="accepted"):
        v = by_id.get(row.video_id)
        if v is None or not v["public"]:
            row.delete()  # gone or private on YouTube: dropped from the lesson
            continue
        row.title, row.channel, row.seconds, row.embeddable, row.fetched_at = (
            v["title"], v["channel"], v["seconds"], v["embeddable"], now)
        row.save(update_fields=["title", "channel", "seconds", "embeddable", "fetched_at"])
    write_videos(lesson)
    return {"message": f"Refreshed {len(by_id)} accepted video(s)."}


def needs_refresh(lesson: Lesson) -> bool:
    return lesson.videos.filter(status="accepted",
                                fetched_at__lt=timezone.now() - timedelta(days=REFRESH_DAYS)).exists()


def stale(row: VideoSuggestion) -> bool:
    """Details older than 30 days must not be shown (API terms) until they are refreshed."""
    return row.fetched_at < timezone.now() - timedelta(days=KEEP_DAYS)


def decide(row: VideoSuggestion, status: str) -> dict:
    if status not in ("suggested", "accepted", "rejected"):
        raise SafeError("Unknown decision.")
    if stale(row) and row.status != "accepted":
        purge()
        raise SafeError("This suggestion is more than 30 days old and was removed. Search again.")
    row.status, row.decided_at = status, (timezone.now() if status != "suggested" else None)
    row.save(update_fields=["status", "decided_at"])
    return write_videos(row.lesson)


def length(seconds: int) -> str:
    h, rest = divmod(seconds, 3600)
    m, s = divmod(rest, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def url(video_id: str) -> str:
    return f"https://www.youtube.com/watch?v={video_id}"


def _page(lesson: Lesson, accepted: list[VideoSuggestion]) -> str:
    rows = "\n".join(
        (f'<li><a href="{url(v.video_id)}">{url(v.video_id)}</a> (details are being refreshed)</li>' if stale(v) else
         f'<li><a href="{url(v.video_id)}">{html.escape(v.title)}</a> &middot; {html.escape(v.channel)} &middot; '
         f"{length(v.seconds)}</li>") for v in accepted) or "<li>No videos accepted yet.</li>"
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Videos - Week {lesson.week}: {html.escape(lesson.title)}</title>
<style>body{{font-family:Segoe UI,Arial,sans-serif;max-width:46rem;margin:2rem;line-height:1.5}}a{{color:#a6192e}}</style>
</head><body>
<h1>Videos: Week {lesson.week}, {html.escape(lesson.title)}</h1>
<p>{html.escape(lesson.course.name)}. Videos chosen by the instructor. Source: YouTube
(<a href="{YOUTUBE_TERMS}">YouTube Terms of Service</a>).</p>
<ol>
{rows}
</ol>
</body></html>
"""


def write_videos(lesson: Lesson) -> dict:
    """Spec videos (new version, if they changed) and Videos.html: rewritten only if the app's last copy is untouched,
    otherwise the next version is written next to it."""
    accepted = list(lesson.videos.filter(status="accepted").order_by("decided_at", "id"))
    videos = [{"video_id": v.video_id, "url": url(v.video_id)} if stale(v) else
              {"video_id": v.video_id, "title": v.title, "channel": v.channel, "seconds": v.seconds,
               "url": url(v.video_id)} for v in accepted]
    if lesson.spec and lesson.spec.get("videos", []) != videos:
        save_spec(lesson.pk, {**lesson.spec, "videos": videos}, note=f"videos: {len(videos)} accepted")
        lesson.refresh_from_db()
    folder = folders.make_lesson_folder(lesson.folder)
    text = _page(lesson, accepted)
    last = lesson.outputs.filter(kind="videos").order_by("-version").first()
    if last is not None and file_state(last) == "unchanged" and (folder / last.filename).read_text(
            encoding="utf-8") == text:
        return {"filename": last.filename, "accepted": len(videos)}
    if last is not None and file_state(last) == "unchanged":
        target, version = folder / last.filename, last.version  # the app's own, untouched copy: update it
    else:  # first page, or Chad edited/moved the last one: never overwrite, write the next version
        on_disk = [int(m.group(1) or 1) for p in folder.iterdir() if (m := VIDEOS_NAME.match(p.name))]
        recorded = lesson.outputs.filter(kind="videos").aggregate(m=Max("version"))["m"] or 0
        version = max([recorded, *on_disk, 0]) + 1
        target = folder / ("Videos.html" if version == 1 else f"Videos v{version}.html")
        if target.exists():
            raise SafeError(f"{target.name} is already in the lesson folder and is not the app's; it was left alone.")
    tmp = target.with_name(target.name + ".part")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    os.replace(tmp, target)
    if last is not None and target.name == last.filename:
        last.sha256, last.size, last.spec_version = sha256_file(target), target.stat().st_size, lesson.spec_version
        last.save(update_fields=["sha256", "size", "spec_version"])
    else:
        OutputFile.objects.create(lesson=lesson, kind="videos", version=version, filename=target.name,
                                  sha256=sha256_file(target), size=target.stat().st_size,
                                  spec_version=lesson.spec_version, slide_count=0, checks=[])
    return {"filename": target.name, "accepted": len(videos)}
