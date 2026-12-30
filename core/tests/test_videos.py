"""Phase 8: YouTube suggestions through privacy_gate.youtube (YouTube faked; nothing leaves the PC in tests)."""

from __future__ import annotations

import json
import os
import urllib.parse
from datetime import timedelta
from unittest import mock

from django.test import Client
from django.utils import timezone

from core import jobs, videos
from core.models import Course, Lesson, VideoSearch, VideoSuggestion
from core.specs import save_spec
from core.tests.helpers import TempRootTestCase, small_spec
from privacy_gate import youtube
from privacy_gate.gate import QuotaWait, Refused
from privacy_gate.labels import Text
from privacy_gate.models import OutgoingLog
from privacy_gate.requests import YouTubeDetails, YouTubeSearch

KEY = "FAKE-KEY-123"
IDS = ["aaaaaaaaaaa", "bbbbbbbbbbb"]


class FakeYouTube:
    def __init__(self):
        self.calls = []

    def __call__(self, host, path, headers):
        self.calls.append((host, path, headers))
        if path.startswith("/youtube/v3/search?"):
            items = [{"id": {"kind": "youtube#video", "videoId": v}} for v in IDS]
        else:
            ids = urllib.parse.parse_qs(urllib.parse.urlsplit(path).query)["id"][0].split(",")
            items = [{"id": v, "snippet": {"title": f"Equilibrium {v[:3]}", "channelTitle": "Physics Ch"},
                      "contentDetails": {"duration": "PT12M5S"}, "status": {"embeddable": True,
                                                                             "privacyStatus": "public"}} for v in ids]
        return 200, json.dumps({"items": items}).encode()


class VideoBase(TempRootTestCase):
    def setUp(self):
        super().setUp()
        self.client = Client()
        course = Course.objects.create(name="Statics", term="T1", folder="Statics/T1")
        self.lesson = Lesson.objects.create(course=course, week=4, title="12.02 Conditions for Static Equilibrium",
                                            folder="Statics/T1/01 Lessons/Week 02 - Equilibrium")
        save_spec(self.lesson.pk, small_spec(), note="test")
        self.lesson.refresh_from_db()
        self.env = mock.patch.dict(os.environ, {youtube.KEY_NAME: KEY})
        self.env.start()
        self.addCleanup(self.env.stop)

    def post(self, body):
        return self.client.post(f"/api/lessons/{self.lesson.pk}/videos", body, content_type="application/json")

    def search(self, query="static equilibrium torque"):
        fake = FakeYouTube()
        with mock.patch.object(youtube, "_get", fake):
            self.assertEqual(self.post({"query": query, "confirm": True}).status_code, 200)  # returns the job
            jobs.work(once=True)
        return fake



class VideoTests(VideoBase):
    def test_default_words_drop_the_section_number(self):
        self.assertEqual(videos.default_query(self.lesson), "Conditions for Static Equilibrium")

    def test_nothing_is_sent_without_confirmation(self):
        with mock.patch.object(youtube, "_get") as get:
            self.assertEqual(self.post({"query": "torque", "confirm": False}).status_code, 400)
        get.assert_not_called()
        self.assertFalse(VideoSearch.objects.exists())

    def test_search_sends_only_the_confirmed_words_and_ids_and_lists_title_channel_length(self):
        fake = self.search()
        self.assertEqual(len(fake.calls), 2)
        (h1, search_path, head1), (h2, details_path, _) = fake.calls
        self.assertEqual({h1, h2}, {"youtube.googleapis.com"})
        self.assertIn("q=static+equilibrium+torque", search_path)
        self.assertNotIn(KEY, search_path + details_path)  # the key travels in a header only
        self.assertEqual(head1["x-goog-api-key"], KEY)
        self.assertNotIn("equilibrium", details_path.lower())
        rows = self.client.get(f"/api/lessons/{self.lesson.pk}/videos").json()["videos"]
        self.assertEqual([(r["channel"], r["length"]) for r in rows], [("Physics Ch", "12:05")] * 2)
        for log in OutgoingLog.objects.filter(service="youtube"):
            self.assertNotIn("torque", log.reason + json.dumps(log.fields))
            self.assertNotIn(KEY, log.reason + json.dumps(log.fields))

    def test_the_gate_refuses_reused_forged_or_odd_requests(self):
        self.search()
        s = VideoSearch.objects.get()
        with mock.patch.object(youtube, "_get") as get:
            for req in (
                YouTubeSearch(self.lesson.pk, s.pk, Text(s.query, "private", f"search:{s.pk}"), 10),  # used once
                YouTubeSearch(self.lesson.pk, s.pk, Text("my exam answers", "private", f"search:{s.pk}"), 10),
                YouTubeDetails(self.lesson.pk, ("../../etc",)),
                YouTubeDetails(self.lesson.pk, tuple(IDS * 30)),  # more than 50
            ):
                with self.assertRaises(Refused):
                    youtube.send(req)
            fresh = VideoSearch.objects.create(lesson=self.lesson, query="torque")
            with self.assertRaises(Refused):  # another lesson's id
                youtube.send(YouTubeSearch(self.lesson.pk + 1, fresh.pk,
                                           Text("torque", "private", f"search:{fresh.pk}"), 10))
        get.assert_not_called()

    def test_daily_search_budget(self):
        for _ in range(youtube.search_daily_limit()):
            OutgoingLog.objects.create(service="youtube", kind="YouTubeSearch", status="sent", reached=True)
        s = VideoSearch.objects.create(lesson=self.lesson, query="torque")
        with mock.patch.object(youtube, "_get") as get, self.assertRaises(QuotaWait):
            youtube.send(YouTubeSearch(self.lesson.pk, s.pk, Text("torque", "private", f"search:{s.pk}"), 10))
        get.assert_not_called()

    def test_accept_goes_into_the_spec_and_videos_page_and_an_edited_page_is_kept(self):
        self.search()
        first, second = VideoSuggestion.objects.order_by("id")
        resp = self.client.put(f"/api/videos/{first.pk}", {"status": "accepted"}, content_type="application/json")
        self.assertEqual(resp.json()["filename"], "Videos.html")
        self.lesson.refresh_from_db()
        self.assertEqual([v["video_id"] for v in self.lesson.spec["videos"]], [first.video_id])
        page = self.root / self.lesson.folder / "Videos.html"
        self.assertIn(f"watch?v={first.video_id}", page.read_text(encoding="utf-8"))
        self.assertIn("YouTube Terms of Service", page.read_text(encoding="utf-8"))
        page.write_text("my notes", encoding="utf-8")  # Chad edits the page
        resp = self.client.put(f"/api/videos/{second.pk}", {"status": "accepted"}, content_type="application/json")
        self.assertEqual(resp.json()["filename"], "Videos v2.html")
        self.assertEqual(page.read_text(encoding="utf-8"), "my notes")

    def test_unaccepted_data_is_deleted_after_30_days_and_accepted_details_refreshed(self):
        self.search()
        old = timezone.now() - timedelta(days=31)
        a, b = VideoSuggestion.objects.order_by("id")
        VideoSuggestion.objects.filter(pk=a.pk).update(status="accepted", fetched_at=old)
        VideoSuggestion.objects.filter(pk=b.pk).update(fetched_at=old)
        self.assertEqual(videos.purge(), 1)
        fake = self.search("torque about a pivot")
        self.assertIn(a.video_id, fake.calls[1][1])  # accepted one refreshed in the details call
        a.refresh_from_db()
        self.assertGreater(a.fetched_at, timezone.now() - timedelta(minutes=5))

    def test_duration_parser(self):
        self.assertEqual(youtube.seconds("PT1H2M3S"), 3723)
        self.assertEqual(youtube.seconds("PT45S"), 45)
        self.assertEqual(youtube.seconds("junk"), 0)

    def test_search_job_runs_in_the_main_worker_only(self):
        self.assertIn("search_videos", jobs.QUEUES["main"])


