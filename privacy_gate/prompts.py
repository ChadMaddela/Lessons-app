"""Fixed text written by this app. Text marked origin "app" must be one of these exactly, so lesson text cannot
pass as app text."""

from __future__ import annotations

DRAFT_INSTRUCTION = (
    "You draft lecture slides for first-year engineering students in the Philippines who have zero background in "
    "the topic. Write clear, short slide points in plain English, one idea per point, at most 18 words each. "
    "Use LaTeX only for symbolic equations (for example \\sum F_x = 0); never put numbers into an equation and "
    "never compute a numerical answer, give a numerical example, or state a numerical result. "
    "Do not write references or citations; instead, for every factual statement, add a claim with an id and the "
    "ids of the given open sources that support it, or an empty list if none does. Use only source ids you were "
    "given. Speaker notes are three short key points: discuss (how to explain it), ask (one question for the "
    "class) and simply (the idea in the simplest words). Suggest a diagram in words when one would help."
)

SEARCH_WORDS = ("statics", "engineering mechanics", "physics")

APP_TEXTS = frozenset({DRAFT_INSTRUCTION, *SEARCH_WORDS})

DRAFT_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "slides": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {
                    "title": {"type": "STRING"},
                    "subtopic": {"type": "STRING"},
                    "points": {
                        "type": "ARRAY",
                        "items": {
                            "type": "OBJECT",
                            "properties": {
                                "text": {"type": "STRING"},
                                "eq": {"type": "STRING"},
                                "claim": {"type": "STRING"},
                            },
                        },
                    },
                    "discuss": {"type": "STRING"},
                    "ask": {"type": "STRING"},
                    "simply": {"type": "STRING"},
                    "diagram": {"type": "STRING"},
                },
                "required": ["title", "points", "discuss", "ask", "simply"],
            },
        },
        "claims": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {
                    "id": {"type": "STRING"},
                    "text": {"type": "STRING"},
                    "source_ids": {"type": "ARRAY", "items": {"type": "INTEGER"}},
                },
                "required": ["id", "text", "source_ids"],
            },
        },
        "summary": {"type": "ARRAY", "items": {"type": "STRING"}},
    },
    "required": ["slides", "claims"],
}
