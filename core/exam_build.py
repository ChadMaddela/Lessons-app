"""Build an exam: Set A and Set B Word files and their keys, re-checked from disk, never overwriting a file."""

from __future__ import annotations

import os
import random
import re
from datetime import timedelta
from pathlib import Path

from django.db import transaction
from django.db.models import Max
from django.utils import timezone

from core import folders
from core.models import Exam, OutputFile, ProblemUse
from core.problem_templates import is_approved
from core.rewording import reword, summary
from core.safe_errors import SafeError
from core.versioning import sha256_file
from engine.exams.docx_writer import write_exam, write_key
from engine.exams.sets import ExamSpec, ItemSpec, build_sets, param_key, set_record, table_of_specifications
from engine.exams.verify import verify_set
from engine.problems import REGISTRY
from lessons_site.config import app_dir

RECENT_DAYS = 365  # problems used in this course within a year are skipped


def spec_for(exam: Exam) -> ExamSpec:
    return ExamSpec(course=exam.course.name, title=exam.title, term=exam.course.term,
                    instructor=exam.course.instructor, fmt=exam.fmt, seed=exam.seed,
                    items=[ItemSpec(i["template"], int(i["count"]), int(i["points"])) for i in exam.items])


def file_names(exam: Exam, label: str, version: int) -> tuple[str, str]:
    stem = folders.safe_name(exam.name, 40)
    return f"{stem} Set {label} v{version}.docx", f"{stem} Set {label} Key v{version}.docx"


def next_version(exam: Exam, folder: Path) -> int:
    recorded = exam.outputs.aggregate(m=Max("version"))["m"] or 0
    pattern = re.compile(rf"^{re.escape(folders.safe_name(exam.name, 40))} Set [A-Z]( Key)? v(\d+)\.docx$", re.I)
    on_disk = [int(m.group(2)) for p in folder.iterdir() if (m := pattern.match(p.name))] if folder.is_dir() else []
    return max([recorded, *on_disk]) + 1


def build_exam(exam_id: int, new_numbers: bool = False, reworded: bool = False) -> dict:
    exam = Exam.objects.select_related("course").get(pk=exam_id)
    blocked = [i["template"] for i in exam.items if not is_approved(i["template"])]
    if blocked:
        names = ", ".join(REGISTRY[b].title if b in REGISTRY else b for b in blocked)
        raise SafeError(f"Not signed off yet, so it cannot go in an exam: {names}. "
                        "Sign it off on the Problem templates screen first.")
    if new_numbers:
        exam.seed = random.SystemRandom().randrange(1, 10**12)
        exam.save(update_fields=["seed"])

    since = timezone.now() - timedelta(days=RECENT_DAYS)
    avoid = set(ProblemUse.objects.filter(course=exam.course, created_at__gte=since)
                .exclude(exam=exam).values_list("key", flat=True))
    spec = spec_for(exam)
    sets = build_sets(spec, avoid)
    wording = []
    if reworded:  # an exam is course-wide, so its text is treated as private (never no_ai: templates are code)
        for items in sets.values():
            for x in items:
                r = reword(x.problem.text, "private", x.seed)
                x.problem.text = r.text
                wording.append(r)
    tos = table_of_specifications(spec, sets)

    folder = folders.resolve(exam.folder)
    folder.mkdir(parents=True, exist_ok=True)
    work = app_dir(folders.root()) / "work" / f"exam-{exam.pk}"
    work.mkdir(parents=True, exist_ok=True)

    built: list[tuple[str, str, Path]] = []  # (set label, kind, temporary path)
    problems: list[str] = []
    for label, items in sets.items():
        exam_tmp = write_exam(spec, label, items, work / f"set-{label}.docx", work / "figures")
        key_tmp = write_key(spec, label, items, tos, work / f"set-{label}-key.docx")
        problems += [f"Set {label}: {p}" for p in verify_set(set_record(items), exam_tmp, key_tmp, spec.fmt)]
        built += [(label, "exam", exam_tmp), (label, "key", key_tmp)]
    if problems:
        raise SafeError("The answer-key check failed, so nothing was saved: " + "; ".join(problems[:5]))

    version = next_version(exam, folder)
    while any((folder / n).exists() for label in sets for n in file_names(exam, label, version)):
        version += 1
    with transaction.atomic():
        outputs = []
        for label, kind, tmp in built:
            exam_name, key_name = file_names(exam, label, version)
            final = folder / (exam_name if kind == "exam" else key_name)
            os.rename(tmp, final)  # refuses to replace an existing file on Windows
            outputs.append(OutputFile.objects.create(
                exam=exam, set_label=label, kind=kind, version=version, filename=final.name,
                sha256=sha256_file(final), size=final.stat().st_size, spec_version=0,
                slide_count=0, checks=[]))
        exam.sets = {label: set_record(items) for label, items in sets.items()}
        exam.save(update_fields=["sets"])
        ProblemUse.objects.filter(exam=exam).delete()
        ProblemUse.objects.bulk_create([
            ProblemUse(course=exam.course, exam=exam, set_label=label, key=param_key(x.template, x.problem.params))
            for label, items in sets.items() for x in items])
    return {"skipped": False, "version": version, "files": [o.filename for o in outputs],
            "message": f"Built Set {' and Set '.join(sets)} v{version}. Every key was re-checked from the saved "
                       "files: no wrong key." + summary(wording)}
