"""YouTube Data API v3 through privacy_gate: search.list and videos.list with an API key, nothing else.

What may leave the PC: the search words Chad confirmed for one lesson on the Videos screen (a VideoSearch row, used
once), and video ids YouTube itself returned. The gate refuses any other type, field or value, logs every request
with sizes only, keeps the key out of URLs and logs (it goes in the x-goog-api-key header), and stops at the daily
budget (search.list has its own bucket of 100 calls a day; quotas reset at midnight Pacific time).
Replies are not cached here: API data is stored only as VideoSuggestion rows, refreshed or deleted within 30 days.
"""

from __future__ import annotations

import dataclasses
import http.client
import json
import re
import ssl
import urllib.parse
from datetime import timedelta

from django.utils import timezone

from lessons_site.config import env_value
from privacy_gate import guard
from privacy_gate.gate import MAX_REPLY, QuotaWait, Refused, ServiceError, _finish, _log, pacific_day_start
from privacy_gate.labels import Text
from privacy_gate.models import OutgoingLog
from privacy_gate.requests import HOSTS, YOUTUBE_ALLOWED, YouTubeDetails, YouTubeSearch

KEY_NAME = "YOUTUBE_API_KEY"
VIDEO_ID = re.compile(r"^[A-Za-z0-9_-]{11}$")
MAX_QUERY = 100
DETAILS_DAILY_LIMIT = 500  # videos.list costs 1 unit from the shared 10,000: a generous cap


def plain(text: str) -> bool:
    """No control or format characters (newlines, DEL, bidi overrides, zero-width marks)."""
    import unicodedata

    return all(unicodedata.category(c) not in ("Cc", "Cf") for c in text)


def search_daily_limit() -> int:
    raw = env_value("YOUTUBE_DAILY_LIMIT")
    return int(raw) if raw and raw.isdigit() else 100  # PROMPT section 5: 100 searches a day


def used_today(kind: str) -> int:
    return OutgoingLog.objects.filter(service="youtube", kind=kind, reached=True,
                                      created_at__gte=pacific_day_start()).count()


def check(request) -> dict:
    """The log's field summary, after every check passes. Raises Refused."""
    kind = type(request)
    if kind not in YOUTUBE_ALLOWED:
        raise Refused("This kind of request is not allowed.")
    if tuple(f.name for f in dataclasses.fields(request)) != YOUTUBE_ALLOWED[kind]:
        raise Refused("The request has fields that are not on its allowed list.")
    if type(request.lesson_id) is not int:
        raise Refused("The request has no valid lesson.")
    if kind is YouTubeDetails:
        ids = request.video_ids
        if type(ids) is not tuple or not 1 <= len(ids) <= 50 or any(type(v) is not str or not VIDEO_ID.match(v)
                                                                   for v in ids):
            raise Refused("The video ids are not in the allowed form.")
        from core.models import VideoSearch, VideoSuggestion

        known = set(VideoSuggestion.objects.filter(lesson_id=request.lesson_id).values_list("video_id", flat=True))
        for found in VideoSearch.objects.filter(lesson_id=request.lesson_id, found__isnull=False).values_list(
                "found", flat=True):
            known.update(v for v in found if isinstance(v, str))
        if not set(ids) <= known:
            raise Refused("Only video ids YouTube returned for this lesson may be sent.")
        return {"video_ids": {"label": "open", "items": len(ids), "chars": sum(map(len, ids))}}
    from core.models import VideoSearch

    q = request.query
    if type(request.search_id) is not int or type(request.max_results) is not int or \
            not 1 <= request.max_results <= 25:
        raise Refused("The request has a value out of range.")
    if type(q) is not Text or any(type(x) is not str for x in (q.value, q.label, q.origin)):
        raise Refused("The request has a value of the wrong type.")
    row = VideoSearch.objects.filter(pk=request.search_id, lesson_id=request.lesson_id).first()
    if row is None or row.sent_at is not None or q.origin != f"search:{row.pk}" or q.value != row.query:
        raise Refused("Only search words you confirmed for this lesson, once, may be sent.")
    if not q.value.strip() or len(q.value) > MAX_QUERY or not plain(q.value):
        raise Refused("The search words are empty, too long or hold control characters.")
    return {"query": {"label": "released", "items": 1, "chars": len(q.value)}}


def build(request) -> tuple[str, str]:
    """(kind, path with query string), built only from checked fields. The key is not in it."""
    if type(request) is YouTubeDetails:
        params = {"part": "snippet,contentDetails,status", "id": ",".join(request.video_ids)}
        return "YouTubeDetails", "/youtube/v3/videos?" + urllib.parse.urlencode(params)
    params = {"part": "snippet", "q": request.query.value, "type": "video", "maxResults": request.max_results,
              "safeSearch": "strict", "relevanceLanguage": "en", "videoEmbeddable": "true"}
    return "YouTubeSearch", "/youtube/v3/search?" + urllib.parse.urlencode(params)


