"""Problem templates for particle equilibrium (Phase 1 deck). Each builds a Model from its parameters.

Directions are of the force acting ON the particle, in degrees counter-clockwise from +x.
Phase 3 turns these into full templates with ranges, distractors and sign-off.
"""

from __future__ import annotations

from engine.particle import Answer, Force, Model, Particle, sig, solve_model


def two_cable(W: float, theta_left: float, theta_right: float) -> Model:
    return Model(
        particles=[Particle("A", [
            Force("T_AB", "T_{AB}", "cable", direction=180 - theta_left, anchor="B"),
            Force("T_AC", "T_{AC}", "cable", direction=theta_right, anchor="C"),
            Force("W", "W", "weight", direction=270, magnitude=W),
        ])],
        answers=[Answer("T_AB", "T_{AB}", "N"), Answer("T_AC", "T_{AC}", "N")],
    )


def cable_spring(W: float, theta: float, k: float) -> Model:
    """Weight at A held by cable AB (up-left at theta) and a horizontal spring AC (to the right)."""
    return Model(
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
    return Model(
        particles=[Particle("A", [
            Force("T_AB", "T_{AB}", "cable", direction=90 + theta, ref="v", anchor="B"),
            Force("P", "P", "applied", direction=0),
            Force("W", "W", "weight", direction=270, magnitude=W),
        ], noun="lamp")],
        answers=[Answer("P", "P", "N"), Answer("T_AB", "T_{AB}", "N")],
    )


def incline(W: float, alpha: float) -> Model:
    """Crate on a smooth incline (angle alpha), held by a cable parallel to the slope."""
    return Model(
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
    return Model(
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
    return Model(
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
