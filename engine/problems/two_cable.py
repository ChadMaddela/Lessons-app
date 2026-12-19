"""A weight hangs from a ring held by two cables (particle equilibrium in two dimensions)."""

from __future__ import annotations

import math
from pathlib import Path

from engine import design as d
from engine import figures
from engine.particle import agree, sig, solve_model
from engine.problems.base import article, HandExample, LimitingCase, Param, Q, Stage, Target, Template, near
from engine.templates import two_cable as particle_model

DIAGRAM_BOX = d.Box(0, 0, 6.0, 3.6)  # inches; printed at about 4 in wide


def _c(deg: float) -> float:
    return math.cos(math.radians(deg))


def _s(deg: float) -> float:
    return math.sin(math.radians(deg))


class TwoCable(Template):
    id = "two_cable"
    title = "Weight held by two cables"
    topic = "Equilibrium of a particle (2D)"
    difficulty = "easy"
    params = [
        Param("W", "weight", "N", 200, 1500, 50),
        Param("theta_left", "angle of cable AB above the horizontal", "°", 20, 70, 5),
        Param("theta_right", "angle of cable AC above the horizontal", "°", 20, 70, 5),
    ]
    targets = [
        Target("k", "the ratio k in T_AB = k·T_AC", "k", ""),
        Target("T_AC", "the tension in cable AC", "T_AC", "N"),
        Target("T_AB", "the tension in cable AB", "T_AB", "N"),
    ]
    # PROMPT.md section 6: 500 N at 30° and 45°: T(30°) = 366.0 N, T(45°) = 448.3 N.
    hand_example = HandExample(params={"W": 500, "theta_left": 30, "theta_right": 45},
                               expected={"T_AB": 366.0, "T_AC": 448.3}, tolerance={"T_AB": 0.05, "T_AC": 0.05})

    def valid(self, p: dict) -> bool:
        return p["theta_left"] != p["theta_right"]

    def solve(self, p: dict) -> dict[str, float]:
        v = solve_model(particle_model(p["W"], p["theta_left"], p["theta_right"]))
        return {"k": v["T_AB"] / v["T_AC"], "T_AC": v["T_AC"], "T_AB": v["T_AB"]}

    def check(self, p: dict, a: dict) -> list[str]:
        """Lami's theorem: each force divided by the sine of the angle between the other two is the same."""
        W, tl, tr = Q(p["W"], "N"), p["theta_left"], p["theta_right"]
        t_ab, t_ac = Q(a["T_AB"], "N"), Q(a["T_AC"], "N")
        ang_w = 180 - tl - tr  # between the two cables
        ang_ab = 90 + tr  # between cable AC and the weight
        ang_ac = 90 + tl  # between cable AB and the weight
        ratio = W / _s(ang_w)
        agree("T_AB by Lami", (ratio * _s(ang_ab)).to("N").magnitude, a["T_AB"])
        agree("T_AC by Lami", (ratio * _s(ang_ac)).to("N").magnitude, a["T_AC"])
        agree("k", (t_ab / t_ac).to("").magnitude, a["k"])
        return [
            "Check by Lami’s theorem (a separate method):",
            f"T_AB / sin {ang_ab:g}° = T_AC / sin {ang_ac:g}° = W / sin {ang_w:g}° = {sig(ratio.magnitude)} N,",
            f"so T_AB = {sig(a['T_AB'])} N and T_AC = {sig(a['T_AC'])} N. Both agree.",
        ]

    def text(self, p: dict) -> str:
        return (f"{article(p['W'])} {p['W']:g} N weight hangs from ring A. Cable AB pulls the ring up and to the left at "
                f"{p['theta_left']:g}° above the horizontal. Cable AC pulls it up and to the right at "
                f"{p['theta_right']:g}° above the horizontal. The ring is in equilibrium.")

    def stages(self, p: dict, a: dict) -> list[Stage]:
        tl, tr, W = p["theta_left"], p["theta_right"], p["W"]
        return [
            Stage("Use ΣFx = 0 to write T_AB = k·T_AC. Find k.", "k", [
                f"ΣFx = 0:  −T_AB cos {tl:g}° + T_AC cos {tr:g}° = 0",
                f"T_AB = (cos {tr:g}° / cos {tl:g}°)·T_AC = {sig(a['k'])}·T_AC",
            ]),
            Stage("Use ΣFy = 0 to find the tension in cable AC.", "T_AC", [
                f"ΣFy = 0:  T_AB sin {tl:g}° + T_AC sin {tr:g}° − {W:g} = 0",
                f"({sig(a['k'])} sin {tl:g}° + sin {tr:g}°)·T_AC = {W:g}  →  T_AC = {sig(a['T_AC'])} N",
            ]),
            Stage("Find the tension in cable AB.", "T_AB", [
                f"T_AB = {sig(a['k'])} × {sig(a['T_AC'])} = {sig(a['T_AB'])} N",
            ]),
        ]

    def mistakes(self, p: dict, a: dict) -> dict[str, list[tuple[str, float]]]:
        tl, tr, W = p["theta_left"], p["theta_right"], p["W"]
        # Angles read from the vertical instead of the horizontal: sin and cos swap.
        k_v = _s(tr) / _s(tl)
        tac_v = W / (k_v * _c(tl) + _c(tr))
        return {
            "k": [("used sines instead of cosines", _s(tr) / _s(tl)), ("inverted the ratio", _c(tl) / _c(tr)),
                  ("used tangents", math.tan(math.radians(tr)) / math.tan(math.radians(tl)))],
            "T_AC": [("measured the angles from the vertical", tac_v),
                     ("left cable AB out of ΣFy", W / _s(tr)),
                     ("treated the weight as a mass (multiplied by g)", 9.81 * a["T_AC"])],
            "T_AB": [("measured the angles from the vertical", k_v * tac_v),
                     ("left cable AC out of ΣFy", W / _s(tl)),
                     ("inverted k", a["T_AC"] / a["k"])],
        }

    def limiting_cases(self) -> list[LimitingCase]:
        return [
            LimitingCase("Equal angles: both cables carry the same tension, W / (2 sin θ).",
                         {"W": 600, "theta_left": 40, "theta_right": 40},
                         lambda a: near(a["T_AB"], a["T_AC"]) and near(a["T_AB"], 600 / (2 * _s(40)))),
            LimitingCase("Both cables nearly vertical (89°): each carries about half the weight.",
                         {"W": 600, "theta_left": 89, "theta_right": 89},
                         lambda a: abs(a["T_AB"] - 300) < 0.1 and abs(a["T_AC"] - 300) < 0.1),
            LimitingCase("Steeper cable carries more: θ_AB > θ_AC gives T_AB > T_AC.",
                         {"W": 600, "theta_left": 60, "theta_right": 30}, lambda a: a["T_AB"] > a["T_AC"]),
        ]

    def diagram(self, p: dict, stem: Path) -> Path:
        model = particle_model(p["W"], p["theta_left"], p["theta_right"])
        _, png = figures.space_diagram(model, {}, DIAGRAM_BOX, stem)
        return png
