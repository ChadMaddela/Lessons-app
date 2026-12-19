"""privacy_gate: the only code in the app that may use the internet.

send(request) takes one of the typed requests in privacy_gate.requests and either answers it (from the cache or the
service) or refuses it. Refused by default: an unknown request type, an extra or missing field, a value of the wrong
type, any `no_ai` text, app text that is not one of the app's fixed texts, source text that is not the stored text
of an open source, and lesson text Chad has not released for that lesson (or released before he changed the
outline). The gate builds every request body itself from the checked fields. Every request, sent or not, is logged
with field names, labels and sizes only. Keys come from .env and are never logged or shown.
"""

from __future__ import annotations

import dataclasses
import hashlib
import http.client
import json
import ssl
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from django.utils import timezone

from core.safe_errors import SafeError
from lessons_site.config import env_value
from privacy_gate import guard
from privacy_gate.labels import Text, strictest, text_hash
from privacy_gate.models import GateCache, OutgoingLog, Release
from privacy_gate.prompts import APP_TEXTS, DRAFT_INSTRUCTION, DRAFT_SCHEMA
from privacy_gate.requests import (ALLOWED, GEMINI_MODELS, HOSTS, OPEN_DOMAINS, SERVICE, GeminiDraft, OpenSearch,
                                   SourceExcerpt)

PACIFIC = ZoneInfo("America/Los_Angeles")  # Gemini daily quotas reset at midnight Pacific time
MAX_REPLY = 5 * 1024 * 1024
KEY_NAMES = {"gemini": "GEMINI_API_KEY", "tavily": "TAVILY_API_KEY"}


class Refused(SafeError):
    """The gate would not send this request. The reason is app-written and quotes no text."""

    status = 403


class QuotaWait(SafeError):
    """The daily or per-minute quota is used up; try again after resume_at."""

    status = 429

    def __init__(self, message: str, resume_at: datetime) -> None:
        super().__init__(message)
        self.resume_at = resume_at


class ServiceError(SafeError):
    status = 502


# ---------- checks ----------


def check(request) -> list[tuple[str, Text]]:
    """Every text in the request, with the field it is in, after all checks pass. Raises Refused."""
    kind = type(request)
    if kind not in ALLOWED:
        raise Refused("This kind of request is not allowed.")
    names = tuple(f.name for f in dataclasses.fields(request))
    if names != ALLOWED[kind]:
        raise Refused("The request has fields that are not on its allowed list.")
    lesson_id = request.lesson_id
    if type(lesson_id) is not int:
        raise Refused("The request has no valid lesson.")
    texts: list[tuple[str, Text]] = []
    if kind is OpenSearch:
        _tuple_of(request.query, Text, "query", 1, 6)
        texts += [("query", t) for t in request.query]
        _tuple_of(request.domains, str, "domains", 1, len(OPEN_DOMAINS))
        if not set(request.domains) <= set(OPEN_DOMAINS):
            raise Refused("Search is allowed only on the open-source sites.")
        _int(request.max_results, "max_results", 1, 10)
    else:
        if type(request.model) is not str or request.model not in GEMINI_MODELS:
            raise Refused("That model is not on the allowed list.")
        _int(request.parts, "parts", 1, 5)
        _int(request.part, "part", 1, request.parts)
        _int(request.slides, "slides", 1, 40)
        _int(request.minutes, "minutes", 1, 300)
        if type(request.want_summary) is not bool:
            raise Refused("The request has a value of the wrong type.")
        for name in ("instruction", "topic"):
            if type(getattr(request, name)) is not Text:
                raise Refused("The request has a value of the wrong type.")
            texts.append((name, getattr(request, name)))
        if request.instruction != Text(DRAFT_INSTRUCTION, "open", "app"):
            raise Refused("The drafting instruction is not the app's own.")
        for name, low in (("outcomes", 0), ("subtopics", 1)):
            _tuple_of(getattr(request, name), Text, name, low, 30)
            texts += [(name, t) for t in getattr(request, name)]
        _tuple_of(request.sources, SourceExcerpt, "sources", 0, 12)
        for s in request.sources:
            texts += _check_source(s)
    for name, t in texts:
        _check_text(t, lesson_id, name)
    return texts


def _tuple_of(value, kind, name: str, low: int, high: int) -> None:
    if type(value) is not tuple or not low <= len(value) <= high or any(type(v) is not kind for v in value):
        raise Refused(f"The field '{name}' is not a list of the allowed kind and size.")


def _int(value, name: str, low: int, high: int) -> None:
    if type(value) is not int or not low <= value <= high:
        raise Refused(f"The field '{name}' is out of range.")


