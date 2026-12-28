"""Phase 6: library import, page index, printed page numbers, OCR adapter, claim-to-page matching, See also."""

from __future__ import annotations

import logging
import subprocess
import sys
from pathlib import Path
from unittest import mock

from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import connection
from django.test import Client

from core import jobs, library, ocr
from core.models import Course, LibraryDoc, Lesson, PageMatch
from core.specs import save_spec
from core.tests import fakedocs
from core.tests.helpers import MARKER, TempRootTestCase, small_spec
from engine.deck import page_list
from privacy_gate import guard


def _upload(client: Client, path: Path, kind: str, **meta):
    data = {"file": SimpleUploadedFile(path.name, path.read_bytes()), "kind": kind, "title": meta.pop("title", path.stem)}
    data.update(meta)
    return client.post("/api/library", data)


class LibraryBase(TempRootTestCase):
    def setUp(self):
        super().setUp()
        self.client = Client()
        self.work = self.root / "_inputs"
        self.work.mkdir()

    def add_book(self, scanned: bool = True, **meta) -> LibraryDoc:
        path = fakedocs.make_textbook(self.work / "book.pdf", scanned=scanned)
        meta.setdefault("authors", "Writer, Fake A.; Second, B.")
        meta.setdefault("year", "2024")
        meta.setdefault("publisher", "Fake Press")
        resp = _upload(self.client, path, "book", title="Fake Statics", **meta)
        self.assertEqual(resp.status_code, 200, resp.content[:300])
        jobs.work(once=True)
        return LibraryDoc.objects.get(title="Fake Statics")


class ImportTests(LibraryBase):
    def test_book_is_copied_private_and_indexed_with_printed_numbers(self):
        with mock.patch.object(ocr, "available", return_value=False):
            doc = self.add_book()
        self.assertEqual(doc.status, "ready")
        self.assertEqual(doc.label, "private")
        self.assertTrue(doc.filename.startswith("Reference PDFs/"))
        self.assertTrue((self.root / doc.filename).is_file())
        self.assertEqual(doc.pages_total, fakedocs.FRONT + fakedocs.PRINTED_PAGES)
        pages = {p.number: p for p in doc.pages.all()}
        self.assertEqual(pages[1].printed, "i")
        self.assertEqual(pages[fakedocs.FRONT].printed, "vi")
        self.assertEqual(pages[fakedocs.FRONT + 1].printed, "1")
        self.assertEqual(pages[fakedocs.FRONT + 12].printed, "12")
        self.assertEqual(doc.authors[0], {"family": "Writer", "given": "Fake A."})
        self.assertIn("look scanned but OCR is not installed", doc.message)
        self.assertEqual(doc.pages_empty, 1)

    def test_pdf_page_labels_are_used(self):
        path = fakedocs.make_labelled(self.work / "lab.pdf")
        _upload(self.client, path, "book", title="Labelled")
        jobs.work(once=True)
        doc = LibraryDoc.objects.get(title="Labelled")
        self.assertEqual(doc.label_source, "pdf")
        self.assertEqual([p.printed for p in doc.pages.all()][:6], ["i", "ii", "iii", "iv", "1", "2"])

    def test_manual_offset(self):
        with mock.patch.object(ocr, "available", return_value=False):
            doc = self.add_book()
        resp = self.client.put(f"/api/library/{doc.pk}", {"title": doc.title, "page_offset": -5, "offset_from": 6},
                               content_type="application/json")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(doc.pages.get(number=6).printed, "1")
        self.assertEqual(doc.pages.get(number=6).printed_source, "manual")

    def test_deck_module_and_exam(self):
        deck = fakedocs.make_deck(self.work / "old.pptx")
        module = fakedocs.make_docx(self.work / "mod.docx")
        exam = fakedocs.make_docx(self.work / "exam.docx", kind="exam")
        for path, kind in [(deck, "deck"), (module, "module"), (exam, "exam")]:
            self.assertEqual(_upload(self.client, path, kind, title=f"Old {kind}").status_code, 200)
        jobs.work(once=True)
        d = LibraryDoc.objects.get(kind="deck")
        self.assertEqual((d.status, d.pages_total), ("ready", 3))
        self.assertIn("Old note on moments", d.pages.get(number=3).text)
        self.assertTrue(d.filename.startswith("Old Materials/Decks/"))
        e = LibraryDoc.objects.get(kind="exam")
        self.assertTrue(e.filename.startswith("Question Bank/Past exams/"))
        self.assertGreater(e.pages_total, 1)

    def test_upload_checks(self):
        pdf = fakedocs.make_labelled(self.work / "a.pdf")
        self.assertEqual(_upload(self.client, pdf, "deck").status_code, 400)  # a deck must be .pptx
        fake = self.work / "fake.pdf"
        fake.write_bytes(b"not a pdf at all")
        self.assertEqual(_upload(self.client, fake, "book").status_code, 400)
        self.assertEqual(_upload(self.client, pdf, "book").status_code, 200)
        self.assertEqual(_upload(self.client, pdf, "book", title="again").status_code, 400)  # same file twice
        self.assertEqual(LibraryDoc.objects.count(), 1)

    def test_damaged_pdf_fails_without_text(self):
        bad = self.work / "bad.pdf"
        bad.write_bytes(b"%PDF-1.4\n" + MARKER.encode() + b"\n%%EOF")
        _upload(self.client, bad, "book", title="Bad")
        job = jobs.work(once=True)
        doc = LibraryDoc.objects.get(title="Bad")
        self.assertEqual(doc.status, "failed")
        self.assertNotIn(MARKER, doc.message)
        from core.models import Job

        self.assertNotIn(MARKER, Job.objects.get(kind="index_library").error)
        self.assertEqual(job, 1)

    def test_delete_removes_index_rows(self):
        with mock.patch.object(ocr, "available", return_value=False):
            doc = self.add_book()
        self.client.delete(f"/api/library/{doc.pk}")
        with connection.cursor() as cur:
            cur.execute("SELECT count(*) FROM library_fts")
            self.assertEqual(cur.fetchone()[0], 0)


