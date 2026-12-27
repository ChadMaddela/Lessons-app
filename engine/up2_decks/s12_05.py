"""12.5 Magnetic Field of a Current Loop (University Physics Vol. 2, 12.5). Our own words; the two-loop example is the
book's, the ring is ours, with values in assets/up2/data/ch12.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "12.05"
TITLE = "Magnetic Field of a Current Loop"


def _mu0() -> tuple[float, str]:
    k = data(12)["const"]["k_mu"]
    return 4 * math.pi * k, f"4\\pi\\times 10^{{{round(math.log10(k))}}}"


def _axis(I: float, R: float, y: float) -> float:
    m, _ = _mu0()
    return m * I * R ** 2 / (2 * (y ** 2 + R ** 2) ** 1.5)


def loops() -> dict:
    """The book's example: two coaxial loops with opposite currents, P between them."""
    p = data(12)["loops"]
    b1, b2 = (_axis(p["I"], R, y) for R, y in zip(p["R"], p["y"]))
    return {"I": sf(p["I"] * 1e3, 2), "Is": sci(p["I"], 2), "R1": sf(p["R"][0], 2),
            "R2": sf(p["R"][1], 2), "R1s": sf(p["R"][0], 2), "R2s": sf(p["R"][1], 2),
            "y1": sf(p["y"][0], 2), "y2": sf(p["y"][1], 2), "B1": sci(b1, 3), "B2": sci(b2, 3),
            "B": sci(b1 - b2, 3), "mu": _mu0()[1]}


def ring() -> dict:
    """Our example: one ring, at its centre and one radius along the axis."""
    o = data(12)["own"]
    b0, b1 = _axis(o["ring_I"], o["ring_R"], 0.0), _axis(o["ring_I"], o["ring_R"], o["ring_R"])
    return {"R": sf(o["ring_R"] * 100, 2), "Rs": sf(o["ring_R"], 2), "I": sf(o["ring_I"], 2), "B0": sci(b0, 2),
            "B1": sci(b1, 2),
            "B2": sci(_axis(o["ring_I"], o["ring_R"], 2 * o["ring_R"]), 2), "ratio": sf(b0 / b1, 3), "mu": _mu0()[1]}


