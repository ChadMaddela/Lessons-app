"""2.09 Products of Vectors, part 2: the vector product (OpenStax 2.4). Our own words and drawings. Book values come
from assets/up1/data/ch02.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks import vec
from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "2.09"
TITLE = "Products of Vectors (Part 2)"


def wrench() -> dict:
    """The book's Example 2.9.1: F = 20.00 N on a 0.25 m wrench; (a) 40 deg counterclockwise from R, (b) 45 deg
    clockwise. The book prints 3.53 N m for (b); 0.25 x 20.00 x sin 45 deg = 3.54 N m."""
    w = data(2)["wrench"]
    f, r = w["F_N"], w["R_m"]
    ta = r * f * math.sin(math.radians(w["phi_a_deg"]))
    tb = r * f * math.sin(math.radians(w["phi_b_deg"]))
    za = vec.cross((r, 0, 0), (*vec.polar(f, w["phi_a_deg"]), 0))[2]
    zb = vec.cross((r, 0, 0), (*vec.polar(f, -w["phi_b_deg"]), 0))[2]
    assert abs(za - ta) < 1e-9 and abs(zb + tb) < 1e-9
    return {"F": f"{f:.2f}", "R": f"{r:.2f}", "pa": w["phi_a_deg"], "pb": w["phi_b_deg"], "ta": sf(ta, 3),
            "tb": sf(tb, 3), "max": sf(r * f, 3)}


def particle() -> dict:
    """The book's Example 2.9.2: F = zeta u x B for two magnetic fields; check F is perpendicular to B."""
    p = data(2)["particle"]
    fa, fb = vec.cross(p["u"], p["B_a"]), vec.cross(p["u"], p["B_b"])
    assert abs(vec.dot(fa, p["B_a"])) < 1e-9 and abs(vec.dot(fb, p["B_b"])) < 1e-9
    return {"u": vec.vtex(p["u"], dp=1), "Ba": vec.vtex(p["B_a"], dp=1), "Bb": vec.vtex(p["B_b"], dp=1),
            "Fa": vec.vtex(fa, dp=1), "Fb": vec.vtex(fb, dp=1), "ma": f"{vec.mag(fa):.1f}", "mb": f"{vec.mag(fb):.1f}"}


def turn() -> dict:
    """Your turn, the book's Exercise 2.16: A = -i + j, B = 3i - j. A x B, its magnitude, the angle between A and B."""
    a, b = (-1.0, 1.0, 0.0), (3.0, -1.0, 0.0)
    c = vec.cross(a, b)
    phi = vec.between(a, b)
    assert abs(vec.mag(c) - vec.mag(a) * vec.mag(b) * math.sin(math.radians(phi))) < 1e-9
    return {"C": vec.vtex(c, dp=0), "m": f"{vec.mag(c):.0f}", "phi": f"{phi:.1f}"}


