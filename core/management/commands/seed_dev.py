"""Fill the development data folder with the Statics course and the week 4 lesson (hand-written spec)."""

import json
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from core import folders
from core.models import Course, Lesson
from core.specs import save_spec
from lessons_site.config import REPO

SPEC = REPO / "specs" / "statics-week04-equilibrium-particle-2d.json"


class Command(BaseCommand):
    help = "Create the sample course and lesson. Works only when the data folder is inside ./dev-data."

    def handle(self, *args, **options):
        root = Path(settings.TEACHING_ROOT).resolve()
        if (REPO / "dev-data").resolve() not in root.parents:
            raise CommandError("seed_dev only runs on a data folder inside ./dev-data.")
        rel = folders.course_folder("Engineering Mechanics - Statics", "2026-2027 Sem 2")
        course, _ = Course.objects.get_or_create(
            name="Engineering Mechanics - Statics", term="2026-2027 Sem 2",
            defaults={"code": "Statics", "folder": rel})
        folders.make_course_tree(course.folder)
        spec = json.loads(SPEC.read_text(encoding="utf-8"))
        lesson = Lesson.objects.filter(course=course, week=spec["week"]).first()
        if lesson is None:
            lrel = folders.lesson_folder(course.folder, spec["week"], spec["title"])
            lesson = Lesson.objects.create(course=course, week=spec["week"], title=spec["title"], folder=lrel)
            folders.make_lesson_folder(lrel)
        if lesson.spec_version == 0:
            save_spec(lesson.pk, spec, "imported from specs/ (sample)")
            lesson.refresh_from_db()
        self.stdout.write(f"Course {course.pk}, lesson {lesson.pk} (week {lesson.week}), spec v{lesson.spec_version}")
