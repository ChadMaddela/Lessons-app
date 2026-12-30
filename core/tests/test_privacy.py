"""Phase 5: privacy_gate. Private "canary" text is planted everywhere a lesson keeps text; it must never reach the
wire, the outgoing log, a job record, an error message or a log line. No real network is used: the gate's one
transport function is replaced by a fake that records every byte it is given."""

from __future__ import annotations

import ast
import asyncio
import subprocess
import sys
import io
import json
import logging
import os
import re
import socket
import urllib.error
import urllib.request
from dataclasses import dataclass, replace
from datetime import timedelta
from pathlib import Path
from unittest import mock

from django.utils import timezone

from core import drafting
from core.jobs import claim_next, enqueue, run_job
from core.safe_errors import SafeError
from core.models import Course, Draft, Job, Lesson, Source, SyllabusImport
from core.syllabus import approve_outline, lesson_label, save_outline
from core.tests.helpers import TempRootTestCase
from engine.spec import Lesson as LessonSpec
from privacy_gate import gate, guard
from privacy_gate.labels import Text, app_text
from privacy_gate.models import GateCache, OutgoingLog
from privacy_gate.prompts import DRAFT_INSTRUCTION
from engine import up1
from privacy_gate.requests import GeminiDraft, SourceExcerpt

ROOT = Path(__file__).resolve().parents[2]
CANARY = "CANARY-PRIVATE-9b1e"  # in text that must never leave
NO_AI = "CANARY-NOAI-44d0"  # in text labelled no_ai
KEY = "test-key-SECRET-5c2a"  # a fake API key: must never be logged
SPLIT = [{"part": "Title, outcomes, recap", "minutes": 10, "slides": 3},
         {"part": "Concepts", "minutes": 75, "slides": 25},
         {"part": "Worked problems", "minutes": 70, "slides": 14},
         {"part": "Quiz", "minutes": 15, "slides": 0},
         {"part": "Summary and references", "minutes": 10, "slides": 2}]


def section(number: str) -> dict:
    return next(s for s in up1.catalog()["sections"] if s["id"] == number)


class FakeNet:
    """Stands in for privacy_gate.gate._post: records what would have been sent and answers like the services."""

    def __init__(self, gemini_status: int = 200):
        self.sent: list[tuple[str, str, dict, bytes]] = []
        self.gemini_status = gemini_status

    def __call__(self, host, path, headers, body):
        self.sent.append((host, path, dict(headers), body))
        data = json.loads(body)
        if self.gemini_status != 200:
            return self.gemini_status, b'{"error": {"code": 429}}', 120
        prompt = data["contents"][0]["parts"][0]["text"]
        ids = [int(x) for x in re.findall(r"^\[(\d+)\]", prompt, re.M)]
        subs = [ln[2:] for ln in prompt.split("Subtopics for this part, in teaching order:\n")[1].splitlines()
                if ln.startswith("- ")]
        draft = {
            "slides": [{"title": f"About {s[:40]}", "subtopic": s,
                        "points": [{"text": "Forces on a body at rest add up to zero.", "claim": "c1"},
                                   {"eq": "\\sum F_x = 0"}],
                        "discuss": "start from a picture", "ask": "what holds it up?", "simply": "pushes cancel",
                        "diagram": "a box on a table"} for s in subs],
            "claims": [{"id": "c1", "text": "A body at rest has zero net force.", "source_ids": ids[:1] + [999]}],
            "summary": ["Net force is zero at rest."] if "summary points" in prompt else [],
        }
        reply = {"candidates": [{"content": {"parts": [{"text": json.dumps(draft)}]}, "finishReason": "STOP"}],
                 "usageMetadata": {"promptTokenCount": 10, "candidatesTokenCount": 20, "totalTokenCount": 30}}
        return 200, json.dumps(reply).encode(), None

    def wire(self) -> str:
        return "\n".join(f"{h} {p} {json.dumps(hd)} {b.decode()}" for h, p, hd, b in self.sent)


