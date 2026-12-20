"""2.02 Scalars and Vectors, part 1 (OpenStax 2.1). Our own words and drawings. Book values come from
assets/up1/data/ch02.json; every number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "2.02"
TITLE = "Scalars and Vectors (Part 1)"


def fishing() -> dict:
    """The book's fishing trip: D_AB = 6.0 km northeast; rest at 0.75 of the way; walk back 1.2 km southwest."""
    f = data(2)["fishing"]
    d, frac, back = f["D_km"], f["rest_fraction"], f["back_km"]
    ac = frac * d
    cd = -back / d  # as a multiple of D_AB
    ad = frac + cd
    db = 1 - ad
    assert abs(ad * d + db * d - d) < 1e-9
    return {"D": sf(d, 2), "frac": f"{frac:.2f}", "back": sf(back, 2), "AC": sf(ac, 2), "cd": f"{cd:.1f}",
            "ad": f"{ad:.2f}", "AD": sf(ad * d, 2), "db": f"{db:.2f}", "DB": sf(db * d, 2)}


def turn() -> dict:
    """Your turn (own): A = 4.0 m north. 3A and -2A; then 5.0 km north plus 2.0 km south."""
    a, n1, s1 = 4.0, 5.0, 2.0
    return {"A": sf(a, 2), "3A": sf(3 * a, 2), "2A": sf(2 * a, 2), "n": sf(n1, 2), "s": sf(s1, 2),
            "R": sf(n1 - s1, 2)}


