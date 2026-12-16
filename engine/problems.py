"""Problem solvers. Code computes every number shown to students; nothing is typed by hand.

Phase 1 holds only the two-cable particle problem used in the sample deck.
Phase 3 replaces this with the full template engine.
"""

from __future__ import annotations

import sympy as sp

TOLERANCE_N = 1e-6


def solve_two_cable(W: float, theta_left_deg: float, theta_right_deg: float) -> dict[str, float]:
    """A weight W hangs from ring A held by cable AB (up-left) and cable AC (up-right).

    Angles are measured above the horizontal. Returns tensions and the equilibrium residuals.
    """
    t_ab, t_ac = sp.symbols("T_AB T_AC", positive=True)
    a = sp.rad(sp.nsimplify(theta_left_deg))
    b = sp.rad(sp.nsimplify(theta_right_deg))
    sum_fx = -t_ab * sp.cos(a) + t_ac * sp.cos(b)
    sum_fy = t_ab * sp.sin(a) + t_ac * sp.sin(b) - sp.nsimplify(W)
    sol = sp.solve([sum_fx, sum_fy], [t_ab, t_ac], dict=True)
    if len(sol) != 1:
        raise ValueError("two-cable problem has no unique solution for these parameters")
    values = {"T_AB": float(sol[0][t_ab]), "T_AC": float(sol[0][t_ac])}

    # Independent check: substitute the numbers back into both equilibrium equations.
    res_x = float(sum_fx.subs({t_ab: values["T_AB"], t_ac: values["T_AC"]}))
    res_y = float(sum_fy.subs({t_ab: values["T_AB"], t_ac: values["T_AC"]}))
    if abs(res_x) > TOLERANCE_N or abs(res_y) > TOLERANCE_N:
        raise ArithmeticError("two-cable solution fails the equilibrium check")

    a_f, b_f = float(a), float(b)
    values.update(
        W=W,
        theta_left=theta_left_deg,
        theta_right=theta_right_deg,
        cos_left=float(sp.cos(a_f)),
        sin_left=float(sp.sin(a_f)),
        cos_right=float(sp.cos(b_f)),
        sin_right=float(sp.sin(b_f)),
        T_AB_x=values["T_AB"] * float(sp.cos(a_f)),
        T_AB_y=values["T_AB"] * float(sp.sin(a_f)),
        T_AC_x=values["T_AC"] * float(sp.cos(b_f)),
        T_AC_y=values["T_AC"] * float(sp.sin(b_f)),
        residual_x=res_x,
        residual_y=res_y,
    )
    return values


SOLVERS = {"two_cable": solve_two_cable}


def solve(template: str, params: dict[str, float]) -> dict[str, float]:
    if template not in SOLVERS:
        raise KeyError(f"no solver for template {template!r}")
    return SOLVERS[template](**params)
