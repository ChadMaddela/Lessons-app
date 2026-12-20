"""2.07 Algebra of Vectors, worked examples (OpenStax 2.3). Our own words and drawings. Book values come from
assets/up1/data/ch02.json; every number on a slide is computed below."""

from __future__ import annotations

import math
from fractions import Fraction

from engine.up1_decks import vec
from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "2.07"
TITLE = "Algebra of Vectors Examples"


def resultant() -> dict:
    """The book's Example 2.7.1: A = 10.0 cm at 35 deg, B = 7.0 cm at -110 deg, C = 8.0 cm at 30 deg; R = A + B + C."""
    v = data(2)["abc"]
    a, b, cc = vec.polar(*v["A"]), vec.polar(*v["B"]), vec.polar(*v["C"])
    r = vec.add(a, b, cc)
    return {"A": v["A"], "B": v["B"], "C": v["C"], "a": vec.vtex(a, dp=2), "b": vec.vtex(b, dp=2),
            "c": vec.vtex(cc, dp=2), "r": vec.vtex(r, dp=2, unit="cm"), "R": sf(vec.mag(r), 3),
            "t": f"{vec.angle(r):.1f}",
            "plot": [["$\\vec{A}$", *a, "blue", 1.0], ["$\\vec{B}$", *b, "blue", -1.0], ["$\\vec{C}$", *cc, "blue", -1.0]]}


def tug() -> dict:
    """The book's Example 2.7.2: three dogs pull a toy; the fourth (Dug) must cancel their resultant."""
    t = data(2)["tug_N"]
    parts = {k: vec.polar(m[0], m[1]) for k, m in t.items()}
    r = vec.add(*parts.values())
    dug = vec.mul(-1, r)
    south_of_west = math.degrees(math.atan2(abs(dug[1]), abs(dug[0])))
    assert dug[0] < 0 and dug[1] < 0
    return {"t": t, "r": vec.vtex(r, dp=1, unit="N"), "D": sf(vec.mag(dug), 3), "deg": f"{south_of_west:.1f}",
            "dug": vec.vtex(dug, dp=1, unit="N")}


def skier() -> dict:
    """The book's Example 2.7.4: 5.0 km north, 3.0 km west, 4.0 km southwest. Displacement, and the way back."""
    legs = [vec.polar(m, deg) for m, deg in data(2)["skier_km"]]
    dv = vec.add(*legs)
    back = vec.mul(-1, dv)
    deg = math.degrees(math.atan2(abs(back[1]), abs(back[0])))
    return {"legs": data(2)["skier_km"], "D": vec.vtex(dv, digits=2, unit="km"), "B": sf(vec.mag(back), 2),
            "deg": f"{deg:.0f}"}


def solve() -> dict:
    """Your turn, the book's Example 2.7.3: 2A - 6B + 3C = 2j with A = i - 2k, B = -j + k/2. Exact fractions."""
    a = (Fraction(1), Fraction(0), Fraction(-2))
    b = (Fraction(0), Fraction(-1), Fraction(1, 2))
    rhs = (Fraction(0), Fraction(2), Fraction(0))
    c = tuple((r - 2 * x + 6 * y) / 3 for r, x, y in zip(rhs, a, b))
    assert all(2 * x - 6 * y + 3 * z == r for x, y, z, r in zip(a, b, c, rhs))
    m2 = sum(x * x for x in c)

    def frac(q: Fraction) -> str:
        sign = "-" if q < 0 else ""
        q = abs(q)
        return f"{sign}{q.numerator}" if q.denominator == 1 else f"{sign}\\tfrac{{{q.numerator}}}{{{q.denominator}}}"
    terms = [f"{frac(q)}{u}" for q, u in zip(c, vec.UNITS)]
    ctex = terms[0] + "".join(f" {'-' if t.startswith('-') else '+'} {t.lstrip('-')}" for t in terms[1:])
    return {"C": ctex, "m2": f"\\sqrt{{{m2.numerator}/{m2.denominator}}}", "m": sf(math.sqrt(float(m2)), 3)}


