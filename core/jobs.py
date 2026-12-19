"""Background jobs: a table in SQLite and one worker process (python manage.py run_worker). No Celery or Redis."""

from __future__ import annotations

import logging
import time
from collections.abc import Callable

from django.db import transaction
from django.utils import timezone

from core.models import Job, Lesson
from core.safe_errors import code_location, safe_message
from core.exam_build import build_exam
from core.versioning import build_slides

log = logging.getLogger("core.worker")
MAX_ATTEMPTS = 3

HANDLERS: dict[str, Callable[[dict], dict]] = {
    "build_slides": lambda p: build_slides(int(p["lesson_id"]), force=bool(p.get("force", False))),
    "build_exam": lambda p: build_exam(int(p["exam_id"]), new_numbers=bool(p.get("new_numbers", False))),
}


def enqueue(kind: str, payload: dict, lesson: Lesson | None = None) -> Job:
    if kind not in HANDLERS:
        raise ValueError(f"unknown job kind {kind}")
    return Job.objects.create(kind=kind, payload=payload, lesson=lesson)


def active_exam_job(exam_id: int) -> Job | None:
    return (Job.objects.filter(kind="build_exam", payload__exam_id=exam_id, status__in=["queued", "running"])
            .order_by("created_at").first())


def active_job(lesson: Lesson, kind: str) -> Job | None:
    return lesson.jobs.filter(kind=kind, status__in=["queued", "running"]).order_by("created_at").first()


def requeue_interrupted() -> int:
    """Jobs left 'running' by a worker that stopped: try again, up to MAX_ATTEMPTS."""
    n = 0
    for job in Job.objects.filter(status="running"):
        if job.attempts < MAX_ATTEMPTS:
            job.status, job.started_at = "queued", None
        else:
            job.status, job.error, job.finished_at = "failed", "Stopped part-way too many times.", timezone.now()
        job.save()
        n += 1
    return n


def claim_next() -> Job | None:
    """Take the oldest queued job. The conditional UPDATE makes the claim safe if two workers ever run."""
    with transaction.atomic():
        job = Job.objects.filter(status="queued").order_by("created_at", "id").first()
        if job is None:
            return None
        claimed = Job.objects.filter(pk=job.pk, status="queued").update(
            status="running", started_at=timezone.now(), attempts=job.attempts + 1)
    if not claimed:
        return None
    job.refresh_from_db()
    return job


def run_job(job: Job) -> Job:
    try:
        job.result = HANDLERS[job.kind](job.payload)
        job.status = "done"
    except Exception as exc:  # noqa: BLE001 - every failure is recorded on the job, safely
        job.status, job.error, job.where = "failed", safe_message(exc)[:600], code_location(exc.__traceback__)[:600]
    job.finished_at = timezone.now()
    job.save()
    log.info("job %s %s: %s", job.pk, job.kind, job.status)
    return job


def work(once: bool = False, poll_seconds: float = 1.0) -> int:
    """Run jobs until stopped (or until the queue is empty when once=True). Returns the number run."""
    requeue_interrupted()
    done = 0
    while True:
        job = claim_next()
        if job is None:
            if once:
                return done
            time.sleep(poll_seconds)
            continue
        run_job(job)
        done += 1
