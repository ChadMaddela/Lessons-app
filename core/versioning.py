"""Versioned output files. The app never overwrites a file: each build writes the next version.

A stored SHA-256 per file tells whether the user edited it after it was made (state "edited").
"""

from __future__ import annotations

import hashlib
import os
import re
from pathlib import Path

from django.db.models import Max

from core import folders
from core.models import Lesson, OutputFile
from core.safe_errors import SafeError
from engine.checks import check_deck
from engine.deck import build_deck
from engine.spec import Lesson as LessonSpec
from engine.template import TEMPLATE_PATH, build_template
from lessons_site.config import app_dir

SLIDES_NAME = re.compile(r"^Slides v(\d+)\.pptx$", re.IGNORECASE)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def output_path(out: OutputFile) -> Path:
    owner = out.lesson if out.lesson_id else out.exam
    return folders.resolve(owner.folder) / out.filename


def file_state(out: OutputFile) -> str:
    """'unchanged', 'edited' (bytes differ from what the app wrote) or 'missing'."""
    path = output_path(out)
    if not path.is_file():
        return "missing"
    return "unchanged" if sha256_file(path) == out.sha256 else "edited"


def next_version(lesson: Lesson, folder: Path) -> int:
    """One more than any version the app recorded or any 'Slides vN.pptx' already in the folder."""
    recorded = lesson.outputs.filter(kind="slides").aggregate(m=Max("version"))["m"] or 0
    on_disk = [int(m.group(1)) for p in folder.iterdir() if (m := SLIDES_NAME.match(p.name))] if folder.is_dir() else []
    return max([recorded, *on_disk]) + 1


def template_path() -> Path:
    return TEMPLATE_PATH if TEMPLATE_PATH.is_file() else build_template()


def build_slides(lesson_id: int, force: bool = False) -> dict:
    """Build the lesson's deck as the next version. Skips when the newest deck is untouched and up to date."""
    lesson = Lesson.objects.select_related("course").get(pk=lesson_id)
    if not lesson.spec:
        raise SafeError("This lesson has no spec yet. Import one first.")
    latest = lesson.outputs.filter(kind="slides").order_by("-version").first()
    if (latest and not force and latest.spec_version == lesson.spec_version
            and file_state(latest) == "unchanged"):
        return {"skipped": True, "version": latest.version,
                "message": f"Slides v{latest.version} is already up to date with spec v{lesson.spec_version}."}

    spec = LessonSpec.model_validate(lesson.spec)
    folder = folders.make_lesson_folder(lesson.folder)
    work = app_dir(folders.root()) / "work" / f"lesson-{lesson.pk}"
    work.mkdir(parents=True, exist_ok=True)

    version = next_version(lesson, folder)
    tmp = work / f"build-v{version}.pptx"
    report = build_deck(spec, template_path(), tmp, work)
    problems = check_deck(tmp)
    while True:  # os.rename refuses to replace an existing file on Windows: nothing is ever overwritten
        final = folder / f"Slides v{version}.pptx"
        try:
            os.rename(tmp, final)
            break
        except FileExistsError:
            version += 1

    out = OutputFile.objects.create(
        lesson=lesson, kind="slides", version=version, filename=final.name, sha256=sha256_file(final),
        size=final.stat().st_size, spec_version=lesson.spec_version, slide_count=report.slides, checks=problems)
    return {"skipped": False, "version": out.version, "output_id": out.pk, "slides": report.slides,
            "splits": len(report.splits), "checks": problems,
            "message": f"Built Slides v{out.version} from spec v{lesson.spec_version}."}