def spec() -> dict:
    r, t, sk, so = resultant(), tug(), skier(), solve()
    tt = t["t"]
    names = list(tt)
    slides = [
        slide("s01", "intro", TITLE, 2, ("four dogs pull on one toy and it does not move: what does that say about "
              "their forces?", "what must the forces add up to? (Zero.)", "components make it routine."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("three worked problems and one to try.", "what is the first step every time? (Components.)",
               "components, add, recombine."),
              [T("Find a resultant from components."), T("Find the force that balances others."),
               T("Solve a vector equation for an unknown vector.")]),

        slide("k01", "concepts", "The method", 4,
              ("the same three steps in every problem.", "which step needs care with angles? (Step 1.)",
               "split, add, rebuild."),
              [T("1. Split each vector: $A_x = A\\cos\\theta$, $A_y = A\\sin\\theta$ (θ from +x).", "c_method"),
               T("2. Add all x parts and all y parts.", "c_method"),
               T("3. Rebuild: Pythagoras for $R$, $\\tan\\theta_R = R_y/R_x$, check the quadrant.",
                 "c_method")]),

        slide("e1a", "example", "Example 1: three vectors", 1,
              ("the book's Example 2.7.1; we drew these in section 2.3.", "guess the direction of the sum.",
               "split, add, rebuild."),
              [T(f"$\\vec{{A}}$: {r['A'][0]} cm at {r['A'][1]}°."), T(f"$\\vec{{B}}$: {r['B'][0]} cm at {r['B'][1]}°."),
               T(f"$\\vec{{C}}$: {r['C'][0]} cm at {r['C'][1]}°."),
               T("Find $\\vec{R} = \\vec{A} + \\vec{B} + \\vec{C}$.")], diagram="d_abc"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("each row is one vector split into x and y.", "which vector pulls the sum down? ($\\vec{B}$.)",
               "add the columns."),
              [T("Components in cm:"), EQ(f"\\vec{{A}} = {r['a']}"), EQ(f"\\vec{{B}} = {r['b']}"), EQ(f"\\vec{{C}} = {r['c']}"),
               EQ(f"\\vec{{R}} = {r['r']}", answer=True),
               T(f"$R = {r['R']}$ cm at $\\theta_R = {r['t']}°$.")], diagram="d_abc"),
        slide("e2a", "example", "Example 2: tug of war", 1,
              ("the book's Example 2.7.2. Turn each compass direction into an angle from +x (east).",
               "what is 60° east of north from +x? (30°.)", "balance = cancel the resultant."),
              [T(f"{names[0]}: {tt[names[0]][0]} N, {tt[names[0]][2]} ({tt[names[0]][1]}°)."),
               T(f"{names[1]}: {tt[names[1]][0]} N, {tt[names[1]][2]} ({tt[names[1]][1]}°)."),
               T(f"{names[2]}: {tt[names[2]][0]} N, {tt[names[2]][2]} ({tt[names[2]][1]}°)."),
               T("What force must a fourth dog pull with so the toy stays still?")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the fourth force must be the negative of the other three's resultant.",
               "why the negative? (Total must be zero.)", "equal and opposite to the sum."),
              [EQ(f"\\vec{{R}}_{{3}} = {t['r']}"),
               EQ(f"\\vec{{F}}_4 = -\\vec{{R}}_{{3}} = {t['dug']}"),
               EQ(f"F_4 = {t['D']}\\;\\mathrm{{N}}, \\; {t['deg']}^\\circ \\text{{ south of west}}", answer=True)]),
        slide("e3a", "example", "Example 3: a skier", 1,
              ("the book's Example 2.7.4.", "what angle is southwest? (225°.)", "add the legs."),
              [T(f"A skier goes {sk['legs'][0][0]} km north, {sk['legs'][1][0]} km west, then "
                 f"{sk['legs'][2][0]} km southwest."),
               T("Find the displacement, and the straight way back to the start.")]),
        slide("e3b", "example", "Example 3: solution", 2,
              ("the way back is the negative of the displacement.", "which quadrant is the way back? (South-east.)",
               "back = minus there."),
              [EQ(f"\\vec{{D}} = {sk['D']}"),
               EQ(f"\\text{{back: }} {sk['B']}\\;\\mathrm{{km}}, \\; {sk['deg']}^\\circ \\text{{ south of east}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: solve for a vector", 3,
              ("the book's Example 2.7.3.", "how many equations? (Three: x, y, z.)", "match components."),
              [EQ("2\\vec{A} - 6\\vec{B} + 3\\vec{C} = 2\\hat{j}"),
               T("with $\\vec{A} = \\hat{i} - 2\\hat{k}$ and $\\vec{B} = -\\hat{j} + \\tfrac{1}{2}\\hat{k}$."),
               T("Find $\\vec{C}$ and its magnitude.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("rearrange: $3\\vec{C} = 2\\hat{j} - 2\\vec{A} + 6\\vec{B}$, then divide by 3.",
               "how do you check? (Put $\\vec{C}$ back in.)", "solve like algebra."),
              [EQ(f"\\vec{{C}} = {so['C']}", answer=True),
               EQ(f"C = {so['m2']} = {so['m']}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 2.8: multiplying two vectors.", "what is the balancing force? (Minus the resultant.)",
               "split, add, rebuild."),
              [T("Split each vector into components; θ from +x."), T("Add the components; rebuild R and θ."),
               T("A balancing force is the negative of the resultant."),
               T("A vector equation is one equation per component.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 2.7.1-2.7.4.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Find resultants of several vectors from their components.",
                   "Find a vector that balances a set of vectors.", "Solve vector equations for unknown vectors."],
                  slides,
                  [claim("c_method", "The analytical method resolves vectors into components, adds them, and finds "
                                     "the resultant's magnitude and direction.")],
                  [drawing("d_abc", "vector_plot", "A, B and C tail to head; R from the first tail to the last head.",
                           vecs=r["plot"], mode="chain", resultant=["$\\vec{R}$", "red", -1.0, 0.3], axes=["$x$", "$y$"])])
