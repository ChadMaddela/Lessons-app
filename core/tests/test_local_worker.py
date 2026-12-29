"""Phase 7: exam and PDF work runs in a separate worker whose network guard reaches only Ollama on 127.0.0.1."""

from __future__ import annotations

import socket
from unittest import mock

from django.test import TestCase

from core import jobs
from core.models import Course, Job, Lesson
from privacy_gate import guard


class LocalOnlyGuardTests(TestCase):
    def test_locked_guard_refuses_every_host_and_every_window(self):
        with mock.patch.object(guard, "_local_only", True):
            with self.assertRaises(guard.NetworkBlocked):
                with guard.window("generativelanguage.googleapis.com"):
                    pass
            with self.assertRaises(guard.NetworkBlocked):
                socket.getaddrinfo("example.com", 443)
            s = socket.socket()
            try:
                with self.assertRaises(guard.NetworkBlocked):
                    s.connect(("93.184.216.34", 443))
            finally:
                s.close()
            guard.check_address(("127.0.0.1", 11434))  # Ollama is still allowed
            with self.assertRaises(guard.NetworkBlocked):
                guard.check_address(("127.0.0.1", 8000))  # but not another local program

    def test_a_window_still_works_when_not_locked(self):
        self.assertFalse(guard.local_only())
        with guard.window("example.com"):
            guard.check_lookup("example.com")


class QueueTests(TestCase):
    def setUp(self):
        course = Course.objects.create(name="Statics", term="T1", folder="Statics/T1")
        self.lesson = Lesson.objects.create(course=course, week=1, title="Intro", folder="Statics/T1/01 Lessons/W1")

    def test_every_job_kind_has_exactly_one_queue(self):
        self.assertEqual(jobs.QUEUES["local"] | jobs.QUEUES["main"], frozenset(jobs.HANDLERS))
        self.assertFalse(jobs.QUEUES["local"] & jobs.QUEUES["main"])
        for kind in ("build_exam", "build_quiz", "index_library", "draft_questions"):
            self.assertIn(kind, jobs.QUEUES["local"])
        self.assertIn("draft_lesson", jobs.QUEUES["main"])  # the only job that uses the internet (Gemini)

    def test_local_worker_refuses_to_start_unlocked(self):
        with self.assertRaises(RuntimeError):
            jobs.work(once=True, queue="local")

    def test_each_worker_takes_only_its_own_jobs(self):
        slides = jobs.enqueue("build_slides", {"lesson_id": self.lesson.pk}, lesson=self.lesson)
        quiz = jobs.enqueue("build_quiz", {"lesson_id": self.lesson.pk}, lesson=self.lesson)
        self.assertEqual(jobs.claim_next(jobs.QUEUES["local"]).pk, quiz.pk)
        self.assertIsNone(jobs.claim_next(jobs.QUEUES["local"]))
        # the main worker starting up must not requeue the local worker's running job
        jobs.requeue_interrupted(jobs.QUEUES["main"])
        self.assertEqual(Job.objects.get(pk=quiz.pk).status, "running")
        self.assertEqual(jobs.claim_next(jobs.QUEUES["main"]).pk, slides.pk)

    def test_local_queue_runs_with_the_lock(self):
        jobs.enqueue("build_quiz", {"lesson_id": self.lesson.pk}, lesson=self.lesson)
        with mock.patch.object(guard, "_local_only", True), \
                mock.patch.dict(jobs.HANDLERS, {"build_quiz": lambda p: {"message": "ok"}}):
            self.assertEqual(jobs.work(once=True, queue="local"), 1)
        self.assertEqual(Job.objects.get(kind="build_quiz").status, "done")
