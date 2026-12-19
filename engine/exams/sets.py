"""Exam sets: pick problems from signed-off templates, give Set A and Set B different numbers and order.

Everything here is deterministic from the exam seed, so a rebuild makes the same sets unless the seed changes.
"""

from __future__ import annotations

import random
import string
from dataclasses import dataclass, field

from engine.problems import REGISTRY
from engine.problems.base import Choice, Problem

MAX_TRIES = 60


@dataclass
class ItemSpec:
    template: str
    count: int
    points: int  # per item


@dataclass
class ExamSpec:
    course: str  # "Engineering Mechanics - Statics"
    title: str  # "Midterm Examination"
    term: str
    instructor: str
    items: list[ItemSpec]
    fmt: str = "mc"  # "mc": multiple choice per part; "solve": show your solution
    seed: int = 1
    sets: tuple[str, ...] = ("A", "B")


@dataclass
class Part:
    letter: str  # "a", "b", ...
    question: str
    target: str
    choices: list[Choice] = field(default_factory=list)

    @property
    def correct_letter(self) -> str | None:
        for i, c in enumerate(self.choices):
            if c.correct:
                return string.ascii_uppercase[i]
        return None


@dataclass
class SetItem:
    number: int
    template: str
    seed: int
    points: int
    problem: Problem
    parts: list[Part]


def param_key(template: str, params: dict) -> str:
    return template + ":" + ",".join(f"{k}={params[k]:g}" for k in sorted(params))


def build_sets(spec: ExamSpec, avoid: set[str] | None = None) -> dict[str, list[SetItem]]:
    """One list of items per set. `avoid` holds param_key()s used recently; no two items anywhere repeat."""
    used = set(avoid or ())
    rng = random.Random(spec.seed)
    out: dict[str, list[SetItem]] = {}
    previous_order: list[str] | None = None
    for label in spec.sets:
        drafts = []
        for item in spec.items:
            template = REGISTRY[item.template]
            for _ in range(item.count):
                for _ in range(MAX_TRIES):
                    seed = rng.randrange(1, 10**9)
                    problem = template.generate(seed)
                    key = param_key(item.template, problem.params)
                    if key not in used:
                        used.add(key)
                        break
                else:
                    raise ValueError(f"not enough different problems from template {item.template}")
                drafts.append((item, seed, problem, key))
        order = list(range(len(drafts)))
        # Set B gets a different order of templates (not just different numbers) whenever one is possible.
        possible = len({d[0].template for d in drafts}) > 1
        for _ in range(50):
            rng.shuffle(order)
            if previous_order is None or not possible or [drafts[i][0].template for i in order] != previous_order:
                break
        items = []
        for n, i in enumerate(order, 1):
            item, seed, problem, _ = drafts[i]
            parts = [Part(string.ascii_lowercase[k], st.question, st.target,
                          problem.choices(st.target, rng) if spec.fmt == "mc" else [])
                     for k, st in enumerate(problem.stages)]
            items.append(SetItem(n, item.template, seed, item.points, problem, parts))
        previous_order = [drafts[i][0].template for i in order]
        out[label] = items
    return out


def table_of_specifications(spec: ExamSpec, sets: dict[str, list[SetItem]]) -> list[dict]:
    total = sum(i.count * i.points for i in spec.items) or 1
    rows = []
    for item in spec.items:
        t = REGISTRY[item.template]
        rows.append({
            "topic": t.topic, "template": t.title, "difficulty": t.difficulty, "items": item.count,
            "points_each": item.points, "points": item.count * item.points,
            "percent": round(100 * item.count * item.points / total, 1),
            "numbers": {label: [x.number for x in items if x.template == item.template]
                        for label, items in sets.items()},
        })
    return rows


def set_record(items: list[SetItem]) -> list[dict]:
    """What the database keeps for a set: enough to rebuild and to re-check every item."""
    return [{"number": x.number, "template": x.template, "seed": x.seed, "points": x.points,
             "params": x.problem.params,
             "parts": [{"letter": p.letter, "target": p.target, "correct": p.correct_letter,
                        "choices": [c.text for c in p.choices]} for p in x.parts]} for x in items]
