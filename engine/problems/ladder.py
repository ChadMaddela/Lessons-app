"""A uniform ladder leans on a smooth wall and stands on a rough floor (rigid body with friction)."""

from __future__ import annotations

import math
from pathlib import Path

import sympy as sp

from engine.particle import agree, sig
from engine.problems import drawing
from engine.problems.base import HandExample, LimitingCase, Param, Q, Stage, Target, Template, near


def _c(deg: float) -> float:
    return math.cos(math.radians(deg))


def _s(deg: float) -> float:
    return math.sin(math.radians(deg))


def _t(deg: float) -> float:
    return math.tan(math.radians(deg))


class Ladder(Template):
    id = "ladder_wall"
    title = "Ladder against a smooth wall on a rough floor"
    topic = "Equilibrium of a rigid body (2D), friction"
    difficulty = "difficult"
    params = [
        Param("L", "length of the ladder", "m", 3, 8, 0.5),
        Param("W", "weight of the ladder", "N", 100, 600, 25),
        Param("theta", "angle between the ladder and the floor", "°", 50, 75, 5),
    ]
    targets = [
        Target("N_A", "the normal force from the floor at A", "N_A", "N"),
        Target("N_B", "the force from the wall at B", "N_B", "N"),
        Target("F_A", "the friction force at A", "F_A", "N"),
        Target("mu", "the smallest coefficient of static friction that prevents slipping", "μs", ""),
    ]
    # PROMPT.md section 6: uniform 5 m ladder, 200 N, 60° to a rough floor, smooth wall:
    # N = 200 N, friction = 57.7 N, minimum μs = 0.289.
    hand_example = HandExample(params={"L": 5, "W": 200, "theta": 60},
                               expected={"N_A": 200.0, "F_A": 57.7, "mu": 0.289},
                               tolerance={"N_A": 0.05, "F_A": 0.05, "mu": 0.0005})

    def solve(self, p: dict) -> dict[str, float]:
        L, W = sp.nsimplify(p["L"]), sp.nsimplify(p["W"])
        sin_t, cos_t = sp.Float(_s(p["theta"])), sp.Float(_c(p["theta"]))  # numeric trig keeps SymPy fast
        NA, FA, NB = sp.symbols("N_A F_A N_B", real=True)
        # A = foot (origin), B = top at the wall (wall on the right). The wall pushes left, friction pushes right.
        eqs = [sp.Eq(FA - NB, 0), sp.Eq(NA - W, 0),
               sp.Eq(NB * L * sin_t - W * (L / 2) * cos_t, 0)]
        sol = sp.solve(eqs, [NA, FA, NB], dict=True)
        if len(sol) != 1:
            raise ArithmeticError("expected one solution")
        s = {str(k): float(v) for k, v in sol[0].items()}
        return {"N_A": s["N_A"], "N_B": s["N_B"], "F_A": s["F_A"], "mu": s["F_A"] / s["N_A"]}

    def check(self, p: dict, a: dict) -> list[str]:
        """Moments about the top B (not the foot A), with units; then the closed form μs = 1 / (2 tan θ)."""
        L, W, th = Q(p["L"], "m"), Q(p["W"], "N"), p["theta"]
        lc, ls = L * _c(th), L * _s(th)
        # ΣM_B = 0:  −N_A·L cos θ + F_A·L sin θ + W·(L/2) cos θ = 0, with N_A = W.
        F_by_B = ((W * lc - W * lc / 2) / ls).to("N")
        agree("F_A by moments about B", F_by_B.magnitude, a["F_A"])
        agree("N_A", W.to("N").magnitude, a["N_A"])
        agree("N_B = F_A", a["F_A"], a["N_B"])
        agree("mu closed form", 1 / (2 * _t(th)), a["mu"])
        return [
            "Check by moments about B (a separate equation):",
            f"ΣM_B = 0:  −N_A·{p['L']:g} cos {th:g}° + F_A·{p['L']:g} sin {th:g}° + {p['W']:g}·{p['L'] / 2:g} cos {th:g}° = 0",
            f"With N_A = {p['W']:g} N:  F_A = {sig(F_by_B.magnitude)} N, which agrees.",
            f"Also μs = 1 / (2 tan {th:g}°) = {sig(a['mu'])}: the same, and it does not depend on L or W.",
        ]

    def text(self, p: dict) -> str:
        return (f"A uniform ladder AB is {p['L']:g} m long and weighs {p['W']:g} N. Its foot A rests on a rough "
                f"floor and its top B leans on a smooth vertical wall. The ladder makes {p['theta']:g}° with the "
                f"floor and is just about to slip.")

    def stages(self, p: dict, a: dict) -> list[Stage]:
        L, W, th = p["L"], p["W"], p["theta"]
        return [
            Stage("Use ΣFy = 0 to find the normal force from the floor at A.", "N_A", [
                f"The wall is smooth, so it pushes horizontally only.  ΣFy = 0:  N_A − {W:g} = 0  →  N_A = {sig(a['N_A'])} N",
            ]),
            Stage("Take moments about A to find the force from the wall at B.", "N_B", [
                f"ΣM_A = 0:  N_B·{L:g} sin {th:g}° − {W:g}·{L / 2:g} cos {th:g}° = 0  →  N_B = {sig(a['N_B'])} N",
            ]),
            Stage("Use ΣFx = 0 to find the friction force at A.", "F_A", [
                f"ΣFx = 0:  F_A − N_B = 0  →  F_A = {sig(a['F_A'])} N (toward the wall)",
            ]),
            Stage("Find the smallest coefficient of static friction that keeps the ladder in place.", "mu", [
                f"μs = F_A / N_A = {sig(a['F_A'])} / {sig(a['N_A'])} = {sig(a['mu'])}",
            ]),
        ]

    def mistakes(self, p: dict, a: dict) -> dict[str, list[tuple[str, float]]]:
        W, th = p["W"], p["theta"]
        swapped = W * _t(th) / 2  # sin and cos swapped in the moment arms
        at_top = W / _t(th)  # weight placed at the top instead of the middle
        length_arm = W * _c(th) / 2  # used the ladder length as the wall height
        return {
            "N_A": [("shared the weight between the floor and the wall", W / 2), ("used W cos θ", W * _c(th)),
                    ("used W sin θ", W * _s(th))],
            "N_B": [("swapped sin and cos in the moment arms", swapped), ("put the weight at the top", at_top),
                    ("used the ladder length as the height", length_arm)],
            "F_A": [("swapped sin and cos in the moment arms", swapped), ("put the weight at the top", at_top),
                    ("assumed friction equals the weight", W)],
            "mu": [("swapped sin and cos in the moment arms", swapped / W), ("put the weight at the top", at_top / W),
                   ("divided N_A by F_A", W / a["F_A"])],
        }

    def limiting_cases(self) -> list[LimitingCase]:
        return [
            LimitingCase("Ladder almost upright (89°): almost no friction is needed.",
                         {"L": 5, "W": 200, "theta": 89}, lambda r: r["F_A"] < 2 and r["mu"] < 0.01),
            LimitingCase("μs does not depend on the weight: 200 N and 600 N give the same μs at 60°.",
                         {"L": 5, "W": 600, "theta": 60}, lambda r: near(r["mu"], 1 / (2 * _t(60)))),
            LimitingCase("At 45° the wall force is half the weight and μs = 0.5.",
                         {"L": 4, "W": 300, "theta": 45}, lambda r: near(r["N_B"], 150) and near(r["mu"], 0.5)),
        ]

    def diagram(self, p: dict, stem: Path) -> Path:
        return drawing.ladder(p["L"], p["W"], p["theta"], stem)