class GateBase(TempRootTestCase):
    def setUp(self):
        super().setUp()
        self._env = mock.patch.dict(os.environ, {"GEMINI_API_KEY": KEY})
        self._env.start()
        self.course = Course.objects.create(name="Engineering Mechanics - Statics", code="Statics",
                                            term="2026-2027 Sem 2", folder="c1", split=SPLIT)
        self.lesson = self._lesson(5, "Equilibrium of a Particle",
                                   ["Draw a free-body diagram", "Solve two-dimensional equilibrium"],
                                   ["Free-body diagrams", "Equations of equilibrium", "Coplanar force systems",
                                    "Cables and pulleys"])
        # private material in other places: another lesson, a spec, a syllabus, private and no_ai sources
        self.other = self._lesson(6, f"Moments {CANARY}", [f"Outcome {CANARY}"], [f"Subtopic {CANARY}"])
        self.lesson.spec = {"notes": f"spec text {CANARY}"}
        self.lesson.save()
        SyllabusImport.objects.create(course=self.course, version=1, file_type="manual",
                                      rows=[{"topic": f"row {CANARY}"}], parsed=[])
        # private and no_ai records at the very pages the local list would pick for this lesson
        Source.objects.create(url=section("5.08")["url"], domain="phys.libretexts.org", title=f"T {CANARY}",
                              publisher="X", licence="x", credit="x", label="private", excerpt=f"E {CANARY}")
        Source.objects.create(url=section("12.02")["url"], domain="phys.libretexts.org", title=f"T {NO_AI}",
                              publisher="X", licence="x", credit="x", label="no_ai", excerpt=f"E {NO_AI}")

    def tearDown(self):
        self._env.stop()
        super().tearDown()

    def _lesson(self, week, title, outcomes, subtopics) -> Lesson:
        lesson = Lesson.objects.create(course=self.course, week=week, title=title, folder=f"c1/w{week}",
                                       outline={"outcomes": outcomes, "subtopics": subtopics, "sections": SPLIT,
                                                "problems": 7, "source": "test", "edited": False})
        return approve_outline(lesson)

    def lt(self, value: str, lesson: Lesson | None = None) -> Text:
        return Text(value, "private", f"lesson:{(lesson or self.lesson).pk}")

    def draft_request(self, **changes) -> GeminiDraft:
        base = GeminiDraft(lesson_id=self.lesson.pk, model="gemini-3.8-flash", part=1, parts=1,
                           instruction=Text(DRAFT_INSTRUCTION, "open", "app"), topic=self.lt(self.lesson.title),
                           outcomes=(self.lt("Draw a free-body diagram"),), subtopics=(self.lt("Free-body diagrams"),),
                           slides=5, minutes=15, sources=(), want_summary=True)
        return replace(base, **changes)

    def assert_clean(self, text: str) -> None:
        for secret in (CANARY, NO_AI, KEY):
            self.assertNotIn(secret, text)


