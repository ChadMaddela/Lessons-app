"""Syllabus imports, the topic table, approval into lessons, and lesson outlines.

Rules: the uploaded file is kept as "00 Syllabus/Syllabus vN.ext" (never overwritten) and starts `private`.
Approval never touches a lesson that already has a spec or an outline Chad edited; it reports what it kept.
Errors name the problem, never syllabus text.
"""

from __future__ import annotations

import hashlib
import json
import re
import zipfile
from pathlib import Path

from django.conf import settings
from django.db import transaction
from django.utils import timezone

from core import folders
from core.models import Course, Lesson, SyllabusImport
from core.safe_errors import SafeError
from core.versioning import sha256_file
from engine.syllabus.fit import default_split, fit, split_problems
from engine.syllabus.read import read
from privacy_gate.labels import strictest

ROW_FIELDS = ["week_from", "week_to", "kind", "topic", "subtopics", "outcomes", "hours"]
MAX_UNZIPPED = 200 * 1024 * 1024  # a .docx larger than this unpacked is refused (zip bomb guard)
SYLLABUS_DIR = "00 Syllabus"


# ---------- course plan (weeks, minutes and the split of a class) ----------


def course_split(course: Course) -> list[dict]:
    return course.split or default_split(course.minutes_per_class)


def check_split(split: list[dict], minutes: int) -> None:
    total = sum(p["minutes"] for p in split)
    if total != minutes:
        raise SafeError(f"The parts of a class add up to {total} min, but a class is {minutes} min.")


def problems_in(split: list[dict]) -> int:
    part = next((p for p in split if "problem" in p["part"].lower()), None)
    return split_problems(part["minutes"]) if part else 0


# ---------- upload ----------


def _check_file(upload) -> str:
    ext = Path(upload.name or "").suffix.lower()
    if ext == ".doc":
        raise SafeError("Old Word files (.doc) cannot be read. Open it in Word and save it as .docx.")
    if ext not in (".docx", ".pdf"):
        raise SafeError("Upload the syllabus as a Word (.docx) or PDF file.")
    if upload.size > settings.SYLLABUS_UPLOAD_MAX_BYTES:
        raise SafeError(f"The file is larger than {settings.SYLLABUS_UPLOAD_MAX_BYTES // (1024 * 1024)} MB.")
    head = upload.read(5)
    upload.seek(0)
    if ext == ".pdf" and head != b"%PDF-":
        raise SafeError("This file is named .pdf but is not a PDF.")
    if ext == ".docx" and head[:2] != b"PK":
        raise SafeError("This file is named .docx but is not a Word file.")
    return ext


def _check_docx(path: Path) -> None:
    try:
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
            if "word/document.xml" not in names:
                raise SafeError("This file is named .docx but is not a Word document.")
            if sum(i.file_size for i in z.infolist()) > MAX_UNZIPPED:
                raise SafeError("This Word file unpacks to an unusually large size, so it was not read.")
    except zipfile.BadZipFile:
        raise SafeError("This Word file is damaged and cannot be opened.") from None


def _next_version(course: Course) -> int:
    last = course.syllabi.order_by("-version").first()
    n = (last.version if last else 0) + 1
    base = folders.resolve(f"{course.folder}/{SYLLABUS_DIR}")
    while any((base / f"Syllabus v{n}{ext}").exists() for ext in (".docx", ".pdf")):
        n += 1
    return n


def import_upload(course: Course, upload) -> SyllabusImport:
    ext = _check_file(upload)
    base = folders.resolve(f"{course.folder}/{SYLLABUS_DIR}")
    base.mkdir(parents=True, exist_ok=True)
    version = _next_version(course)
    path = base / f"Syllabus v{version}{ext}"
    with open(path, "xb") as fh:  # "x": never replaces a file
        for chunk in upload.chunks():
            fh.write(chunk)
    try:
        if ext == ".docx":
            _check_docx(path)
        reading = read(path)
    except SafeError:
        path.unlink(missing_ok=True)
        raise
    except Exception:  # the message could quote the file; say only what happened
        path.unlink(missing_ok=True)
        raise SafeError("Could not read this file. It may be damaged or password-protected.") from None
    return SyllabusImport.objects.create(
        course=course, version=version, file_type=ext[1:], filename=path.name, sha256=sha256_file(path),
        size=path.stat().st_size, parsed=reading.rows, rows=reading.rows, notes=reading.notes)


def start_by_hand(course: Course) -> SyllabusImport:
    last = course.syllabi.order_by("-version").first()
    return SyllabusImport.objects.create(course=course, version=(last.version if last else 0) + 1,
                                         file_type="manual", notes=["Started by hand."])


# ---------- the topic table ----------


def save_rows(imp: SyllabusImport, rows: list[dict], revision: int) -> SyllabusImport:
    with transaction.atomic():
        fresh = SyllabusImport.objects.select_for_update().get(pk=imp.pk)
        if fresh.revision != revision:
            raise SafeError("This table was changed in another window. Reload it, then make your change again.")
        seen = set()
        for i, r in enumerate(rows, 1):
            if r["week_from"] and r["week_to"] and r["week_to"] < r["week_from"]:
                r["week_from"], r["week_to"] = r["week_to"], r["week_from"]
            if not r["id"] or r["id"] in seen:
                r["id"] = f"n{fresh.revision + 1}-{i}"
            seen.add(r["id"])
        fresh.rows = rows
        fresh.revision += 1
        fresh.save(update_fields=["rows", "revision"])
    return fresh


