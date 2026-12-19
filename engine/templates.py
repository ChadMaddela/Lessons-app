"""Problem templates for particle equilibrium (Phase 1 deck). Each builds a Model from its parameters.

Directions are of the force acting ON the particle, in degrees counter-clockwise from +x.
Phase 3 turns these into full templates with ranges, distractors and sign-off.
"""

from __future__ import annotations

import math

from engine.particle import Answer, Force, Model, Particle, agree, sig, solve_model


def _s(deg: float) -> float:
    return math.sin(math.radians(deg))


def _c(deg: float) -> float:
    return math.cos(math.radians(deg))


def _between(a: float, b: float) -> float:
    x = abs(a - b) % 360
    return min(x, 360 - x)


def lami_check(names: list[str], dirs: list[float], v: dict, known: dict) -> list[dict]:
    """Lami's theorem: each force over the sine of the angle between the other two is the same number."""
    mags = [known.get(n, v.get(n)) for n in names]
    angles = [_between(dirs[(i + 1) % 3], dirs[(i + 2) % 3]) for i in range(3)]
    ratios = [m / _s(a) for m, a in zip(mags, angles)]
    for r in ratios[1:]:
        agree("Lami ratio", r, ratios[0])
    fracs = " = ".join(f"\\frac{{{sig(m)}}}{{\\sin {a:.0f}^\\circ}}" for m, a in zip(mags, angles))
    return [
        {"text": "Check with Lami’s theorem, a separate method:"},
        {"eq": fracs},
        {"text": f"All three ratios equal {sig(ratios[0])} N, so the answers agree."},
    ]


def two_cable(W: float, theta_left: float, theta_right: float) -> Model:
    def check(v: dict) -> list[dict]:
        return lami_check(["T_AB", "T_AC", "W"], [180 - theta_left, theta_right, 270], v, {"W": W})

    return Model(
        check=check,
        particles=[Particle("A", [
            Force("T_AB", "T_{AB}", "cable", direction=180 - theta_left, anchor="B"),
            Force("T_AC", "T_{AC}", "cable", direction=theta_right, anchor="C"),
            Force("W", "W", "weight", direction=270, magnitude=W),
        ])],
        answers=[Answer("T_AB", "T_{AB}", "N"), Answer("T_AC", "T_{AC}", "N")],
    )


def cable_spring(W: float, theta: float, k: float) -> Model:
    """Weight at A held by cable AB (up-left at theta) and a horizontal spring AC (to the right)."""
    def check(v: dict) -> list[dict]:
        fs = agree("F_s", W / math.tan(math.radians(theta)), v["F_s"])
        t = agree("T_AB", W / _s(theta), v["T_AB"])
        return [
            {"text": "Check with the force triangle (a right triangle here):"},
            {"eq": f"F_s = \\frac{{{W:.0f}}}{{\\tan {theta:.0f}^\\circ}} = {sig(fs)}\\;\\mathrm{{N}} \\qquad "
                   f"T_{{AB}} = \\frac{{{W:.0f}}}{{\\sin {theta:.0f}^\\circ}} = {sig(t)}\\;\\mathrm{{N}}"},
        ]

    return Model(
        check=check,
        particles=[Particle("A", [
            Force("T_AB", "T_{AB}", "cable", direction=180 - theta, anchor="B"),
            Force("F_s", "F_s", "spring", direction=0, anchor="C"),
            Force("W", "W", "weight", direction=270, magnitude=W),
        ])],
        answers=[Answer("T_AB", "T_{AB}", "N"), Answer("F_s", "F_s", "N"), Answer("s", "s", "mm", "sig", 1000)],
        relations=[("F_s = k\\,s", lambda S: S["F_s"] - k * S["s"])],
        extra_unknowns=["s"],
    )