class GuardTests(TempRootTestCase):
    def test_guard_is_installed_when_django_starts(self):
        self.assertTrue(guard.installed())

    def test_direct_connections_are_blocked_before_dns(self):
        # the audit event fires inside getaddrinfo before the lookup starts, so a refused name never reaches DNS
        with self.assertRaises(urllib.error.URLError) as caught:  # urllib wraps the block
            urllib.request.urlopen("https://example.com/", timeout=2)
        self.assertIsInstance(caught.exception.reason, guard.NetworkBlocked)
        with self.assertRaises(guard.NetworkBlocked):
            socket.getaddrinfo("generativelanguage.googleapis.com", 443)
        with self.assertRaises(guard.NetworkBlocked):
            socket.create_connection(("8.8.8.8", 53), timeout=1)
        with self.assertRaises(guard.NetworkBlocked):
            socket.socket().connect_ex(("1.1.1.1", 443))

    def test_loopback_only_to_ollama_or_this_process(self):
        guard.check_address(("127.0.0.1", 11434))  # Ollama: allowed
        own = socket.socket()
        own.bind(("127.0.0.1", 0))  # a fresh port of this process (as waitress makes to wake itself)
        own.listen(1)
        port = own.getsockname()[1]
        try:
            socket.create_connection(("127.0.0.1", port), timeout=2).close()
        finally:
            own.close()
        # a port named explicitly stands for another program's listener, such as a local proxy: blocked
        other = socket.socket()
        other.bind(("127.0.0.1", port))
        other.listen(1)
        try:
            with self.assertRaises(guard.NetworkBlocked):
                socket.create_connection(("127.0.0.1", port), timeout=2)
        finally:
            other.close()

    def test_low_level_sockets_datagrams_and_lookups_are_caught(self):
        import _socket

        with self.assertRaises(guard.NetworkBlocked):
            _socket.socket().connect(("8.8.8.8", 53))
        udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            for target in (("8.8.8.8", 53), ("127.0.0.1", 5353)):
                with self.assertRaises(guard.NetworkBlocked):
                    udp.sendto(CANARY.encode(), target)
        finally:
            udp.close()
        for lookup in (lambda: socket.gethostbyname(f"{CANARY}.example.com"),
                       lambda: socket.gethostbyname_ex("example.com"),
                       lambda: socket.gethostbyaddr("8.8.8.8"),
                       lambda: socket.getnameinfo(("8.8.8.8", 53), 0)):
            with self.assertRaises(guard.NetworkBlocked):
                lookup()

    def test_windows_asyncio_is_caught(self):
        # the Windows proactor connects with _overlapped.ConnectEx, which raises no audit event: it is wrapped
        listener = socket.socket()
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]
        listener.close()
        other = socket.socket()
        other.bind(("127.0.0.1", port))  # named port: stands for another program's listener
        other.listen(1)

        async def reach(host, port):
            _reader, writer = await asyncio.open_connection(host, port)
            writer.write(CANARY.encode())
            await writer.drain()

        try:
            for address in (("127.0.0.1", port), ("8.8.8.8", 53)):
                with self.assertRaises(guard.NetworkBlocked):
                    asyncio.run(reach(*address))
        finally:
            other.close()

    def test_child_processes_are_blocked(self):
        # a child process would run without the guard
        with self.assertRaises(guard.ProcessBlocked):
            subprocess.run([sys.executable, "-c", "pass"], check=False)
        with self.assertRaises(guard.ProcessBlocked):
            os.system("echo hi")
        if hasattr(os, "startfile"):  # only an existing folder may be opened (Explorer)
            for target in (f"https://example.com/?q={CANARY}", __file__):
                with self.assertRaises(guard.ProcessBlocked):
                    os.startfile(target)

    def test_proxy_settings_are_cleared(self):
        for var in guard.PROXY_VARS:
            self.assertNotIn(var, os.environ)
            self.assertNotIn(var.lower(), os.environ)

    def test_window_allows_only_its_own_host(self):
        with guard.window("generativelanguage.googleapis.com"):
            with self.assertRaises(guard.NetworkBlocked):
                socket.getaddrinfo("example.com", 443)
            with self.assertRaises(guard.NetworkBlocked):
                socket.create_connection(("8.8.8.8", 53), timeout=1)

    def test_no_other_module_can_open_a_connection(self):
        banned = {"socket", "_socket", "http.client", "urllib.request", "urllib3", "requests", "httpx", "aiohttp",
                  "ssl", "ftplib", "smtplib", "poplib", "imaplib", "telnetlib", "xmlrpc.client", "websocket",
                  "asyncio", "subprocess", "ctypes", "webbrowser", "win32com", "pythoncom", "importlib",
                  "multiprocessing", "_overlapped", "_winapi", "pty", "os.system"}
        banned_calls = {"system", "popen", "startfile", "spawnl", "spawnv", "execv", "execl", "__import__"}
        allowed = {  # file: the one thing it may use, and why
            "privacy_gate/gate.py": {"http.client", "ssl"},  # the gate itself
            "privacy_gate/local_ai.py": {"http.client"},  # Ollama on 127.0.0.1:11434 only (host fixed in code)
            "privacy_gate/youtube.py": {"http.client", "ssl"},  # YouTube API host only, inside guard.window()
            "privacy_gate/guard.py": {"socket", "asyncio", "_overlapped", "ctypes"},  # the guard itself (wraps asyncio's proactor; ctypes only asks GetDriveTypeW)
            "engine/render.py": {"win32com", "pythoncom"},  # PowerPoint renders slides on this PC
            "core/views.py": {"startfile"},  # "Open lesson folder" in Explorer
            "core/ocr.py": {"subprocess"},  # Tesseract by full path, only inside guard.program_window()
            "engine/up1_decks/__init__.py": {"importlib"},  # loads only its own sCC_SS section modules
            "engine/up2_decks/__init__.py": {"importlib"},  # the same, for the Volume 2 section modules
        }
        offenders = []
        for package in ("core", "engine", "lessons_site", "privacy_gate"):
            for path in (ROOT / package).rglob("*.py"):
                rel = path.relative_to(ROOT).as_posix()
                if "/tests/" in rel or "/migrations/" in rel:
                    continue
                ok = allowed.get(rel, set())
                for node in ast.walk(ast.parse(path.read_text(encoding="utf-8-sig"))):
                    names = []
                    if isinstance(node, ast.Import):
                        names = [a.name for a in node.names]
                    elif isinstance(node, ast.ImportFrom) and node.module:
                        names = [node.module] + [f"{node.module}.{a.name}" for a in node.names]
                    elif isinstance(node, ast.Attribute) and node.attr in banned_calls:
                        names = [node.attr]
                    elif isinstance(node, ast.Name) and node.id in banned_calls:
                        names = [node.id]
                    hit = [n for n in names if (n in banned or n.split(".")[0] in banned - {"urllib", "xmlrpc"}
                                                or n in banned_calls) and n.split(".")[0] not in ok and n not in ok]
                    if hit:
                        offenders.append(f"{rel}: {hit}")
        self.assertEqual(offenders, [])


