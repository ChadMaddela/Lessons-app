"""Drafting a lesson's concept slides with Gemini, only through privacy_gate.

Flow: Chad approves the outline, reads exactly what would leave the PC and releases it (privacy_gate.Release). A job
searches the open-source sites once (Tavily) and asks Gemini for the concept slides in at most 4 parts, saving after
each part, so a quota stop resumes where it left off. At most 5 Gemini requests per lesson. Gemini writes slide text,
notes and claims; code checks every reply (numbers, equations, source ids), writes the references from the Sources
table, and makes the lesson spec only when Chad approves the reviewed draft.
"""

from __future__ import annotations

import math
import re

from django.db import transaction
from django.utils import timezone
from pydantic import BaseModel, Field, ValidationError

from core.models import Draft, Lesson, Source
from core.safe_errors import SafeError
from core.specs import save_spec
from core.syllabus import lesson_label, outline_hash, outline_state
from privacy_gate import gate
from privacy_gate.labels import Text, app_text, text_hash
from privacy_gate.models import Release
from privacy_gate.prompts import DRAFT_INSTRUCTION
from privacy_gate.requests import GEMINI_MODELS, OPEN_DOMAINS, GeminiDraft, OpenSearch, SourceExcerpt

MAX_REQUESTS = 5  # PROMPT section 5: at most 5 Gemini requests per lesson
MAX_PARTS = 4  # leaves one request for a retry
SUBTOPICS_PER_PART = 3
MAX_SOURCES = 6
NUMBER_UNIT = re.compile(r"\d+(?:[.,]\d+)?\s*(?:N|kN|MN|lb|kip|m|mm|cm|km|kg|g|s|Pa|kPa|MPa|GPa|J|W|%|°|deg|degrees)"
                         r"(?![A-Za-z])")
# in an equation, 0, 1 and 2 are symbolic (= 0, \frac{1}{2}, x^2); a decimal or a number of 2+ digits is data
EQ_NUMBER = re.compile(r"\d+\.\d+|(?<![_^{\w.])\d{2,}|(?<![_^{\w.])[3-9](?![\w}])")


# ---------- release ----------


def release_items(lesson: Lesson) -> list[dict]:
    """The lesson texts a draft would send, exactly as they would be sent."""
    outline = lesson.outline or {}
    items = [{"field": "Topic", "text": lesson.title}]
    items += [{"field": "Outcome", "text": o} for o in outline.get("outcomes", []) if o.strip()]
    items += [{"field": "Subtopic", "text": s} for s in outline.get("subtopics", []) if s.strip()]
    return items


def release_state(lesson: Lesson) -> dict:
    hashes = gate.released_hashes(lesson.pk)
    items = release_items(lesson)
    return {"outline": outline_state(lesson), "released": bool(hashes) and all(
        text_hash(i["text"]) in hashes for i in items), "items": items,
            "search_domains": list(OPEN_DOMAINS), "models": list(GEMINI_MODELS)}


def release(lesson: Lesson) -> Release:
    if outline_state(lesson) != "approved":
        raise SafeError("Approve this lesson's outline first; only an approved outline can be released.")
    if lesson_label(lesson) == "no_ai":
        raise SafeError("This lesson is labelled no_ai, so none of its text can go to an AI service.")
    with transaction.atomic():
        Release.objects.filter(lesson=lesson, revoked_at__isnull=True).update(revoked_at=timezone.now())
        return Release.objects.create(lesson=lesson, hashes=[text_hash(i["text"]) for i in release_items(lesson)],
                                      outline_hash=outline_hash(lesson))


def revoke(lesson: Lesson) -> None:
    Release.objects.filter(lesson=lesson, revoked_at__isnull=True).update(revoked_at=timezone.now())


# ---------- plan ----------


def concept_section(outline: dict) -> dict:
    sections = outline.get("sections") or []
    found = next((s for s in sections if "concept" in s["part"].lower()), None)
    return found or max(sections, key=lambda s: s["minutes"], default={"part": "Concepts", "minutes": 75,
                                                                        "slides": 25})


