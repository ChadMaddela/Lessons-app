"""Phase 2: folders, safety, specs, jobs, versioning and the API."""

from __future__ import annotations

import io
import json
import logging

from django.test import Client
from pptx import Presentation

from core import folders, jobs
from core.models import Course, Job, Lesson, OutputFile
from core.safe_errors import SafeLogFilter
from core.tests.helpers import MARKER, TempRootTestCase, small_spec
from core.versioning import file_state, output_path


class SafeNameTests(TempRootTestCase):
    def test_windows_safe(self):
        self.assertEqual(folders.safe_name('Statics: forces <2D> "intro"?'), "Statics - forces 2D intro")
        self.assertEqual(folders.safe_name("CON"), "_CON")
        self.assertEqual(folders.safe_name("nul.txt"), "_nul.txt")
        self.assertEqual(folders.safe_name("Week 1 ... "), "Week 1")
        self.assertEqual(folders.safe_name("a/b\\c|d"), "a b c d")
        self.assertEqual(folders.safe_name("   "), "Untitled")
        long = folders.safe_name("word " * 40)
        self.assertLessEqual(len(long), folders.MAX_NAME)
        self.assertFalse(long.endswith(" "))

    def test_resolve_stays_inside_root(self):
        with self.assertRaises(Exception):
            folders.resolve("../outside")
        self.assertEqual(folders.resolve("a/b"), (self.root / "a" / "b").resolve())


class ApiBase(TempRootTestCase):
    def setUp(self):
        super().setUp()
        self.client = Client(enforce_csrf_checks=True)
        self.client.get("/")  # the app page sets the CSRF cookie
        self.token = self.client.cookies["csrftoken"].value

    def post(self, url, data=None, **kw):
        return self.client.post(url, json.dumps(data or {}), content_type="application/json",
                                HTTP_X_CSRFTOKEN=self.token, **kw)

    def make_lesson(self, spec: dict | None = None) -> Lesson:
        c = self.post("/api/courses", {"name": "Engineering Mechanics - Statics", "code": "Statics",
                                       "term": "2026-2027 Sem 2"}).json()
        lesson = self.post(f"/api/courses/{c['id']}/lessons", {"week": 4, "title": "Equilibrium: particles"}).json()
        if spec is not None:
            upload = io.BytesIO(json.dumps(spec).encode())
            upload.name = "lesson.json"
            r = self.client.post(f"/api/lessons/{lesson['id']}/import", {"file": upload}, HTTP_X_CSRFTOKEN=self.token)
            self.assertEqual(r.status_code, 201, r.content)
        return Lesson.objects.get(pk=lesson["id"])

    def build(self, lesson: Lesson, force: bool = False) -> Job:
        r = self.post(f"/api/lessons/{lesson.pk}/build", {"force": force})
        self.assertEqual(r.status_code, 202, r.content)
        jobs.work(once=True)
        return Job.objects.get(pk=r.json()["id"])


class SecurityTests(ApiBase):
    def test_post_without_csrf_token_is_refused(self):
        r = Client(enforce_csrf_checks=True).post("/api/courses", json.dumps({"name": "X", "term": "T"}),
                                                  content_type="application/json")
        self.assertEqual(r.status_code, 403)
        self.assertEqual(Course.objects.count(), 0)

    def test_other_host_is_refused(self):
        self.assertEqual(self.client.get("/api/courses", HTTP_HOST="evil.example").status_code, 400)

    def test_upload_checks(self):
        lesson = self.make_lesson()
        url = f"/api/lessons/{lesson.pk}/import"
        for name, body in [("spec.txt", b"{}"), ("spec.json", b"not json"), ("big.json", b" " * (3 * 1024 * 1024))]:
            f = io.BytesIO(body)
            f.name = name
            r = self.client.post(url, {"file": f}, HTTP_X_CSRFTOKEN=self.token)
            self.assertIn(r.status_code, (400, 413), name)
        self.assertEqual(Lesson.objects.get(pk=lesson.pk).spec_version, 0)

    def test_invalid_spec_error_hides_lesson_text(self):
        lesson = self.make_lesson()
        bad = small_spec()
        bad["slides"][1]["layout"] = MARKER  # an invalid value that is also "private text"
        bad["slides"][1]["notes"] = ""
        r = self.client.put(f"/api/lessons/{lesson.pk}/spec", json.dumps({"spec": bad, "base_version": 0}),
                            content_type="application/json", HTTP_X_CSRFTOKEN=self.token)
        self.assertEqual(r.status_code, 400)
        self.assertNotIn(MARKER, r.content.decode())
        self.assertIn("slides.1.layout", r.content.decode())

    def test_failed_job_hides_lesson_text(self):
        spec = small_spec(problems=[{"id": "p1", "template": MARKER, "params": {}}])
        lesson = self.make_lesson(spec)
        job = self.build(lesson)
        self.assertEqual(job.status, "failed")
        self.assertNotIn(MARKER, job.error + job.where + json.dumps(job.result))
        self.assertIn("KeyError", job.error)

    def test_log_filter_hides_exception_message(self):
        stream = io.StringIO()
        handler = logging.StreamHandler(stream)
        handler.addFilter(SafeLogFilter())
        log = logging.getLogger("test.safe")
        log.addHandler(handler)
        try:
            raise ValueError(f"slide text {MARKER}")
        except ValueError:
            log.error("failed", exc_info=True)
        finally:
            log.removeHandler(handler)
        self.assertNotIn(MARKER, stream.getvalue())
        self.assertIn("ValueError", stream.getvalue())