def send(request) -> dict:
    kind_name = type(request).__name__ if type(request) in YOUTUBE_ALLOWED else "unknown"
    lesson_id = getattr(request, "lesson_id", None)
    lesson_id = lesson_id if type(lesson_id) is int else None
    try:
        fields = check(request)
    except Refused as exc:
        _log("youtube", kind_name, lesson_id, "refused", reason=str(exc))
        raise
    kind, path = build(request)
    limit = search_daily_limit() if kind == "YouTubeSearch" else DETAILS_DAILY_LIMIT
    if used_today(kind) >= limit:
        _log("youtube", kind, lesson_id, "waiting", reason="Daily YouTube limit reached.", fields=fields)
        raise QuotaWait(f"Today's {limit} YouTube requests of this kind are used; try again after midnight "
                        "Pacific time.", pacific_day_start() + timedelta(days=1, minutes=5))
    secret = env_value(KEY_NAME)
    if not secret:
        _log("youtube", kind, lesson_id, "refused", reason=f"{KEY_NAME} is not set in .env.", fields=fields)
        raise Refused(f"{KEY_NAME} is not set in .env. Add it there yourself, then try again.")
    if kind == "YouTubeSearch":
        from core.models import VideoSearch

        VideoSearch.objects.filter(pk=request.search_id).update(sent_at=timezone.now())  # one use only
    row = _log("youtube", kind, lesson_id, "sending", fields=fields, bytes_out=len(path), reached=True)
    try:
        status, data = _get(HOSTS["youtube"], path, {"x-goog-api-key": secret, "Accept": "application/json"})
    except guard.NetworkBlocked:
        _finish(row, "failed", "Blocked by the network guard.")
        raise ServiceError("The network guard blocked the connection.") from None
    except Exception as exc:  # noqa: BLE001 - logged by type only
        _finish(row, "failed", f"Network or protocol error ({type(exc).__name__}).")
        raise ServiceError("Could not reach YouTube, or its reply was broken. Try again later.") from None
    if status != 200:
        reason = (f"YouTube refused the key or the quota is used ({status}). Check {KEY_NAME} in .env."
                  if status in (401, 403) else f"YouTube answered with an error ({status}).")
        _finish(row, "failed", reason, http_status=status, bytes_in=len(data))
        raise ServiceError(reason)
    try:
        reply = _parse(kind, data)
    except ServiceError as exc:
        _finish(row, "failed", str(exc), http_status=status, bytes_in=len(data))
        raise
    _finish(row, "sent", "", http_status=status, bytes_in=len(data))
    if kind == "YouTubeSearch":  # the gate's own record of what YouTube returned: the only ids details may ask for
        from core.models import VideoSearch

        VideoSearch.objects.filter(pk=request.search_id).update(found=reply["video_ids"])
    return reply


def _get(host: str, path: str, headers: dict) -> tuple[int, bytes]:
    """One HTTPS GET to the YouTube API host. No redirects are followed. Tests replace this function."""
    if host != HOSTS["youtube"]:
        raise guard.NetworkBlocked()
    with guard.window(host):
        conn = http.client.HTTPSConnection(host, 443, timeout=30, context=ssl.create_default_context())
        try:
            conn.request("GET", path, headers=headers)
            resp = conn.getresponse()
            data = resp.read(MAX_REPLY + 1)
        finally:
            conn.close()
    if len(data) > MAX_REPLY:
        raise ServiceError("YouTube's reply was too large.")
    return resp.status, data


_DURATION = re.compile(r"^P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?$")


def seconds(iso: str) -> int:
    """ISO 8601 duration from contentDetails.duration (e.g. PT12M5S) in seconds; 0 if unreadable."""
    m = _DURATION.match(iso or "")
    if not m:
        return 0
    d, h, mi, s = (int(x or 0) for x in m.groups())
    return ((d * 24 + h) * 60 + mi) * 60 + s


def _parse(kind: str, data: bytes) -> dict:
    try:
        body = json.loads(data.decode("utf-8"))
        items = body["items"]
        if not isinstance(items, list):
            raise TypeError
        if kind == "YouTubeSearch":
            ids = [it["id"]["videoId"] for it in items if isinstance(it, dict)
                   and (it.get("id") or {}).get("kind") == "youtube#video"]
            return {"video_ids": [v for v in ids if isinstance(v, str) and VIDEO_ID.match(v)]}
        videos = []
        for it in items:
            if not isinstance(it, dict) or not VIDEO_ID.match(str(it.get("id", ""))):
                continue
            sn, cd, st = it.get("snippet") or {}, it.get("contentDetails") or {}, it.get("status") or {}
            videos.append({"video_id": it["id"], "title": str(sn.get("title", ""))[:300],
                           "channel": str(sn.get("channelTitle", ""))[:200],
                           "seconds": seconds(str(cd.get("duration", ""))),
                           "embeddable": bool(st.get("embeddable", True)),
                           "public": st.get("privacyStatus", "public") == "public"})
        return {"videos": videos}
    except (UnicodeDecodeError, json.JSONDecodeError, KeyError, TypeError):
        raise ServiceError("YouTube sent a reply in an unexpected form.") from None
