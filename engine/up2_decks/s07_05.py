"""7.5 Determining Field from Potential (University Physics Vol. 2, 7.5). Our own words; the point-charge and ring
results are the book's; its examples are symbolic, so the numbers in the examples and the exercise are ours, with
values in assets/up2/data/ch07.json, and every number on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "07.05"
TITLE = "Determining Field from Potential"


def uniform() -> dict:
    """Our example 1: E = Delta V / Delta s between two plates."""
    o = data(7)["own"]
    d = o["unif_d_mm"] / 1000
    return {"V": sf(o["unif_V"], 3), "dmm": sf(o["unif_d_mm"], 3), "d": sci(d, 3), "E": sci(o["unif_V"] / d, 3)}


def ring() -> dict:
    """Our example 2 with the book's result: E_z = kQz / (z^2 + R^2)^(3/2) on the axis of a ring."""
    c, o = data(7)["const"], data(7)["own"]
    q, r, z = o["ring_Q_nC"] * 1e-9, o["ring_R"], o["ring_z"]
    return {"Qn": sf(o["ring_Q_nC"], 3), "Q": sci(q, 3), "R": sf(r, 3), "z": sf(z, 3), "k": sci(c["k"], 3),
            "E": sf(c["k"] * q * z / (z ** 2 + r ** 2) ** 1.5, 3)}


def turn() -> dict:
    """Our exercise: V = a x^2, so E_x = -2 a x."""
    o = data(7)["own"]
    a, x = o["vx_a"], o["vx_x"]
    return {"a": f"{a}", "x": sf(x, 3), "E": sf(-2 * a * x, 3)}


def slope() -> dict:
    """V falling steadily with distance (shape only): the field points downhill."""
    xs = [0, 1]
    return {"curves": [["", xs, [0.9, 0.2], "red"], ["", [0.3, 0.7], [0.3, 0.3], "blue"]],
            "texts": [[0.16, 0.86, "high $V$", "red"], [0.88, 0.1, "low $V$", "red"],
                      [0.5, 0.32, "$\\vec{E}$", "blue"]],
            "arrows": [[0.66, 0.3, 0.7, 0.3, "blue"]],
            "xlabel": "$s$", "ylabel": "$V$"}