def plan_parts(lesson: Lesson) -> list[dict]:
    """Subtopics in order, split into at most MAX_PARTS parts; concept slides and minutes shared by subtopic count."""
    outline = lesson.outline or {}
    subs = [s for s in outline.get("subtopics", []) if s.strip()]
    if not subs:
        raise SafeError("This outline has no subtopics to draft.")
    k = min(MAX_PARTS, max(1, math.ceil(len(subs) / SUBTOPICS_PER_PART)))
    size = math.ceil(len(subs) / k)
    chunks = [subs[i:i + size] for i in range(0, len(subs), size)]
    section = concept_section(outline)
    slides = max(len(chunks), int(section.get("slides") or round(section["minutes"] / 3)))
    minutes = max(len(chunks), int(section["minutes"]))
    return [{"subtopics": c, "slides": max(1, round(slides * len(c) / len(subs))),
             "minutes": max(1, round(minutes * len(c) / len(subs)))} for c in chunks]


# ---------- start and run ----------


def start(lesson: Lesson) -> Draft:
    from core.jobs import enqueue

    if not release_state(lesson)["released"]:
        raise SafeError("Release this lesson's outline for sending first (the OK to send box).")
    active = lesson.drafts.filter(status__in=["drafting", "waiting"]).first()
    if active:
        return active
    draft = Draft.objects.create(lesson=lesson, outline_hash=outline_hash(lesson), parts_total=len(plan_parts(lesson)),
                                 data={"slides": [], "claims": [], "summary": []})
    enqueue("draft_lesson", {"draft_id": draft.pk}, lesson=lesson)
    return draft


def run(draft_id: int) -> dict:
    draft = Draft.objects.select_related("lesson", "lesson__course").get(pk=draft_id)
    if draft.status not in ("drafting", "waiting"):
        return {"draft_id": draft.pk, "status": draft.status}
    lesson = draft.lesson
    draft.status, draft.message = "drafting", ""
    draft.save(update_fields=["status", "message"])
    try:
        if outline_hash(lesson) != draft.outline_hash:
            raise SafeError("The outline changed after this draft started. Start a new draft.")
        parts = plan_parts(lesson)
        if not draft.data.get("searched"):
            _search(draft, lesson)
        for i in range(draft.parts_done, len(parts)):
            reply = _ask(draft, lesson, parts, i)
            _merge(draft, i + 1, reply.get("draft") or {})
            draft.parts_done = i + 1
            draft.save()
        draft.flags = review_flags(draft)
        draft.status, draft.message = "ready", ""
        draft.save()
    except gate.QuotaWait as exc:
        draft.status, draft.message = "waiting", str(exc)[:300]
        draft.save()
        raise
    except Exception as exc:
        from core.safe_errors import safe_message

        draft.status, draft.message = "failed", safe_message(exc)[:300]
        draft.save()
        raise
    return {"draft_id": draft.pk, "status": draft.status, "requests": draft.requests_used}


def _lesson_text(lesson: Lesson, value: str) -> Text:
    return Text(value, lesson_label(lesson), f"lesson:{lesson.pk}")


def _search(draft: Draft, lesson: Lesson) -> None:
    request = OpenSearch(lesson_id=lesson.pk, query=(_lesson_text(lesson, lesson.title), app_text("statics")),
                         domains=OPEN_DOMAINS, max_results=MAX_SOURCES)
    try:
        results = gate.send(request)["results"]
    except SafeError as exc:  # Refused or ServiceError: app-written text only
        draft.data["search_note"] = f"No open sources: {exc}"[:300]
        results = []
    for r in results:
        source = record_source(r)
        if source is not None:
            draft.sources.add(source)
    draft.data["searched"] = True
    draft.save()