def _check_source(s: SourceExcerpt) -> list[tuple[str, Text]]:
    from core.models import Source

    if type(s) is not SourceExcerpt or type(s.source_id) is not int or type(s.url) is not str or type(
            s.title) is not Text or type(s.excerpt) is not Text:
        raise Refused("A source in the request is not in the allowed form.")
    row = Source.objects.filter(pk=s.source_id).first()
    if row is None or row.label != "open" or row.domain not in OPEN_DOMAINS or row.url != s.url:
        raise Refused("A source in the request is not an open source on record.")
    for t, stored in ((s.title, row.title), (s.excerpt, row.excerpt)):
        if t.origin != f"source:{row.pk}" or t.label != "open" or t.value != stored:
            raise Refused("Source text in the request is not the stored text of that open source.")
    return [("sources", s.title), ("sources", s.excerpt)]


def _check_text(t: Text, lesson_id: int, field: str) -> None:
    if type(t) is not Text or any(type(x) is not str for x in (t.value, t.label, t.origin)):
        raise Refused("The request has a value of the wrong type.")  # a str subclass could fake equality
    if t.label == "no_ai":
        raise Refused("The request holds text labelled no_ai.")
    if t.origin == "app":
        if t.label != "open" or t.value not in APP_TEXTS:
            raise Refused("Text marked as app text is not one of the app's fixed texts.")
        return
    if t.origin.startswith("source:"):
        if field != "sources":  # source text was checked against the Sources table, and only there
            raise Refused("Source text is allowed only in the sources field.")
        return
    if t.origin == f"lesson:{lesson_id}":
        if text_hash(t.value) not in released_hashes(lesson_id):
            raise Refused("The request holds lesson text that was not released for sending.")
        return
    raise Refused("The request holds text from an unknown or different origin.")


def released_hashes(lesson_id: int) -> set[str]:
    """Hashes Chad released for this lesson, if the outline is still the one he released them from."""
    from core.models import Lesson

    lesson = Lesson.objects.filter(pk=lesson_id).first()
    if lesson is None or not lesson.outline_approved_at:
        return set()
    from core.syllabus import lesson_label, outline_hash

    if lesson_label(lesson) == "no_ai":  # even an older release is void once the lesson or its syllabus is no_ai
        return set()

    release = Release.objects.filter(lesson_id=lesson_id, revoked_at__isnull=True).first()
    if release is None or release.outline_hash != outline_hash(lesson) or release.outline_hash != \
            lesson.outline_approved_hash:
        return set()
    return set(release.hashes)


# ---------- bodies ----------


def build(request) -> tuple[str, str, dict]:
    """(service, path, JSON body), built only from checked fields."""
    if type(request) is OpenSearch:
        return "tavily", "/search", {
            "query": " ".join(t.value for t in request.query)[:400],
            "search_depth": "basic",
            "max_results": request.max_results,
            "include_domains": list(request.domains),
            "include_answer": False,
            "include_raw_content": False,
            "include_images": False,
        }
    r: GeminiDraft = request
    lines = [f"Topic: {r.topic.value}",
             f"Write {r.slides} concept slides for about {r.minutes} minutes of class "
             f"(part {r.part} of {r.parts} of this lesson).",
             "Learning outcomes of the whole lesson:", *[f"- {t.value}" for t in r.outcomes],
             "Subtopics for this part, in teaching order:", *[f"- {t.value}" for t in r.subtopics]]
    if r.sources:
        lines.append("Open sources you may cite, by id:")
        for s in r.sources:
            lines += [f"[{s.source_id}] {s.title.value} ({s.url})", s.excerpt.value]
    else:
        lines.append("No sources were given: leave every claim's source_ids empty.")
    if r.want_summary:
        lines.append("Also write 4 to 6 summary points for the end of the whole lesson.")
    else:
        lines.append("Leave summary empty.")
    return "gemini", f"/v1beta/models/{r.model}:generateContent", {
        "systemInstruction": {"parts": [{"text": r.instruction.value}]},
        "contents": [{"role": "user", "parts": [{"text": "\n".join(lines)}]}],
        "generationConfig": {"responseMimeType": "application/json", "responseSchema": DRAFT_SCHEMA,
                             "temperature": 0.4},
    }


def preview(request) -> str:
    """Exactly what the request would send, for Chad to read before he releases a lesson."""
    service, path, body = build(request)
    return json.dumps(body, ensure_ascii=False, indent=1)


# ---------- send ----------


