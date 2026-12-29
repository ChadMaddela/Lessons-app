"""Phase 7 privacy fixes: each test reproduces one finding of the privacy-tester and shows it now holds."""

from __future__ import annotations

import json
from unittest import mock

from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import Client

from core import conceptual, jobs
from core.models import ConceptQuestion, Course, Lesson, SyllabusImport
from core.safe_errors import SafeError
from core.specs import save_spec
from core.tests.helpers import TempRootTestCase, small_spec
from core.tests.test_conceptual import GOOD, FakeOllama
from privacy_gate import guard, local_ai
from privacy_gate.labels import Text
from privacy_gate.models import GateCache, OutgoingLog

NOAI = "CANARY-NOAI-9b1d"


class Phase7PrivacyTests(TempRootTestCase):
    def setUp(self):
        super().setUp()
        self.client = Client()
        self.course = Course.objects.create(name="Statics", term="T1", folder="Statics/T1")
        self.lesson = Lesson.objects.create(course=self.course, week=4, title="Equilibrium", folder="Statics/T1/w4")
        spec = small_spec()
        spec["slides"][1]["body"] = [{"text": f"A body is in equilibrium when the net force is zero. {NOAI}"},
                                     {"text": "Forces are vectors: they have size and direction."},
                                     {"text": "A free-body diagram shows every force on one body."}]
        save_spec(self.lesson.pk, spec, note="test")
        self.lesson.refresh_from_db()

    def sent(self, fake):
        return any(NOAI in json.dumps(c) for c in fake.calls)

    def test_a_no_ai_syllabus_stops_drafting(self):  # finding 1
        SyllabusImport.objects.create(course=self.course, version=1, file_type="manual", rows=[], parsed=[],
                                      label="no_ai")
        self.lesson.outline = {"source": "syllabus v1", "outcomes": [NOAI], "subtopics": []}
        self.lesson.save()
        fake = FakeOllama([[GOOD]])
        with mock.patch.object(local_ai, "_post", fake):
            resp = self.client.post(f"/api/lessons/{self.lesson.pk}/questions", {"count": 5},
                                    content_type="application/json")
            self.assertEqual(resp.status_code, 400)
            with self.assertRaises(SafeError):
                conceptual.draft(self.lesson.pk, 5)
        self.assertEqual(fake.calls, [])

    def test_relabel_mid_job_stops_the_next_call(self):  # finding 2
        def relabel_then_reply(raw):
            Lesson.objects.filter(pk=self.lesson.pk).update(label="no_ai")
            return FakeOllama([[]])(raw)

        calls = []
        with mock.patch.object(local_ai, "_post", side_effect=lambda raw: (calls.append(raw), relabel_then_reply(raw))[1]):
            with self.assertRaises(SafeError):
                conceptual.draft(self.lesson.pk, 10)
        self.assertEqual(len(calls), 1)

    def test_old_no_ai_stems_make_the_already_list_no_ai(self):  # finding 3
        ConceptQuestion.objects.create(lesson=self.lesson, stem=f"Old {NOAI}?", choices=list("abcd"), proposed=0,
                                       label="no_ai", model="qwen3.5:9b")
        fake = FakeOllama([[GOOD]])
        with mock.patch.object(local_ai, "_post", fake), self.assertRaises(SafeError):
            conceptual.draft(self.lesson.pk, 5)
        self.assertEqual(fake.calls, [])

    def test_a_crafted_kind_is_not_logged(self):  # finding 4
        t = local_ai.LocalTask(kind=f"x {NOAI}", model="qwen3.5:4b", instruction=Text("", "open", "app"),
                               inputs=(Text("a", "open", "app"),))
        with self.assertRaises(local_ai.LocalRefused):
            local_ai.ask(t)
        self.assertFalse(OutgoingLog.objects.filter(kind__contains=NOAI).exists())

    def test_a_text_with_an_unknown_label_is_refused(self):  # finding 5
        bad = object.__new__(Text)
        for k, v in (("value", "a"), ("label", "NO_AI"), ("origin", "app")):
            object.__setattr__(bad, k, v)
        with self.assertRaises(local_ai.LocalRefused):
            local_ai.check(local_ai.task("reword", "qwen3.5:4b", (bad,)))

    def test_a_malformed_reply_is_not_cached(self):  # finding 6
        raw = json.dumps({"message": {"content": json.dumps({"questions": {"a": 1}})}, "done": True}).encode()
        with mock.patch.object(local_ai, "_post", return_value=(200, raw)):
            for _ in range(2):
                with self.assertRaises(local_ai.LocalError):
                    local_ai.ask(local_ai.task("conceptual", "qwen3.5:9b", (Text("x" * 100, "open", "app"),)))
        self.assertEqual(GateCache.objects.count(), 0)

    def test_a_bad_cached_reply_is_asked_again(self):  # re-test leftover
        t = local_ai.task("reword", "qwen3.5:4b", (Text("A 10 N box rests.", "open", "app"),))
        import hashlib
        raw = json.dumps(local_ai.body(t), sort_keys=True, ensure_ascii=False).encode("utf-8")
        GateCache.objects.create(key=hashlib.sha256(b"ollama|/api/chat|" + raw).hexdigest(), service="ollama",
                                 reply={"reply": {"text": 5}})
        good = json.dumps({"message": {"content": json.dumps({"text": "A 10 N box sits."})}, "done": True}).encode()
        with mock.patch.object(local_ai, "_post", return_value=(200, good)) as post:
            out = local_ai.ask(t)
        post.assert_called_once()
        self.assertEqual(out["reply"]["text"], "A 10 N box sits.")

    def test_build_bodies_are_validated(self):  # finding 7
        url = f"/api/lessons/{self.lesson.pk}/quiz/build"
        spec = {**self.lesson.spec, "quiz_items": [{"kind": "problem", "template": "two_cable", "seed": 1,
                                                    "points": 5, "level": "average"}]}
        save_spec(self.lesson.pk, spec, note="t")
        self.assertEqual(self.client.post(url, ["x"], content_type="application/json").status_code, 400)
        self.assertEqual(self.client.post(url, {"reword": "false"}, content_type="application/json").status_code, 200)
        self.assertIs(self.lesson.jobs.get(kind="build_quiz").payload["reword"], False)

    def test_run_worker_needs_a_queue(self):  # finding 8
        with self.assertRaises(CommandError):
            call_command("run_worker", "--once")

    def test_ollama_port_only_on_127_0_0_1(self):  # finding 9
        guard.check_address(("127.0.0.1", 11434))
        for host in ("127.0.0.2", "::1"):
            with self.assertRaises(guard.NetworkBlocked):
                guard.check_address((host, 11434))
