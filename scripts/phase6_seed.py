"""Dev data for the Phase 6 screen check (fake files only, in the dev teaching root).

  phase6_seed.py book          -> makes a fake textbook PDF and adds it to the library (the app's worker indexes
                                  it); prints the library id. Reuses the book if it is already there.
  phase6_seed.py lessons <n>   -> makes n lessons whose spec has claims about the fake book's topics; prints ids

Never run with TEACHING_ROOT pointing at real data: it refuses unless the root is under dev-data.
"""

from __future__ import annotations

import hashlib
import os
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "lessons_site.settings")

import django  # noqa: E402

django.setup()

from django.conf import settings  # noqa: E402

if "dev-data" not in Path(settings.TEACHING_ROOT).as_posix():
    sys.exit("TEACHING_ROOT must point at dev-data for this script.")

from django.core.files.uploadedfile import SimpleUploadedFile  # noqa: E402

from core import library  # noqa: E402
from core.folders import course_folder, lesson_folder, make_course_tree, make_lesson_folder  # noqa: E402
from core.models import Course, LibraryDoc, Lesson  # noqa: E402
from core.specs import save_spec  # noqa: E402
from core.tests import fakedocs  # noqa: E402
from core.tests.helpers import small_spec  # noqa: E402

INPUTS = REPO / "dev-data" / "phase6" / "inputs"

# one claim per topic page of the fake book, plus one the book does not cover
CLAIMS = [
    ("c1", "Two forces are added with the parallelogram law, and the resultant is the diagonal."),
    ("c2", "A free-body diagram isolates the particle and shows every force acting on it."),
    ("c3", "For a particle in equilibrium the sums of the x and y force components are zero."),
    ("c4", "The moment of a force about a point is the force times the perpendicular distance."),
    ("c5", "A couple is two equal and opposite parallel forces, and its moment is the same about every point."),
    ("c6", "The maximum static friction force is the coefficient of static friction times the normal force."),
    ("c7", "The centroid of an area is the first moment of area divided by the total area."),
    ("c8", "Zebras migrate across the savanna every year."),
]


def add_book() -> None:
    INPUTS.mkdir(parents=True, exist_ok=True)
    path = fakedocs.make_textbook(INPUTS / "fake-statics.pdf")
    data = path.read_bytes()
    found = LibraryDoc.objects.filter(sha256=hashlib.sha256(data).hexdigest()).first()
    if found:
        print(found.pk)
        return
    meta = {"title": "Fake Statics", "authors": [{"family": "Writer", "given": "Fake A."}], "year": 2024,
            "edition": "2nd", "publisher": "Fake Press"}
    doc = library.import_upload(SimpleUploadedFile(path.name, data), "book", meta)
    print(doc.pk)


def make_lessons(n: int) -> None:
    stamp = int(time.time())
    name = f"Library check {stamp}"
    course = Course.objects.create(name=name, code="Statics", term="2026-2027 Sem 2",
                                   folder=course_folder(name, "2026-2027 Sem 2"))
    make_course_tree(course.folder)
    ids = []
    for week in range(1, n + 1):
        title = f"Forces and equilibrium {week}"
        folder = lesson_folder(course.folder, week, title)
        make_lesson_folder(folder)
        lesson = Lesson.objects.create(course=course, week=week, title=title, folder=folder)
        spec = small_spec(week=week, title=title, claims=[{"id": i, "text": t} for i, t in CLAIMS])
        spec["slides"][1]["body"][0]["claim"] = "c3"
        save_spec(lesson.pk, spec, note="dev seed")
        ids.append(lesson.pk)
    print(" ".join(map(str, ids)))


if __name__ == "__main__":
    if sys.argv[1:2] == ["book"]:
        add_book()
    elif sys.argv[1:2] == ["lessons"]:
        make_lessons(int(sys.argv[2]))
    else:
        sys.exit(__doc__)
