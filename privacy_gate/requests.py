"""The only requests that may leave the PC. Each is a frozen dataclass with a fixed list of fields; the gate checks
the exact type, the exact field names and every value before it builds the body itself from these fields."""

from __future__ import annotations

from dataclasses import dataclass

from privacy_gate.labels import Text

# Hosts the gate may connect to, by service. Nothing else is reachable from the app.
HOSTS = {"gemini": "generativelanguage.googleapis.com", "tavily": "api.tavily.com"}

# Open sources: Chad's rule (PROMPT section 6) makes OpenStax and its LibreTexts copies `open`.
OPEN_DOMAINS = ("openstax.org", "phys.libretexts.org", "eng.libretexts.org")

GEMINI_MODELS = ("gemini-3.8-flash", "gemini-3.5-flash-lite")  # checked on ai.google.dev, 2026-12-19


@dataclass(frozen=True)
class SourceExcerpt:
    """An open source the draft may cite, by its id in the Sources table."""

    source_id: int
    title: Text
    url: str
    excerpt: Text


@dataclass(frozen=True)
class OpenSearch:
    """Search the open-source domains for one lesson topic (Tavily, basic search: 1 credit)."""

    lesson_id: int
    query: tuple[Text, ...]  # joined with spaces; topic text from the lesson needs Chad's release
    domains: tuple[str, ...]
    max_results: int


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
    OpenSearch: ("lesson_id", "query", "domains", "max_results"),
    GeminiDraft: ("lesson_id", "model", "part", "parts", "instruction", "topic", "outcomes", "subtopics", "slides",
                  "minutes", "sources", "want_summary"),
}
SERVICE = {OpenSearch: "tavily", GeminiDraft: "gemini"}
