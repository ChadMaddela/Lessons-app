"""Phase 4: syllabus reader, fit to weeks and minutes, topic approval and lesson outlines."""

from __future__ import annotations

import importlib.util
import io
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from django.test import SimpleTestCase

from core.models import Lesson, SyllabusImport
from core.tests.helpers import MARKER, small_spec
from core.tests.test_foundation import ApiBase
from engine.syllabus.fit import default_split, fit
from engine.syllabus.read import (expand_outcome_codes, hours, items, outcome_definitions, read, split_topics,
                                  weeks)

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("fake_syllabi", ROOT / "scripts" / "make_fake_syllabi.py")
fake = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fake)
DEV_PDFS = ROOT / "dev-data" / "syllabi"


class FakeFiles:
    """The three fake .docx syllabi, made fresh in a temporary folder."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.dir = Path(tempfile.mkdtemp(prefix="syllabi-"))
        cls.truth = {"obe_table": fake.obe_table(cls.dir), "week_list": fake.week_list(cls.dir),
                     "two_tables": fake.two_tables(cls.dir), "tup_style": fake.tup_style(cls.dir)}

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.dir, ignore_errors=True)
        super().tearDownClass()


def _strip_ids(rows: list[dict]) -> list[dict]:
    return [{k: v for k, v in r.items() if k != "id"} for r in rows]


def _expected(name: str, rows: list[dict]) -> list[dict]:
    if name == "week_list":  # a week list has no outcomes or hours
        return [{**r, "outcomes": [], "hours": None} for r in rows]
    return rows


class ReaderTests(FakeFiles, SimpleTestCase):
    def test_each_docx_layout_reads_exactly(self):
        for name, want in self.truth.items():
            with self.subTest(name):
                self.assertEqual(_strip_ids(read(self.dir / f"{name}.docx").rows), _expected(name, want))

    @unittest.skipUnless((DEV_PDFS / "obe_table.pdf").exists(), "run scripts/make_fake_syllabi.py (needs Word)")
    def test_each_pdf_layout_reads_exactly(self):
        truth = json.loads((DEV_PDFS / "truth.json").read_text(encoding="utf-8"))
        for name, want in truth.items():
            with self.subTest(name):
                self.assertEqual(_strip_ids(read(DEV_PDFS / f"{name}.pdf").rows), _expected(name, want))

    def test_scanned_pdf_says_why(self):
        path = fake.scan_pdf(self.dir)
        reading = read(path)
        self.assertEqual(reading.rows, [])
        self.assertIn("no text layer", reading.notes[0])

    def test_cell_rules(self):
        self.assertEqual(items("At the end, students should be able to:\n1. Add forces\n2.1 Resolve forces\n• Draw"),
                         ["Add forces", "Resolve forces", "Draw"])
        self.assertEqual(items("• Cables and springs\nin space\n• Two-\nforce members", wrapped=True),
                         ["Cables and springs in space", "Two-force members"])
        self.assertEqual([weeks("Weeks 6–7"), weeks("Wk 12 - 13"), weeks("9"), weeks("TBA")],
                         [(6, 7), (12, 13), (9, 9), (None, None)])
        self.assertEqual([weeks("1 - 2"), weeks("Week\n9-11"), weeks("Course Title:\nES3-M"), weeks("Page 6 of 9")],
                         [(1, 2), (9, 11), (None, None), (None, None)])
        self.assertEqual([hours("3 hrs"), hours("90 min"), hours(""), hours("6")], [3.0, 1.5, None, 6.0])

    def test_numbered_topics_with_bullets_split(self):
        cell = "3. Moments\n• About a point\n4. Couples\n• Moment of a couple"
        self.assertEqual(split_topics(cell), ["3. Moments\n• About a point", "4. Couples\n• Moment of a couple"])
        numbered_list = "Statics\n1. Add forces\n2. Resolve forces"
        self.assertEqual(split_topics(numbered_list), [numbered_list])

    def test_outcome_codes_get_their_wording(self):
        defs = outcome_definitions(["LO1: Add forces in a plane. LO2 Apply the equilibrium equations", "LO3 x"])
        self.assertEqual(defs, {"LO1": "Add forces in a plane.", "LO2": "Apply the equilibrium equations"})
        rows = [{"outcomes": ["LO1-LO2"]}, {"outcomes": ["LO2, LO3"]}, {"outcomes": ["Draw a FBD"]}]
        expand_outcome_codes(rows, defs)
        self.assertEqual([r["outcomes"] for r in rows],
                         [["LO1: Add forces in a plane.", "LO2: Apply the equilibrium equations"],
                          ["LO2: Apply the equilibrium equations", "LO3"], ["Draw a FBD"]])


class FitTests(FakeFiles, SimpleTestCase):
    def test_obe_syllabus_fits_18_weeks_without_flags(self):
        plan, flags = fit(self.truth["obe_table"], 18, 180)
        self.assertEqual(flags, [])
        self.assertEqual(len(plan), 18)
        self.assertEqual([p["week"] for p in plan if p["kind"] == "exam"], [9, 18])
        self.assertEqual(plan[5]["title"], "Force System Resultants (part 1 of 2)")
        self.assertEqual(len(plan[5]["subtopics"]) + len(plan[6]["subtopics"]), 6)
        self.assertEqual([plan[11]["title"], plan[12]["title"]], ["Trusses", "Frames and Machines"])
        self.assertTrue(plan[12]["outcomes"])  # inherited from the merged outcome cell
        self.assertTrue(all(p["minutes"] == 180 for p in plan if p["kind"] == "lesson"))

    def test_flags(self):
        rows = [dict(r, id=f"r{i}") for i, r in enumerate(self.truth["week_list"])]
        rows[4]["week_from"] = rows[4]["week_to"] = 4  # weeks 4 and 5 now share a week; week 5 is empty
        rows[0]["hours"] = 2
        rows[1]["week_from"] = None
        rows[-1]["week_from"] = rows[-1]["week_to"] = 20
        _, flags = fit(rows, 18, 180)
        text = " ".join(flags)
        for expected in ("Week 5 has no topic", "Week 4 has 2 topics", "2 h for week 1", "has no week",
                         "outside the course", "Week 2 has no topic"):
            self.assertIn(expected, text)

    def test_overlapping_weeks_are_placed_in_order(self):
        plan, flags = fit(self.truth["tup_style"], 18, 180)  # 1-2, 2-3 (three topics), then 5: no week 4
        self.assertEqual([p["title"] for p in plan[:6]], ["Introduction to Statics", "Force Systems", "Moments",
                                                          "Couples and Resultants", "Equilibrium of Particles",
                                                          "Preliminary Examination"])
        self.assertTrue(plan[2]["outcomes"])  # inherited from the merged outcome cell
        self.assertEqual([p["week"] for p in plan if p["kind"] == "exam"], [6, 12, 18])
        self.assertEqual(plan[8]["title"], "Friction (part 1 of 3)")
        self.assertEqual(len(flags), 1)
        self.assertIn("Weeks 1–5", flags[0])

    def test_a_part_with_no_subtopics_is_flagged(self):
        rows = [{"id": "r1", "week_from": 1, "week_to": 3, "kind": "lesson", "topic": "Friction",
                 "subtopics": ["Dry friction", "Wedges"], "outcomes": [], "hours": None}]
        _, flags = fit(rows, 3, 180)
        self.assertTrue(any("Week 3" in f and "no subtopics" in f for f in flags))

    def test_default_split(self):
        self.assertEqual([p["minutes"] for p in default_split(180)], [10, 75, 70, 15, 10])
        self.assertEqual(sum(p["minutes"] for p in default_split(120)), 120)


class SyllabusApiTests(FakeFiles, ApiBase):
    def setUp(self):
        super().setUp()
        self.course = self.post("/api/courses", {"name": "Engineering Mechanics - Statics", "code": "Statics",
                                                 "term": "2026-2027 Sem 2"}).json()

    def upload(self, path: Path | None = None, name: str | None = None, body: bytes | None = None):
        f = io.BytesIO(body if body is not None else path.read_bytes())
        f.name = name or path.name
        return self.client.post(f"/api/courses/{self.course['id']}/syllabus", {"file": f},
                                HTTP_X_CSRFTOKEN=self.token)

    def put(self, url, data):
        return self.client.put(url, json.dumps(data), content_type="application/json", HTTP_X_CSRFTOKEN=self.token)

    def syllabus_dir(self) -> Path:
        return self.root / self.course["folder"] / "00 Syllabus"

    def test_upload_keeps_a_private_copy_and_reads_rows(self):
        r = self.upload(self.dir / "obe_table.docx", name=f"{MARKER}.docx")
        self.assertEqual(r.status_code, 201, r.content)
        cur = r.json()["current"]
        self.assertEqual((cur["version"], cur["label"], cur["read_rows"], cur["corrections"]), (1, "private", 16, 0))
        self.assertEqual(cur["filename"], "Syllabus v1.docx")  # never the uploaded name
        self.assertTrue((self.syllabus_dir() / "Syllabus v1.docx").is_file())
        r2 = self.upload(self.dir / "two_tables.docx")
        self.assertEqual(r2.json()["current"]["filename"], "Syllabus v2.docx")
        self.assertTrue((self.syllabus_dir() / "Syllabus v1.docx").is_file())
        self.assertNotIn(MARKER, json.dumps(r.json()))

    def test_upload_checks(self):
        cases = [(f"{MARKER}.doc", b"\xd0\xcf\x11\xe0"), ("s.txt", b"hello"), ("s.pdf", b"PK\x03\x04 not a pdf"),
                 ("s.docx", b"%PDF-1.7"), ("s.docx", b"PK\x03\x04broken zip"), ("s.pdf", b"%PDF-1.7 garbage"),
                 ("big.pdf", b"%PDF-" + b" " * (20 * 1024 * 1024))]
        for name, body in cases:
            with self.subTest(name):
                r = self.upload(name=name, body=body)
                self.assertEqual(r.status_code, 400, r.content)
                self.assertNotIn(MARKER, r.content.decode())
        self.assertEqual(SyllabusImport.objects.count(), 0)
        self.assertEqual(list(self.syllabus_dir().iterdir()), [])

    def test_corrections_count_and_stale_save(self):
        cur = self.upload(self.dir / "obe_table.docx").json()["current"]
        rows = cur["rows"]
        rows[0]["topic"] = "Introduction to Statics"  # 1 field
        del rows[1]  # 1 deleted row
        rows.append({"id": "", "week_from": 18, "week_to": 18, "kind": "other", "topic": "Course review",
                     "subtopics": [], "outcomes": [], "hours": None})  # 1 added row
        r = self.put(f"/api/syllabus/{cur['id']}", {"rows": rows, "revision": cur["revision"]})
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(r.json()["current"]["corrections"], 3)
        stale = self.put(f"/api/syllabus/{cur['id']}", {"rows": rows, "revision": cur["revision"]})
        self.assertEqual(stale.status_code, 400)

    def test_approve_creates_lessons_and_respects_existing_ones(self):
        cid = self.course["id"]
        by_hand = self.post(f"/api/courses/{cid}/lessons", {"week": 3, "title": "My own week 3"}).json()
        with_spec = self.post(f"/api/courses/{cid}/lessons", {"week": 4, "title": "Particles (mine)"}).json()
        f = io.BytesIO(json.dumps(small_spec()).encode())
        f.name = "spec.json"
        self.client.post(f"/api/lessons/{with_spec['id']}/import", {"file": f}, HTTP_X_CSRFTOKEN=self.token)

        cur = self.upload(self.dir / "obe_table.docx").json()["current"]
        r = self.post(f"/api/syllabus/{cur['id']}/approve", {"revision": cur["revision"]})
        self.assertEqual(r.status_code, 200, r.content)
        applied = r.json()["current"]["applied"]
        self.assertEqual(applied["outline_added"], [3, 4])  # made by hand: titles kept, outlines added
        self.assertEqual(applied["kept_spec"], [])
        self.assertEqual(len(applied["created"]), 14)  # 16 lesson weeks, 2 already existed
        self.assertEqual(Lesson.objects.get(pk=by_hand["id"]).title, "My own week 3")
        self.assertEqual(Lesson.objects.get(pk=with_spec["id"]).title, "Particles (mine)")
        self.assertEqual(r.json()["current"]["approval"], "approved")
        week6 = Lesson.objects.get(course_id=cid, week=6)
        self.assertEqual(week6.title, "Force System Resultants (part 1 of 2)")
        self.assertTrue((self.root / week6.folder).is_dir())

        # Chad edits week 6's outline; a second approval keeps his edit and reports it
        o = self.client.get(f"/api/courses/{cid}/outlines").json()["lessons"]
        w6 = next(x for x in o if x["week"] == 6)
        body = {"title": "Moments", "outline": {**w6["outline"], "subtopics": ["Moment of a force"]},
                "revision": w6["revision"]}
        self.assertEqual(self.put(f"/api/lessons/{w6['id']}/outline", body).status_code, 200)
        cur2 = self.upload(self.dir / "obe_table.docx").json()["current"]
        r2 = self.post(f"/api/syllabus/{cur2['id']}/approve", {"revision": cur2["revision"]}).json()["current"]
        self.assertIn(6, r2["applied"]["kept_edited"])
        self.assertIn(4, r2["applied"]["kept_spec"])
        self.assertEqual(Lesson.objects.get(pk=w6["id"]).title, "Moments")

        # changing a row after approval shows it
        rows = r2["rows"]
        rows[0]["topic"] = "Changed"
        after = self.put(f"/api/syllabus/{cur2['id']}", {"rows": rows, "revision": r2["revision"]}).json()
        self.assertEqual(after["current"]["approval"], "changed since approval")

    def test_outline_save_and_approve(self):
        cur = self.upload(self.dir / "week_list.docx").json()["current"]
        self.post(f"/api/syllabus/{cur['id']}/approve", {"revision": cur["revision"]})
        row = next(x for x in self.client.get(f"/api/courses/{self.course['id']}/outlines").json()["lessons"]
                   if x["week"] == 4)
        self.assertEqual(row["state"], "draft")
        self.assertEqual(sum(p["minutes"] for p in row["outline"]["sections"]), 180)
        self.assertEqual(row["outline"]["problems"], 7)
        bad = {**row["outline"], "sections": [{"part": "Everything", "minutes": 100, "slides": 20}]}
        r = self.put(f"/api/lessons/{row['id']}/outline", {"title": row["title"], "outline": bad,
                                                          "revision": row["revision"]})
        self.assertEqual(r.status_code, 400)
        self.assertIn("100 min", r.json()["detail"])
        ok = self.put(f"/api/lessons/{row['id']}/outline", {"title": row["title"], "outline": row["outline"],
                                                           "revision": row["revision"]}).json()
        self.assertEqual(self.post(f"/api/lessons/{row['id']}/outline/approve", {"revision": row["revision"]})
                         .status_code, 400, "stale revision")
        approved = self.post(f"/api/lessons/{row['id']}/outline/approve", {"revision": ok["revision"]}).json()
        self.assertEqual(approved["state"], "approved")
        changed = self.put(f"/api/lessons/{row['id']}/outline",
                           {"title": "New title", "outline": row["outline"], "revision": approved["revision"]})
        self.assertEqual(changed.json()["state"], "changed since approval")

    def test_course_plan(self):
        url = f"/api/courses/{self.course['id']}/plan"
        plan = self.client.get(url).json()
        self.assertEqual((plan["weeks"], plan["problems"]), (18, 7))
        r = self.put(url, {"weeks": 16, "minutes_per_class": 120, "split": plan["split"]}).json()
        self.assertEqual(sum(p["minutes"] for p in r["split"]), 120)  # untouched split is rescaled
        bad = [{"part": "All", "minutes": 100, "slides": 10}]
        self.assertEqual(self.put(url, {"weeks": 16, "minutes_per_class": 120, "split": bad}).status_code, 400)

    def test_start_by_hand(self):
        r = self.post(f"/api/courses/{self.course['id']}/syllabus", {"manual": True})
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.json()["current"]["file_type"], "manual")
