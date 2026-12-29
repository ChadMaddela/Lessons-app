"""Conceptual questions: the offline model drafts them from a lesson's own text; Chad keeps or rejects each one.

The model proposes a key; code checks only the form (four different choices, a key in range, no number to compute,
not a repeat). Whether the key is right is Chad's call: a question is usable only once he keeps it, with the key he
confirms. A no_ai lesson gets no questions at all.
"""

from __future__ import annotations

import re

from django.conf import settings
from django.db.models import Count, F, Q
from django.utils import timezone

from core.models import ConceptQuestion, Lesson
from core.safe_errors import SafeError
from privacy_gate import local_ai
from privacy_gate.labels import Text, strictest

PER_CALL = 5
MAX_PER_REQUEST = 20
MATERIAL_CHARS = 6000
ALREADY = "Questions already written for this lesson. Do not repeat them or ask the same thing in new words:\n"
_CALC = re.compile(r"\d+(?:\.\d+)?\s*(?:N|kN|kg|m|cm|mm|s|J|W|Pa|°)\b")


def material(lesson: Lesson) -> str:
    """The lesson's own words: slide titles and points from its spec, else its approved outline."""
    if lesson.spec:
        lines = [lesson.spec.get("title", lesson.title)]
        for s in lesson.spec.get("slides", []):
            if s.get("layout") in ("content", "content_diagram", "two_content", "text", "summary"):
                lines.append(s.get("title", ""))
                lines += [i["text"] for i in s.get("body", []) if isinstance(i, dict) and i.get("text")]
        text = "\n".join(x for x in lines if x)
    elif lesson.outline:
        text = "\n".join([lesson.title, *lesson.outline.get("outcomes", []), *lesson.outline.get("subtopics", [])])
    else:
        text = ""
    return text[:MATERIAL_CHARS]


def form_issues(q: dict) -> list[str]:
    choices = q.get("choices")
    issues = []
    if not isinstance(q.get("stem"), str) or len(q["stem"].strip()) < 10:
        issues.append("no stem")
    if not isinstance(choices, list) or len(choices) != 4 or not all(isinstance(c, str) and c.strip() for c in choices) \
            or len({c.strip().lower() for c in choices}) != 4:
        issues.append("choices are not four different answers")
    if type(q.get("answer")) is not int or not 0 <= q["answer"] <= 3:
        issues.append("key out of range")
    if isinstance(q.get("stem"), str) and _CALC.search(q["stem"]):
        issues.append("asks for a calculation")
    return issues


def _norm(stem: str) -> str:
    return re.sub(r"[^a-z0-9 ]", "", stem.lower()).strip()


def draft(lesson_id: int, count: int = 10) -> dict:
    """Ask the offline model for `count` questions on the lesson; store the well-formed, new ones as drafts."""
    from core.syllabus import lesson_label  # the lesson's label made stricter by its syllabus

    lesson = Lesson.objects.get(pk=lesson_id)
    if lesson_label(lesson) == "no_ai":
        raise SafeError("This lesson is labelled no_ai, so no AI may read it.")
    text = material(lesson)
    if len(text) < 80:
        raise SafeError("This lesson has too little text to write questions from. Give it a spec or outline first.")
    count = max(1, min(int(count), MAX_PER_REQUEST))
    model = settings.LOCAL_MODELS["conceptual"]
    seen_stems = list(lesson.concept_questions.values_list("stem", flat=True))
    seen = {_norm(x) for x in seen_stems}
    seed = lesson.concept_questions.count() + 1
    made = dropped = 0
    calls = 0
    while made < count and calls < (count + PER_CALL - 1) // PER_CALL + 2:
        calls += 1
        want = min(PER_CALL, count - made)
        lesson.refresh_from_db()  # read the label again before every call: a relabel mid-job stops it
        label = lesson_label(lesson)
        if label == "no_ai":
            raise SafeError("This lesson is now labelled no_ai, so drafting stopped.")
        text = material(lesson)
        inputs = (Text(text, label, f"lesson:{lesson.pk}"),)
        if "no_ai" in lesson.concept_questions.values_list("label", flat=True):
            raise SafeError("A question of this lesson is labelled no_ai, so no AI may read the lesson's questions.")
        if seen_stems:  # the lesson's existing questions, so the model writes new ones (at their strictest label)
            old_labels = lesson.concept_questions.values_list("label", flat=True)
            inputs += (Text(ALREADY + "\n".join(f"- {x}" for x in seen_stems[-30:]), strictest(label, *old_labels),
                            f"lesson:{lesson.pk}"),)
        out = local_ai.ask(local_ai.task("conceptual", model, inputs,
                                         lesson_id=lesson.pk, count=want, seed=seed + calls * 101, temperature=0.4))
        reply = out["reply"].get("questions")
        for q in (reply if isinstance(reply, list) else [])[:want]:
            if not isinstance(q, dict) or form_issues(q) or _norm(q["stem"]) in seen:
                dropped += 1
                continue
            seen.add(_norm(q["stem"]))
            seen_stems.append(q["stem"].strip())
            ConceptQuestion.objects.create(
                lesson=lesson, stem=q["stem"].strip(), choices=[c.strip() for c in q["choices"]],
                proposed=q["answer"], why=str(q.get("why", ""))[:500], label=strictest(label, lesson.label), model=model,
                seed=seed + calls * 101, spec_version=lesson.spec_version)
            made += 1
    return {"made": made, "dropped": dropped,
            "message": f"Drafted {made} question(s) with {model}" + (f"; {dropped} dropped by the form check." if
                                                                     dropped else ".")}


def decide(q: ConceptQuestion, status: str, answer: int | None = None, reason: str = "") -> None:
    if status == "kept":
        if answer is None or not 0 <= answer <= 3:
            raise SafeError("Choose the right answer before keeping the question.")
        q.answer, q.reason = answer, ""
    elif status == "rejected":
        if reason not in dict(ConceptQuestion.REASONS) or not reason:
            raise SafeError("Choose why the question is rejected.")
        q.answer, q.reason = None, reason
    elif status == "draft":
        q.answer, q.reason = None, ""
    else:
        raise SafeError("Unknown decision.")
    q.status = status
    q.decided_at = timezone.now() if status != "draft" else None
    q.save(update_fields=["status", "answer", "reason", "decided_at"])


def stats() -> dict:
    """Across all lessons: how many rated, kept and rejected, and why; and the share kept."""
    agg = ConceptQuestion.objects.aggregate(total=Count("id"), kept=Count("id", filter=Q(status="kept")),
                                            rejected=Count("id", filter=Q(status="rejected")),
                                            key_changed=Count("id", filter=Q(status="kept") & ~Q(answer=F("proposed"))))
    rated = agg["kept"] + agg["rejected"]
    reasons = dict(ConceptQuestion.objects.filter(status="rejected").values_list("reason").annotate(n=Count("id")))
    return {**agg, "rated": rated, "share_kept": round(agg["kept"] / rated, 3) if rated else None,
            "reasons": reasons, "target": 50}