def record_source(result: dict) -> Source | None:
    """A licence record for an open-source search result. LibreTexts licences vary by page, so a page that is not
    an OpenStax copy is kept as non-commercial until Chad checks it."""
    from urllib.parse import urlsplit  # parsing only

    url, title = result["url"], (result.get("title") or "").strip() or result["url"]
    domain = (urlsplit(url).hostname or "").lower()
    if domain not in OPEN_DOMAINS:
        raise SafeError("A search result came from a site that is not on the open list.")
    openstax_copy = "openstax" in (url + " " + title).lower()
    if domain == "openstax.org":
        publisher, licence, note, nc = "OpenStax", "CC BY 4.0", "", False
    elif openstax_copy:
        publisher, licence, note, nc = "LibreTexts", "CC BY 4.0", "LibreTexts copy of an OpenStax book.", False
    else:
        publisher, licence, note, nc = ("LibreTexts", "See page", "LibreTexts licences vary by page; check the "
                                        "page before reusing figures. Treated as non-commercial until checked.", True)
    credit = f"“{title[:200]}”, {publisher}, {url}" + (f", {licence}" if licence != "See page" else "")
    existing = Source.objects.filter(url=url[:500]).first()
    if existing is not None:  # a search never changes a record: not its label, licence or text
        return existing if existing.label == "open" else None
    return Source.objects.create(url=url[:500], domain=domain, title=title[:300], publisher=publisher,
                                 licence=licence, licence_note=note, credit=credit[:300], noncommercial=nc,
                                 label="open", excerpt=(result.get("content") or "")[:1200])


def _ask(draft: Draft, lesson: Lesson, parts: list[dict], i: int) -> dict:
    part = parts[i]
    outline = lesson.outline or {}
    sources = tuple(SourceExcerpt(source_id=s.pk, title=Text(s.title, "open", f"source:{s.pk}"), url=s.url,
                                  excerpt=Text(s.excerpt, "open", f"source:{s.pk}"))
                    for s in draft.sources.filter(label="open").order_by("pk")[:MAX_SOURCES])
    last_error: Exception | None = None
    for model in GEMINI_MODELS:  # the backup model only if the first one fails
        if draft.requests_used >= MAX_REQUESTS:
            raise SafeError(f"This lesson has used its {MAX_REQUESTS} Gemini requests. Review what was drafted, "
                            "or start a new draft tomorrow.")
        request = GeminiDraft(
            lesson_id=lesson.pk, model=model, part=i + 1, parts=len(parts),
            instruction=Text(DRAFT_INSTRUCTION, "open", "app"), topic=_lesson_text(lesson, lesson.title),
            outcomes=tuple(_lesson_text(lesson, o) for o in outline.get("outcomes", []) if o.strip()),
            subtopics=tuple(_lesson_text(lesson, s) for s in part["subtopics"]),
            slides=min(40, part["slides"]), minutes=min(300, part["minutes"]), sources=sources,
            want_summary=i == len(parts) - 1)
        try:
            reply = gate.send(request)
        except gate.ServiceError as exc:
            draft.requests_used += 1  # counted: it may have reached Google
            draft.save(update_fields=["requests_used"])
            last_error = exc
            continue
        if not reply.get("cached"):
            draft.requests_used += 1
            draft.save(update_fields=["requests_used"])
        return reply
    raise last_error or SafeError("Gemini did not answer.")


# ---------- reply checks ----------


def _s(value, limit: int = 300) -> str:
    return " ".join(str(value or "").split())[:limit]


def _merge(draft: Draft, part_no: int, reply: dict) -> None:
    allowed = set(draft.sources.values_list("pk", flat=True))
    claim_ids: dict[str, str] = {}
    claims = []
    for n, c in enumerate(reply.get("claims") or [], 1):
        if not isinstance(c, dict) or not _s(c.get("text")):
            continue
        new_id = f"p{part_no}c{n}"
        claim_ids[str(c.get("id"))] = new_id
        ids = [x for x in (c.get("source_ids") or []) if isinstance(x, int)]
        claims.append({"id": new_id, "text": _s(c.get("text")), "source_ids": [x for x in ids if x in allowed],
                       "dropped_sources": len([x for x in ids if x not in allowed]), "status": "pending"})
    slides = []
    for n, sl in enumerate(reply.get("slides") or [], 1):
        if not isinstance(sl, dict) or not _s(sl.get("title")):
            continue
        points = []
        for p in (sl.get("points") or [])[:7]:
            if not isinstance(p, dict):
                continue
            text, eq = _s(p.get("text")), _s(p.get("eq"), 200)
            if text or eq:
                points.append({"text": text, "eq": eq, "claim": claim_ids.get(str(p.get("claim")))})
        slides.append({"id": f"p{part_no}s{n}", "part": part_no, "title": _s(sl.get("title"), 120),
                       "subtopic": _s(sl.get("subtopic"), 200), "points": points, "discuss": _s(sl.get("discuss")),
                       "ask": _s(sl.get("ask")), "simply": _s(sl.get("simply")), "diagram": _s(sl.get("diagram")),
                       "keep": True})
    draft.data["slides"] = [s for s in draft.data.get("slides", []) if s.get("part") != part_no] + slides
    draft.data["claims"] = [c for c in draft.data.get("claims", []) if not c["id"].startswith(f"p{part_no}c")] + claims
    summary = [_s(x, 200) for x in (reply.get("summary") or []) if _s(x)]
    if summary:
        draft.data["summary"] = summary[:8]


