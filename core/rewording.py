"""Reword a generated problem's scenario with the offline model, keeping it only if code accepts it.

The model (settings.LOCAL_MODELS["reword"]) only proposes new wording. engine.problems.reword.check_reword decides:
any change to a number, unit, label or given, or any failure at all (Ollama off, bad reply, refused), means the
original text is printed. no_ai text is never sent. The same text and seed give the same wording (gate cache).
"""

from __future__ import annotations

from dataclasses import dataclass

from django.conf import settings

from engine.problems.reword import check_reword
from privacy_gate import local_ai
from privacy_gate.labels import Text


@dataclass
class Reworded:
    text: str  # what to print
    reworded: bool
    why: str = ""  # short reason the original was kept (app text only, never the problem text)


def reword(text: str, label: str, seed: int, lesson_id: int | None = None) -> Reworded:
    if label == "no_ai":
        return Reworded(text, False, "no_ai")
    try:
        out = local_ai.ask(local_ai.task("reword", settings.LOCAL_MODELS["reword"],
                                         (Text(text, label, "problem"),), lesson_id=lesson_id,
                                         seed=int(seed) % 2**31, temperature=0.3))
        new = out["reply"].get("text") if isinstance(out.get("reply"), dict) else None
    except local_ai.LocalRefused:
        return Reworded(text, False, "refused by the privacy check")
    except Exception:  # noqa: BLE001 - any failure: print the original
        return Reworded(text, False, "offline model not available")
    if not isinstance(new, str):
        return Reworded(text, False, "no text in the reply")
    if check_reword(text, new):
        return Reworded(text, False, "a number, unit, label or given changed")
    return Reworded(new.strip(), True)


def summary(results: list[Reworded]) -> str:
    if not results:
        return ""
    n = sum(r.reworded for r in results)
    if n == len(results):
        return f" All {n} problem text(s) reworded by the offline model and checked by code."
    reasons = sorted({r.why for r in results if not r.reworded})
    return (f" Reworded {n} of {len(results)} problem text(s); the rest are printed as written "
            f"({'; '.join(reasons)}).")
