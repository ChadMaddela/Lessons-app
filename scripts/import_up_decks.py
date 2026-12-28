"""Put the University Physics decks (built by scripts/build_up1.py) into the app.

Each chapter becomes a course ("University Physics 1 - 01 Units and Measurement"; a course holds at most 18 weeks,
so a whole volume cannot be one course). Each section becomes a lesson: its spec from specs/<book>/ is saved as spec v1
and its deck is copied into the lesson folder as "Slides v1.pptx" (the repository copy stays where it is). The decks
are from open (CC BY 4.0) LibreTexts copies, so lessons are labelled open.

  import_up_decks.py [up1|up2 ...]     (default: both books)

Safe to run again: a chapter course that already exists is skipped. Prints counts only.
"""

from __future__ import annotations

import json
import os
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "lessons_site.settings")

import django  # noqa: E402

django.setup()

from django.db import transaction  # noqa: E402
from pptx import Presentation  # noqa: E402

from core import folders  # noqa: E402
from core.models import Course, Lesson, OutputFile  # noqa: E402
from core.specs import save_spec  # noqa: E402
from core.versioning import sha256_file  # noqa: E402

BOOKS = {"up1": "University Physics 1", "up2": "University Physics 2"}
TERM = "LibreTexts decks"


def import_book(key: str) -> tuple[int, int, int]:
    """Returns (courses made, lessons made, chapters skipped because they were already there)."""
    catalog = json.loads((REPO / "assets" / key / "catalog.json").read_text(encoding="utf-8"))
    sections = catalog["sections"]
    courses = lessons = skipped = 0
    for chap in catalog["chapters"]:
        chap_folder = "".join(ch for ch in f"{chap['number']:02d} {chap['title']}" if ch not in '<>:"/\\|?*').strip()
        specs = REPO / "specs" / key / chap_folder
        decks = REPO / "assets" / key / "decks" / chap_folder
        mine = [s for s in sections if s["chapter"] == chap["number"] and (specs / f"{s['id']}.json").is_file()]
        if not mine:
            continue
        name = f"{BOOKS[key]} - {chap_folder}"
        if Course.objects.filter(name=name, term=TERM).exists():
            skipped += 1
            continue
        with transaction.atomic():
            course = Course.objects.create(name=name, code="Physics", term=TERM, weeks=len(mine),
                                           folder=folders.course_folder(name, TERM))
            folders.make_course_tree(course.folder)
            courses += 1
            for week, sec in enumerate(mine, 1):
                title = f"{sec['id']} {sec['title']}"
                lesson = Lesson.objects.create(course=course, week=week, title=title, label="open",
                                               folder=folders.lesson_folder(course.folder, week, title))
                data = json.loads((specs / f"{sec['id']}.json").read_text(encoding="utf-8"))
                save_spec(lesson.pk, {**data, "week": week}, note="imported from the University Physics build")
                lesson.refresh_from_db()
                deck = next(decks.glob(f"{sec['id']} *.pptx"), None)
                if deck is not None:
                    target = folders.make_lesson_folder(lesson.folder) / "Slides v1.pptx"
                    shutil.copy2(deck, target)
                    OutputFile.objects.create(lesson=lesson, kind="slides", version=1, filename=target.name,
                                              sha256=sha256_file(target), size=target.stat().st_size,
                                              spec_version=lesson.spec_version,
                                              slide_count=len(Presentation(str(target)).slides))
                lessons += 1
    return courses, lessons, skipped


if __name__ == "__main__":
    keys = sys.argv[1:] or list(BOOKS)
    for key in keys:
        if key not in BOOKS:
            sys.exit(__doc__)
        made, n, skipped = import_book(key)
        print(f"{key}: {made} chapter courses, {n} lessons with slides; {skipped} chapters already there")