def lamp_pushed(W: float, theta: float) -> Model:
    """Lamp hung by cable AB, pushed sideways by a horizontal force P; AB makes theta with the vertical."""
    def check(v: dict) -> list[dict]:
        p = agree("P", W * math.tan(math.radians(theta)), v["P"])
        t = agree("T_AB", W / _c(theta), v["T_AB"])
        return [
            {"text": "Check with the force triangle (a right triangle here):"},
            {"eq": f"P = {W:.0f}\\tan {theta:.0f}^\\circ = {sig(p)}\\;\\mathrm{{N}} \\qquad "
                   f"T_{{AB}} = \\frac{{{W:.0f}}}{{\\cos {theta:.0f}^\\circ}} = {sig(t)}\\;\\mathrm{{N}}"},
        ]

    return Model(
        check=check,
        particles=[Particle("A", [
            Force("T_AB", "T_{AB}", "cable", direction=90 + theta, ref="v", anchor="B"),
            Force("P", "P", "applied", direction=0),
            Force("W", "W", "weight", direction=270, magnitude=W),
        ], noun="lamp")],
        answers=[Answer("P", "P", "N"), Answer("T_AB", "T_{AB}", "N")],
    )


def incline(W: float, alpha: float) -> Model:
    """Crate on a smooth incline (angle alpha), held by a cable parallel to the slope."""
    def check(v: dict) -> list[dict]:
        t = agree("T_AB", W * _s(alpha), v["T_AB"])
        n = agree("N", W * _c(alpha), v["N"])
        return [
            {"text": "Check with axes along ($x'$) and across ($y'$) the slope:"},
            {"eq": f"\\sum F_{{x'}} = 0:\\quad T_{{AB}} = {W:.0f}\\sin {alpha:.0f}^\\circ = {sig(t)}\\;\\mathrm{{N}}"},
            {"eq": f"\\sum F_{{y'}} = 0:\\quad N = {W:.0f}\\cos {alpha:.0f}^\\circ = {sig(n)}\\;\\mathrm{{N}}"},
        ]

    return Model(
        check=check,
        particles=[Particle("A", [
            Force("T_AB", "T_{AB}", "cable", direction=alpha, anchor="B"),
            Force("N", "N", "normal", direction=90 + alpha, ref="v"),
            Force("W", "W", "weight", direction=270, magnitude=W),
        ], kind="crate", noun="crate")],
        answers=[Answer("T_AB", "T_{AB}", "N"), Answer("N", "N", "N")],
        incline_deg=alpha,
    )


def pulley_angle(W: float, W2: float, beta: float) -> Model:
    """Ring A carries W. Cable AC passes over a pulley to a hanging weight W2 (so its tension is W2), at beta.
    Cable AB pulls up-left at an unknown angle theta and unknown tension."""
    def check(v: dict) -> list[dict]:
        inside = 90 - beta  # angle between W and T_AC where they meet in the force triangle
        t = agree("T_AB", math.sqrt(W ** 2 + W2 ** 2 - 2 * W * W2 * _c(inside)), v["T_AB"])
        return [
            {"text": "Check with the force triangle and the law of cosines:"},
            {"eq": f"T_{{AB}}^2 = {W:.0f}^2 + {W2:.0f}^2 - 2({W:.0f})({W2:.0f})\\cos {inside:.0f}^\\circ"},
            {"text": f"So $T_{{AB}} = {sig(t)}$ N, the same as above."},
        ]

    return Model(
        check=check,
        particles=[Particle("A", [
            Force("T_AB", "T_{AB}", "cable", angle_key="theta", quadrant=(-1, 1), anchor="B"),
            Force("T_AC", "T_{AC}", "pulley", direction=beta, magnitude=W2, anchor="C"),
            Force("W", "W", "weight", direction=270, magnitude=W),
        ])],
        answers=[Answer("T_AB", "T_{AB}", "N"), Answer("theta", "\\theta", "°")],
    )