class OcrTests(LibraryBase):
    def test_scanned_page_goes_to_ocr(self):
        calls = []

        def fake_read(image):
            calls.append(image.size)
            return "A couple is two parallel forces of equal size and opposite direction.\n21"

        with mock.patch.object(ocr, "available", return_value=True), mock.patch.object(ocr, "read_image", fake_read):
            doc = self.add_book()
        self.assertEqual(len(calls), 1)
        page = doc.pages.get(number=fakedocs.FRONT + fakedocs.SCANNED)
        self.assertTrue(page.ocr)
        self.assertEqual(page.printed, str(fakedocs.SCANNED))
        self.assertEqual(doc.pages_ocr, 1)
        self.assertEqual(doc.message, "")

    def test_real_tesseract_if_installed(self):
        if not ocr.available():
            self.skipTest("Tesseract is not installed on this PC")
        doc = self.add_book()
        page = doc.pages.get(number=fakedocs.FRONT + fakedocs.SCANNED)
        self.assertTrue(page.ocr)
        self.assertIn("couple", page.text.lower())


class GuardProgramTests(TempRootTestCase):
    def test_programs_blocked_outside_window(self):
        with self.assertRaises(guard.ProcessBlocked):
            subprocess.run([sys.executable, "-c", "pass"], executable=sys.executable)

    def test_window_allows_only_that_program(self):
        other = Path(r"C:\Windows\System32\where.exe")
        python = Path(sys.executable).name.lower()
        with mock.patch.object(guard, "PROGRAMS", {python, "where.exe"}), guard.program_window(sys.executable) as exe:
            done = subprocess.run([exe, "-c", "print(1)"], executable=exe, capture_output=True)
            self.assertEqual(done.returncode, 0)
            if other.is_file():
                with self.assertRaises(guard.ProcessBlocked):
                    subprocess.run([str(other), "x"], executable=str(other), capture_output=True)
            with self.assertRaises(guard.ProcessBlocked):  # no executable given: refused
                subprocess.run([exe, "-c", "pass"], capture_output=True)
        with self.assertRaises(guard.ProcessBlocked):
            subprocess.run([sys.executable, "-c", "pass"], executable=sys.executable)

    def test_window_needs_an_absolute_existing_exe(self):
        for bad in ("python.exe", r"C:\nope\missing.exe", __file__, sys.executable, r"C:\Windows\System32\cmd.exe",
                    r"\\127.0.0.1\c$\Program Files\Tesseract-OCR\tesseract.exe",
                    r"\\?\C:\Program Files\Tesseract-OCR\tesseract.exe", r"C:/Program Files/Tesseract-OCR/tesseract.exe"):
            with self.assertRaises(guard.ProcessBlocked):
                with guard.program_window(bad):
                    pass


    def test_window_does_not_leak_to_another_thread(self):
        import contextvars
        import threading

        python = Path(sys.executable).name.lower()
        with mock.patch.object(guard, "PROGRAMS", {python}):
            with guard.program_window(sys.executable):
                ctx = contextvars.copy_context()
            errors = []

            def start():
                try:
                    subprocess.run([sys.executable, "-c", "pass"], executable=sys.executable)
                except guard.ProcessBlocked:
                    errors.append("blocked")

            t = threading.Thread(target=lambda: ctx.run(start))
            t.start()
            t.join()
        self.assertEqual(errors, ["blocked"])

    def test_ocr_uses_only_tesseract_by_name(self):
        with mock.patch.object(ocr, "env_value", return_value=r"C:\Windows\System32\cmd.exe"):
            self.assertIsNone(ocr.executable())
        with mock.patch.object(ocr, "env_value", return_value=r"\\127.0.0.1\c$\x\tesseract.exe"):
            self.assertIsNone(ocr.executable())


