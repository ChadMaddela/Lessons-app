"""2.08 Products of Vectors, part 1: the scalar product (OpenStax 2.4). Our own words and drawings. Book values come
from assets/up1/data/ch02.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks import vec
from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "2.08"
TITLE = "Products of Vectors (Part 1)"


def af() -> dict:
    """The book's Example 2.8.1: A = 10.0 at 35 deg and F = 20.0 at 110 deg; the angle between them is 75 deg."""
    v = data(2)["abc"]
    phi = v["F"][1] - v["A"][1]
    p = v["A"][0] * v["F"][0] * math.cos(math.radians(phi))
    alt = vec.dot(vec.polar(*v["A"]), vec.polar(*v["F"]))
    assert abs(p - alt) < 1e-9
    return {"A": f"{v['A'][0]:.1f}", "F": f"{v['F'][0]:.1f}", "phi": phi, "p": f"{p:.2f}", "tA": v["A"][1], "tF": v["F"][1]}


def dogs() -> dict:
    """The book's Examples 2.8.2-2.8.3 and Exercises 2.13-2.14: three dogs' forces (N) and a displacement (cm)."""
    f = data(2)["dogs_N"]
    d = data(2)["dogs_D_cm"]
    f1, f2, f3 = f["F1"], f["F2"], f["F3"]
    w3, w1 = vec.dot(f3, d), vec.dot(f1, d)
    return {"F1": vec.vtex(f1, dp=1, unit="N"), "F2": vec.vtex(f2, dp=1, unit="N"), "F3": vec.vtex(f3, dp=1, unit="N"),
            "D": vec.vtex(d, dp=1, unit="cm"), "m1": f"{vec.mag(f1):.1f}", "m2": f"{vec.mag(f2):.1f}",
            "m3": f"{vec.mag(f3):.1f}", "d12": f"{vec.dot(f1, f2):.1f}", "a12": f"{vec.between(f1, f2):.1f}",
            "d13": f"{vec.dot(f1, f3):.1f}", "a13": f"{vec.between(f1, f3):.1f}",
            "w3": f"{w3:.2f}", "w3J": sf(w3 / 100, 2), "w1": f"{w1:.2f}", "w1J": sf(w1 / 100, 3)}


