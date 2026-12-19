"""Problem templates: code that turns parameters into a problem, its staged solution, answers and wrong choices.

Rules (PROMPT.md section 6):
- The text, diagram, solution and answers all read the same parameters.
- Code computes every number. Each generated problem passes a second, independent check before use.
- Wrong choices come from coded student mistakes, never from guessing.
- A template is `unapproved` until Chad signs it off in the app; sign-off is tied to its code fingerprint.
"""

from __future__ import annotations

import hashlib
import inspect
import math
import random
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import ClassVar

import pint

from engine.particle import CheckFailed, sig


def article(number: float) -> str:
    """'An' before a number said with a vowel sound (800, 8.5, 11, 18, 11 000), else 'A'."""
    digits = f"{number:g}".split(".")[0]
    vowel = digits.startswith("8") or (len(digits) in (2, 5) and digits[:2] in ("11", "18"))
    return "An" if vowel else "A"

ureg = pint.UnitRegistry()
Q = ureg.Quantity
G = 9.81


@dataclass(frozen=True)
class Param:
    name: str
    label: str
    unit: str
    lo: float
    hi: float
    step: float

    def grid(self) -> list[float]:
        n = round((self.hi - self.lo) / self.step)
        return [round(self.lo + i * self.step, 6) for i in range(n + 1)]


@dataclass(frozen=True)
class Target:
    """A value the student must find."""

    key: str
    label: str  # "the tension in cable AB"
    symbol: str  # "T_AB"
    unit: str  # "N", "kN", "" (no unit)


@dataclass
class Stage:
    question: str  # sequential sub-question, e.g. "Find the tension in cable AC."
    target: str  # Target.key answered by this stage
    work: list[str]  # worked-solution lines for the key (plain text with Unicode maths)


@dataclass
class Choice:
    text: str
    value: float
    correct: bool
    why: str  # "correct" or the coded mistake that gives this value


@dataclass
class Problem:
    template: str
    seed: int
    params: dict[str, float]
    text: str
    stages: list[Stage]
    answers: dict[str, float]
    targets: dict[str, Target]
    mistakes: dict[str, list[tuple[str, float]]]
    check: list[str]  # the independent check, as lines for the key

    def show(self, key: str, value: float | None = None) -> str:
        unit = self.targets[key].unit
        v = self.answers[key] if value is None else value
        return f"{sig(v)} {unit}".strip()

    def choices(self, key: str, rng: random.Random, n: int = 4) -> list[Choice]:
        """The correct answer plus n-1 wrong choices from coded mistakes, in random order."""
        right = self.answers[key]
        picked = [Choice(self.show(key), right, True, "correct")]
        pool = list(self.mistakes.get(key, []))
        pool += [("doubled the answer", 2 * right), ("halved the answer", right / 2),
                 ("multiplied by g = 9.81 by mistake", G * right), ("used 1.5 times the answer", 1.5 * right)]
        for why, value in pool:
            if len(picked) == n:
                break
            if not math.isfinite(value) or value <= 0:
                continue
            text = self.show(key, value)
            if any(text == c.text or abs(value - c.value) <= 0.02 * abs(c.value) for c in picked):
                continue
            picked.append(Choice(text, value, False, why))
        if len(picked) < n:
            raise CheckFailed(f"{self.template}: could not make {n} distinct choices for {key}")
        rng.shuffle(picked)
        return picked

    def to_dict(self) -> dict:
        return {"template": self.template, "seed": self.seed, "params": self.params, "text": self.text,
                "stages": [{"question": s.question, "target": s.target, "work": s.work,
                            "answer": self.show(s.target)} for s in self.stages],
                "answers": {k: {"value": self.answers[k], "shown": self.show(k)} for k in self.targets},
                "mistakes": {k: [{"why": w, "shown": self.show(k, v)} for w, v in ms]
                             for k, ms in self.mistakes.items()},
                "check": self.check}


@dataclass
class HandExample:
    """A problem Chad solved by hand (PROMPT.md section 6). The engine must reproduce it."""

    params: dict[str, float]
    expected: dict[str, float]
    tolerance: dict[str, float]  # absolute tolerance per key, at the precision Chad gave


@dataclass
class LimitingCase:
    description: str
    params: dict[str, float]
    holds: Callable[[dict[str, float]], bool]  # given the solved answers


class Template:
    id: ClassVar[str]
    title: ClassVar[str]
    topic: ClassVar[str]
    difficulty: ClassVar[str]  # easy | average | difficult
    params: ClassVar[list[Param]]
    targets: ClassVar[list[Target]]
    hand_example: ClassVar[HandExample]
    max_tries: ClassVar[int] = 500

    # ----- to implement per template -----
    def valid(self, p: dict) -> bool:
        return True

    def solve(self, p: dict) -> dict[str, float]:
        raise NotImplementedError

    def check(self, p: dict, a: dict) -> list[str]:
        """A second, independent method. Must call agree() for every answer; raises CheckFailed on mismatch."""
        raise NotImplementedError

    def text(self, p: dict) -> str:
        raise NotImplementedError

    def stages(self, p: dict, a: dict) -> list[Stage]:
        raise NotImplementedError

    def mistakes(self, p: dict, a: dict) -> dict[str, list[tuple[str, float]]]:
        raise NotImplementedError

    def limiting_cases(self) -> list[LimitingCase]:
        raise NotImplementedError

    def diagram(self, p: dict, stem: Path) -> Path:
        """Draw the space diagram; return the PNG path."""
        raise NotImplementedError

    # ----- shared -----
    def sample(self, rng: random.Random) -> dict[str, float]:
        for _ in range(self.max_tries):
            p = {prm.name: rng.choice(prm.grid()) for prm in self.params}
            if self.valid(p):
                return p
        raise CheckFailed(f"{self.id}: no valid parameters found")

    def make(self, p: dict[str, float], seed: int = 0) -> Problem:
        a = self.solve(p)
        check_lines = self.check(p, a)
        return Problem(self.id, seed, dict(p), self.text(p), self.stages(p, a), a,
                       {t.key: t for t in self.targets}, self.mistakes(p, a), check_lines)

    def generate(self, seed: int) -> Problem:
        return self.make(self.sample(random.Random(seed)), seed)

    def hand_check(self) -> list[dict]:
        """Compare the engine with Chad's hand solution."""
        got = self.solve(self.hand_example.params)
        return [{"key": k, "expected": v, "engine": got[k],
                 "ok": abs(got[k] - v) <= self.hand_example.tolerance.get(k, 1e-6)}
                for k, v in self.hand_example.expected.items()]

    def limiting_results(self) -> list[dict]:
        return [{"description": c.description, "ok": bool(c.holds(self.solve(c.params)))}
                for c in self.limiting_cases()]


def fingerprint(template: Template) -> str:
    """Hash of the template's code and of this shared module: any change withdraws Chad's sign-off."""
    import engine.particle as particle_module
    src = inspect.getsource(type(template)) + inspect.getsource(inspect.getmodule(Template))
    src += inspect.getsource(particle_module)
    module = inspect.getmodule(type(template))
    if module is not None:
        src += inspect.getsource(module)
    return hashlib.sha256(src.encode()).hexdigest()


def near(a: float, b: float, rel: float = 1e-6) -> bool:
    return abs(a - b) <= rel * max(1.0, abs(a), abs(b))


__all__ = ["Choice", "HandExample", "LimitingCase", "Param", "Problem", "Q", "Stage", "Target", "Template",
           "fingerprint", "near", "ureg"]