def max_load(T_max: float, theta_left: float, theta_right: float) -> Model:
    """Largest weight W if neither cable may exceed T_max. Solved with W = 1 N, then scaled."""
    unit = two_cable(1.0, theta_left, theta_right)
    ratios = solve_model(unit)

    def derived(_: dict) -> dict:
        r_ab, r_ac = ratios["T_AB"], ratios["T_AC"]
        w_ab, w_ac = T_max / r_ab, T_max / r_ac
        return {"r_AB": r_ab, "r_AC": r_ac, "W_AB": w_ab, "W_AC": w_ac, "W_max": min(w_ab, w_ac),
                "governs": "AC" if w_ac < w_ab else "AB"}

    def stage3(v: dict) -> list[dict]:
        other = "AB" if v["governs"] == "AC" else "AC"
        return [
            {"eq": f"T_{{AB}} = {v['r_AB']:.3f}\\,W \\qquad T_{{AC}} = {v['r_AC']:.3f}\\,W"},
            {"text": f"AB at {T_max:.0f} N needs $W = {sig(v['W_AB'], down=True)}$ N; "
                     f"AC at {T_max:.0f} N needs $W = {sig(v['W_AC'], down=True)}$ N."},
            {"eq": f"W = {sig(v['W_max'], down=True)}\\;\\mathrm{{N}}", "answer": True},
            {"text": f"Cable {v['governs']} reaches its limit first, so it governs. "
                     f"Then $T_{{{other}}} = {sig(v['r_' + other] * v['W_max'])}$ N, below {T_max:.0f} N."},
        ]

    model = Model(
        particles=[Particle("A", [
            Force("T_AB", "T_{AB}", "cable", direction=180 - theta_left, anchor="B"),
            Force("T_AC", "T_{AC}", "cable", direction=theta_right, anchor="C"),
            Force("W", "W", "weight", direction=270),
        ])],
        answers=[],
        stage3=stage3,
    )
    model.post = derived
    return model


def two_rings(W_A: float, theta_A: float, theta_B: float) -> Model:
    """Rings A and B joined by a horizontal cable AB. Cable AD holds A (up-left), cable BC holds B (up-right).
    Find the weight W_B that keeps AB horizontal, and the three tensions."""
    def check(v: dict) -> list[dict]:
        x_left, x_right = v["T_AD"] * _c(theta_A), v["T_BC"] * _c(theta_B)
        y_up = v["T_AD"] * _s(theta_A) + v["T_BC"] * _s(theta_B)
        agree("whole system x", x_right, x_left)
        agree("whole system y", y_up, W_A + v["W_B"])
        return [
            {"text": "Check: take both rings together as one body. Cable AB is inside it, so it drops out:"},
            {"eq": f"\\sum F_x = -{sig(x_left)} + {sig(x_right)} = 0"},
            {"eq": f"\\sum F_y = {y_up:.1f} - {W_A:.0f} - {v['W_B']:.1f} = 0"},
        ]

    return Model(
        check=check,
        particles=[
            Particle("A", [
                Force("T_AD", "T_{AD}", "cable", direction=180 - theta_A, anchor="D"),
                Force("T_AB", "T_{AB}", "link", direction=0, target="B"),
                Force("W_A", "W_A", "weight", direction=270, magnitude=W_A),
            ], pos=(0.0, 0.0)),
            Particle("B", [
                Force("T_AB", "T_{AB}", "link", direction=180, target="A"),
                Force("T_BC", "T_{BC}", "cable", direction=theta_B, anchor="C"),
                Force("W_B", "W_B", "weight", direction=270),
            ], pos=(1.6, 0.0)),
        ],
        answers=[Answer("T_AD", "T_{AD}", "N"), Answer("T_AB", "T_{AB}", "N"),
                 Answer("T_BC", "T_{BC}", "N"), Answer("W_B", "W_B", "N")],
    )


TEMPLATES = {
    "two_cable": two_cable,
    "cable_spring": cable_spring,
    "lamp_pushed": lamp_pushed,
    "incline": incline,
    "pulley_angle": pulley_angle,
    "max_load": max_load,
    "two_rings": two_rings,
}


def build(template: str, params: dict[str, float]) -> Model:
    return TEMPLATES[template](**params)


def solve_problem(template: str, params: dict[str, float]) -> tuple[Model, dict]:
    model = build(template, params)
    if template == "max_load":
        values = dict(params)
        values.update(model.post(values))  # type: ignore[misc]
        return model, values
    values = solve_model(model)
    values.update(params)
    return model, values