def spec() -> dict:
    lp, rg = loops(), ring()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a loop of current makes a field like a small bar magnet.", "where is the "
              "field of a loop strongest? (Near its centre.)", "a loop is a small magnet."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one formula on the axis of a loop.", "does B get weaker along the axis? (Yes.)", "field on the axis."),
              [T("Find the field on the axis of a circular loop."),
               T("Add the fields of two loops on the same axis.")]),

        slide("k01", "concepts", "On the axis of a loop", 3,
              ("Biot-Savart around the loop: the sideways parts cancel, the parts along the axis add.", "what is y at "
               "the centre? (Zero.)", "only the axis part survives."),
              [EQ("B = \\frac{\\mu_0 I R^2}{2\\left(y^2 + R^2\\right)^{3/2}}"),
               T("$R$: loop radius; $y$: distance along the axis from the centre.", "axis"),
               T("At the centre ($y$ = 0): $B = \\mu_0 I/(2R)$. Direction by the right-hand rule: fingers along "
                 "$I$, thumb along $\\vec{B}$.", "axis")], diagram="d_ring"),
        slide("k02", "concepts", "Far from the loop", 2,
              ("far away the loop's field looks like a bar magnet's.", "which magnet does a loop act like? (A small "
               "bar magnet.)", "loop = dipole."),
              [T("Far away ($y \\gg R$) the field falls off as $1/y^3$, like a magnetic dipole.", "dip"),
               EQ("B \\approx \\frac{\\mu_0 \\mu}{2\\pi y^3}, \\qquad \\mu = I\\pi R^2"),
               T("μ: the loop's magnetic dipole moment, in A·m².", "dip")]),

        slide("e1a", "example", "Example 1: one ring", 1,
              ("our own example.", "will B at y = R be half of B at the centre? (Guess first.)", "two points."),
              [T(f"A ring of radius {rg['R']} cm carries {rg['I']} A."),
               T("Find $B$ at its centre and at one radius along the axis.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("at y = R the bracket becomes two R squared to the three halves.", "how much weaker at y = R? "
               "(About a third.)", "falls fast along the axis."),
              [EQ(f"B_0 = \\frac{{\\mu_0 I}}{{2R}} = \\frac{{({rg['mu']})({rg['I']})}}{{2({rg['Rs']})}} = "
                  f"{rg['B0']}\\;\\mathrm{{T}}", answer=True),
               EQ(f"y = R:\\; B = \\frac{{\\mu_0 I}}{{2^{{5/2}} R}} = {rg['B1']}\\;\\mathrm{{T}}", answer=True),
               T(f"$B_0/B$ = {rg['ratio']}.")]),
        slide("e2a", "example", "Example 2: two loops", 1,
              ("the book's example.", "opposite currents: add or subtract? (Subtract.)", "two loops, one point."),
              [T(f"Two loops on one axis carry {lp['I']} mA in opposite directions. Radii: {lp['R1']} m and "
                 f"{lp['R2']} m."),
               T(f"P lies on the axis, {lp['y1']} m from the first loop and {lp['y2']} m from the second. Find $B$ "
                 "at P.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("same formula for each loop; the fields point opposite ways.", "which loop wins? (The nearer, "
               "smaller one.)", "subtract the two."),
              [EQ(f"B_1 = \\frac{{({lp['mu']})({lp['Is']})({lp['R1s']}^2)}}{{2\\left({lp['y1']}^2 + {lp['R1s']}^2"
                  f"\\right)^{{3/2}}}} = {lp['B1']}\\;\\mathrm{{T}}"),
               EQ(f"B_2 = \\frac{{({lp['mu']})({lp['Is']})({lp['R2s']}^2)}}{{2\\left({lp['y2']}^2 + {lp['R2s']}^2"
                  f"\\right)^{{3/2}}}} = {lp['B2']}\\;\\mathrm{{T}}"),
               EQ(f"B = B_1 - B_2 = {lp['B']}\\;\\mathrm{{T}}", answer=True),
               T("Along the axis, the way the first (nearer, smaller) loop's field points.", "axis")]),

        slide("y01", "example", "Your turn: farther along", 2,
              ("our own exercise, using Example 1.", "will it be a quarter of B0? (Less: about a tenth.)",
               "same formula, y = 2R."),
              [T("For the ring in Example 1, find $B$ on the axis at $y = 2R$.")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("the bracket becomes five R squared to the three halves.", "and far away? (Falls as one over y "
               "cubed.)", "five to the three halves."),
              [EQ(f"B = \\frac{{\\mu_0 I}}{{2 \\cdot 5^{{3/2}} R}} = {rg['B2']}\\;\\mathrm{{T}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: Ampère's law, a shortcut for symmetric currents.", "B at the centre of a loop? (mu0 I over "
               "two R.)", "a loop is a small magnet."),
              [T("On the axis: $B = \\mu_0 I R^2/[2(y^2+R^2)^{3/2}]$; at the centre $\\mu_0 I/(2R)$."),
               T("Far away a loop acts like a magnetic dipole.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 2 is the book's (its figure caption "
               "wrongly says the field is zero); example 1 is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how the Biot-Savart law is used to determine the magnetic field due to a current in a "
                   "loop of wire at a point along a line perpendicular to the plane of the loop.",
                   "Determine the magnetic field of an arc of current."],
                  slides,
                  [claim("axis", "On the axis of a circular loop the field is mu0 I R^2/(2 (y^2+R^2)^(3/2)), along the "
                                 "axis; at the centre mu0 I/(2R)."),
                   claim("dip", "Far from the loop the axial field falls off as 1/y^3, like a magnetic dipole of "
                                "moment I pi R^2.")],
                  [drawing("d_ring", "m_source", "A circular loop of radius R carrying I, and the field B on its axis "
                                                 "a distance y from the centre.", mode="ring",
                           labels=["$I$", "$R$", "$y$", "$\\vec{B}$"])])
