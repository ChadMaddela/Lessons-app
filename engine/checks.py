"""Static checks on a built deck: notes on every slide, references last, no loose text boxes, text sizes."""

from __future__ import annotations

from pathlib import Path

from pptx import Presentation

MIN_BODY_PT = 20
SMALL_TEXT_ALLOWED = {"Footer", "Slide number"}  # DESIGN.md section 5


def check_deck(path: Path) -> list[str]:
    """Return a list of problems; empty means the deck passed. Messages hold slide numbers, never slide text."""
    problems = []
    prs = Presentation(str(path))
    slides = list(prs.slides)
    for i, slide in enumerate(slides, 1):
        if not slide.has_notes_slide or not slide.notes_slide.notes_text_frame.text.strip():
            problems.append(f"slide {i}: no speaker notes")
        for shape in slide.shapes:
            if shape.has_text_frame and not shape.is_placeholder:
                problems.append(f"slide {i}: loose text box '{shape.name}'")
            if shape.has_text_frame and shape.name not in SMALL_TEXT_ALLOWED:
                for p in shape.text_frame.paragraphs:
                    for r in p.runs:
                        if r.font.size is not None and r.font.size.pt < MIN_BODY_PT:
                            problems.append(f"slide {i}: '{shape.name}' has {r.font.size.pt} pt text")
    if slides and slides[-1].slide_layout.name != "References":
        problems.append("last slide is not the references slide")
    return problems