def _eq_ok(eq: str) -> bool:
    from engine.omml import latex_to_omath, prepare_latex

    try:
        latex_to_omath(prepare_latex(eq))
        return True
    except Exception:  # noqa: BLE001 - any failure means "cannot be typeset"; the text is not logged
        return False


def review_flags(draft: Draft) -> list[dict]:
    """App-written checks for Chad's review. Flags name slides and claims, not their text."""
    lesson = draft.lesson
    flags: list[dict] = []
    claims = {c["id"]: c for c in draft.data.get("claims", [])}
    for s in draft.data.get("slides", []):
        if not s.get("keep", True):
            continue
        for p in s["points"]:
            if NUMBER_UNIT.search(p.get("text", "")) or EQ_NUMBER.search(p.get("eq", "")):
                flags.append({"where": s["id"], "text": "Has a number: check it. Numbers in a lesson come from "
                                                        "the problem solvers, never from Gemini."})
            if p.get("eq") and not _eq_ok(p["eq"]):
                flags.append({"where": s["id"], "text": "An equation cannot be typeset; correct its LaTeX."})
            if p.get("claim") and p["claim"] not in claims:
                p["claim"] = None
    for c in claims.values():
        if not c["source_ids"]:
            flags.append({"where": c["id"], "text": "No open source supports this claim yet."})
        if c.get("dropped_sources"):
            flags.append({"where": c["id"], "text": "Gemini cited a source it was not given; that citation was "
                                                    "removed."})
        if NUMBER_UNIT.search(c["text"]):
            flags.append({"where": c["id"], "text": "Has a number: check it."})
    covered = " ".join((s.get("subtopic", "") + " " + s["title"]).lower() for s in draft.data.get("slides", [])
                       if s.get("keep", True))
    for sub in (lesson.outline or {}).get("subtopics", []):
        words = [w for w in re.findall(r"[a-z]{4,}", sub.lower())][:3]
        if words and not any(w in covered for w in words):
            flags.append({"where": "lesson", "text": f"Subtopic {_sub_index(lesson, sub)} may have no slide."})
    if draft.data.get("search_note"):
        flags.append({"where": "lesson", "text": draft.data["search_note"]})
    if lesson.for_sale and draft.sources.filter(noncommercial=True).exists():
        flags.append({"where": "lesson", "text": "This lesson is marked for sale, but a source is non-commercial "
                                                 "(or its licence is not checked yet)."})
    flags.append({"where": "lesson", "text": "No problem template fits this topic yet: the worked-problem time "
                                             "becomes one placeholder slide. Add problems before teaching."})
    return flags


def _sub_index(lesson: Lesson, sub: str) -> int:
    return (lesson.outline or {}).get("subtopics", []).index(sub) + 1


# ---------- review ----------


class PointIn(BaseModel):
    model_config = {"extra": "forbid"}
    text: str = Field(default="", max_length=300)
    eq: str = Field(default="", max_length=200)
    claim: str | None = None


class SlideIn(BaseModel):
    model_config = {"extra": "forbid"}
    id: str
    part: int
    title: str = Field(min_length=1, max_length=120)
    subtopic: str = Field(default="", max_length=200)
    points: list[PointIn] = Field(max_length=12)
    discuss: str = Field(default="", max_length=300)
    ask: str = Field(default="", max_length=300)
    simply: str = Field(default="", max_length=300)
    diagram: str = Field(default="", max_length=300)
    keep: bool = True


