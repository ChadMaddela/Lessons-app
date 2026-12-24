"""9.02 Linear Momentum (OpenStax 9.1). Our own words and drawings. Book values come from
assets/up1/data/ch09.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "9.02"
TITLE = "Linear Momentum"


def molecule() -> dict:
    """The book's air molecule: about 6 x 10^-25 kg at about 500 m/s; p = m v."""
    m = data(9)["molecule"]
    return {"m": sci(m["m"], 1), "v": g(m["v"]), "p": sci(m["m"] * m["v"], 1), "pv": m["m"] * m["v"]}


def car() -> dict:
    """The book's car: 1400 kg at 15 m/s. The book says the two momenta differ by 27 orders of magnitude;
    the ratio is about 7 x 10^25 (26 orders). Your turn: double the speed; p doubles, K = p^2/2m quadruples."""
    c = data(9)["car"]
    p = c["m"] * c["v"]
    ratio = p / (data(9)["molecule"]["m"] * data(9)["molecule"]["v"])
    K1, K2 = 0.5 * c["m"] * c["v"] ** 2, 0.5 * c["m"] * (2 * c["v"]) ** 2
    return {"m": g(c["m"]), "v": g(c["v"]), "p": g(p), "ratio": sci(ratio, 1), "orders": g(math.floor(math.log10(ratio))),
            "book": g(c["book_orders"]), "v2": g(2 * c["v"]), "p2": g(2 * p), "K1": sci(K1, 3), "K2": sci(K2, 3),
            "pf": g(2 * p / p), "kf": g(round(K2 / K1, 6))}


def spec() -> dict:
    mo, ca = molecule(), car()
    slides = [
        slide("s01", "intro", TITLE, 2, ("momentum is mass times velocity: how hard a moving thing is to stop.",
              "which is harder to stop, a rolling ball or a rolling truck at the same speed? (The truck.)",
              "mass in motion."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one new quantity for the whole chapter.", "is momentum a vector? (Yes: it has a direction.)", "p = mv."),
              [T("Explain what momentum means."), T("Calculate the momentum of a moving object.")]),

        slide("k01", "concepts", "What momentum is", 3,
              ("momentum points the same way as the velocity.", "a ball moving left: which way is its momentum? "
               "(Left.)", "mass times velocity."),
              [EQ("\\vec{p} = m\\vec{v}"),
               T("A vector, in the direction of the velocity.", "c_def"),
               T("Unit: kg·m/s.", "c_def"),
               T("In one dimension the sign gives the direction.", "c_def")], diagram="d_p"),
        slide("k02", "concepts", "Mass and speed count equally", 3,
              ("double the mass or double the speed: either doubles p.", "a slow truck and a fast bullet: can they "
               "have the same p? (Yes.)", "p grows with m and with v."),
              [T("Momentum is proportional to mass and to speed.", "c_equal"),
               T("Large momentum: hard to start, stop or turn.", "c_equal"),
               T("A supertanker needs kilometres to stop.", "c_equal")]),
        slide("k03", "concepts", "Momentum and kinetic energy", 3,
              ("both use m and v, but in different ways.", "double the speed: K grows how much? (Four times.)",
               "p is linear in v; K is squared."),
              [EQ("K = \\tfrac{1}{2}mv^2 = \\frac{p^2}{2m}"),
               T("Momentum is a vector; kinetic energy is a scalar.", "c_ke"),
               T("$p$ grows with $v$; $K$ grows with $v^2$.", "c_ke")]),

        slide("e1a", "example", "Example 1: an air molecule", 2,
              ("the book's first estimate.", "big or small momentum? (Tiny: the mass is tiny.)", "p = mv."),
              [T(f"An air molecule has a mass of about ${mo['m']}$ kg."),
               T(f"It moves at about {mo['v']} m/s. Find its momentum.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("one multiplication.", "why do molecules change direction so easily? (Tiny momentum.)", "p = mv."),
              [EQ(f"p = mv = ({mo['m']})({mo['v']})"),
               EQ(f"p = {mo['p']}\\;\\mathrm{{kg}}\\cdot\\mathrm{{m/s}}", answer=True)]),

        slide("e2a", "example", "Example 2: a car", 2,
              ("the book's second estimate.", "guess the ratio of the two momenta. (Huge.)", "p = mv, then compare."),
              [T(f"A {ca['m']} kg car moves at {ca['v']} m/s."),
               T("Find its momentum and compare it with the molecule's.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"the book says {ca['book']} orders of magnitude; the ratio is about {ca['ratio']}, which is "
               f"{ca['orders']} orders.", "which is harder to stop? (The car, by far.)", "divide the two."),
              [EQ(f"p = ({ca['m']})({ca['v']}) = {ca['p']}\\;\\mathrm{{kg}}\\cdot\\mathrm{{m/s}}", answer=True),
               EQ(f"\\frac{{p_{{\\mathrm{{car}}}}}}{{p_{{\\mathrm{{molecule}}}}}} = \\frac{{{ca['p']}}}{{{mo['p']}}}"
                  f" \\approx {ca['ratio']}", answer=True)]),

        slide("y01", "example", "Your turn: twice as fast", 2,
              ("our own follow-up to Example 2.", "which grows more, p or K? (K.)", "compare factors."),
              [T(f"The car of Example 2 speeds up to {ca['v2']} m/s."),
               T("By what factor do its momentum and its kinetic energy change?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("p is linear in v, K goes with v squared.", "what if the speed halves? (p halves, K drops to a "
               "quarter.)", "×2 and ×4."),
              [EQ(f"p = ({ca['m']})({ca['v2']}) = {ca['p2']}\\;\\mathrm{{kg}}\\cdot\\mathrm{{m/s}}"),
               EQ(f"K: {ca['K1']} \\to {ca['K2']}\\;\\mathrm{{J}}"),
               T(f"Momentum: × {ca['pf']}. Kinetic energy: × {ca['kf']}.")]),

        slide("z01", "close", "Summary", 2,
              ("next: what changes momentum.", "unit of momentum? (kg·m/s.)", "p = mv."),
              [T("$\\vec{p} = m\\vec{v}$, a vector along $\\vec{v}$."),
               T("Mass and speed count equally."), T("$K = p^2/2m$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's air "
               "molecule and car estimates; the exercise is ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain what momentum is, physically.", "Calculate the momentum of a moving object."],
                  slides,
                  [claim("c_def", "Momentum is the product of mass and velocity, p = m v, a vector along the "
                                  "velocity; SI unit kg m/s."),
                   claim("c_equal", "Momentum depends equally on mass and velocity; large momentum means motion that "
                                    "is hard to change."),
                   claim("c_ke", "Kinetic energy is (1/2) m v^2 = p^2/(2m), a scalar, while momentum is a vector.")],
                  [drawing("d_p", "collide", "A moving block: its momentum points along its velocity.",
                           rows=[["", [["$m$", 0.45, "$\\vec{v}$, $\\vec{p} = m\\vec{v}$", 1, 1.1]]]])])
