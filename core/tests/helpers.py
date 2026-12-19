"""Test helpers: a temporary teaching folder and a small fake lesson spec."""

from __future__ import annotations

import shutil
import tempfile
from pathlib import Path

from django.test import TestCase, override_settings

MARKER = "PRIVATE-MARKER-7f3a"  # stands for private lesson text: must never show in errors or logs


def small_spec(week: int = 4, title: str = "Equilibrium of a particle", **changes) -> dict:
    spec = {
        "schema_version": 1, "spec_version": 1,
        "course": {"code": "Statics", "title": "Engineering Mechanics - Statics", "term": "2026-2027 Sem 2",
                   "instructor": "Engr. Test"},
        "week": week, "title": title, "minutes": 10,
        "outcomes": ["Say when a body is in equilibrium."],
        "sections": [{"id": "intro", "title": "Intro", "minutes": 10}],
        "slides": [
            {"id": "s01", "section": "intro", "layout": "title", "title": title, "notes": "Welcome.", "minutes": 2},
            {"id": "k01", "section": "intro", "layout": "content", "title": "Balance",
             "body": [{"text": "The forces add up to zero."}, {"eq": "\\sum F_x = 0"}],
             "notes": "Discuss: balance.", "minutes": 6},
            {"id": "z02", "section": "intro", "layout": "references", "title": "References",
             "notes": "Sources.", "minutes": 2},
        ],
        "references": [{"id": "r1", "kind": "web", "authors": [{"family": "Test", "given": "A."}], "year": 2026,
                        "title": "A fake source", "url": "https://example.org", "label": "open",
                        "licence": "CC BY 4.0", "credit": "Test"}],
    }
    spec.update(changes)
    return spec


class TempRootTestCase(TestCase):
    """Each test gets its own empty teaching folder."""

    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix="lessons-test-"))
        self._override = override_settings(TEACHING_ROOT=self.root)
        self._override.enable()

    def tearDown(self):
        self._override.disable()
        shutil.rmtree(self.root, ignore_errors=True)