class ClaimIn(BaseModel):
    model_config = {"extra": "forbid"}
    id: str
    text: str = Field(min_length=1, max_length=300)
    source_ids: list[int]
    dropped_sources: int = 0
    status: str = Field(pattern="^(pending|accepted|rejected)$")


class ReviewIn(BaseModel):
    model_config = {"extra": "forbid"}
    slides: list[SlideIn] = Field(max_length=80)
    claims: list[ClaimIn] = Field(max_length=200)
    summary: list[str] = Field(default=[], max_length=10)


def save_review(draft: Draft, data: dict, revision: int) -> Draft:
    if draft.status != "ready":
        raise SafeError("Only a finished draft can be edited.")
    try:
        review = ReviewIn.model_validate(data)
    except ValidationError:
        raise SafeError("The draft could not be saved: some fields are missing or too long.") from None
    with transaction.atomic():
        fresh = Draft.objects.select_for_update().get(pk=draft.pk)
        if fresh.revision != revision:
            raise SafeError("This draft changed since you opened it. Reload and make your edit again.")
        allowed = set(fresh.sources.values_list("pk", flat=True))
        old_claims = {c["id"]: c for c in fresh.data.get("claims", [])}
        claims = []
        for c in review.claims:
            if c.id not in old_claims:
                raise SafeError("The draft has a claim the app did not make.")
            claims.append({**c.model_dump(), "source_ids": [x for x in c.source_ids if x in allowed]})
        fresh.data = {**fresh.data, "slides": [s.model_dump() for s in review.slides], "claims": claims,
                      "summary": [" ".join(x.split())[:200] for x in review.summary if x.strip()]}
        fresh.revision += 1
        fresh.flags = review_flags(fresh)
        fresh.save()
    return fresh


# ---------- approve: draft -> lesson spec ----------


def approve(draft: Draft) -> dict:
    lesson = draft.lesson
    if draft.status != "ready":
        raise SafeError("Only a finished draft can be approved.")
    if outline_hash(lesson) != draft.outline_hash:
        raise SafeError("The outline changed after this draft was made. Start a new draft.")
    pending = [c for c in draft.data.get("claims", []) if c["status"] == "pending"]
    if pending:
        raise SafeError(f"Accept or reject every claim first ({len(pending)} still to check).")
    spec = build_spec(draft)
    row = save_spec(lesson.pk, spec, note=f"from approved draft {draft.pk}", base_version=lesson.spec_version)
    draft.status, draft.approved_at, draft.spec_version = "approved", timezone.now(), row.version
    draft.save(update_fields=["status", "approved_at", "spec_version"])
    return {"spec_version": row.version}


def _notes(*lines: tuple[str, str]) -> str:
    return "\n".join(f"• {k}: {v}" for k, v in lines if v) or "• Discuss: (add your key points)."


