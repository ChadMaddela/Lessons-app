"""Saving lesson specs. Every save is a new, validated, numbered version; old versions are kept."""

from __future__ import annotations

from django.db import transaction

from core.models import Lesson, SpecVersion
from core.safe_errors import SafeError
from engine.spec import Lesson as LessonSpec


class StaleSpec(SafeError):
    """The spec changed since the editor loaded it."""

    status = 409


def save_spec(lesson_id: int, data: dict, note: str, base_version: int | None = None) -> SpecVersion:
    """Validate and store `data` as the lesson's next spec version. Raises pydantic.ValidationError if invalid."""
    if not isinstance(data, dict):
        raise SafeError("A lesson spec must be a JSON object.")
    with transaction.atomic():  # IMMEDIATE transaction: one writer at a time
        lesson = Lesson.objects.get(pk=lesson_id)
        if base_version is not None and base_version != lesson.spec_version:
            raise StaleSpec(f"This lesson changed since you opened it (now spec v{lesson.spec_version}). "
                            "Reload and make your edit again.")
        if data.get("week") != lesson.week:
            raise SafeError(f"The spec is for week {data.get('week')!s:.3}, but this lesson is week {lesson.week}.")
        version = lesson.spec_version + 1
        data = {**data, "spec_version": version}
        LessonSpec.model_validate(data)
        row = SpecVersion.objects.create(lesson=lesson, version=version, spec=data, note=note[:200])
        lesson.spec, lesson.spec_version = data, version
        lesson.save(update_fields=["spec", "spec_version", "updated_at"])
    return row
