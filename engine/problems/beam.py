"""A simply supported beam with a point load and a uniform distributed load (rigid body in two dimensions)."""

from __future__ import annotations

from pathlib import Path

import sympy as sp

from engine.particle import agree, sig
from engine.problems import drawing
from engine.problems.base import HandExample, LimitingCase, Param, Q, Stage, Target, Template, near


class SimpleBeam(Template):
    id = "beam_point_udl"
    title = "Simply supported beam: point load and uniform load"
    topic = "Equilibrium of a rigid body (2D)"
    difficulty = "average"
    params = [
        Param("L", "span AB", "m", 4, 10, 0.5),
        Param("a", "distance of the point load from A", "m", 1, 9, 0.5),
        Param("P", "point load", "kN", 5, 30, 1),
        Param("w", "uniform load", "kN/m", 1, 6, 0.5),
    ]
    targets = [
        Target("R", "the resultant of the uniform load", "R", "kN"),
        Target("B", "the vertical reaction at B", "B_y", "kN"),
        Target("A", "the vertical reaction at A", "A_y", "kN"),
    ]
    # PROMPT.md section 6: 6 m span, 12 kN at 2 m from A, 3 kN/m over the full length: A = 17 kN, B = 13 kN, up.
    hand_example = HandExample(params={"L": 6, "a": 2, "P": 12, "w": 3},
                               expected={"A": 17.0, "B": 13.0}, tolerance={"A": 0.005, "B": 0.005})

    def valid(self, p: dict) -> bool:
        return 1 <= p["a"] <= p["L"] - 1 and p["a"] != p["L"] / 2

    def solve(self, p: dict) -> dict[str, float]:
        L, a, P, w = (sp.nsimplify(p[k]) for k in ("L", "a", "P", "w"))
        Ax, Ay, By = sp.symbols("A_x A_y B_y", real=True)
        R = w * L
        eqs = [sp.Eq(Ax, 0), sp.Eq(Ay + By - P - R, 0), sp.Eq(By * L - P * a - R * L / 2, 0)]
        sol = sp.solve(eqs, [Ax, Ay, By], dict=True)
        if len(sol) != 1:
            raise ArithmeticError("expected one solution")
        s = sol[0]
        return {"R": float(R), "B": float(s[By]), "A": float(s[Ay]), "A_x": float(s[Ax])}

    def check(self, p: dict, a: dict) -> list[str]:
        """Moments about B (not A), with units, then the vertical sum."""
        L, x, P, w = Q(p["L"], "m"), Q(p["a"], "m"), Q(p["P"], "kN"), Q(p["w"], "kN/m")
        R = w * L
        A_by_B = ((P * (L - x) + R * L / 2) / L).to("kN")
        agree("A_y by moments about B", A_by_B.magnitude, a["A"])
        agree("R", R.to("kN").magnitude, a["R"])
        residual = (Q(a["A"], "kN") + Q(a["B"], "kN") - P - R).to("kN").magnitude
        if abs(residual) > 1e-9:
            raise AssertionError("vertical forces do not balance")
        return [
            "Check by moments about B (a separate equation):",
            f"ΣM_B = 0:  −A_y({p['L']:g}) + {p['P']:g}({p['L'] - p['a']:g}) + {sig(a['R'])}({p['L'] / 2:g}) = 0"
            f"  →  A_y = {sig(A_by_B.magnitude)} kN, which agrees.",
            f"ΣFy: {sig(a['A'])} + {sig(a['B'])} − {p['P']:g} − {sig(a['R'])} = 0. Balanced.",
        ]

    def text(self, p: dict) -> str:
        return (f"Beam AB has a span of {p['L']:g} m, with a pin at A (left end) and a roller at B (right end). "
                f"It carries a downward point load of {p['P']:g} kN at {p['a']:g} m from A and a uniform "
                f"downward load of {p['w']:g} kN/m over its full length. Ignore the weight of the beam.")

    def stages(self, p: dict, a: dict) -> list[Stage]:
        L, x, P, w = p["L"], p["a"], p["P"], p["w"]
        return [
            Stage("Replace the uniform load by one resultant force. Find its size.", "R", [
                f"R = w·L = {w:g} × {L:g} = {sig(a['R'])} kN, acting at the middle, {L / 2:g} m from A",
            ]),
            Stage("Take moments about A to find the reaction at B.", "B", [
                f"ΣM_A = 0:  B_y({L:g}) − {P:g}({x:g}) − {sig(a['R'])}({L / 2:g}) = 0",
                f"B_y = {sig(a['B'])} kN (up)",
            ]),
            Stage("Use ΣFy = 0 to find the vertical reaction at A.", "A", [
                f"ΣFy = 0:  A_y + {sig(a['B'])} − {P:g} − {sig(a['R'])} = 0  →  A_y = {sig(a['A'])} kN (up)",
                "ΣFx = 0 gives A_x = 0 (no horizontal loads).",
            ]),
        ]

    def mistakes(self, p: dict, a: dict) -> dict[str, list[tuple[str, float]]]:
        L, x, P, w = p["L"], p["a"], p["P"], p["w"]
        R = w * L
        b_end = (P * x + R * L) / L  # resultant placed at the far end
        b_none = P * x / L  # uniform load ignored
        return {
            "R": [("used w without multiplying by the length", w), ("took half of w·L", w * L / 2),
                  ("used w·L²/2 (a moment, not a force)", w * L * L / 2)],
            "B": [("put the resultant at B instead of the middle", b_end), ("ignored the uniform load", b_none),
                  ("measured the point load’s arm from B", (P * (L - x) + R * L / 2) / L),
                  ("forgot to divide by the span", P * x + R * L / 2)],
            "A": [("forgot the reaction at B (A = total load)", P + R), ("put the resultant at B", P + R - b_end),
                  ("ignored the uniform load", P - b_none), ("swapped A and B", a["B"])],
        }

    def limiting_cases(self) -> list[LimitingCase]:
        return [
            LimitingCase("No uniform load: B = P·a/L and A = P·(L − a)/L (lever rule).",
                         {"L": 6, "a": 2, "P": 12, "w": 0},
                         lambda r: near(r["B"], 4) and near(r["A"], 8)),
            LimitingCase("No point load: each support takes half of w·L.",
                         {"L": 6, "a": 2, "P": 0, "w": 3}, lambda r: near(r["A"], 9) and near(r["B"], 9)),
            LimitingCase("Point load at mid-span: A = B.",
                         {"L": 6, "a": 3, "P": 12, "w": 3}, lambda r: near(r["A"], r["B"])),
        ]

    def diagram(self, p: dict, stem: Path) -> Path:
        return drawing.beam(p["L"], p["a"], p["P"], p["w"], stem)