def build_spec(draft: Draft) -> dict:
    lesson = draft.lesson
    course = lesson.course
    outline = lesson.outline or {}
    outcomes = [o for o in outline.get("outcomes", []) if o.strip()]
    if not outcomes:
        raise SafeError("Add at least one outcome to the outline before approving the draft.")
    accepted = {c["id"]: c for c in draft.data.get("claims", []) if c["status"] == "accepted"}
    rejected = {c["id"] for c in draft.data.get("claims", []) if c["status"] == "rejected"}
    sources = {s.pk: s for s in draft.sources.all()}
    used = sorted({sid for c in accepted.values() for sid in c["source_ids"] if sid in sources})
    references = [{"id": f"src{pk}", "kind": "web", "authors": [], "year": None, "title": sources[pk].title,
                   "publisher": sources[pk].publisher, "url": sources[pk].url, "label": "open",
                   "licence": sources[pk].licence, "credit": sources[pk].credit} for pk in used]
    claims = [{"id": c["id"], "text": c["text"], "sources": [f"src{x}" for x in c["source_ids"] if x in sources],
               "status": "suggested" if c["source_ids"] else "unsourced"} for c in accepted.values()]

    sections, slides_by_section = [], []
    concept_slides = [s for s in draft.data.get("slides", []) if s.get("keep", True)]
    if not concept_slides:
        raise SafeError("Keep at least one drafted slide.")
    split = outline.get("sections") or []
    close_index = next((i for i, p in enumerate(split) if re.search(r"summar|referenc", p["part"].lower())),
                       len(split) - 1)
    for i, part in enumerate(split):
        name = part["part"].lower()
        sid = f"sec{i + 1}"
        sections.append({"id": sid, "title": part["part"][:80], "minutes": part["minutes"]})
        made: list[dict] = []
        if re.search(r"title|outcome|recap|intro", name):
            made.append({"layout": "title", "title": lesson.title, "subtitle": f"Week {lesson.week}",
                         "notes": _notes(("Discuss", "say what today's lesson is for and where it is used"),
                                         ("Simply", "one sentence on why this topic matters"))})
            made.append({"layout": "content", "title": "What you will be able to do",
                         "body": [{"text": o} for o in outcomes],
                         "notes": _notes(("Discuss", "read each outcome aloud"),
                                         ("Ask", "which of these sounds hardest?"))})
        elif "concept" in name:
            for s in concept_slides:
                body = []
                for p in s["points"]:
                    claim = p.get("claim")
                    if claim in rejected:
                        continue
                    link = claim if claim in accepted else None
                    if p.get("text"):
                        body.append({"text": p["text"], "claim": link})
                    if p.get("eq"):
                        body.append({"eq": p["eq"]})
                notes = _notes(("Discuss", s["discuss"]), ("Ask", s["ask"]), ("Simply", s["simply"]),
                               ("Diagram idea", s.get("diagram", "")))
                made.append({"layout": "content", "title": s["title"], "body": body, "notes": notes})
        elif "problem" in name:
            n = outline.get("problems") or 0
            made.append({"layout": "section", "title": "Worked problems",
                         "subtitle": f"{n} problems" if n else None,
                         "notes": _notes(("Discuss", f"work {n} problems here, in stages; no problem template "
                                                     "fits this topic yet, so add them before class"))})
        elif "quiz" in name:
            made.append({"layout": "section", "title": "Quiz", "subtitle": f"{part['minutes']} minutes",
                         "notes": _notes(("Discuss", "quiz questions arrive in a later phase; use your own quiz "
                                                     "for now"))})
        elif re.search(r"summar", name):
            points = draft.data.get("summary") or [s["title"] for s in concept_slides][:6]
            made.append({"layout": "summary", "title": "Summary", "body": [{"text": p} for p in points],
                         "notes": _notes(("Ask", "which idea from today will you use first?"),
                                         ("Simply", "say the one rule to remember"))})
        if not made and i != close_index:  # every part of the class needs a slide to hold its minutes
            made.append({"layout": "section", "title": part["part"][:80],
                         "notes": _notes(("Discuss", "plan this part of the class"))})
        slides_by_section.append((sid, part["minutes"], made))
    unsourced = sum(1 for c in claims if c["status"] == "unsourced")
    refs_slide = {"layout": "references", "title": "References",
                  "notes": _notes(("Discuss", "sources were suggested by search and accepted by you; none is "
                                              "checked page by page yet"),
                                  ("Note", f"{unsourced} claim(s) have no source yet") if unsourced else ("", ""))}
    slides = []
    n = 0
    close_sid = slides_by_section[close_index][0]
    for sid, minutes, made in slides_by_section:
        members = made + ([refs_slide] if sid == close_sid else [])
        per = minutes / len(members) if members else 0
        for m in members:
            if m is refs_slide:
                continue
            n += 1
            slides.append({"id": f"s{n:02d}", "section": sid, "minutes": per,
                           **{k: v for k, v in m.items() if v is not None}})
    n += 1
    close_minutes = slides_by_section[close_index][1]
    close_count = len(slides_by_section[close_index][2]) + 1
    slides.append({"id": f"s{n:02d}", "section": close_sid, "minutes": close_minutes / close_count, **refs_slide})
    return {"schema_version": 1, "spec_version": lesson.spec_version + 1,
            "course": {"code": course.code or course.name[:20], "title": course.name, "term": course.term,
                       "instructor": course.instructor},
            "week": lesson.week, "title": lesson.title, "minutes": course.minutes_per_class, "outcomes": outcomes,
            "sections": sections, "slides": slides, "claims": claims, "problems": [], "diagrams": [],
            "quiz_items": [], "videos": [], "references": references}
