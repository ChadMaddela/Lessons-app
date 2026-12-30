"""Phase 8: Moodle XML with every quiz build, and a Google Forms script only for a quiz marked OK to release."""

from __future__ import annotations

from unittest import mock

from django.test import Client

from core import quizzes
from core.models import ConceptQuestion, Course, Lesson, OutputFile
from core.specs import save_spec
from core.tests.helpers import TempRootTestCase, small_spec
from engine.forms_script import read_forms_script
from engine.moodle_xml import read_moodle, tolerance
from engine.problems import REGISTRY
from privacy_gate.models import OutgoingLog


class ExportTests(TempRootTestCase):
    def setUp(self):
        super().setUp()
        self.client = Client()
        course = Course.objects.create(name="Statics", term="T1", folder="Statics/T1", instructor="Engr. Test")
        self.lesson = Lesson.objects.create(course=course, week=4, title="Equilibrium",
                                            folder="Statics/T1/01 Lessons/Week 04 - Equilibrium")
        save_spec(self.lesson.pk, small_spec(), note="test")
        self.lesson.refresh_from_db()
        self.qs = [ConceptQuestion.objects.create(
            lesson=self.lesson, stem=f"Question {n} about equilibrium?", choices=[f"c{n}-{k} & <x>" for k in range(4)],
            proposed=n % 4, answer=n % 4, status="kept", label="private", model="qwen3.5:9b") for n in range(2)]

    def build(self, points_problem=5):
        with mock.patch.object(quizzes, "is_approved", return_value=True):
            quizzes.set_quiz(self.lesson, [q.pk for q in self.qs], [{"template": "two_cable", "count": 1}],
                             points_problem=points_problem)
            quizzes.build_quiz(self.lesson.pk)
        return OutputFile.objects.get(lesson=self.lesson, kind="quiz", version=1)

    def folder(self):
        return self.root / self.lesson.folder

    def test_moodle_file_is_built_with_the_quiz_and_its_keys_are_right(self):
        quiz = self.build()
        path = self.folder() / "Quiz v1 Moodle.xml"
        self.assertTrue(path.read_bytes().startswith(b"<?xml version='1.0' encoding='UTF-8'?>"))
        got = read_moodle(path)
        items = quiz.record["items"]
        n_parts = len(items[2]["parts"])
        self.assertEqual([g["type"] for g in got], ["multichoice"] * 2 + ["numerical"] * n_parts)
        for g, it, q in zip(got, items, self.qs):  # the key follows the choice text, whatever the letter order
            self.assertEqual(g["right"], [q.choices[q.answer]])
        problem = REGISTRY["two_cable"].generate(items[2]["seed"])
        for g, stage in zip(got[2:], problem.stages):
            self.assertEqual(g["right"], problem.answers[stage.target])
            self.assertTrue(g["has_figure"])
        self.assertEqual(sum(g["points"] for g in got), 1 + 1 + 5)

    def test_tolerance_passes_the_rounded_answer_and_fails_every_coded_mistake(self):
        import random
        for seed in range(1, 40):
            problem = REGISTRY["two_cable"].generate(seed)
            for stage in problem.stages:
                right = problem.answers[stage.target]
                tol = tolerance(right)
                shown = float(problem.show(stage.target).split()[0])
                self.assertLessEqual(abs(shown - right), tol)
                for c in problem.choices(stage.target, random.Random(seed)):
                    if not c.correct:
                        self.assertGreater(abs(c.value - right), tol)

    def test_release_needs_confirmation_then_writes_a_checked_script_and_logs_it(self):
        quiz = self.build()
        url = f"/api/quiz-files/{quiz.pk}/release"
        preview = self.client.get(url).json()
        n_parts = len(quiz.record["items"][2]["parts"])
        self.assertEqual(len(preview["items"]), 2 + n_parts)
        self.assertTrue(preview["items"][2]["has_figure"])
        self.assertEqual(self.client.post(url, {"confirm": False}, content_type="application/json").status_code, 400)
        self.assertFalse((self.folder() / "Quiz v1 Google Forms.gs").exists())
        self.assertEqual(self.client.post(url, {"confirm": True}, content_type="application/json").status_code, 200)
        data = read_forms_script(self.folder() / "Quiz v1 Google Forms.gs")
        part_points = [q["points"] for q in data["items"]][2:]  # 5 points over the parts, whole numbers
        self.assertEqual(sum(part_points), 5)
        self.assertTrue(all(isinstance(x, int) and x >= 1 for x in part_points))
        for q, cq in zip(data["items"], self.qs):
            self.assertEqual(q["choices"][q["answer"]], cq.choices[cq.answer])
        quiz.refresh_from_db()
        self.assertIsNotNone(quiz.released_at)
        log = OutgoingLog.objects.get(service="google_forms")
        self.assertEqual(log.status, "released")
        self.assertNotIn("Question", log.reason + str(log.fields))  # no quiz text in the log
        again = self.client.post(url, {"confirm": True}, content_type="application/json").json()
        self.assertIn("Already released", again["message"])
        self.assertEqual(OutputFile.objects.filter(lesson=self.lesson, kind="forms").count(), 1)
        (self.folder() / "Quiz v1 Google Forms.gs").unlink()  # Chad deletes the script: it can be written again
        self.assertEqual(self.client.post(url, {"confirm": True}, content_type="application/json").status_code, 200)
        self.assertTrue((self.folder() / "Quiz v1 Google Forms.gs").exists())
        self.assertEqual(OutputFile.objects.filter(lesson=self.lesson, kind="forms").count(), 1)

    def test_an_edited_quiz_or_a_key_file_cannot_be_released(self):
        quiz = self.build()
        key = OutputFile.objects.get(lesson=self.lesson, kind="quiz_key")
        self.assertEqual(self.client.get(f"/api/quiz-files/{key.pk}/release").status_code, 400)
        with open(self.folder() / "Quiz v1.docx", "ab") as f:
            f.write(b"edited")
        resp = self.client.post(f"/api/quiz-files/{quiz.pk}/release", {"confirm": True},
                                content_type="application/json")
        self.assertEqual(resp.status_code, 400)
        self.assertIn("edited", resp.json()["detail"])

    def test_fractional_points_are_refused_for_google_forms(self):
        quiz = self.build(points_problem=2.5)
        resp = self.client.get(f"/api/quiz-files/{quiz.pk}/release")
        self.assertEqual(resp.status_code, 400)
        self.assertIn("whole points", resp.json()["detail"])
