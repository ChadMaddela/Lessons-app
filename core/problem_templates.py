"""Template status and sign-off. A template is usable in exams only while its code matches what Chad approved."""

from __future__ import annotations

from django.utils import timezone

from core.models import TemplateSignoff
from core.safe_errors import SafeError
from engine.problems import REGISTRY
from engine.problems.base import fingerprint

SELF_TEST_SEEDS = range(1, 21)


def get_template(template_id: str):
    if template_id not in REGISTRY:
        raise SafeError(f"There is no problem template called {template_id!r}.")
    return REGISTRY[template_id]


def status(template_id: str) -> dict:
    t = get_template(template_id)
    row = TemplateSignoff.objects.filter(template_id=template_id).first()
    if row is None or row.approved_at is None:
        state = "unapproved"
    elif row.fingerprint == fingerprint(t):
        state = "approved"
    else:
        state = "changed since sign-off"
    return {"status": state, "approved_at": row and row.approved_at and row.approved_at.isoformat()}


def is_approved(template_id: str) -> bool:
    return status(template_id)["status"] == "approved"


def self_test(template_id: str) -> list[str]:
    """What must hold before sign-off: the hand example, the limiting cases, and 20 generated problems."""
    t = get_template(template_id)
    problems = [f"hand example: {r['key']} is {r['engine']:.4g}, expected {r['expected']:g}"
                for r in t.hand_check() if not r["ok"]]
    problems += [f"limiting case fails: {r['description']}" for r in t.limiting_results() if not r["ok"]]
    for seed in SELF_TEST_SEEDS:
        try:
            t.generate(seed)
        except Exception as exc:  # noqa: BLE001 - reported to the screen as a failed self-test
            problems.append(f"generated problem {seed} failed its check: {type(exc).__name__}")
    return problems


def approve(template_id: str) -> dict:
    problems = self_test(template_id)
    if problems:
        raise SafeError("This template cannot be signed off yet: " + "; ".join(problems[:5]))
    TemplateSignoff.objects.update_or_create(
        template_id=template_id,
        defaults={"approved_at": timezone.now(), "fingerprint": fingerprint(get_template(template_id))})
    return status(template_id)


def withdraw(template_id: str) -> dict:
    get_template(template_id)
    TemplateSignoff.objects.update_or_create(template_id=template_id,
                                             defaults={"approved_at": None, "fingerprint": ""})
    return status(template_id)