def spec() -> dict:
    w, pt, y = wrench(), particle(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("turning a nut with a wrench: the push is sideways, but the nut turns about "
              "an axis.", "which way does that axis point? (Along the bolt.)", "a product that gives a new direction."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the vector product is used for torque and magnetic force.", "where have you used a wrench? (Turning a nut: torque.)",
               "cross product = a vector."),
              [T("Calculate the vector (cross) product of two vectors."),
               T("Find its direction with the right-hand rule.")]),

        slide("k01", "concepts", "The vector (cross) product", 4,
              ("the result is a vector at right angles to both.",
               "what if the two vectors are parallel? (Zero.)", "sizes × sin(angle), perpendicular."),
              [EQ("|\\vec{A} \\times \\vec{B}| = AB\\sin\\varphi"),
               T("The result is perpendicular to both vectors.", "c_cross"),
               T("It is largest at 90° and zero for parallel vectors.", "c_cross")], diagram="d_cross"),
        slide("k02", "concepts", "The right-hand rule", 4,
              ("point your fingers along A, curl them toward B: your thumb gives A × B.",
               "what happens if you swap the order? (The thumb flips.)", "order matters."),
              [T("Right-hand fingers along the first vector.", "c_rhr"),
               T("Curl them toward the second vector.", "c_rhr"),
               T("Thumb gives the direction.", "c_rhr"),
               EQ("\\vec{A} \\times \\vec{B} = -\\vec{B} \\times \\vec{A}")], diagram="d_cross"),
        slide("k03", "concepts", "Unit vectors", 3,
              ("go round the circle i → j → k → i: forward gives +, backward gives −.",
               "what is $\\hat{j} \\times \\hat{i}$? ($-\\hat{k}$.)", "i, j, k in a circle."),
              [T("$\\hat{i}\\times\\hat{i} = \\hat{j}\\times\\hat{j} = \\hat{k}\\times\\hat{k} = 0$.", "c_units"),
               T("$\\hat{i}\\times\\hat{j} = \\hat{k}$, $\\hat{j}\\times\\hat{k} = \\hat{i}$, "
                 "$\\hat{k}\\times\\hat{i} = \\hat{j}$.", "c_units"),
               T("Reverse the order and the sign flips.", "c_units")], diagram="d_axes"),
        slide("k04", "concepts", "With components", 3,
              ("each component uses the other two axes.", "which components give $C_z$? (x and y only.)",
               "pattern: y z, z x, x y."),
              [T("For $\\vec{C} = \\vec{A} \\times \\vec{B}$:"), EQ("C_x = A_yB_z - A_zB_y"), EQ("C_y = A_zB_x - A_xB_z"), EQ("C_z = A_xB_y - A_yB_x")]),

        slide("e1a", "example", "Example 1: torque on a nut", 1,
              ("the book's Example 2.9.1. Torque is $\\vec{\\tau} = \\vec{R} \\times \\vec{F}$.",
               "which angle gives the most torque? (90°.)", "R F sin φ."),
              [T(f"A force of {w['F']} N acts on a wrench at {w['R']} m from the nut."),
               T(f"(a) At {w['pa']}° counterclockwise from $\\vec{{R}}$. (b) At {w['pb']}° clockwise from $\\vec{{R}}$."),
               T("Find the torque in each case, and the largest possible torque.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("out of the page means the nut turns counterclockwise. The book prints 3.53 N·m for (b), a "
               "misprint: the product is 3.536.", "what does the direction of the torque mean? (Which way it turns.)",
               "R F sin φ, then right-hand rule."),
              [EQ(f"(a)\\;\\tau = ({w['R']})({w['F']})\\sin {w['pa']}^\\circ = {w['ta']}\\;\\mathrm{{N}}\\cdot\\mathrm{{m}}, "
                  "\\text{ out of the page}", answer=True),
               EQ(f"(b)\\;\\tau = {w['tb']}\\;\\mathrm{{N}}\\cdot\\mathrm{{m}}, \\text{{ into the page}}", answer=True),
               T(f"Largest at 90°: {w['max']} N·m.")]),
        slide("e2a", "example", "Example 2: magnetic force", 1,
              ("the book's Example 2.9.2: $\\vec{F} = \\zeta\\,\\vec{u} \\times \\vec{B}$, ζ a positive constant.",
               "which way must F point compared with B? (At 90°.)", "use the component formulas."),
              [EQ("\\vec{F} = \\zeta\\,\\vec{u} \\times \\vec{B}, \\quad \\zeta > 0"),
               EQ(f"\\vec{{u}} = {pt['u']}"),
               T(f"(a) $\\vec{{B}} = {pt['Ba']}$. (b) $\\vec{{B}} = {pt['Bb']}$."),
               T("Find $\\vec{F}/\\zeta$ in each case.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("check: $\\vec{F} \\cdot \\vec{B} = 0$ in both cases, so F is at 90° to B.",
               "how could you check your answer? (Dot it with B.)", "component pattern."),
              [EQ(f"(a)\\;\\vec{{F}} = \\zeta\\left({pt['Fa']}\\right), \\; F = {pt['ma']}\\zeta", answer=True),
               EQ(f"(b)\\;\\vec{{F}} = \\zeta\\left({pt['Fb']}\\right), \\; F = {pt['mb']}\\zeta", answer=True)]),

        slide("y01", "example", "Your turn: a cross product", 3,
              ("the book's Exercise 2.16.", "which component will be non-zero? (Only z.)", "pattern, then sin."),
              [EQ("\\vec{A} = -\\hat{i} + \\hat{j}, \\quad \\vec{B} = 3\\hat{i} - \\hat{j}"),
               T("Find $\\vec{A} \\times \\vec{B}$, its magnitude, and the angle between $\\vec{A}$ and $\\vec{B}$.")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("both vectors lie in the xy plane, so the product points along z.",
               "check: does $AB\\sin\\varphi$ give the same size? (Yes.)", "in the plane → along z."),
              [EQ(f"\\vec{{A}} \\times \\vec{{B}} = {y['C']}, \\quad |\\vec{{A}} \\times \\vec{{B}}| = {y['m']}",
                  answer=True),
               EQ(f"\\varphi = {y['phi']}^\\circ", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, chapter 3: motion along a straight line.", "dot or cross gives a vector? (Cross.)",
               "perpendicular product."),
              [T("$|\\vec{A} \\times \\vec{B}| = AB\\sin\\varphi$, perpendicular to both."),
               T("Right-hand rule; $\\vec{A} \\times \\vec{B} = -\\vec{B} \\times \\vec{A}$."),
               T("$\\hat{i}\\times\\hat{j} = \\hat{k}$ and round the circle."), T("Torque: $\\vec{\\tau} = \\vec{R} \\times \\vec{F}$.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 2.9.1-2.9.2 and Exercise 2.16.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Determine the vector product of two vectors.",
                   "Describe how the vector product is used in physics."],
                  slides,
                  [claim("c_cross", "|A x B| = AB sin(phi); A x B is perpendicular to the plane of A and B and "
                                    "vanishes for parallel vectors."),
                   claim("c_rhr", "The direction follows the right-hand (corkscrew) rule; A x B = -B x A."),
                   claim("c_units", "i x j = k, j x k = i, k x i = j; reversing the order changes the sign; i x i = "
                                    "0.")],
                  [drawing("d_cross", "cross", "A and B in a plane; A x B is perpendicular to both."),
                   drawing("d_axes", "axes3d", "Right-handed axes with unit vectors i, j, k.")])