def corrections(parsed: list[dict], rows: list[dict]) -> int:
    """Changed fields, plus rows added or deleted, since the file was read."""
    now = {r["id"]: r for r in rows}
    count = 0
    for old in parsed:
        new = now.pop(old["id"], None)
        count += 1 if new is None else sum(old.get(f) != new.get(f) for f in ROW_FIELDS)
    return count + len(now)


def plan_for(imp: SyllabusImport) -> tuple[list[dict], list[str]]:
    course = imp.course
    return fit(imp.rows, course.weeks, course.minutes_per_class)


def _hash(value) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def approval_hash(imp: SyllabusImport) -> str:
    c = imp.course
    return _hash({"rows": imp.rows, "weeks": c.weeks, "minutes": c.minutes_per_class, "split": course_split(c)})


def approval_state(imp: SyllabusImport) -> str | None:
    if not imp.approved_at:
        return None
    return "approved" if approval_hash(imp) == imp.approved_hash else "changed since approval"


# ---------- approval into lessons ----------


def lesson_label(lesson: Lesson) -> str:
    """The lesson's own label, made stricter by the syllabus its outline came from (derived items inherit)."""
    labels = [lesson.label]
    m = re.fullmatch(r"syllabus v(\d+)", str((lesson.outline or {}).get("source", "")))
    if m:
        imp = SyllabusImport.objects.filter(course_id=lesson.course_id, version=int(m[1])).first()
        labels.append(imp.label if imp else "private")
    return strictest(*labels)


def _new_outline(entry: dict, course: Course, version: int) -> dict:
    split = course_split(course)
    return {"outcomes": entry["outcomes"], "subtopics": entry["subtopics"], "sections": split,
            "problems": problems_in(split), "source": f"syllabus v{version}", "edited": False}


def approve(imp: SyllabusImport) -> dict:
    plan, _flags = plan_for(imp)
    lessons = [p for p in plan if p["kind"] == "lesson"]
    if not lessons:
        raise SafeError("There are no lesson weeks to approve. Add topics with a week and the kind “lesson”.")
    course = imp.course
    applied = {"created": [], "updated": [], "outline_added": [], "kept_spec": [], "kept_edited": [],
               "not_in_plan": []}
    with transaction.atomic():
        existing = {lesson.week: lesson for lesson in course.lessons.select_for_update()}
        for entry in lessons:
            week = entry["week"]
            outline = _new_outline(entry, course, imp.version)
            title = entry["title"][:200] or f"Week {week}"
            lesson = existing.get(week)
            if lesson is None:
                rel = folders.lesson_folder(course.folder, week, title)
                Lesson.objects.create(course=course, week=week, title=title, folder=rel, outline=outline,
                                      outline_revision=1, label=strictest("private", imp.label))
                folders.make_lesson_folder(rel)
                applied["created"].append(week)
            elif lesson.outline is None:  # made by hand: keep its title, add the outline
                lesson.outline, lesson.outline_revision = outline, lesson.outline_revision + 1
                lesson.label = strictest(lesson.label, imp.label)
                lesson.save(update_fields=["outline", "outline_revision", "label", "updated_at"])
                applied["outline_added"].append(week)
            elif lesson.outline.get("edited"):
                applied["kept_edited"].append(week)
            elif lesson.spec_version > 0:
                applied["kept_spec"].append(week)
            else:  # both title and outline came from an earlier syllabus approval: replace them
                changed = lesson.title != title or lesson.outline != outline
                if changed:
                    lesson.title, lesson.outline = title, outline
                    lesson.label = strictest(lesson.label, imp.label)
                    lesson.outline_revision += 1
                    lesson.outline_approved_at, lesson.outline_approved_hash = None, ""
                    lesson.save()
                    applied["updated"].append(week)
        planned = {p["week"] for p in lessons}
        applied["not_in_plan"] = sorted(w for w in existing if w not in planned)
        imp.approved_at, imp.approved_hash, imp.applied = timezone.now(), approval_hash(imp), applied
        imp.save(update_fields=["approved_at", "approved_hash", "applied"])
    return applied


# ---------- outlines ----------


def outline_hash(lesson: Lesson) -> str:
    return _hash({"title": lesson.title, "outline": lesson.outline})


def outline_state(lesson: Lesson) -> str:
    if lesson.outline is None:
        return "none"
    if not lesson.outline_approved_at:
        return "draft"
    return "approved" if outline_hash(lesson) == lesson.outline_approved_hash else "changed since approval"


def save_outline(lesson: Lesson, title: str, outline: dict, revision: int) -> Lesson:
    check_split(outline["sections"], lesson.course.minutes_per_class)
    with transaction.atomic():
        fresh = Lesson.objects.select_for_update().select_related("course").get(pk=lesson.pk)
        if fresh.outline_revision != revision:
            raise SafeError("This outline was changed in another window. Reload it, then make your change again.")
        source = (fresh.outline or {}).get("source", "typed in")
        fresh.outline = {**outline, "source": source, "edited": True}
        if fresh.spec_version == 0:
            fresh.title = title
        fresh.outline_revision += 1
        fresh.save()
    return fresh


def approve_outline(lesson: Lesson) -> Lesson:
    if lesson.outline is None:
        raise SafeError("This lesson has no outline yet.")
    check_split(lesson.outline["sections"], lesson.course.minutes_per_class)
    if not lesson.outline.get("subtopics"):
        raise SafeError("Add at least one subtopic before approving the outline.")
    lesson.outline_approved_at, lesson.outline_approved_hash = timezone.now(), outline_hash(lesson)
    lesson.save(update_fields=["outline_approved_at", "outline_approved_hash", "updated_at"])
    return lesson
