"""Phase 7: the offline model may reword a problem's scenario; code keeps the original on any change or failure."""

from __future__ import annotations

import re
from unittest import mock

from docx import Document

from core import quizzes, rewording
from core.models import Course, Lesson
from core.specs import save_spec
from core.tests.helpers import TempRootTestCase, small_spec
from engine.problems import REGISTRY
from privacy_gate import local_ai

TEXT = REGISTRY["two_cable"].generate(5).text


def _reply(text):
    return mock.patch.object(local_ai, "ask", return_value={"reply": {"text": text}})


def _bump_first_number(text):
    return re.sub(r"\d+", lambda m: str(int(m.group()) + 1), text, count=1)


class RewordTests(TempRootTestCase):
    def test_an_accepted_rewording_is_used(self):
        with _reply(TEXT + " Use the figure."):
            r = rewording.reword(TEXT, "private", 7)
        self.assertTrue(r.reworded)
        self.assertTrue(r.text.endswith("Use the figure."))

    def test_a_changed_number_keeps_the_original(self):
        with _reply(_bump_first_number(TEXT)):
            r = rewording.reword(TEXT, "private", 7)
        self.assertFalse(r.reworded)
        self.assertEqual(r.text, TEXT)
        self.assertNotIn("1150", r.why)  # the reason never repeats problem text

    def test_model_off_or_bad_reply_keeps_the_original(self):
        with mock.patch.object(local_ai, "ask", side_effect=local_ai.LocalError("Ollama is not answering.")):
            self.assertEqual(rewording.reword(TEXT, "open", 7).text, TEXT)
        with mock.patch.object(local_ai, "ask", return_value={"reply": {"words": 3}}):
            self.assertEqual(rewording.reword(TEXT, "open", 7).text, TEXT)

    def test_no_ai_text_is_never_sent(self):
        with mock.patch.object(local_ai, "ask") as ask:
            r = rewording.reword(TEXT, "no_ai", 7)
        ask.assert_not_called()
        self.assertEqual((r.text, r.reworded), (TEXT, False))

    def test_the_real_gate_check_refuses_no_ai(self):
        t = local_ai.task("reword", "qwen3.5:4b", (local_ai.Text(TEXT, "no_ai", "problem"),))
        with self.assertRaises(local_ai.LocalRefused):
            local_ai.check(t)


class QuizRewordTests(TempRootTestCase):
    def setUp(self):
        super().setUp()
        course = Course.objects.create(name="Statics", term="T1", folder="Statics/T1", instructor="Engr. Test")
        self.lesson = Lesson.objects.create(course=course, week=4, title="Equilibrium",
                                            folder="Statics/T1/01 Lessons/Week 04 - Equilibrium")
        save_spec(self.lesson.pk, small_spec(), note="test")
        self.lesson.refresh_from_db()
        with mock.patch.object(quizzes, "is_approved", return_value=True):
            quizzes.set_quiz(self.lesson, [], [{"template": "two_cable", "count": 2}])
        self.lesson.refresh_from_db()

    def _quiz_text(self, name):
        folder = self.root / self.lesson.folder
        return "\n".join(p.text for p in Document(folder / name).paragraphs)

    def _build(self, reword_to):
        with mock.patch.object(quizzes, "is_approved", return_value=True), \
                mock.patch.object(local_ai, "ask", side_effect=lambda t: {"reply": {"text": reword_to(t.inputs[0].value)}}):
            return quizzes.build_quiz(self.lesson.pk, reworded=True)

    def test_accepted_wording_is_printed_and_the_key_still_checks(self):
        out = self._build(lambda s: s + " Use the figure.")
        self.assertIn("All 2 problem text(s) reworded", out["message"])
        self.assertEqual(self._quiz_text("Quiz v1.docx").count("Use the figure."), 2)

    def test_rejected_wording_prints_the_original(self):
        out = self._build(_bump_first_number)
        self.assertIn("Reworded 0 of 2", out["message"])
        text = self._quiz_text("Quiz v1.docx")
        for it in quizzes.render_items(self.lesson.spec["quiz_items"]):
            self.assertIn(it["text"], text)
