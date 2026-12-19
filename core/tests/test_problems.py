"""Phase 3: problem templates, sign-off, Word exams in Set A and Set B, and the answer-key re-check."""

from __future__ import annotations

import json
import random

from django.test import SimpleTestCase
from docx import Document

from core import jobs
from core.models import Exam, Job, OutputFile, ProblemUse, TemplateSignoff
from core.problem_templates import status
from core.tests.test_foundation import ApiBase
from core.versioning import output_path
from engine.exams.sets import ExamSpec, ItemSpec, build_sets, param_key
from engine.exams.verify import verify_set
from engine.particle import sig
from engine.problems import REGISTRY

ITEMS = [{"template": "two_cable", "count": 2, "points": 10}, {"template": "beam_point_udl", "count": 1, "points": 15},
         {"template": "ladder_wall", "count": 1, "points": 20}]


class EngineTests(SimpleTestCase):
    def test_hand_examples_from_prompt(self):
        for t in REGISTRY.values():
            for r in t.hand_check():
                self.assertTrue(r["ok"], f"{t.id} {r}")

    def test_limiting_cases(self):
        for t in REGISTRY.values():
            for r in t.limiting_results():
                self.assertTrue(r["ok"], f"{t.id}: {r['description']}")

    def test_generated_problems_and_choices(self):
        for t in REGISTRY.values():
            for seed in range(1, 41):
                p = t.generate(seed)  # raises if the independent check disagrees
                for k, prm in ((prm.name, prm) for prm in t.params):
                    self.assertTrue(prm.lo <= p.params[k] <= prm.hi)
                for stage in p.stages:
                    choices = p.choices(stage.target, random.Random(seed))
                    texts = [c.text for c in choices]
                    self.assertEqual(len(set(texts)), 4, texts)
                    self.assertEqual(sum(c.correct for c in choices), 1)
                    self.assertEqual(next(c.text for c in choices if c.correct), p.show(stage.target))

    def test_half_up_rounding(self):
        self.assertEqual([sig(32.25), sig(19.75), sig(366.0254), sig(0.28868)], ["32.3", "19.75", "366", "0.289"])
        self.assertEqual(sig(1338.9, down=True), "1338")

    def test_article_before_numbers(self):
        from engine.problems.base import article
        self.assertEqual([article(n) for n in (800, 850, 8.5, 11, 18, 1100, 200, 1500, 80)],
                         ["An", "An", "An", "An", "An", "A", "A", "A", "An"])


class SetOrderTests(SimpleTestCase):
    def test_set_b_always_has_a_different_template_order(self):
        items = [ItemSpec("two_cable", 2, 10), ItemSpec("beam_point_udl", 1, 15), ItemSpec("ladder_wall", 1, 20)]
        for seed in range(1, 31):
            sets = build_sets(ExamSpec("Statics", "Midterm", "T", "I", items, seed=seed))
            order = {label: [i.template for i in s] for label, s in sets.items()}
            self.assertNotEqual(order["A"], order["B"], f"seed {seed}")


class ExamApi(ApiBase):
    def course(self) -> dict:
        return self.post("/api/courses", {"name": "Engineering Mechanics - Statics", "term": "2026-2027 Sem 2",
                                          "instructor": "Engr. Test"}).json()

    def exam(self, course_id: int, name: str = "Midterm", items=None) -> dict:
        r = self.post(f"/api/courses/{course_id}/exams", {"name": name, "kind": "Midterm",
                                                          "title": "Midterm Examination", "items": items or ITEMS})
        self.assertEqual(r.status_code, 201, r.content)
        return r.json()

    def approve_all(self):
        for tid in REGISTRY:
            self.assertEqual(self.post(f"/api/templates/{tid}/approve").json()["status"], "approved")

    def build(self, exam_id: int, new_numbers: bool = False) -> Job:
        r = self.post(f"/api/exams/{exam_id}/build", {"new_numbers": new_numbers})
        self.assertEqual(r.status_code, 202, r.content)
        jobs.work(once=True)
        return Job.objects.get(pk=r.json()["id"])


