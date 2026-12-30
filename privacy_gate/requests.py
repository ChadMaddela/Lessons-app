"""The only requests that may leave the PC. Each is a frozen dataclass with a fixed list of fields; the gate checks
the exact type, the exact field names and every value before it builds the body itself from these fields."""

from __future__ import annotations

from dataclasses import dataclass

from privacy_gate.labels import Text

# Hosts the gate may connect to, by service. Nothing else is reachable from the app.
HOSTS = {"gemini": "generativelanguage.googleapis.com", "youtube": "youtube.googleapis.com"}

# Open sources: the LibreTexts copy of University Physics Volume 1 (CC BY 4.0), listed on this PC (engine/up1.py).
# Not openstax.org: it now shows CC BY-NC-SA 4.0 and forbids AI use without permission.
OPEN_DOMAINS = ("phys.libretexts.org",)

GEMINI_MODELS = ("gemini-3.8-flash", "gemini-3.5-flash-lite")  # checked on ai.google.dev, 2026-12-19


@dataclass(frozen=True)
class SourceExcerpt:
    """An open source the draft may cite, by its id in the Sources table."""

    source_id: int
    title: Text
    url: str
    excerpt: Text


@dataclass(frozen=True)
class GeminiDraft:
    """Draft the concept slides and claims for some subtopics of one lesson."""

    lesson_id: int
    model: str
    part: int  # 1..parts
    parts: int
    instruction: Text  # app-written
    topic: Text
    outcomes: tuple[Text, ...]
    subtopics: tuple[Text, ...]  # the subtopics this part covers
    slides: int  # how many concept slides to write
    minutes: int  # minutes those slides fill
    sources: tuple[SourceExcerpt, ...]
    want_summary: bool  # the last part also writes the summary points


ALLOWED = {
    GeminiDraft: ("lesson_id", "model", "part", "parts", "instruction", "topic", "outcomes", "subtopics", "slides",
                  "minutes", "sources", "want_summary"),
}
SERVICE = {GeminiDraft: "gemini"}


# YouTube (privacy_gate.youtube, not gate.send): only search words Chad confirmed for a lesson, and video ids.
@dataclass(frozen=True)
class YouTubeSearch:
    """search.list for videos: the words Chad confirmed on the Videos screen (a VideoSearch row), nothing else."""

    lesson_id: int
    search_id: int  # the VideoSearch row holding the confirmed words
    query: Text  # origin f"search:{search_id}"; must equal that row's words
    max_results: int


@dataclass(frozen=True)
class YouTubeDetails:
    """videos.list: title, channel, length and status for video ids the search returned (or Chad accepted)."""

    lesson_id: int
    video_ids: tuple[str, ...]


YOUTUBE_ALLOWED = {YouTubeSearch: ("lesson_id", "search_id", "query", "max_results"),
                   YouTubeDetails: ("lesson_id", "video_ids")}