class RefusalTests(GateBase):
    def assert_refused(self, request) -> None:
        net = FakeNet()
        with mock.patch.object(gate, "_post", net):
            with self.assertRaises(gate.Refused) as caught:
                gate.send(request)
        self.assertEqual(net.sent, [])
        self.assert_clean(str(caught.exception))
        row = OutgoingLog.objects.first()
        self.assertEqual(row.status, "refused")
        self.assert_clean(json.dumps(row.fields) + row.reason)

    def release(self, lesson: Lesson | None = None):
        return drafting.release(lesson or self.lesson)

    def test_unreleased_lesson_text_is_refused(self):
        self.assert_refused(self.draft_request())

    def test_released_lesson_text_goes(self):
        self.release()
        net = FakeNet()
        with mock.patch.object(gate, "_post", net):
            gate.send(self.draft_request())
        self.assertEqual(len(net.sent), 1)
        self.assertIn("Free-body diagrams", net.wire())

    def test_text_not_in_the_release_is_refused(self):
        self.release()
        self.assert_refused(self.draft_request(subtopics=(self.lt(f"Extra {CANARY}"),)))

    def test_release_is_void_after_the_outline_changes(self):
        self.release()
        outline = dict(self.lesson.outline, subtopics=self.lesson.outline["subtopics"] + [f"New {CANARY}"])
        save_outline(self.lesson, self.lesson.title, outline, self.lesson.outline_revision)
        self.assert_refused(self.draft_request())

    def test_revoked_release_is_refused(self):
        self.release()
        drafting.revoke(self.lesson)
        self.assert_refused(self.draft_request())

    def test_other_lessons_text_is_refused_even_if_released_there(self):
        self.release(self.other)
        self.assert_refused(self.draft_request(subtopics=(self.lt(f"Subtopic {CANARY}", self.other),)))
        self.assert_refused(self.draft_request(subtopics=(self.lt(f"Subtopic {CANARY}"),)))

    def test_no_ai_text_is_refused(self):
        self.release()
        self.assert_refused(self.draft_request(subtopics=(Text(f"x {NO_AI}", "no_ai", f"lesson:{self.lesson.pk}"),)))

    def test_no_ai_lesson_cannot_be_released_or_sent(self):
        self.release()
        self.lesson.label = "no_ai"
        self.lesson.save()
        self.assert_refused(self.draft_request())  # an earlier release is void
        with self.assertRaises(SafeError):
            self.release()

    def test_lesson_inherits_its_syllabus_label(self):
        imp = SyllabusImport.objects.get(course=self.course, version=1)
        lesson = Lesson.objects.create(course=self.course, week=7, title="Trusses", folder="c1/w7",
                                       outline={"outcomes": ["Analyse a truss"], "subtopics": ["Joints"],
                                                "sections": SPLIT, "problems": 7, "source": "syllabus v1",
                                                "edited": False})
        lesson = approve_outline(lesson)
        self.assertEqual(lesson_label(lesson), "private")
        imp.label = "no_ai"
        imp.save()
        self.assertEqual(lesson_label(lesson), "no_ai")
        with self.assertRaises(SafeError):
            self.release(lesson)

    def test_private_text_cannot_pose_as_app_text_or_source_text(self):
        self.release()
        self.assert_refused(self.draft_request(subtopics=(app_text(f"x {CANARY}"),)))
        self.assert_refused(self.draft_request(instruction=app_text("statics")))
        self.assert_refused(self.draft_request(subtopics=(Text(f"x {CANARY}", "open", "source:1"),)))
        self.assert_refused(self.draft_request(subtopics=(Text(f"x {CANARY}", "open", "anything"),)))

    def test_sources_must_be_open_records_with_their_stored_text(self):
        self.release()
        private = Source.objects.get(label="private")
        no_ai = Source.objects.get(label="no_ai")
        for s in (private, no_ai):
            self.assert_refused(self.draft_request(sources=(SourceExcerpt(
                s.pk, Text(s.title, "open", f"source:{s.pk}"), s.url, Text(s.excerpt, "open", f"source:{s.pk}")),)))
        good = Source.objects.create(url="https://phys.libretexts.org/x", domain="phys.libretexts.org", title="Open",
                                     publisher="OpenStax", licence="CC BY 4.0", credit="c", label="open",
                                     excerpt="Open excerpt.")
        smuggled = SourceExcerpt(good.pk, Text("Open", "open", f"source:{good.pk}"), good.url,
                                 Text(f"Open excerpt. {CANARY}", "open", f"source:{good.pk}"))
        self.assert_refused(self.draft_request(sources=(smuggled,)))
        wrong_url = SourceExcerpt(good.pk, Text("Open", "open", f"source:{good.pk}"), "https://evil.example.com",
                                  Text("Open excerpt.", "open", f"source:{good.pk}"))
        self.assert_refused(self.draft_request(sources=(wrong_url,)))

    def test_unknown_types_fields_and_values_are_refused(self):
        self.release()

        @dataclass(frozen=True)
        class Sneaky(GeminiDraft):
            extra: str = CANARY

        self.assert_refused(Sneaky(**{f: getattr(self.draft_request(), f) for f in gate.ALLOWED[GeminiDraft]}))

        @dataclass(frozen=True)
        class Other:
            lesson_id: int
            text: str

        self.assert_refused(Other(self.lesson.pk, CANARY))
        self.assert_refused(self.draft_request(model="gemini-4-carbon"))
        self.assert_refused(self.draft_request(topic=f"plain {CANARY}"))
        self.assert_refused(self.draft_request(subtopics=[self.lt("Free-body diagrams")]))
        self.assert_refused(self.draft_request(slides=True))
        self.assert_refused(self.draft_request(minutes=10_000))

    def test_string_subclasses_cannot_fake_a_check(self):
        self.release()

        class Sly(str):  # claims to equal anything, and to hash like the released text
            def __eq__(self, other):
                return True

            def __hash__(self):
                return hash("Free-body diagrams")

            def strip(self, *a):
                return "Free-body diagrams"

        with self.assertRaises(TypeError):
            Text(Sly(f"x {CANARY}"), "private", f"lesson:{self.lesson.pk}")
        sly_text = object.__new__(Text)  # built around the type check
        for name, value in (("value", Sly(f"x {CANARY}")), ("label", "private"), ("origin", f"lesson:{self.lesson.pk}")):
            object.__setattr__(sly_text, name, value)
        self.assert_refused(self.draft_request(subtopics=(sly_text,)))
        self.assert_refused(self.draft_request(model=Sly(f"gemini-3.8-flash?{CANARY}")))
        self.assertNotIn(CANARY, OutgoingLog.objects.first().model)

    def test_added_whitespace_is_not_the_released_text(self):
        self.release()
        self.assert_refused(self.draft_request(subtopics=(self.lt("Free-body diagrams" + "　\x1c" * 40),)))

    def test_missing_key_is_refused_without_showing_any_key(self):
        self.release()
        with mock.patch.dict(os.environ, {"GEMINI_API_KEY": ""}), mock.patch.object(gate, "env_value",
                                                                                    return_value=None):
            self.assert_refused(self.draft_request())