class VideoPrivacyFixTests(VideoBase):
    """Phase 8 privacy test findings, each shown to hold now."""

    def test_details_only_for_ids_youtube_returned_for_this_lesson(self):  # finding 1
        with mock.patch.object(youtube, "_get") as get, self.assertRaises(Refused):
            youtube.send(YouTubeDetails(self.lesson.pk, ("CANARY-PRIV",)))
        get.assert_not_called()
        self.search()
        self.assertEqual(VideoSearch.objects.get().found, IDS)

    def test_old_data_is_not_served_or_accepted(self):  # finding 2
        self.search()
        old = timezone.now() - timedelta(days=45)
        a, b = VideoSuggestion.objects.order_by("id")
        VideoSuggestion.objects.filter(pk=a.pk).update(fetched_at=old)
        resp = self.client.put(f"/api/videos/{a.pk}", {"status": "accepted"}, content_type="application/json")
        self.assertEqual(resp.status_code, 400)
        self.assertFalse(VideoSuggestion.objects.filter(pk=a.pk).exists())
        self.client.put(f"/api/videos/{b.pk}", {"status": "accepted"}, content_type="application/json")
        VideoSuggestion.objects.filter(pk=b.pk).update(fetched_at=old)
        rows = self.client.get(f"/api/lessons/{self.lesson.pk}/videos").json()["videos"]
        self.assertEqual(rows[0]["title"], "(details are being refreshed)")
        self.assertEqual(rows[0]["channel"], "")
        with mock.patch.object(youtube, "_get", FakeYouTube()):
            jobs.work(once=True)  # the refresh job the GET queued
        b.refresh_from_db()
        self.assertGreater(b.fetched_at, timezone.now() - timedelta(minutes=5))

    def test_a_search_resumed_after_a_quota_wait_is_not_sent_again(self):  # finding 4
        fake = FakeYouTube()
        with mock.patch.object(youtube, "_get", fake), \
                mock.patch.object(youtube, "DETAILS_DAILY_LIMIT", 0):
            self.post({"query": "torque", "confirm": True})
            jobs.work(once=True)
        self.assertEqual(len(fake.calls), 1)  # the search went; details waited
        from core.models import Job
        Job.objects.filter(kind="search_videos").update(status="queued", run_after=None)
        with mock.patch.object(youtube, "_get", fake):
            jobs.work(once=True)
        self.assertEqual([c[1].split("?")[0] for c in fake.calls], ["/youtube/v3/search", "/youtube/v3/videos"])
        self.assertEqual(VideoSuggestion.objects.count(), 2)

    def test_control_and_bidi_characters_are_refused(self):
        for q in ("torque\x7f", "torque‮", "tor​que"):
            self.assertEqual(self.post({"query": q, "confirm": True}).status_code, 400)
