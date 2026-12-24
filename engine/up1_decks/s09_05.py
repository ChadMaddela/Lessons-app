"""9.05 Conservation of Linear Momentum, part 1 (OpenStax 9.3). Our own words and drawings. The section has no
worked examples; the skaters exercise uses values marked assumed in assets/up1/data/ch09.json. Every number on a
slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "9.05"
TITLE = "Conservation of Linear Momentum (Part 1)"
PU = "\\;\\mathrm{kg}\\cdot\\mathrm{m/s}"


def skaters() -> dict:
    """Our own exercise: two skaters at rest push apart. Total momentum stays zero, m1 v1 + m2 v2 = 0."""
    s = data(9)["skaters_assumed"]
    v1 = -s["m2"] * s["v2"] / s["m1"]
    return {"m1": g(s["m1"]), "m2": g(s["m2"]), "v2": sf(s["v2"], 2), "p2": g(s["m2"] * s["v2"]), "v1": sf(v1, 2),
            "v1a": sf(abs(v1), 2)}


def spec() -> dict:
    sk = skaters()
    slides = [
        slide("s01", "intro", TITLE, 2, ("in a closed system the total momentum never changes.", "two skaters push "
              "apart from rest: what is their total momentum after? (Still zero.)", "total p stays fixed."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the law, and when it applies.", "is a falling ball a closed system? (Not on its own.)",
               "closed system: p conserved."),
              [T("Explain conservation of momentum."), T("Tell whether a system is closed."),
               T("Write the law as an equation and use it.")]),

        slide("k01", "concepts", "Newton's third law in a collision", 3,
              ("in a collision each object pushes the other equally and oppositely, for the same time.", "do they get "
               "equal and opposite impulses? (Yes.)", "equal and opposite."),
              [T("$\\vec{F}_{21}$: force on 1 from 2; $\\vec{F}_{12}$: force on 2 from 1.", "c_third"),
               EQ("\\vec{F}_{21} = -\\vec{F}_{12}, \\quad \\frac{d\\vec{p}_1}{dt} = \\vec{F}_{21}"),
               EQ("\\frac{d\\vec{p}_1}{dt} = -\\frac{d\\vec{p}_2}{dt}"),
               T("What one object gains, the other loses.", "c_third")], diagram="d_carts"),
        slide("k02", "concepts", "The total stays the same", 3,
              ("add the two rates: the total does not change.", "three objects or a million: does it still hold? "
               "(Yes.)", "sum of p is constant."),
              [EQ("\\frac{d}{dt}(\\vec{p}_1 + \\vec{p}_2) = 0 \\;\\Rightarrow\\; \\vec{p}_1 + \\vec{p}_2 = "
                  "\\mathrm{constant}"),
               EQ("\\sum_j \\vec{p}_j = \\vec{p}_{\\mathrm{tot}} = \\mathrm{constant}"),
               T("Holds for any number of objects in a closed system.", "c_law")]),
        slide("k03", "concepts", "A closed system", 3,
              ("two conditions; check both before you use the law.", "a car braking on a road: closed? (No: friction "
               "from the road.)", "fixed mass, no outside force."),
              [T("1. The mass of the system stays the same.", "c_closed"),
               T("2. No net external force acts on it.", "c_closed"),
               T("Choose the system to make this true, e.g. both colliding cars.", "c_closed")]),
        slide("k04", "concepts", "Which systems are closed?", 3,
              ("practice picking the system.", "a ball falling alone? (No: gravity is external.) Ball plus Earth? "
               "(Yes.)", "include whatever pushes."),
              [T("Two carts colliding on a level, smooth track: closed.", "c_closed"),
               T("A ball falling on its own: not closed (Earth's pull).", "c_closed"),
               T("The ball and Earth together: closed.", "c_closed")]),

        slide("y01", "example", "Your turn: skaters push apart", 2,
              ("the values are our own.", "which way does the heavier skater go? (Opposite, slower.)",
               "total p before = total p after."),
              [T(f"Two skaters, {sk['m1']} kg and {sk['m2']} kg, stand at rest on smooth ice and push apart."),
               T(f"The {sk['m2']} kg skater moves off at {sk['v2']} m/s to the right."),
               T(f"Find the velocity of the {sk['m1']} kg skater.")]),
        slide("y02", "example", "Your turn: answer", 3,
              ("the ice pushes up and gravity pulls down, but they cancel: no net external force sideways.", "is the "
               "total momentum zero after? (Yes.)", "0 = m₁v₁ + m₂v₂."),
              [T("Right is positive."),
               EQ(f"0 = m_1 v_1 + m_2 v_2 = ({sk['m1']})v_1 + ({sk['m2']})({sk['v2']})"),
               EQ(f"v_1 = -\\frac{{{sk['p2']}}}{{{sk['m1']}}} = {sk['v1']}\\;\\mathrm{{m/s}}", answer=True),
               T(f"{sk['v1a']} m/s to the left.")]),

        slide("z01", "close", "Summary", 2,
              ("next: solving collision problems.", "two conditions for a closed system? (Fixed mass, no net "
               "external force.)", "closed: p conserved."),
              [T("Third law: equal and opposite impulses."), T("Closed system: $\\sum \\vec{p}$ is constant."),
               T("Closed = fixed mass + no net external force.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the section has no worked "
               "examples; the skaters exercise is ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the meaning of “conservation of momentum”.",
                   "Correctly identify if a system is, or is not, closed.",
                   "Define a system whose momentum is conserved.",
                   "Mathematically express conservation of momentum for a given system.",
                   "Calculate an unknown quantity using conservation of momentum."],
                  slides,
                  [claim("c_third", "By Newton's third law the forces two objects exert on each other are equal and "
                                    "opposite, so dp1/dt = -dp2/dt."),
                   claim("c_law", "For a closed system the total momentum is constant, sum p_j = constant, for any "
                                  "number of objects."),
                   claim("c_closed", "A closed system has constant mass and no net external force.")],
                  [drawing("d_carts", "collide", "Two carts before and after a collision: the total momentum is the "
                           "same.",
                           rows=[["before", [["$m_1$", 0.2, "$\\vec{v}_1$", 1.4, 0.9], ["$m_2$", 0.7, "$\\vec{v}_2$", 0.6, 0.75]]],
                                 ["after", [["$m_1$", 0.4, "$\\vec{v}_1'$", 0.7, 0.9], ["$m_2$", 0.8, "$\\vec{v}_2'$", 1.4, 0.75]]]])])