def spec() -> dict:
    f, y = fishing(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("\"the school is 2 km away\": can you find it? Not without a direction.",
              "what extra information do you need? (Which way.)", "some quantities need a direction."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("vectors are the language of mechanics.", "name a quantity that has a direction. (Force, velocity.)",
               "size plus direction."),
              [T("Tell a vector from a scalar."), T("Give a vector's magnitude and direction."),
               T("Multiply a vector by a number."), T("Add and subtract vectors along a line.")]),

        slide("k01", "concepts", "Scalars and vectors", 4,
              ("a scalar is just a number with a unit; a vector also points somewhere.",
               "is temperature a vector? (No: it has no direction.)", "scalar = size; vector = size + direction."),
              [T("Scalar: a number and a unit. Mass, time, distance, energy.", "c_sv"),
               T("Vector: a size and a direction. Displacement, velocity, force.", "c_sv"),
               T("We draw a vector as an arrow: its length is the size.", "c_sv")]),
        slide("k02", "concepts", "Writing vectors", 3,
              ("bold or an arrow on top means vector; plain means its size.",
               "can a magnitude be negative? (No.)", "arrow on top = vector."),
              [T("$\\vec{A}$ is a vector; $A = |\\vec{A}|$ is its magnitude, never negative.", "c_mag"),
               T("Equal vectors: same size and same direction.", "c_rel"),
               T("Antiparallel: opposite directions. Orthogonal: at 90°.", "c_rel")]),
        slide("k03", "concepts", "Multiplying by a number", 4,
              ("multiplying stretches or shrinks the arrow; a minus sign flips it.",
               "what does $-\\vec{A}$ look like? (Same length, reversed.)", "number stretches, minus flips."),
              [EQ("\\vec{B} = \\alpha \\vec{A}, \\qquad B = |\\alpha| A"),
               T("$\\alpha > 0$: same direction. $\\alpha < 0$: opposite direction.", "c_scale"),
               T("The first is a vector equation; the second is a scalar equation.", "c_scale")],
              diagram="d_scale"),
        slide("k04", "concepts", "Adding along a line", 4,
              ("on one line, vectors add like signed numbers.",
               "walk 3 m forward and 1 m back: where are you? (2 m forward.)", "same way: add; opposite: subtract."),
              [T("Same direction: $R = A + B$.", "c_1d"),
               T("Opposite directions: the size is $|A - B|$, in the direction of the larger.", "c_1d"),
               T("Order does not matter: $\\vec{A} + \\vec{B} = \\vec{B} + \\vec{A}$.", "c_1d")]),
        slide("k05", "concepts", "Unit vectors", 3,
              ("a unit vector is an arrow of length 1 that only shows direction.",
               "does a unit vector have units? (No.)", "unit vector = direction only."),
              [T("A unit vector $\\hat{u}$ has magnitude 1 and no unit.", "c_unit"),
               T("Any vector = its size × a unit vector along it.", "c_unit"),
               EQ(f"\\vec{{D}} = ({f['D']}\\;\\mathrm{{km}})\\,\\hat{{u}}")]),

        slide("e1a", "example", "Example 1: a fishing trip", 1,
              ("the book's fishing-trip example.", "what is the positive direction? (Northeast.)",
               "write each leg as a multiple of the whole trip."),
              [T(f"From camp A to lake B is $\\vec{{D}}_{{AB}}$ = {f['D']} km northeast."),
               T(f"You rest at C, {f['frac']} of the way; then walk {f['back']} km back to D."),
               T("Write each part as a multiple of $\\vec{D}_{AB}$; how far is D from the lake?")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"walking back {f['back']} km is a negative multiple of the {f['D']} km trip.",
               "why negative? (It points the other way.)", "fractions of one vector."),
              [EQ(f"\\vec{{D}}_{{AC}} = {f['frac']}\\,\\vec{{D}}_{{AB}}, \\quad "
                  f"\\vec{{D}}_{{CD}} = {f['cd']}\\,\\vec{{D}}_{{AB}}"),
               EQ(f"\\vec{{D}}_{{AD}} = {f['ad']}\\,\\vec{{D}}_{{AB}}, \\quad \\vec{{D}}_{{DB}} = {f['db']}\\,"
                  "\\vec{D}_{AB}"),
               EQ(f"D_{{DB}} = {f['db']} \\times {f['D']}\\;\\mathrm{{km}} = {f['DB']}\\;\\mathrm{{km}}", answer=True)]),

        slide("y01", "example", "Your turn: stretch and add", 3,
              ("two short parts.", "which way does $-2\\vec{A}$ point? (South.)", "scale, then add on a line."),
              [T(f"(a) $\\vec{{A}}$ = {y['A']} m north. Describe $3\\vec{{A}}$ and $-2\\vec{{A}}$."),
               T(f"(b) Walk {y['n']} km north, then {y['s']} km south. Find the displacement.")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("size from the number, direction from its sign.", "is distance walked the same as displacement? "
               "(No.)", "size and direction."),
              [T(f"(a) $3\\vec{{A}}$: {y['3A']} m north. $-2\\vec{{A}}$: {y['2A']} m south."),
               T(f"(b) {y['R']} km north.")]),

        slide("z01", "close", "Summary", 2,
              ("next, section 2.3: adding vectors that point in different directions.",
               "scalar or vector: speed? (Scalar.)", "size plus direction."),
              [T("Scalars have size; vectors have size and direction."),
               T("$\\alpha\\vec{A}$ stretches by $|\\alpha|$; a minus flips it."),
               T("On a line, vectors add like signed numbers."), T("A unit vector shows direction only.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); Example 1 is the book's "
               "fishing-trip example.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the difference between vector and scalar quantities.",
                   "Identify the magnitude and direction of a vector.",
                   "Explain the effect of multiplying a vector by a scalar.",
                   "Describe how one-dimensional vector quantities are added or subtracted."],
                  slides,
                  [claim("c_sv", "A scalar is specified by a number and unit; a vector needs a magnitude and a "
                                 "direction."),
                   claim("c_mag", "The magnitude of a vector is a non-negative scalar."),
                   claim("c_rel", "Equal vectors are parallel with equal magnitudes; antiparallel vectors point in "
                                  "opposite directions; orthogonal vectors are at 90 degrees."),
                   claim("c_scale", "B = alpha A gives a vector of magnitude |alpha| A, reversed when alpha < 0."),
                   claim("c_1d", "Parallel vectors add their magnitudes; antiparallel ones give the difference; "
                                 "vector addition is commutative."),
                   claim("c_unit", "A unit vector has magnitude 1 and no physical unit; it specifies direction.")],
                  [drawing("d_scale", "scale", "A vector, twice the vector, and its negative.")])
