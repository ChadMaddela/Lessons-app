"""Phase 7: lesson quizzes from kept questions (and signed-off problems), and the course table of specifications."""

from __future__ import annotations

from unittest import mock

from django.test import Client
from docx import Document

from core import jobs, quizzes
from core.models import ConceptQuestion, Course, Lesson, OutputFile
from core.specs import save_spec
from core.tests.helpers import TempRootTestCase, small_spec
from engine.quiz_docx import read_key, verify, write_key, write_quiz


def _question(lesson, n, answer=1, status="kept"):
    return ConceptQuestion.objects.create(
        lesson=lesson, stem=f"Conceptual question number {n} about equilibrium?",
        choices=[f"choice {n}-{k}" for k in range(4)], proposed=answer, answer=answer if status == "kept" else None,
        status=status, label=lesson.label, model="qwen3.5:9b")


class QuizTests(TempRootTestCase):
    def setUp(self):
        super().setUp()
        self.client = Client()
        self.course = Course.objects.create(name="Statics", term="T1", folder="Statics/T1", instructor="Engr. Test")
        self.lesson = Lesson.objects.create(course=self.course, week=4, title="Equilibrium",
                                            folder="Statics/T1/01 Lessons/Week 04 - Equilibrium")
        save_spec(self.lesson.pk, small_spec(), note="test")
        self.lesson.refresh_from_db()
        self.kept = [_question(self.lesson, n, answer=n % 4) for n in range(3)]
        self.draft = _question(self.lesson, 9, status="draft")

    def put(self, body):
        return self.client.put(f"/api/lessons/{self.lesson.pk}/quiz", body, content_type="application/json")

    def test_only_kept_questions_and_signed_off_problems(self):
        self.assertEqual(self.put({"question_ids": [self.draft.pk]}).status_code, 400)
        self.assertEqual(self.put({"question_ids": [], "problems": [{"template": "two_cable", "count": 1}]})
                         .status_code, 400)  # not signed off in this test database

    def test_quiz_goes_into_the_spec_and_both_files_check_out(self):
        with mock.patch.object(quizzes, "is_approved", return_value=True):
            resp = self.put({"question_ids": [q.pk for q in self.kept],
                             "problems": [{"template": "two_cable", "count": 1}], "points_conceptual": 2})
            self.assertEqual(resp.status_code, 200, resp.content[:300])
            self.lesson.refresh_from_db()
            self.assertEqual(self.lesson.spec_version, 2)
            items = self.lesson.spec["quiz_items"]
            self.assertEqual([x["kind"] for x in items], ["conceptual"] * 3 + ["problem"])
            for it, q in zip(items, self.kept):  # the letter order may change; the key follows the right choice
                self.assertEqual(it["choices"][it["answer"]], q.choices[q.answer])
            self.client.post(f"/api/lessons/{self.lesson.pk}/quiz/build")
            jobs.work(once=True)
            self.client.post(f"/api/lessons/{self.lesson.pk}/quiz/build")
            jobs.work(once=True)
        names = sorted(OutputFile.objects.filter(lesson=self.lesson).values_list("filename", flat=True))
        self.assertEqual(names, ["Quiz Key v1.docx", "Quiz Key v2.docx", "Quiz v1 Moodle.xml", "Quiz v1.docx",
                                 "Quiz v2 Moodle.xml", "Quiz v2.docx"])
        folder = self.root / self.lesson.folder
        key = read_key(folder / "Quiz Key v1.docx")
        self.assertEqual(key[(1, "")][1], self.kept[0].choices[self.kept[0].answer])
        self.assertIn((4, "a"), key)  # the problem's first part
        text = "\n".join(p.text for p in Document(str(folder / "Quiz v1.docx")).paragraphs)
        self.assertIn("Time: 15 minutes", text)
        self.assertNotIn("ANSWER KEY", text)

    def test_a_wrong_key_is_caught_from_the_files(self):
        items = quizzes.render_items([{"kind": "conceptual", "question_id": 1, "stem": "Why is it at rest?",
                                       "choices": ["a", "b", "c", "d"], "answer": 2, "points": 1, "level": "easy"}])
        head = {"course": "C", "week": 1, "title": "T", "minutes": 15}
        work = self.root / "w"
        write_quiz(head, items, work / "q.docx", work)
        write_key(head, items, work / "k.docx")
        self.assertEqual(verify(items, work / "q.docx", work / "k.docx"), [])
        wrong = [{**items[0], "answer": 1}]
        write_key(head, wrong, work / "k2.docx")
        self.assertEqual(len(verify(items, work / "q.docx", work / "k2.docx")), 1)


class TosApiTests(TempRootTestCase):
    def setUp(self):
        super().setUp()
        self.client = Client()
        self.course = Course.objects.create(name="Statics", term="T1", folder="Statics/T1")
        self.lessons = [Lesson.objects.create(course=self.course, week=w, title=f"Topic {w}",
                                              folder=f"Statics/T1/01 Lessons/Week {w:02d}") for w in (1, 2, 3)]

    def body(self, **extra):
        return {"name": "Midterm", "total_items": 40, "total_points": 80, "easy": 30, "average": 50,
                "difficult": 20, "topics": [{"lesson_id": x.pk, "hours": h} for x, h in zip(self.lessons, (3, 6, 3))],
                **extra}

    def test_fill_and_save_versions(self):
        resp = self.client.post(f"/api/courses/{self.course.pk}/tos/fill", self.body(), content_type="application/json")
        self.assertEqual(resp.status_code, 200, resp.content[:300])
        table = resp.json()["table"]
        self.assertEqual([r["items"] for r in table["rows"]], [10, 20, 10])
        self.assertEqual(table["columns"], {"easy": 12, "average": 20, "difficult": 8})
        for n in (1, 2):
            resp = self.client.post(f"/api/courses/{self.course.pk}/tos/save", self.body(),
                                    content_type="application/json")
            self.assertEqual(resp.json()["filename"], f"Table of Specifications - Midterm v{n}.docx")
        self.assertTrue((self.root / "Statics/T1/02 Exams/Table of Specifications - Midterm v1.docx").is_file())
        saved = self.client.get(f"/api/courses/{self.course.pk}/tos").json()["saved"]
        self.assertEqual(len(saved[0]["files"]), 2)

    def test_topics_must_be_this_courses_lessons(self):
        other = Course.objects.create(name="Other", term="T1", folder="Other/T1")
        stray = Lesson.objects.create(course=other, week=1, title="x", folder="Other/T1/w1")
        resp = self.client.post(f"/api/courses/{self.course.pk}/tos/fill",
                                self.body(topics=[{"lesson_id": stray.pk, "hours": 3}]),
                                content_type="application/json")
        self.assertEqual(resp.status_code, 400)
