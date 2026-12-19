"""Dev data for the Phase 5 screen check (fake text only, in the dev teaching root).

  phase5_seed.py lesson        -> makes a course and a week-5 lesson with an approved outline; prints the lesson id
  phase5_seed.py draft <id>    -> drafts that lesson with the test suite's fake network (no internet); the lesson
                                  must already be released in the app
  phase5_seed.py live <id>     -> releases the lesson and queues a real draft for the running app's worker (uses
                                  real Gemini requests); prints the draft id
  phase5_seed.py report <id>   -> draft status, requests used and the lesson's Outgoing log rows (no text)

Never run with TEACHING_ROOT pointing at real data: it refuses unless the root is under dev-data.
"""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "lessons_site.settings")

import django  # noqa: E402

django.setup()

from django.conf import settings  # noqa: E402

if "dev-data" not in Path(settings.TEACHING_ROOT).as_posix():
    sys.exit("TEACHING_ROOT must point at dev-data for this script.")

from core import drafting  # noqa: E402
from core.folders import course_folder, lesson_folder, make_course_tree, make_lesson_folder  # noqa: E402
from core.models import Course, Draft, Lesson  # noqa: E402
from core.syllabus import approve_outline, outline_hash  # noqa: E402
from core.tests.test_privacy import SPLIT, FakeNet  # noqa: E402
from privacy_gate import gate  # noqa: E402


def make_lesson() -> None:
    stamp = int(time.time())
    name = f"Draft check {stamp}"
    course = Course.objects.create(name=name, code="Statics", term="2026-2027 Sem 2", split=SPLIT,
                                   folder=course_folder(name, "2026-2027 Sem 2"))
    make_course_tree(course.folder)
    title = "Equilibrium of a Particle"
    folder = lesson_folder(course.folder, 5, title)
    make_lesson_folder(folder)
    lesson = Lesson.objects.create(course=course, week=5, title=title, folder=folder,
                                   outline={"outcomes": [f"Draw a free-body diagram of a particle (check {stamp})",
                                                         "Solve two-dimensional particle equilibrium"],
                                            "subtopics": ["Free-body diagrams", "Equations of equilibrium",
                                                          "Coplanar force systems", "Cables and pulleys"],
                                            "sections": SPLIT, "problems": 7, "source": "dev seed", "edited": False})
    approve_outline(lesson)
    print(lesson.pk)


def fake_draft(lesson_id: int) -> None:
    lesson = Lesson.objects.get(pk=lesson_id)
    draft = Draft.objects.create(lesson=lesson, outline_hash=outline_hash(lesson),
                                 parts_total=len(drafting.plan_parts(lesson)),
                                 data={"slides": [], "claims": [], "summary": []})
    with mock.patch.dict(os.environ, {"GEMINI_API_KEY": "fake"}), \
            mock.patch.object(gate, "_post", FakeNet()):
        drafting.run(draft.pk)
    draft.refresh_from_db()
    print(draft.status, draft.requests_used)


def live_draft(lesson_id: int) -> None:
    """Release the fake lesson and queue a real draft; the running app's worker sends it through the gate."""
    lesson = Lesson.objects.get(pk=lesson_id)
    drafting.release(lesson)
    print(drafting.start(lesson).pk)


def report(draft_id: int) -> None:
    """Status, requests used and the Outgoing log rows: counts and statuses only, no text."""
    from privacy_gate.models import OutgoingLog

    draft = Draft.objects.get(pk=draft_id)
    print("draft", draft.status, "parts", draft.parts_done,
          "of", draft.parts_total, "requests_used", draft.requests_used,
          "slides", len(draft.data.get("slides", [])), "sources", draft.sources.count(), "open", draft.sources.filter(label="open").count())
    for row in OutgoingLog.objects.filter(lesson_id=draft.lesson_id).order_by("pk"):
        labels = sorted({f.get("label") for f in row.fields.values()}) if row.fields else []
        print(row.pk, row.service, row.kind, row.status, row.http_status, row.model, "reached", row.reached,
              "out", row.bytes_out, "in", row.bytes_in, "labels", labels)


if __name__ == "__main__":
    if sys.argv[1:2] == ["lesson"]:
        make_lesson()
    elif sys.argv[1:2] == ["draft"]:
        fake_draft(int(sys.argv[2]))
    elif sys.argv[1:2] == ["live"]:
        live_draft(int(sys.argv[2]))
    elif sys.argv[1:2] == ["report"]:
        report(int(sys.argv[2]))
    else:
        sys.exit(__doc__)