def send(request) -> dict:
    kind = type(request).__name__
    service = SERVICE.get(type(request), "unknown")
    lesson_id = getattr(request, "lesson_id", None) if type(getattr(request, "lesson_id", None)) is int else None
    model = getattr(request, "model", "") if service == "gemini" else ""
    model = model if type(model) is str and model in GEMINI_MODELS else ("(not allowed)" if model else "")
    try:
        texts = check(request)
    except Refused as exc:
        _log(service, kind, lesson_id, "refused", reason=str(exc), model=model)
        raise
    fields = _field_summary(texts)
    service, path, body = build(request)
    raw = json.dumps(body, ensure_ascii=False, sort_keys=True).encode("utf-8")
    key = hashlib.sha256(service.encode() + b"|" + path.encode() + b"|" + raw).hexdigest()
    hit = GateCache.objects.filter(key=key).first()
    if hit is not None:
        _log(service, kind, lesson_id, "cached", fields=fields, model=model)
        return {**hit.reply, "cached": True}
    _check_budget(service, kind, lesson_id, fields, model)
    secret = env_value(KEY_NAMES[service])
    if not secret:
        _log(service, kind, lesson_id, "refused", reason=f"{KEY_NAMES[service]} is not set in .env.", fields=fields,
             model=model)
        raise Refused(f"{KEY_NAMES[service]} is not set in .env. Add it there yourself, then try again.")
    headers = {"Content-Type": "application/json"}
    if service == "gemini":
        headers["x-goog-api-key"] = secret
    else:
        headers["Authorization"] = f"Bearer {secret}"
    # logged before anything leaves; every attempt from here on counts against the quota
    row = _log(service, kind, lesson_id, "sending", fields=fields, bytes_out=len(raw), model=model, reached=True)
    try:
        status, data, retry_after = _post(HOSTS[service], path, headers, raw)
    except guard.NetworkBlocked:
        _finish(row, "failed", "Blocked by the network guard.")
        raise ServiceError("The network guard blocked the connection.") from None
    except Exception as exc:  # noqa: BLE001 - any transport failure: logged by type only, never its message
        _finish(row, "failed", f"Network or protocol error ({type(exc).__name__}).")
        raise ServiceError("Could not reach the service, or its reply was broken. Try again later.") from None
    if status == 429:
        resume = timezone.now() + timedelta(seconds=max(60, min(retry_after or 600, 3600)))
        _finish(row, "waiting", "The service said the quota is used up (429).", http_status=status)
        raise QuotaWait("The service quota is used up for now; the job will try again later.", resume)
    if status != 200:
        _finish(row, "failed", _status_reason(service, status), http_status=status, bytes_in=len(data))
        raise ServiceError(_status_reason(service, status))
    try:
        reply = _parse(service, data)
    except ServiceError as exc:
        _finish(row, "failed", str(exc), http_status=status, bytes_in=len(data))
        raise
    _finish(row, "sent", "", http_status=status, bytes_in=len(data))
    GateCache.objects.create(key=key, service=service, reply=reply)  # only complete, valid replies are kept
    return {**reply, "cached": False}


def _post(host: str, path: str, headers: dict, body: bytes) -> tuple[int, bytes, int | None]:
    """One HTTPS POST to an allowed host. No redirects are followed. Tests replace this function."""
    if host not in HOSTS.values():
        raise guard.NetworkBlocked()
    with guard.window(host):
        conn = http.client.HTTPSConnection(host, 443, timeout=90, context=ssl.create_default_context())
        try:
            conn.request("POST", path, body=body, headers=headers)
            resp = conn.getresponse()
            data = resp.read(MAX_REPLY + 1)
            retry = resp.getheader("Retry-After")
        finally:
            conn.close()
    if len(data) > MAX_REPLY:
        raise ServiceError("The reply was too large.")
    return resp.status, data, int(retry) if retry and retry.isdigit() else None


def _parse(service: str, data: bytes) -> dict:
    try:
        body = json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ServiceError("The service sent a reply that is not JSON.") from None
    if service == "tavily":
        results = []
        for r in body.get("results") or []:
            url = str(r.get("url") or "")
            if _domain(url) in OPEN_DOMAINS and url.startswith("https://"):
                results.append({"title": str(r.get("title") or "")[:300], "url": url[:500],
                                "content": str(r.get("content") or "")[:1500], "score": float(r.get("score") or 0)})
        return {"results": results}
    cands = body.get("candidates") or []
    parts = ((cands[0].get("content") or {}).get("parts") or []) if cands else []
    text = "".join(str(p.get("text") or "") for p in parts if not p.get("thought"))
    finish = str(cands[0].get("finishReason") or "") if cands else ""
    try:
        draft = json.loads(text)
    except json.JSONDecodeError:
        raise ServiceError("Gemini's reply was not the JSON that was asked for.") from None
    if finish != "STOP" or not isinstance(draft, dict) or not isinstance(draft.get("slides"), list) \
            or not draft["slides"] or not isinstance(draft.get("claims", []), list):
        raise ServiceError("Gemini's reply was cut off or empty, so it was not kept.")
    usage = body.get("usageMetadata") or {}
    return {"draft": draft, "finish": finish,
            "tokens": {k: int(usage.get(k) or 0) for k in ("promptTokenCount", "candidatesTokenCount",
                                                            "totalTokenCount")}}