def spec() -> dict:
    un, rg, ty, sl = uniform(), ring(), turn(), slope()
    slides = [
        slide("s01", "intro", TITLE, 2, ("on a hill, the steeper the slope, the harder a ball is pushed downhill; "
              "E is the slope of V.", "which way does a ball roll? (Downhill.)", "E points downhill in V."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("going from V to E is often easier than finding E directly.", "why is V easier? (It is a number, "
               "not an arrow.)", "find V, then take the slope."),
              [T("Find the field from how fast $V$ changes."),
               T("Find the field part in one direction."),
               T("Get the field of a point charge and a ring from $V$.")]),

        slide("k01", "concepts", "Field is the slope of potential", 3,
              ("E points from high V to low V, and is bigger where V changes faster.", "where V is flat, what is "
               "E? (Zero.)", "E = − slope of V."),
              [EQ("E = -\\frac{\\Delta V}{\\Delta s}"),
               T("$\\Delta s$: a small step; $\\Delta V$: the change in $V$ over it.", "c_slope"),
               T("$\\vec{E}$ points the way $V$ falls fastest.", "c_slope")], diagram="d_slope"),
        slide("k02", "concepts", "One direction at a time", 3,
              ("take the slope along x, along y and along z separately.", "if V depends only on x, which parts of "
               "E are zero? (y and z.)", "slope in each direction."),
              [EQ("E_x = -\\frac{\\partial V}{\\partial x}, \\quad E_y = -\\frac{\\partial V}{\\partial y}, \\quad "
                  "E_z = -\\frac{\\partial V}{\\partial z}"),
               T("$\\partial V/\\partial x$: the slope of $V$ along $x$, with $y$, $z$ held fixed.", "c_grad"),
               T("Together: $\\vec{E} = -\\vec{\\nabla} V$, the slope in all directions at once.", "c_grad")]),
        slide("k03", "concepts", "Point charge and ring", 3,
              ("the slope of kq/r gives back kq/r²: a good check.", "at the ring's centre (z = 0), E? (Zero.)",
               "take the slope of V."),
              [EQ("V = \\frac{kq}{r} \\;\\Rightarrow\\; E = -\\frac{dV}{dr} = \\frac{kq}{r^2}"),
               EQ("V = \\frac{kQ}{\\sqrt{z^2 + R^2}} \\;\\Rightarrow\\; E_z = -\\frac{dV}{dz} = "
                  "\\frac{kQz}{(z^2 + R^2)^{3/2}}"),
               T("The same results as adding the fields directly.", "c_ring")]),

        slide("e1a", "example", "Example 1: between two plates", 1,
              ("our own example.", "uniform field: does the slope change? (No.)", "voltage over distance."),
              [T(f"Two plates {un['dmm']} mm apart have {un['V']} V across them."),
               T("Find the field between them.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("convert mm to m.", "which way does E point? (From the high-V plate to the low-V plate.)",
               "ΔV/Δs."),
              [EQ(f"|E| = \\frac{{|\\Delta V|}}{{\\Delta s}} = \\frac{{{un['V']}}}{{{un['d']}}}"),
               EQ(f"E = {un['E']}\\;\\mathrm{{V/m}}\\;\\text{{(high to low }}V\\text{{)}}", answer=True)]),
        slide("e2a", "example", "Example 2: a ring", 1,
              ("our numbers for the book's ring result.", "is E along the axis? (Yes: sideways parts cancel.)",
               "use the formula from the slope."),
              [T(f"A ring of radius {rg['R']} m carries {rg['Qn']} nC."),
               T(f"Find $E$ on its axis, {rg['z']} m from its centre.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("the same answer as adding the field directly in chapter 5.", "which way does E point? (Away from "
               "the ring, along the axis.)", "kQz/(z² + R²)^(3/2)."),
              [EQ(f"E_z = \\frac{{kQz}}{{(z^2 + R^2)^{{3/2}}}} = \\frac{{({rg['k']})({rg['Q']})({rg['z']})}}"
                  f"{{(({rg['z']})^2 + ({rg['R']})^2)^{{3/2}}}}"),
               EQ(f"E_z = {rg['E']}\\;\\mathrm{{V/m}}\\;\\text{{(away from the ring)}}", answer=True)]),

        slide("y01", "example", "Your turn: from V to E", 2,
              ("our own exercise.", "what is the slope of ax²? (2ax.)", "E = − slope."),
              [T(f"Along the $x$-axis, $V = {ty['a']}x^2$ (V, with $x$ in m)."),
               T(f"Find $E_x$ at $x = {ty['x']}$ m. Which way does it point?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("V rises with x here, so E points back toward smaller x.", "at x = 0, E? (Zero.)",
               "minus the slope."),
              [EQ(f"E_x = -\\frac{{dV}}{{dx}} = -2({ty['a']})x = -2({ty['a']})({ty['x']})"),
               EQ(f"E_x = {ty['E']}\\;\\mathrm{{V/m}}", answer=True),
               T("Negative: it points in the $-x$ direction.")]),

        slide("z01", "close", "Summary", 2,
              ("next: surfaces of equal potential.", "which way does E point? (Toward lower V.)",
               "E = − slope of V."),
              [T("$E = -\\Delta V/\\Delta s$: field points the way $V$ falls."),
               T("$E_x = -\\partial V/\\partial x$, and so on: $\\vec{E} = -\\vec{\\nabla} V$."),
               T("Units: V/m, the same as N/C.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the point-charge and ring results are the "
               "book's; the numbers in the examples and the exercise are ours.", "where can you read more? (The "
               "section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how to calculate the electric field in a system from the given potential.",
                   "Calculate the electric field in a given direction from a given potential.",
                   "Calculate the electric field throughout space from a given potential."],
                  slides,
                  [claim("c_slope", "The field component in a direction is minus the rate of change of potential in "
                                    "that direction; E points toward decreasing V."),
                   claim("c_grad", "In Cartesian coordinates E = -grad V, with E_x = -dV/dx and so on (partial "
                                   "derivatives)."),
                   claim("c_ring", "From V = kq/r one gets E = kq/r^2; from the ring potential, E_z = kQz / "
                                   "(z^2 + R^2)^(3/2).")],
                  [drawing("d_slope", "graph", "V falling steadily along s: the field points downhill (shape only).",
                           **sl)])