class HardeningTests(LibraryBase):
    def test_zip_with_lying_sizes_is_refused(self):
        import struct
        import zipfile

        path = self.work / "liar.pptx"
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("ppt/big.bin", b"\0" * (60 * 1024 * 1024))
        data = bytearray(path.read_bytes())
        data[22:26] = struct.pack("<I", 100)  # local header: uncompressed size
        cd = data.find(b"PK\x01\x02")
        data[cd + 24:cd + 28] = struct.pack("<I", 100)  # central directory: uncompressed size
        path.write_bytes(bytes(data))
        with self.assertRaises(library.SafeError):
            library._check_office(path)

    def test_bidi_characters_are_dropped_from_file_names(self):
        from core.folders import safe_name

        self.assertEqual(safe_name("\u202eexe.fdp"), "exe.fdp")

    def test_bad_choice_is_not_echoed(self):
        path = fakedocs.make_textbook(self.work / "b.pdf")
        resp = _upload(self.client, path, "book", label="CANARY-7f3a")
        self.assertEqual(resp.status_code, 400)
        self.assertNotIn(b"CANARY", resp.content)


class MatchTests(LibraryBase):
    def setUp(self):
        super().setUp()
        self.course = Course.objects.create(name="Statics", term="T1", folder="Statics/T1")
        self.lesson = Lesson.objects.create(course=self.course, week=4, title="Equilibrium", folder="Statics/T1/w4")
        spec = small_spec(claims=[
            {"id": "c1", "text": "Two force vectors are added with the parallelogram law; the resultant is the diagonal."},
            {"id": "c2", "text": "The maximum static friction force equals the coefficient of static friction times "
                                 "the normal force."},
            {"id": "c3", "text": "Zebras migrate across savannas."},
        ])
        spec["slides"][1]["body"][0]["claim"] = "c1"
        save_spec(self.lesson.pk, spec, note="test")
        self.lesson.refresh_from_db()
        with mock.patch.object(ocr, "available", return_value=False):
            self.doc = self.add_book()

    def test_top_page_is_the_right_one_and_see_also_reaches_the_spec(self):
        data = self.client.post(f"/api/lessons/{self.lesson.pk}/pages").json()
        claims = {c["id"]: c for c in data["claims"]}
        self.assertEqual(claims["c1"]["matches"][0]["page"]["printed"], "3")
        self.assertEqual(claims["c2"]["matches"][0]["page"]["printed"], "26")
        self.assertLessEqual(len(claims["c1"]["matches"]), 3)
        self.assertEqual(claims["c3"]["matches"], [])  # nothing about zebras: stays unmatched
        best = claims["c1"]["matches"][0]["id"]
        self.assertEqual(self.client.put(f"/api/page-matches/{best}", {"status": "accepted"},
                                         content_type="application/json").status_code, 200)
        resp = self.client.post(f"/api/lessons/{self.lesson.pk}/pages/apply")
        self.assertEqual(resp.status_code, 200, resp.content[:300])
        self.lesson.refresh_from_db()
        self.assertEqual(self.lesson.spec_version, 2)
        c1 = next(c for c in self.lesson.spec["claims"] if c["id"] == "c1")
        self.assertEqual(c1["see_also"], [{"ref": f"lib{self.doc.pk}", "page": "3"}])
        ref = next(r for r in self.lesson.spec["references"] if r["id"] == f"lib{self.doc.pk}")
        self.assertEqual((ref["kind"], ref["label"], ref["title"]), ("book", "private", "Fake Statics"))

    def test_one_shared_common_word_is_not_a_match(self):
        self.assertEqual(library.search("Zebras migrate across the savanna every year."), [])  # "every" is on p. 8
        self.assertEqual([library.needed_terms(n) for n in (1, 2, 5, 7, 12)], [1, 2, 2, 3, 4])

    def test_pages_render_safely_from_many_threads(self):
        import threading

        path = self.root / self.doc.filename
        sizes, errors = [], []

        def render(n):
            try:
                sizes.append(library.render_page(path, n, 0.5).size)
            except Exception as e:  # noqa: BLE001
                errors.append(type(e).__name__)

        threads = [threading.Thread(target=render, args=(1 + i % 10,)) for i in range(12)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        self.assertEqual((errors, len(sizes)), ([], 12))

    def test_stricter_book_label_reaches_lessons_that_cite_it(self):
        self.doc.label = "open"
        self.doc.save()
        self.lesson.label = "open"
        self.lesson.save()
        self.client.post(f"/api/lessons/{self.lesson.pk}/pages")
        library.decide(PageMatch.objects.filter(claim_id="c1").first(), "accepted")
        self.client.post(f"/api/lessons/{self.lesson.pk}/pages/apply")
        self.lesson.refresh_from_db()
        self.assertEqual(self.lesson.label, "open")
        resp = self.client.put(f"/api/library/{self.doc.pk}", {"title": "Fake Statics", "label": "no_ai"},
                               content_type="application/json")
        self.assertEqual(resp.status_code, 200, resp.content[:300])
        self.lesson.refresh_from_db()
        self.assertEqual(self.lesson.label, "no_ai")
        ref = next(r for r in self.lesson.spec["references"] if r["id"] == f"lib{self.doc.pk}")
        self.assertEqual(ref["label"], "no_ai")

    def test_changed_claim_text_drops_its_accepted_page(self):
        self.client.post(f"/api/lessons/{self.lesson.pk}/pages")
        m = PageMatch.objects.filter(claim_id="c1").first()
        library.decide(m, "accepted")
        spec = dict(self.lesson.spec)
        spec["claims"] = [{**c, "text": c["text"] + " Edited."} if c["id"] == "c1" else c for c in spec["claims"]]
        save_spec(self.lesson.pk, spec, note="edit")
        self.lesson.refresh_from_db()
        resp = self.client.post(f"/api/lessons/{self.lesson.pk}/pages/apply")
        self.assertEqual(resp.status_code, 400)  # the accepted page was for the old wording

    def test_open_lesson_citing_private_book_becomes_private(self):
        self.lesson.label = "open"
        self.lesson.save()
        self.client.post(f"/api/lessons/{self.lesson.pk}/pages")
        library.decide(PageMatch.objects.filter(claim_id="c1").first(), "accepted")
        self.client.post(f"/api/lessons/{self.lesson.pk}/pages/apply")
        self.lesson.refresh_from_db()
        self.assertEqual(self.lesson.label, "private")

    def test_citation_check_sample_and_marks(self):
        self.client.post(f"/api/lessons/{self.lesson.pk}/pages")
        for m in PageMatch.objects.filter(rank=1):
            library.decide(m, "accepted")
        data = self.client.get("/api/citation-check").json()
        self.assertEqual(data["accepted"], 2)
        self.assertEqual(len(data["sample"]), 2)
        mid = data["sample"][0]["id"]
        self.client.put(f"/api/page-matches/{mid}", {"checked": "right"}, content_type="application/json")
        self.assertEqual(self.client.get("/api/citation-check").json()["right"], 1)

    def test_page_image_and_text(self):
        page = self.doc.pages.get(number=fakedocs.FRONT + 3)
        img = self.client.get(f"/api/library/pages/{page.pk}/image")
        self.assertEqual((img.status_code, img["Content-Type"]), (200, "image/png"))
        self.assertIn("parallelogram", self.client.get(f"/api/library/pages/{page.pk}").json()["page"]["text"])

    def test_pdf_loggers_are_pinned(self):
        for name in ("pdfminer", "pdfplumber", "pypdfium2"):
            self.assertGreaterEqual(logging.getLogger(name).getEffectiveLevel(), logging.ERROR)

    def test_no_page_text_in_logs(self):
        with self.assertLogs(level=logging.DEBUG) as logs:
            logging.getLogger("core.worker").info("start")
            self.client.post(f"/api/lessons/{self.lesson.pk}/pages")
            self.add_book_again()
        joined = "\n".join(logs.output)
        self.assertNotIn("parallelogram", joined)
        self.assertNotIn("friction", joined)

    def add_book_again(self):
        library.enqueue_index(self.doc)
        with mock.patch.object(ocr, "available", return_value=False):
            jobs.work(once=True)


class ReferenceTextTests(TempRootTestCase):
    def test_page_list(self):
        self.assertEqual(page_list(["12"]), " See p. 12.")
        self.assertEqual(page_list(["40", "12"]), " See pp. 12, 40.")
        self.assertEqual(page_list(["PDF page 7"]), " See PDF page 7.")
        self.assertEqual(page_list(["5", "PDF page 2"]), " See p. 5; PDF page 2.")
