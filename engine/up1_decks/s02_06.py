"""2.06 Algebra of Vectors (OpenStax 2.3). Our own words and drawings. Book values come from
assets/up1/data/ch02.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks import vec
from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "2.06"
TITLE = "Algebra of Vectors"


def convoy() -> dict:
    """The book's Example 2.6.1: v = (4.0 i + 3.0 j + 0.1 k) km/h, i east, j north, k up. A retreat is antiparallel."""
    v = data(2)["convoy_km_h"]
    back = vec.mul(-1, v)
    ground = math.degrees(math.atan2(abs(v[1]), abs(v[0])))
    return {"v": vec.vtex(v, dp=1, unit="km/h"), "back": vec.vtex(back, dp=1), "deg": f"{ground:.0f}", "ratio": f"{abs(v[1]):.1f}/{abs(v[0]):.1f}"}


def turn() -> dict:
    """Your turn (own): A = (3.0, -2.0) m, B = (-1.0, 4.0) m. Find A + B, A - B, 2A - B, |A + B| and its unit vector."""
    a, b = (3.0, -2.0), (-1.0, 4.0)
    s, dif, comb = vec.add(a, b), vec.sub(a, b), vec.sub(vec.mul(2, a), b)
    m = vec.mag(s)
    unit = vec.mul(1 / m, s)
    assert abs(vec.mag(unit) - 1) < 1e-12
    sizes = {"A + B": vec.mag(s), "A − B": vec.mag(dif), "2A − B": vec.mag(comb)}
    big = max(sizes, key=sizes.get)
    return {"longest": f"{big}, {sf(sizes[big], 3)} m", "A": vec.vtex(a, dp=1, unit="m"), "B": vec.vtex(b, dp=1, unit="m"), "S": vec.vtex(s, dp=1, unit="m"),
            "D": vec.vtex(dif, dp=1, unit="m"), "C": vec.vtex(comb, dp=1, unit="m"), "m": sf(m, 3),
            "u": vec.vtex(unit, dp=3), "plot": [["$\\vec{A}$", *a, "blue", 1.0], ["$\\vec{B}$", *b, "blue", 1.0]]}