def spec() -> dict:
    a, g = af(), dogs()
    slides = [
        slide("s01", "intro", TITLE, 2, ("pushing a cart straight ahead does more good than pushing it from the side.",
              "how much of your push helps? (Only the part along the motion.)", "how much two vectors line up."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("one product gives a number; the other (next section) gives a vector.",
               "where might \"how much they line up\" matter? (Work done by a force.)", "dot product = a number."),
              [T("Tell the scalar product from the vector product."), T("Calculate a scalar product."),
               T("Find the angle between two vectors."), T("Use the scalar product for work.")]),

        slide("k01", "concepts", "The scalar (dot) product", 4,
              ("multiply the sizes, then by the cosine of the angle between them.",
               "what if they are at 90°? (Zero.)", "sizes × cos(angle)."),
              [EQ("\\vec{A} \\cdot \\vec{B} = AB\\cos\\varphi"),
               T("The result is a scalar: a number, not a vector.", "c_dot"),
               T("Positive below 90°, zero at 90°, negative above 90°.", "c_dot")], diagram="d_proj"),
        slide("k02", "concepts", "What it means", 3,
              ("A cos φ is the shadow of $\\vec{A}$ on the line of $\\vec{B}$.",
               "what is $\\vec{A} \\cdot \\vec{A}$? ($A^2$.)", "shadow × length."),
              [T("$\\vec{A} \\cdot \\vec{B}$ = (length of $\\vec{B}$) × (shadow of $\\vec{A}$ on $\\vec{B}$).", "c_proj"),
               T("$\\vec{A} \\cdot \\vec{A} = A^2$.", "c_proj"),
               T("Order does not matter: $\\vec{A} \\cdot \\vec{B} = \\vec{B} \\cdot \\vec{A}$.", "c_proj")],
              diagram="d_proj"),
        slide("k03", "concepts", "With components", 4,
              ("unit vectors at 90° give zero; the same unit vector gives 1.",
               "what is $\\hat{i} \\cdot \\hat{j}$? (0.)", "multiply matching parts, add."),
              [T("$\\hat{i}\\cdot\\hat{i} = \\hat{j}\\cdot\\hat{j} = \\hat{k}\\cdot\\hat{k} = 1$; "
                 "$\\hat{i}\\cdot\\hat{j} = \\hat{j}\\cdot\\hat{k} = \\hat{k}\\cdot\\hat{i} = 0$.", "c_comp"),
               EQ("\\vec{A} \\cdot \\vec{B} = A_xB_x + A_yB_y + A_zB_z"),
               EQ("\\cos\\varphi = \\frac{\\vec{A} \\cdot \\vec{B}}{AB}")]),
        slide("k04", "concepts", "Work: a use of the dot product", 2,
              ("work is force dotted with displacement.",
               "pushing sideways on a rolling cart: any work? (No: 90°.)", "only the part along the motion works."),
              [EQ("W = \\vec{F} \\cdot \\vec{D}"),
               T("Only the part of the force along the motion does work.", "c_work"),
               T("1 N·m = 1 J (joule).", "c_work")]),

        slide("e1a", "example", "Example 1: a dot product", 1,
              ("the book's Example 2.8.1.", "what is the angle between them? (The difference of their angles.)",
               "sizes × cos(angle)."),
              [T(f"$\\vec{{A}}$: {a['A']} units at {a['tA']}°; $\\vec{{F}}$: {a['F']} units at {a['tF']}° (both from +x)."),
               T("Find $\\vec{A} \\cdot \\vec{F}$.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("the angle between is the difference of their directions.", "is the answer positive? "
               "(Yes: angle below 90°.)", "subtract angles, then cos."),
              [EQ(f"\\varphi = {a['tF']}^\\circ - {a['tA']}^\\circ = {a['phi']}^\\circ"),
               EQ(f"\\vec{{A}} \\cdot \\vec{{F}} = ({a['A']})({a['F']})\\cos {a['phi']}^\\circ = {a['p']}", answer=True)]),
        slide("e2a", "example", "Example 2: three dogs", 1,
              ("the book's Examples 2.8.2-2.8.3.", "which method gives the angle? (The cos formula.)",
               "components, then cos φ."),
              [EQ(f"\\vec{{F}}_1 = {g['F1']}"), EQ(f"\\vec{{F}}_2 = {g['F2']}"), EQ(f"\\vec{{F}}_3 = {g['F3']}"),
               T("Find the angle between $\\vec{F}_1$ and $\\vec{F}_2$, and the work by $\\vec{F}_3$ over"),
               EQ(f"\\vec{{D}} = {g['D']}")]),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"magnitudes: {g['m1']} N and {g['m2']} N. Work: N·cm ÷ 100 gives J.",
               "why is the work negative? (The force points mostly against the motion.)", "dot, then divide."),
              [EQ(f"\\vec{{F}}_1 \\cdot \\vec{{F}}_2 = {g['d12']}\\;\\mathrm{{N^2}}, \\quad "
                  f"\\varphi = {g['a12']}^\\circ", answer=True),
               EQ(f"W_3 = \\vec{{F}}_3 \\cdot \\vec{{D}} = {g['w3']}\\;\\mathrm{{N}}\\cdot\\mathrm{{cm}} \\approx "
                  f"{g['w3J']}\\;\\mathrm{{J}}", answer=True)]),

        slide("y01", "example", "Your turn: more dot products", 3,
              ("the book's Exercises 2.13 and 2.14, same dogs.", "sign of the work by dog 1? (Try it.)",
               "multiply matching parts, add."),
              [T("Using the same forces and displacement:"),
               T("(a) Find the angle between $\\vec{F}_1$ and $\\vec{F}_3$."),
               T("(b) Find the work done by $\\vec{F}_1$.")]),
        slide("y02", "example", "Your turn: answers", 2,
              (f"$F_3$ = {g['m3']} N.", "is (b) positive? (Yes: $\\vec{F}_1$ points partly along the motion.)",
               "components do the work."),
              [EQ(f"\\vec{{F}}_1 \\cdot \\vec{{F}}_3 = {g['d13']}\\;\\mathrm{{N^2}}, \\quad \\varphi = {g['a13']}^\\circ",
                  answer=True),
               EQ(f"W_1 = {g['w1']}\\;\\mathrm{{N}}\\cdot\\mathrm{{cm}} = {g['w1J']}\\;\\mathrm{{J}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 2.9: the vector product.", "dot product of perpendicular vectors? (Zero.)",
               "how much they line up."),
              [T("$\\vec{A} \\cdot \\vec{B} = AB\\cos\\varphi$: a scalar."),
               T("$\\vec{A} \\cdot \\vec{B} = A_xB_x + A_yB_y + A_zB_z$."),
               T("$\\cos\\varphi = \\vec{A} \\cdot \\vec{B}/(AB)$."), T("Work: $W = \\vec{F} \\cdot \\vec{D}$.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 2.8.1-2.8.3 and Exercises 2.13-2.14.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the difference between the scalar product and the vector product.",
                   "Determine the scalar product of two vectors.", "Find the angle between two vectors.",
                   "Describe how the scalar product is used in physics (work)."],
                  slides,
                  [claim("c_dot", "The scalar product A . B = AB cos(phi) is a scalar; positive below 90 degrees, "
                                  "zero at 90, negative above."),
                   claim("c_proj", "A . B equals B times the projection of A on B; A . A = A^2; the product is "
                                   "commutative."),
                   claim("c_comp", "A . B = AxBx + AyBy + AzBz, from i.i = 1 and i.j = 0; cos(phi) = A . B/(AB)."),
                   claim("c_work", "The work of a force is the scalar product of force and displacement.")],
                  [drawing("d_proj", "projection", "The shadow of A on the line of B is A cos(phi).")])