class SignoffTests(ExamApi):
    def test_templates_start_unapproved_and_block_exams(self):
        listing = self.client.get("/api/templates").json()
        self.assertEqual({t["status"] for t in listing}, {"unapproved"})
        exam = self.exam(self.course()["id"])
        job = self.build(exam["id"])
        self.assertEqual(job.status, "failed")
        self.assertIn("Not signed off", job.error)
        self.assertEqual(OutputFile.objects.count(), 0)

    def test_code_change_withdraws_signoff(self):
        self.approve_all()
        TemplateSignoff.objects.filter(template_id="ladder_wall").update(fingerprint="0" * 64)
        self.assertEqual(status("ladder_wall")["status"], "changed since sign-off")
        exam = self.exam(self.course()["id"])
        self.assertEqual(self.build(exam["id"]).status, "failed")

    def test_withdraw(self):
        self.approve_all()
        self.assertEqual(self.post("/api/templates/two_cable/withdraw").json()["status"], "unapproved")

    def test_template_screen_data(self):
        d = self.client.get("/api/templates/beam_point_udl?seed=3").json()
        self.assertTrue(all(r["ok"] for r in d["hand"]["results"]))
        self.assertEqual(d["self_test"], [])
        self.assertEqual(len(d["sample"]["stages"]), 3)
        self.assertEqual(self.client.get("/api/templates/beam_point_udl/diagram?seed=3")["Content-Type"], "image/png")


class ExamBuildTests(ExamApi):
    def test_sets_keys_and_versions(self):
        self.approve_all()
        exam = self.exam(self.course()["id"])
        job = self.build(exam["id"])
        self.assertEqual(job.status, "done", job.error)
        outs = OutputFile.objects.filter(exam_id=exam["id"], version=1)
        self.assertEqual(sorted(o.filename for o in outs), ["Midterm Set A Key v1.docx", "Midterm Set A v1.docx",
                                                             "Midterm Set B Key v1.docx", "Midterm Set B v1.docx"])
        e = Exam.objects.get(pk=exam["id"])
        keys = {label: [param_key(i["template"], i["params"]) for i in items] for label, items in e.sets.items()}
        self.assertFalse(set(keys["A"]) & set(keys["B"]), "Set A and Set B share numbers")
        self.assertEqual(len(keys["A"]), 4)
        order = {label: [i["template"] for i in items] for label, items in e.sets.items()}
        self.assertNotEqual(order["A"], order["B"])  # different order (4 items)

        # same numbers on rebuild, a new version, nothing overwritten
        self.assertEqual(self.build(exam["id"]).result["version"], 2)
        self.assertEqual(OutputFile.objects.filter(exam_id=exam["id"]).count(), 8)
        self.assertEqual({k: [param_key(i["template"], i["params"]) for i in v]
                          for k, v in Exam.objects.get(pk=exam["id"]).sets.items()}, keys)
        # new numbers
        self.build(exam["id"], new_numbers=True)
        new_keys = [param_key(i["template"], i["params"]) for i in Exam.objects.get(pk=exam["id"]).sets["A"]]
        self.assertNotEqual(new_keys, keys["A"])

    def test_recent_problems_are_skipped(self):
        self.approve_all()
        course = self.course()
        first = self.exam(course["id"], "Midterm")
        self.build(first["id"])
        second = self.exam(course["id"], "Midterm makeup")
        self.build(second["id"])
        a = set(ProblemUse.objects.filter(exam_id=first["id"]).values_list("key", flat=True))
        b = set(ProblemUse.objects.filter(exam_id=second["id"]).values_list("key", flat=True))
        self.assertEqual(len(a), 8)
        self.assertFalse(a & b)

    def test_key_check_catches_a_wrong_key(self):
        self.approve_all()
        exam = self.exam(self.course()["id"])
        self.build(exam["id"])
        e = Exam.objects.get(pk=exam["id"])
        exam_file = output_path(OutputFile.objects.get(exam=e, set_label="A", kind="exam", version=1))
        key_file = output_path(OutputFile.objects.get(exam=e, set_label="A", kind="key", version=1))
        self.assertEqual(verify_set(e.sets["A"], exam_file, key_file, "mc"), [])
        doc = Document(str(key_file))  # change one keyed letter, as a slip in the key would
        table = next(t for t in doc.tables if t.rows[0].cells[0].text == "Item")
        cell = table.rows[1].cells[2]
        cell.text = "A" if cell.text != "A" else "B"
        tampered = key_file.with_name("tampered.docx")
        doc.save(str(tampered))
        self.assertTrue(verify_set(e.sets["A"], exam_file, tampered, "mc"))

    def test_exam_screen_data(self):
        self.approve_all()
        exam = self.exam(self.course()["id"])
        self.build(exam["id"])
        d = self.client.get(f"/api/exams/{exam['id']}").json()
        self.assertEqual(d["total_points"], 55)
        self.assertEqual([r["items"] for r in d["tos"]], [2, 1, 1])
        self.assertEqual(len(d["outputs"]), 4)
        self.assertEqual(json.loads(json.dumps(d["sets"]))["A"][0]["number"], 1)
