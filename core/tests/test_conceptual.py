"""Phase 7: conceptual questions drafted offline, kept or rejected by Chad."""

from __future__ import annotations

import json
from unittest import mock

from django.test import Client

from core import jobs
from core.models import ConceptQuestion, Course, Lesson
from core.specs import save_spec
from core.tests.helpers import TempRootTestCase, small_spec
from privacy_gate import local_ai
from privacy_gate.models import OutgoingLog

SECRET = "CANARY-LESSON-5c2e"
GOOD = {"stem": "Why is a body at rest in equilibrium?", "choices": ["No net force", "It is heavy", "It is small",
                                                                     "It is cold"], "answer": 0, "why": "Net force."}


def _reply(questions):
    return 200, json.dumps({"message": {"content": json.dumps({"questions": questions})}, "done": True,
                            "eval_count": 10, "eval_duration": 10**9}).encode()


class FakeOllama:
    def __init__(self, batches):
        self.batches, self.calls = list(batches), []

    def __call__(self, raw):
        self.calls.append(json.loads(raw))
        return _reply(self.batches.pop(0) if self.batches else [])


class ConceptualTests(TempRootTestCase):
    def setUp(self):
        super().setUp()
        self.client = Client()
        course = Course.objects.create(name="Statics", term="T1", folder="Statics/T1")
        self.lesson = Lesson.objects.create(course=course, week=4, title="Equilibrium", folder="Statics/T1/w4")
        spec = small_spec()
        spec["slides"][1]["body"] = [{"text": f"A body is in equilibrium when the net force is zero. {SECRET}"},
                                     {"text": "Forces are vectors: they have size and direction."},
                                     {"text": "A free-body diagram shows every force on one body."}]
        save_spec(self.lesson.pk, spec, note="test")
        self.lesson.refresh_from_db()

    def draft(self, batches, count=5):
        fake = FakeOllama(batches)
        with mock.patch.object(local_ai, "_post", fake):
            resp = self.client.post(f"/api/lessons/{self.lesson.pk}/questions", {"count": count},
                                    content_type="application/json")
            self.assertEqual(resp.status_code, 200, resp.content[:300])
            jobs.work(once=True)
        return fake

    def test_draft_uses_the_9b_model_on_the_lessons_text_and_keeps_only_well_formed_new_questions(self):
        bad = [
            {**GOOD, "stem": "What is the net force on a 20 N box?"},  # asks for a calculation
            {**GOOD, "stem": "Which is a vector?", "choices": ["Force", "Force", "Mass", "Time"]},  # repeated choice
            {**GOOD, "stem": "Which statement about forces is right?", "answer": 7},  # key out of range
            {**GOOD, "stem": "Why is a body at rest in equilibrium?!"},  # repeat of GOOD
        ]
        fake = self.draft([[GOOD, *bad], [{**GOOD, "stem": "What does a free-body diagram show?"}]])
        self.assertIn(GOOD["stem"], fake.calls[1]["messages"][1]["content"])  # second batch is told what exists
        sent = fake.calls[0]
        self.assertEqual(sent["model"], "qwen3.5:9b")
        self.assertIn(SECRET, sent["messages"][1]["content"])  # private lesson text may go to the LOCAL model
        stems = list(ConceptQuestion.objects.values_list("stem", flat=True))
        self.assertEqual(stems, [GOOD["stem"], "What does a free-body diagram show?"])
        q = ConceptQuestion.objects.first()
        self.assertEqual((q.status, q.answer, q.label, q.proposed), ("draft", None, "private", 0))
        self.assertNotIn("CANARY", json.dumps(list(OutgoingLog.objects.values("reason", "fields", "kind"))))

    def test_no_ai_lesson_gets_no_questions(self):
        self.lesson.label = "no_ai"
        self.lesson.save()
        fake = FakeOllama([[GOOD]])
        with mock.patch.object(local_ai, "_post", fake):
            resp = self.client.post(f"/api/lessons/{self.lesson.pk}/questions", {}, content_type="application/json")
        self.assertEqual(resp.status_code, 400)
        self.assertEqual(fake.calls, [])

    def test_keep_needs_a_key_reject_needs_a_reason_and_stats_add_up(self):
        self.draft([[GOOD, {**GOOD, "stem": "Which quantity is a vector, force or mass?"},
                     {**GOOD, "stem": "What must be true of the forces on a body at rest?"}]], count=3)
        a, b, c = ConceptQuestion.objects.all()
        put = lambda q, body: self.client.put(f"/api/questions/{q.pk}", body, content_type="application/json")  # noqa
        self.assertEqual(put(a, {"status": "kept"}).status_code, 400)  # no key chosen
        self.assertEqual(put(b, {"status": "rejected"}).status_code, 400)  # no reason
        self.assertEqual(put(a, {"status": "kept", "answer": 0}).status_code, 200)
        self.assertEqual(put(b, {"status": "kept", "answer": 2}).status_code, 200)  # Chad changed the key
        self.assertEqual(put(c, {"status": "rejected", "reason": "wrong key"}).status_code, 200)
        stats = self.client.get("/api/questions/rate").json()["stats"]
        self.assertEqual((stats["rated"], stats["kept"], stats["rejected"], stats["key_changed"]), (3, 2, 1, 1))
        self.assertEqual(stats["share_kept"], 0.667)
        self.assertEqual(stats["reasons"], {"wrong key": 1})
        self.assertEqual(put(c, {"status": "draft"}).status_code, 200)  # undo
        self.assertEqual(self.client.get("/api/questions/rate").json()["next"]["id"], c.pk)

    def test_bad_values_are_not_echoed(self):
        self.draft([[GOOD]], count=1)
        q = ConceptQuestion.objects.get()
        resp = self.client.put(f"/api/questions/{q.pk}", {"status": "CANARY-x"}, content_type="application/json")
        self.assertEqual(resp.status_code, 400)
        self.assertNotIn(b"CANARY", resp.content)