def spec() -> dict:
    c, y = convoy(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("drawing works for two vectors; for ten, we need numbers.",
              "how would you add 10 forces? (Add their components.)", "add x's to x's, y's to y's."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("component arithmetic is fast and exact.", "is it more accurate than drawing? (Yes.)",
               "vectors as lists of numbers."),
              [T("Add, subtract and scale vectors with components."),
               T("Solve simple vector equations; find a unit vector.")]),

        slide("k01", "concepts", "Adding with components", 4,
              ("add the x parts together, the y parts together, the z parts together.",
               "can an x part ever add to a y part? (No: they are at 90°.)", "like with like."),
              [T("For $\\vec{R} = \\vec{A} + \\vec{B}$:"), EQ("R_x = A_x + B_x, \\quad R_y = A_y + B_y"),
               T("Same for z, and for any number of vectors: $R_x = A_x + B_x + C_x + \\ldots$", "c_add"),
               T("Subtract by subtracting each component.", "c_add")], diagram="d_turn"),
        slide("k02", "concepts", "Scaling and negatives", 3,
              ("multiply every component by the number.", "what is $-\\vec{A}$ in components? (Every sign flipped.)",
               "every component, same factor."),
              [EQ("\\alpha\\vec{A} = \\alpha A_x\\hat{i} + \\alpha A_y\\hat{j} + \\alpha A_z\\hat{k}"),
               T("$-\\vec{A}$ flips the sign of every component.", "c_scale"),
               T("The zero vector has all components zero.", "c_scale")]),
        slide("k03", "concepts", "Equal vectors", 3,
              ("two vectors are equal only if every component matches.",
               "one vector equation in 3D gives how many number equations? (Three.)", "match each component."),
              [T("$\\vec{A} = \\vec{B}$ means $A_x = B_x$, $A_y = B_y$ and $A_z = B_z$.", "c_equal"),
               T("So one vector equation is really two (2D) or three (3D) equations.", "c_equal"),
               T("Use this to solve for an unknown vector.", "c_equal")]),
        slide("k04", "concepts", "The unit vector of a direction", 3,
              ("divide a vector by its own length: you keep the direction and get length 1.",
               "what is the length of $\\hat{V}$? (1.)", "vector ÷ its size."),
              [EQ("\\hat{V} = \\frac{\\vec{V}}{V}"),
               T("$\\hat{V}$ has no unit and points the same way as $\\vec{V}$.", "c_unitv")]),

        slide("e1a", "example", "Example 1: a convoy retreats", 1,
              ("the book's Example 2.6.1.", "what does retreat mean for the vector? (Opposite direction.)",
               "antiparallel = negative."),
              [T("$\\hat{i}$ east, $\\hat{j}$ north, $\\hat{k}$ up. A convoy moves with"),
               EQ(f"\\vec{{v}} = {c['v']}"),
               T("In which direction does it move if it retreats?")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"on the ground the convoy goes west and south; tan φ = {c['ratio']} gives {c['deg']}°.",
               "is it going up or down? (Down: the k part is negative.)", "flip every sign."),
              [EQ(f"\\vec{{u}} = \\alpha\\left({c['back']}\\right), \\quad \\alpha > 0"),
               T(f"Direction: {c['deg']}° south of west, going slightly downhill.")]),

        slide("y01", "example", "Your turn: component algebra", 3,
              ("all by components.", f"which result is longest? ({y['longest']}.)", "like with like."),
              [EQ(f"\\vec{{A}} = {y['A']}"), EQ(f"\\vec{{B}} = {y['B']}"),
               T("Find $\\vec{A} + \\vec{B}$, $\\vec{A} - \\vec{B}$ and $2\\vec{A} - \\vec{B}$."),
               T("Find $|\\vec{A} + \\vec{B}|$ and its unit vector.")], diagram="d_turn"),
        slide("y02", "example", "Your turn: answers", 3,
              ("check the unit vector: its length should be 1.", "how can you check $\\hat{u}$? (Square, add: 1.)",
               "component by component."),
              [EQ(f"\\vec{{A}} + \\vec{{B}} = {y['S']}, \\quad \\vec{{A}} - \\vec{{B}} = {y['D']}"),
               EQ(f"2\\vec{{A}} - \\vec{{B}} = {y['C']}", answer=True),
               EQ(f"|\\vec{{A}} + \\vec{{B}}| = {y['m']}\\;\\mathrm{{m}}, \\quad \\hat{{u}} = {y['u']}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 2.7: more worked examples.", "what is $-\\vec{A}$ in components? (Signs flipped.)",
               "like with like."),
              [T("Add or subtract component by component."), T("$\\alpha\\vec{A}$: scale every component."),
               T("Equal vectors: every component equal."), T("$\\hat{V} = \\vec{V}/V$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); Example 1 is the book's "
               "Example 2.6.1.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Apply analytical methods of vector algebra to find resultant vectors and to solve vector "
                   "equations for unknown vectors.",
                   "Interpret physical situations in terms of vector expressions."],
                  slides,
                  [claim("c_add", "Resultant components are sums of the corresponding components."),
                   claim("c_scale", "alpha A multiplies every component by alpha; -A reverses every component."),
                   claim("c_equal", "Two vectors are equal only when all their corresponding components are equal."),
                   claim("c_unitv", "The unit vector of the direction of V is V/V, which is dimensionless.")],
                  [drawing("d_turn", "vector_plot", "A and B tail to head; their sum from the first tail.",
                           vecs=y["plot"], mode="chain", resultant=["$\\vec{A}+\\vec{B}$", "red", -1.0],
                           axes=["$x$", "$y$"])])