class CourseAndSpecTests(ApiBase):
    def test_course_creates_folder_tree(self):
        lesson = self.make_lesson()
        course_dir = self.root / "Engineering Mechanics - Statics" / "2026-2027 Sem 2"
        for sub in folders.COURSE_FOLDERS:
            self.assertTrue((course_dir / sub).is_dir(), sub)
        for sub in folders.ROOT_FOLDERS:
            self.assertTrue((self.root / sub).is_dir(), sub)
        self.assertTrue((course_dir / "01 Lessons" / "Week 04 - Equilibrium - particles").is_dir())
        self.assertEqual(lesson.label, "private")

    def test_duplicate_week_refused(self):
        lesson = self.make_lesson()
        r = self.post(f"/api/courses/{lesson.course_id}/lessons", {"week": 4, "title": "Again"})
        self.assertEqual(r.status_code, 400)

    def test_spec_versions_and_stale_edit(self):
        lesson = self.make_lesson(small_spec())
        self.assertEqual(lesson.spec_version, 1)
        spec = lesson.spec
        spec["slides"][1]["title"] = "Balance of forces"
        url = f"/api/lessons/{lesson.pk}/spec"
        r = self.client.put(url, json.dumps({"spec": spec, "base_version": 1}), content_type="application/json",
                            HTTP_X_CSRFTOKEN=self.token)
        self.assertEqual(r.json()["spec_version"], 2)
        r = self.client.put(url, json.dumps({"spec": spec, "base_version": 1}), content_type="application/json",
                            HTTP_X_CSRFTOKEN=self.token)
        self.assertEqual(r.status_code, 409)
        self.assertEqual(lesson.spec_versions.count(), 2)

    def test_wrong_week_refused(self):
        lesson = self.make_lesson()
        upload = io.BytesIO(json.dumps(small_spec(week=5)).encode())
        upload.name = "w5.json"
        r = self.client.post(f"/api/lessons/{lesson.pk}/import", {"file": upload}, HTTP_X_CSRFTOKEN=self.token)
        self.assertEqual(r.status_code, 400)


class VersioningTests(ApiBase):
    def test_edit_regenerate_keeps_both_versions(self):
        """The Phase 2 acceptance flow: build, edit the deck by hand, rebuild, both versions exist."""
        lesson = self.make_lesson(small_spec())
        job = self.build(lesson)
        self.assertEqual(job.status, "done", job.error)
        v1 = OutputFile.objects.get(lesson=lesson, version=1)
        self.assertEqual(file_state(v1), "unchanged")

        again = self.build(lesson)
        self.assertTrue(again.result["skipped"])
        self.assertEqual(OutputFile.objects.filter(lesson=lesson).count(), 1)

        path = output_path(v1)  # the user edits Slides v1 in PowerPoint
        prs = Presentation(str(path))
        prs.slides[1].shapes.title.text_frame.text = "My own title"
        prs.save(str(path))
        edited = path.read_bytes()
        self.assertEqual(file_state(v1), "edited")

        job = self.build(lesson)
        self.assertEqual(job.result["version"], 2)
        self.assertEqual(path.read_bytes(), edited)  # the edited file was left alone
        v2 = OutputFile.objects.get(lesson=lesson, version=2)
        self.assertEqual(file_state(v2), "unchanged")
        self.assertEqual(Presentation(str(output_path(v2))).slides[1].shapes.title.text_frame.text, "Balance")

    def test_spec_edit_then_build_writes_next_version(self):
        lesson = self.make_lesson(small_spec())
        self.build(lesson)
        spec = Lesson.objects.get(pk=lesson.pk).spec
        spec["slides"][1]["title"] = "Balance of forces"
        self.client.put(f"/api/lessons/{lesson.pk}/spec", json.dumps({"spec": spec, "base_version": 1}),
                        content_type="application/json", HTTP_X_CSRFTOKEN=self.token)
        job = self.build(lesson)
        self.assertEqual((job.result["version"], OutputFile.objects.get(pk=job.result["output_id"]).spec_version),
                         (2, 2))
        self.assertEqual(sorted(p.name for p in folders.resolve(lesson.folder).glob("*.pptx")),
                         ["Slides v1.pptx", "Slides v2.pptx"])

    def test_file_already_in_folder_is_not_overwritten(self):
        lesson = self.make_lesson(small_spec())
        folder = folders.resolve(lesson.folder)
        (folder / "Slides v1.pptx").write_bytes(b"my own deck")
        job = self.build(lesson)
        self.assertEqual(job.result["version"], 2)
        self.assertEqual((folder / "Slides v1.pptx").read_bytes(), b"my own deck")

    def test_approval_tracks_later_edits(self):
        lesson = self.make_lesson(small_spec())
        job = self.build(lesson)
        oid = job.result["output_id"]
        r = self.client.get(f"/api/outputs/{oid}/download")
        self.assertEqual((r.status_code, b"".join(r.streaming_content)[:2]), (200, b"PK"))  # a .pptx is a zip
        r.close()
        self.assertEqual(self.post(f"/api/outputs/{oid}/approve").json()["approval"], "as approved")
        path = output_path(OutputFile.objects.get(pk=oid))
        path.write_bytes(path.read_bytes() + b"\0")
        out = next(o for o in self.client.get(f"/api/lessons/{lesson.pk}").json()["outputs"] if o["id"] == oid)
        self.assertEqual((out["state"], out["approval"]), ("edited", "changed since approval"))

    def test_interrupted_job_is_retried(self):
        lesson = self.make_lesson(small_spec())
        job = jobs.enqueue("build_slides", {"lesson_id": lesson.pk}, lesson)
        Job.objects.filter(pk=job.pk).update(status="running", attempts=1)
        jobs.work(once=True)
        job.refresh_from_db()
        self.assertEqual((job.status, job.attempts), ("done", 2))
