"""Lesson spec: the single, versioned source record for every output of a lesson."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field, model_validator

SCHEMA_VERSION = 1

Label = Literal["open", "private", "no_ai"]
Layout = Literal["title", "section", "content", "content_diagram", "stage", "summary", "references", "problem"]


class Strict(BaseModel):
    model_config = {"extra": "forbid"}


class Course(Strict):
    code: str
    title: str
    term: str
    instructor: str


class Section(Strict):
    id: str
    title: str
    minutes: float = Field(ge=0)


class Item(Strict):
    """One paragraph of a slide body: either text (bullet) or a display equation in LaTeX.

    Text and LaTeX may contain [[problem_id.name|fmt]] tokens filled from solved problems.
    """

    text: str | None = None
    eq: str | None = None
    level: int = Field(default=0, ge=0, le=1)
    claim: str | None = None
    answer: bool = False  # final result of a worked problem: boxed, cardinal

    @model_validator(mode="after")
    def exactly_one(self) -> Item:
        if (self.text is None) == (self.eq is None):
            raise ValueError("each item needs exactly one of 'text' or 'eq'")
        return self


class Slide(Strict):
    id: str
    section: str
    layout: Layout
    title: str
    subtitle: str | None = None
    stage: str | None = None
    body: list[Item] = []
    diagram: str | None = None
    notes: str = Field(min_length=1)
    minutes: float = Field(ge=0)
    # layout "problem" only: expands into statement + three stage slides
    problem: str | None = None
    stage_notes: list[str] = []
    checks: list[Item] = []


class SeeAlso(Strict):
    """A page of one of Chad's books that he accepted as support for a claim (it was not the claim's source)."""

    ref: str  # a reference id
    page: str  # the printed page number, or "PDF page N" when none is printed


class Claim(Strict):
    id: str
    text: str
    sources: list[str] = []
    status: Literal["unsourced", "suggested", "verified"] = "unsourced"
    see_also: list[SeeAlso] = []


class Person(Strict):
    family: str
    given: str


class Reference(Strict):
    id: str
    kind: Literal["book", "web"]
    authors: list[Person]
    year: int | None = None
    title: str
    edition: str | None = None
    publisher: str | None = None
    url: str | None = None
    label: Label = "private"
    licence: str
    credit: str


class Problem(Strict):
    id: str
    template: str
    params: dict[str, float]


class Diagram(Strict):
    id: str
    kind: str  # "concept:<name>" (drawn in code) or "image:<path under assets/>" (a licensed figure)
    caption: str
    problem: str | None = None
    credit: str | None = None  # licence credit line; shown in the footer of the slide that uses the figure
    params: dict[str, float | str | bool | list] = {}  # values for a concept drawer, computed in code (e.g. to scale)

    @model_validator(mode="after")
    def _image_needs_credit(self):
        if self.kind.startswith("image:") and not self.credit:
            raise ValueError(f"diagram {self.id}: a reused figure needs its credit line")
        return self


class Lesson(Strict):
    schema_version: Literal[1]
    spec_version: int = Field(ge=1)
    course: Course
    week: int = Field(ge=1, le=18)
    tag: str | None = None  # shown on the title slide in place of "Week N" (e.g. "Section 12.2")
    title: str
    minutes: float = Field(gt=0)
    outcomes: list[str] = Field(min_length=1)
    sections: list[Section]
    slides: list[Slide] = Field(min_length=1)
    claims: list[Claim] = []
    problems: list[Problem] = []
    diagrams: list[Diagram] = []
    quiz_items: list[dict] = []
    videos: list[dict] = []
    references: list[Reference] = []

    @model_validator(mode="after")
    def check_links(self) -> Lesson:
        errors: list[str] = []
        section_ids = {s.id for s in self.sections}
        claim_ids = {c.id for c in self.claims}
        ref_ids = {r.id for r in self.references}
        diagram_ids = {d.id for d in self.diagrams}
        problem_ids = {p.id for p in self.problems}
        for slide in self.slides:
            if slide.section not in section_ids:
                errors.append(f"slide {slide.id}: unknown section {slide.section}")
            if slide.diagram and slide.diagram not in diagram_ids:
                errors.append(f"slide {slide.id}: unknown diagram {slide.diagram}")
            for item in slide.body:
                if item.claim and item.claim not in claim_ids:
                    errors.append(f"slide {slide.id}: unknown claim {item.claim}")
            if slide.layout == "problem":
                if slide.problem not in problem_ids:
                    errors.append(f"slide {slide.id}: unknown problem {slide.problem}")
                if len(slide.stage_notes) != 3 or not all(n.strip() for n in slide.stage_notes):
                    errors.append(f"slide {slide.id}: a problem needs speaker notes for each of its 3 stages")
        for section in self.sections:
            used = sum(s.minutes for s in self.slides if s.section == section.id)
            if abs(used - section.minutes) > 0.01:
                errors.append(f"section {section.id}: slides add up to {used:g} min, section has {section.minutes:g}")
        if abs(sum(s.minutes for s in self.sections) - self.minutes) > 0.01:
            errors.append("section minutes do not add up to the class length")
        for claim in self.claims:
            for src in claim.sources:
                if src not in ref_ids:
                    errors.append(f"claim {claim.id}: unknown reference {src}")
            for extra in claim.see_also:
                if extra.ref not in ref_ids:
                    errors.append(f"claim {claim.id}: unknown reference {extra.ref}")
        for d in self.diagrams:
            if d.problem and d.problem not in problem_ids:
                errors.append(f"diagram {d.id}: unknown problem {d.problem}")
        if self.slides[-1].layout != "references":
            errors.append("the last slide must be the references slide")
        if errors:
            raise ValueError("; ".join(errors))
        return self


def load_lesson(path: Path) -> Lesson:
    return Lesson.model_validate(json.loads(path.read_text(encoding="utf-8")))