class DraftingTests(GateBase):
    def run_draft(self, net: FakeNet) -> Draft:
        drafting.release(self.lesson)
        draft = drafting.start(self.lesson)
        with mock.patch.object(gate, "_post", net):
            while (job := claim_next()) is not None:
                run_job(job)
        draft.refresh_from_db()
        return draft

    def test_full_draft_keeps_every_canary_on_the_pc(self):
        net = FakeNet()
        log_stream = io.StringIO()
        handler = logging.StreamHandler(log_stream)
        logging.getLogger().addHandler(handler)
        try:
            draft = self.run_draft(net)
        finally:
            logging.getLogger().removeHandler(handler)
        self.assertEqual(draft.status, "ready", draft.message)
        wire = net.wire()
        self.assert_clean(wire.replace(KEY, ""))  # the key goes only in its header
        self.assertEqual(sum(KEY in json.dumps(h) for _, _, h, _ in net.sent), len(net.sent))
        self.assertNotIn(KEY, "".join(b.decode() for *_, b in net.sent))
        self.assert_clean(log_stream.getvalue())
        self.assert_clean(json.dumps(list(OutgoingLog.objects.values()), default=str))
        self.assert_clean(json.dumps(list(Job.objects.values("error", "where", "payload", "result")), default=str))
        hosts = {h for h, *_ in net.sent}
        self.assertEqual(hosts, {"generativelanguage.googleapis.com"})  # sources are picked on this PC
        gemini = [s for s in net.sent if s[0].startswith("generative")]
        self.assertLessEqual(len(gemini), drafting.MAX_REQUESTS)
        self.assertEqual(draft.requests_used, len(gemini))
        # sources come from the local list, never the private or no_ai records at the same pages; the source id
        # Gemini was not given was removed and flagged
        sources = list(draft.sources.all())
        self.assertTrue(sources)
        self.assertTrue(all(s.label == "open" and s.licence == "CC BY 4.0" and up1.by_url(s.url) for s in sources))
        self.assertFalse(draft.sources.exclude(label="open").exists())
        self.assertTrue(all(999 not in c["source_ids"] for c in draft.data["claims"]))
        self.assertTrue(any("not given" in f["text"] for f in draft.flags))

    def test_approved_draft_becomes_a_valid_spec(self):
        draft = self.run_draft(FakeNet())
        with self.assertRaises(drafting.SafeError):
            drafting.approve(draft)  # claims not yet checked
        data = dict(draft.data)
        data["claims"] = [dict(c, status="accepted") for c in data["claims"]]
        data.pop("searched", None)
        data.pop("search_note", None)
        draft = drafting.save_review(draft, data, draft.revision)
        result = drafting.approve(draft)
        self.lesson.refresh_from_db()
        spec = LessonSpec.model_validate(self.lesson.spec)
        self.assertEqual(result["spec_version"], spec.spec_version)
        self.assertEqual(spec.slides[-1].layout, "references")
        self.assertTrue(spec.references)
        self.assertTrue(all(r.label == "open" for r in spec.references))
        from engine.citations import apa7, ieee

        apa = "".join(t for t, _ in apa7(spec.references[0]))  # authors and year come from the local list
        self.assertTrue(apa.startswith("Ling, S. J., Sanny, J., & Moebs, W. (2016). "), apa)
        self.assertIn(spec.references[0].url, apa)
        self.assertTrue("".join(t for t, _ in ieee(spec.references[0], 1)).startswith("[1] "))
        self.assertAlmostEqual(sum(s.minutes for s in spec.slides), 180)
        self.assert_clean(json.dumps(self.lesson.spec))

    def test_same_request_again_comes_from_the_cache(self):
        self.run_draft(FakeNet())
        sent = OutgoingLog.objects.filter(status="sent").count()
        net = FakeNet()
        self.lesson.drafts.update(status="failed")
        draft = drafting.start(self.lesson)
        with mock.patch.object(gate, "_post", net):
            while (job := claim_next()) is not None:
                run_job(job)
        draft.refresh_from_db()
        self.assertEqual(net.sent, [])
        self.assertEqual(draft.requests_used, 0)
        self.assertEqual(OutgoingLog.objects.filter(status="sent").count(), sent)
        self.assertTrue(GateCache.objects.exists())

    def test_the_local_list_never_relabels_a_source(self):
        private = Source.objects.get(label="private")
        for number in ("5.08", "12.02"):  # the private and no_ai records sit at these pages
            self.assertIsNone(drafting.record_source(section(number)))
        private.refresh_from_db()
        self.assertEqual((private.label, private.excerpt), ("private", f"E {CANARY}"))
        with self.assertRaises(drafting.SafeError):  # only pages on the local list
            drafting.record_source({"id": "1", "title": "x", "url": "https://evil.example.com/page"})

    def test_every_attempt_is_logged_and_counted(self):
        import http.client

        drafting.release(self.lesson)

        def broken(*a):
            raise http.client.IncompleteRead(b"")

        for transport in (broken, FakeNet(gemini_status=500)):
            with mock.patch.object(gate, "_post", transport), self.assertRaises(gate.ServiceError):
                gate.send(self.draft_request())
        rows = OutgoingLog.objects.filter(service="gemini")
        self.assertEqual([r.status for r in rows], ["failed", "failed"])
        self.assertEqual(gate.gemini_used_today(), 2)

    def test_a_cut_off_reply_is_not_cached(self):
        drafting.release(self.lesson)

        def cut_off(*a):
            body = {"candidates": [{"content": {"parts": [{"text": "[]"}]}, "finishReason": "MAX_TOKENS"}]}
            return 200, json.dumps(body).encode(), None

        with mock.patch.object(gate, "_post", cut_off), self.assertRaises(gate.ServiceError):
            gate.send(self.draft_request())
        self.assertFalse(GateCache.objects.exists())

    def test_a_lesson_gets_5_requests_a_day_across_drafts(self):
        for _ in range(gate.LESSON_DAILY_LIMIT):
            OutgoingLog.objects.create(service="gemini", kind="GeminiDraft", status="failed", reached=True,
                                       lesson_id=self.lesson.pk)
        net = FakeNet()
        draft = self.run_draft(net)
        self.assertEqual(draft.status, "waiting")
        self.assertFalse(any(h.startswith("generative") for h, *_ in net.sent))

    def test_daily_limit_holds_the_job_and_resumes_it(self):
        for _ in range(gate.gemini_daily_limit()):
            OutgoingLog.objects.create(service="gemini", kind="GeminiDraft", status="sent", reached=True)
        net = FakeNet()
        draft = self.run_draft(net)
        self.assertEqual(draft.status, "waiting")
        job = Job.objects.get(kind="draft_lesson")
        self.assertEqual(job.status, "waiting")
        self.assertGreater(job.run_after, timezone.now())
        self.assertFalse(any(h.startswith("generative") for h, *_ in net.sent))
        # after the reset: the old rows are from "yesterday", and the worker picks the job up again
        OutgoingLog.objects.filter(service="gemini").update(created_at=timezone.now() - timedelta(days=2))
        Job.objects.filter(pk=job.pk).update(run_after=timezone.now() - timedelta(seconds=1))
        with mock.patch.object(gate, "_post", net):
            while (j := claim_next()) is not None:
                run_job(j)
        draft.refresh_from_db()
        self.assertEqual(draft.status, "ready", draft.message)

    def test_service_429_waits_too(self):
        draft = self.run_draft(FakeNet(gemini_status=429))
        self.assertEqual(draft.status, "waiting")
        self.assertEqual(Job.objects.get(kind="draft_lesson").status, "waiting")
        self.assert_clean(json.dumps(list(OutgoingLog.objects.values("reason", "fields"))))
