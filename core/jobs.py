"""Background jobs: a table in SQLite and two worker processes (manage.py run_worker --queue main|local). No Celery or Redis."""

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
from privacy_gate import guard
from privacy_gate.gate import QuotaWait

log = logging.getLogger("core.worker")
MAX_ATTEMPTS = 3

HANDLERS: dict[str, Callable[[dict], dict]] = {
    "build_slides": lambda p: build_slides(int(p["lesson_id"]), force=bool(p.get("force", False))),
    "build_exam": lambda p: build_exam(int(p["exam_id"]), new_numbers=bool(p.get("new_numbers", False)),
                                      reworded=bool(p.get("reword", False))),
    "draft_lesson": lambda p: _draft(int(p["draft_id"])),
    "index_library": lambda p: _index(int(p["doc_id"])),
    "build_quiz": lambda p: _quiz(int(p["lesson_id"]), bool(p.get("reword", False))),
    "draft_questions": lambda p: _questions(int(p["lesson_id"]), int(p.get("count", 10))),
    "search_videos": lambda p: _videos(int(p["search_id"])),  # online (YouTube): main worker
    "refresh_videos": lambda p: _refresh_videos(int(p["lesson_id"])),  # online (YouTube): main worker
}


def _refresh_videos(lesson_id: int) -> dict:
    from core.videos import refresh

    return refresh(lesson_id)


def _videos(search_id: int) -> dict:
    from core.videos import run_search

    return run_search(search_id)


# Exam and PDF work (and the offline model) runs in a separate worker that may reach only Ollama on 127.0.0.1
# (run_worker --queue local locks its network guard). Everything else, including drafting with Gemini, runs in the main one.
LOCAL_KINDS = frozenset({"build_exam", "build_quiz", "index_library", "draft_questions"})
QUEUES = {"local": LOCAL_KINDS, "main": frozenset(HANDLERS) - LOCAL_KINDS}


def _quiz(lesson_id: int, reworded: bool = False) -> dict:
    from core.quizzes import build_quiz

    return build_quiz(lesson_id, reworded=reworded)


def _questions(lesson_id: int, count: int) -> dict:
    from core.conceptual import draft

    return draft(lesson_id, count)


def _index(doc_id: int) -> dict:
    from core.library import index

    return index(doc_id)


def _draft(draft_id: int) -> dict:
    from core.drafting import run

    return run(draft_id)


def enqueue(kind: str, payload: dict, lesson: Lesson | None = None) -> Job:
    if kind not in HANDLERS:
        raise ValueError(f"unknown job kind {kind}")
    return Job.objects.create(kind=kind, payload=payload, lesson=lesson)


def active_exam_job(exam_id: int) -> Job | None:
    return (Job.objects.filter(kind="build_exam", payload__exam_id=exam_id, status__in=["queued", "running"])
            .order_by("created_at").first())


def active_job(lesson: Lesson, kind: str) -> Job | None:
    return lesson.jobs.filter(kind=kind, status__in=["queued", "running"]).order_by("created_at").first()


def _jobs(kinds: frozenset[str] | None):
    return Job.objects.all() if kinds is None else Job.objects.filter(kind__in=kinds)


def requeue_interrupted(kinds: frozenset[str] | None = None) -> int:
    """Jobs of these kinds left 'running' by a worker that stopped: try again, up to MAX_ATTEMPTS."""
    n = 0
    for job in _jobs(kinds).filter(status="running"):
        if job.attempts < MAX_ATTEMPTS:
            job.status, job.started_at = "queued", None
        else:
            job.status, job.error, job.finished_at = "failed", "Stopped part-way too many times.", timezone.now()
        job.save()
        n += 1
    return n


def claim_next(kinds: frozenset[str] | None = None) -> Job | None:
    """Take the oldest queued job of these kinds. The conditional UPDATE makes the claim safe with two workers."""
    _jobs(kinds).filter(status="waiting", run_after__lte=timezone.now()).update(status="queued")  # quota reset
    with transaction.atomic():
        job = _jobs(kinds).filter(status="queued").order_by("created_at", "id").first()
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
    except QuotaWait as exc:  # saved where it stopped; the worker starts it again after the reset
        job.status, job.run_after, job.error = "waiting", exc.resume_at, str(exc)[:600]
        job.attempts = 0
        job.save()
        log.info("job %s %s: waiting", job.pk, job.kind)
        return job
    except Exception as exc:  # noqa: BLE001 - every failure is recorded on the job, safely
        job.status, job.error, job.where = "failed", safe_message(exc)[:600], code_location(exc.__traceback__)[:600]
    job.finished_at = timezone.now()
    job.save()
    log.info("job %s %s: %s", job.pk, job.kind, job.status)
    return job


def work(once: bool = False, poll_seconds: float = 1.0, queue: str | None = None) -> int:
    """Run jobs until stopped (or until the queue is empty when once=True). Returns the number run.
    queue: "local" (exam/PDF work: needs the local-only network lock), "main", or None for every kind (tests)."""
    kinds = QUEUES[queue] if queue is not None else None
    if queue == "local" and not guard.local_only():
        raise RuntimeError("The exam/PDF worker must lock its network guard to local-only first.")
    requeue_interrupted(kinds)
    done = 0
    while True:
        job = claim_next(kinds)
        if job is None:
            if once:
                return done
            time.sleep(poll_seconds)
            continue
        run_job(job)
        done += 1