def _domain(url: str) -> str:
    from urllib.parse import urlsplit  # parsing only: urllib.parse opens no connection

    return (urlsplit(url).hostname or "").lower()


def _status_reason(service: str, status: int) -> str:
    name = {"gemini": "Gemini", "tavily": "Tavily"}[service]
    if status in (401, 403):
        return f"{name} refused the key ({status}). Check {KEY_NAMES[service]} in .env."
    if status in (432, 433):
        return f"{name}: the plan's monthly credits are used up ({status})."
    if status == 400:
        return f"{name} said the request was not valid (400)."
    return f"{name} answered with an error ({status}). Try again later."


# ---------- budget ----------


def gemini_daily_limit() -> int:
    raw = env_value("GEMINI_DAILY_LIMIT")
    return int(raw) if raw and raw.isdigit() else 20  # PROMPT section 5: assume 20 a day


def tavily_monthly_limit() -> int:
    raw = env_value("TAVILY_MONTHLY_LIMIT")
    return int(raw) if raw and raw.isdigit() else 1000


def pacific_day_start(now: datetime | None = None) -> datetime:
    local = (now or timezone.now()).astimezone(PACIFIC)
    return local.replace(hour=0, minute=0, second=0, microsecond=0)


LESSON_DAILY_LIMIT = 5  # PROMPT section 5: at most 5 Gemini requests per lesson (a day, across all its drafts)


def gemini_used_today(lesson_id: int | None = None) -> int:
    """Every request that reached the transport counts, whatever the answer was (errors and 429s too)."""
    rows = OutgoingLog.objects.filter(service="gemini", reached=True, created_at__gte=pacific_day_start())
    return (rows.filter(lesson_id=lesson_id) if lesson_id is not None else rows).count()


def tavily_used_this_month() -> int:
    start = timezone.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    return OutgoingLog.objects.filter(service="tavily", reached=True, created_at__gte=start).count()


def _check_budget(service: str, kind: str, lesson_id, fields: dict, model: str) -> None:
    resume = pacific_day_start() + timedelta(days=1, minutes=5)
    if service == "gemini" and gemini_used_today() >= gemini_daily_limit():
        _log(service, kind, lesson_id, "waiting", reason="Daily Gemini limit reached.", fields=fields, model=model)
        raise QuotaWait(f"Today's {gemini_daily_limit()} Gemini requests are used; the job resumes after "
                        "midnight Pacific time.", resume)
    if service == "gemini" and gemini_used_today(lesson_id) >= LESSON_DAILY_LIMIT:
        _log(service, kind, lesson_id, "waiting", reason="This lesson's 5 Gemini requests for today are used.",
             fields=fields, model=model)
        raise QuotaWait(f"This lesson has used its {LESSON_DAILY_LIMIT} Gemini requests for today; the job "
                        "resumes after midnight Pacific time.", resume)
    if service == "tavily" and tavily_used_this_month() >= tavily_monthly_limit():
        _log(service, kind, lesson_id, "refused", reason="Monthly Tavily limit reached.", fields=fields)
        raise Refused("This month's Tavily searches are used up; drafting continues without new sources.")


# ---------- log ----------


def _field_summary(texts: list[tuple[str, Text]]) -> dict:
    out: dict[str, dict] = {}
    for name, t in texts:
        entry = out.setdefault(name, {"labels": [], "items": 0, "chars": 0})
        entry["items"] += 1
        entry["chars"] += len(t.value)
        entry["labels"].append(t.label)
    return {n: {"label": strictest(*e.pop("labels")), **e} for n, e in out.items()}


def _log(service: str, kind: str, lesson_id, status: str, reason: str = "", fields: dict | None = None,
         bytes_out: int = 0, bytes_in: int = 0, http_status: int | None = None, model: str = "",
         reached: bool = False) -> OutgoingLog:
    if model and model not in GEMINI_MODELS:
        model = "(not allowed)"  # never log a value the gate did not accept
    return OutgoingLog.objects.create(service=service[:20], kind=kind[:40], lesson_id=lesson_id, status=status,
                                      reason=reason[:200], fields=fields or {}, bytes_out=bytes_out,
                                      bytes_in=bytes_in, http_status=http_status, model=model[:60], reached=reached)


def _finish(row: OutgoingLog, status: str, reason: str, http_status: int | None = None, bytes_in: int = 0) -> None:
    row.status, row.reason, row.http_status, row.bytes_in = status, reason[:200], http_status, bytes_in
    row.save(update_fields=["status", "reason", "http_status", "bytes_in"])
