"""5.4 Coulomb's Law (University Physics Vol. 2, 5.4). Our own words; the hydrogen and two-source examples are the
book's, the third example and the exercise are ours, with values in assets/up2/data/ch05.json, and every number on a
slide is computed below. The book's two-source example uses r21 = d (q1 directly above q2) and gives F_x = -F_23,
but q2 and q3 are both negative and repel, so F_x points to +x; the angle is 58 degrees above the +x-axis, not the
-x-axis."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "05.04"
TITLE = "Coulomb's Law"


def consts() -> dict:
    c = data(5)["const"]
    return {"k": sci(c["k"], 3), "eps": sci(c["eps0"], 3), "e": sci(c["e"], 4)}


def hydrogen() -> dict:
    """The book's example: F = e^2 / (4 pi eps0 r^2)."""
    c, h = data(5)["const"], data(5)["hydrogen"]
    f = c["e"] ** 2 / (4 * math.pi * c["eps0"] * h["r"] ** 2)
    return {"r": sci(h["r"], 3), "e": sci(c["e"], 4), "eps": sci(c["eps0"], 3), "F": sci(f, 3)}


def two_sources() -> dict:
    """The book's example: q3 at the origin, q2 at (2d, 0), q1 at (2d, d); net force on q2."""
    c, t = data(5)["const"], data(5)["two_src"]
    k, e, dd = c["k"], c["e"], t["d"]
    q1, q2, q3 = abs(t["q1_e"]) * e, abs(t["q2_e"]) * e, abs(t["q3_e"]) * e
    f23 = k * q2 * q3 / (2 * dd) ** 2
    f21 = k * q2 * q1 / dd ** 2
    f = math.hypot(f23, f21)
    ang = math.degrees(math.atan2(f21, f23))
    return {"n1": g(t["q1_e"]), "n2": g(abs(t["q2_e"])), "n3": g(abs(t["q3_e"])), "d": sci(dd, 2),
            "k": sci(k, 3), "q1": sci(q1, 4), "q2": sci(q2, 4), "q3": sci(q3, 4), "r23": sci(2 * dd, 3),
            "r21": sci(dd, 3), "f23": sci(f23, 3), "f21": sci(f21, 3), "f23f": sci(f23, 4), "f21f": sci(f21, 4),
            "F": sci(f, 3), "ang": sf(ang, 3), "bF": sci(t["book_F"], 3), "bang": g(t["book_angle"])}


def two_sources_ratio() -> float:
    """F_23 / F_21, so the drawn arrows have the right proportions."""
    t = data(5)["two_src"]
    return abs(t["q3_e"]) / (4 * abs(t["q1_e"]))


def pair() -> dict:
    """Our example: two point charges a distance r apart."""
    c, o = data(5)["const"], data(5)["own"]
    q1, q2 = o["cl_q1_uC"] * 1e-6, o["cl_q2_uC"] * 1e-6
    return {"q1": sf(o["cl_q1_uC"], 3), "q2": sf(o["cl_q2_uC"], 3), "r": sf(o["cl_r"], 3), "k": sci(c["k"], 3),
            "q1s": sci(q1, 3), "q2s": sci(abs(q2), 3), "F": sf(c["k"] * abs(q1 * q2) / o["cl_r"] ** 2, 3)}


def protons() -> dict:
    """Our exercise: two protons a distance r apart in a nucleus."""
    c, o = data(5)["const"], data(5)["own"]
    return {"r": sci(o["pp_r"], 3), "k": sci(c["k"], 3), "e": sci(c["e"], 4),
            "F": sf(c["k"] * c["e"] ** 2 / o["pp_r"] ** 2, 3)}


def spec() -> dict:
    co, h, ts, pr, pp = consts(), hydrogen(), two_sources(), pair(), protons()
    law = {"items": [[0, 0, "+", "$q_1$", "below"], [3, 0, "+", "$q_2$", "below"]],
           "arrows": [[-0.4, 0, -1.4, 0, "red", "$\\vec{F}_{12}$", "above"],
                      [3.4, 0, 4.4, 0, "red", "$\\vec{F}_{21}$", "above"]],
           "dashed": [[0, -0.9, 3, -0.9]], "texts": [[1.5, -0.6, "$r$", "grey"]], "bounds": [-1.8, 4.8, -1.8, 1.4]}
    up = 1.4
    lf = up * two_sources_ratio()
    geo = {"items": [[0, 0, "-"], [2.4, 0, "-", "$q_2$", "below"], [2.4, 2.3, "+", "$q_1$", "right"]],
           "arrows": [[2.4, 0, 2.4 + lf, 0, "red", "$\\vec{F}_{23}$", "below"],
                      [2.4, 0, 2.4, up, "red", "", "right"],
                      [2.4, 0, 2.4 + lf, up, "blue", "$\\vec{F}$", "right"]],
           "dashed": [[2.4 + lf, 0, 2.4 + lf, up], [2.4, up, 2.4 + lf, up], [1.75, 0, 1.75, 2.3]],
           "texts": [[2.0, 0.8, "$\\vec{F}_{21}$", "red"], [1.2, -0.35, "$2d$", "grey"], [1.55, 1.15, "$d$", "grey"],
                     [3.55, 2.75, "not to scale", "grey"], [-0.45, -0.4, "$q_3$", "ink"]],
           "axes": True, "bounds": [-0.9, 4.0, -0.9, 2.9]}
    slides = [
        slide("s01", "intro", TITLE, 2, ("two charged balloons push apart harder the closer they are.", "if the "
              "distance doubles, what happens to the force? (It drops to a quarter.)", "closer = much stronger."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("Coulomb measured this force with a twisting wire.", "what does the force depend on? (The charges "
               "and the distance.)", "Coulomb's law gives the size; signs give the direction."),
              [T("Find the force between two charges."),
               T("Find its direction from the signs."),
               T("Add the forces from several charges.")]),

        slide("k01", "concepts", "Coulomb's law", 3,
              ("bigger charges, bigger force; double the distance, a quarter of the force.", "does the force depend "
               "on mass? (No.)", "product of charges over distance squared."),
              [EQ("F = k\\frac{|q_1 q_2|}{r^2}"),
               T(f"$k = \\frac{{1}}{{4\\pi\\varepsilon_0}} = {co['k']}$ N·m²/C²", "c_law"),
               T(f"$\\varepsilon_0 = {co['eps']}$ C²/(N·m²)", "c_law"),
               T("$r$: distance between the charges (m).", "c_law")], diagram="d_law"),
        slide("k02", "concepts", "Direction of the force", 2,
              ("the force lies along the line joining the charges.", "do the two charges feel equal forces? (Yes: "
               "Newton's third law.)", "like push apart, unlike pull together."),
              [T("The force acts along the line joining the charges.", "c_dir"),
               T("Like charges repel; unlike charges attract.", "c_dir"),
               T("Each charge pushes (or pulls) the other equally hard.", "c_dir"),
               T("$\\vec{F}_{12}$: force on $q_1$ due to $q_2$.")]),
        slide("k03", "concepts", "Several charges: superposition", 3,
              ("each pair acts as if the others were not there.", "can we just add the sizes? (No: add as "
               "vectors.)", "one force per charge, then add arrows."),
              [T("Find the force from each charge alone.", "c_super"),
               T("Size from Coulomb's law; direction from the signs.", "c_super"),
               EQ("\\vec{F}_{\\mathrm{net}} = \\vec{F}_1 + \\vec{F}_2 + \\cdots"),
               T("Add the forces as vectors (components).", "c_super")]),

        slide("e1a", "example", "Example 1: hydrogen", 1,
              ("the book's example: a classical picture of the hydrogen atom.", "attract or repel? (Attract.)",
               "proton +e, electron −e."),
              [T(f"In hydrogen the electron is ${h['r']}$ m from the proton."),
               T("Find the force on the electron.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("both charges have size e.", "which way does the force point? (Toward the proton.)",
               "tiny force, but the electron is tiny too."),
              [EQ("F = \\frac{1}{4\\pi\\varepsilon_0}\\frac{e^2}{r^2}"),
               EQ(f"= \\frac{{({h['e']})^2}}{{4\\pi({h['eps']})({h['r']})^2}}"),
               EQ(f"F = {h['F']}\\;\\mathrm{{N}}\\;\\text{{(toward the proton)}}", answer=True)]),
        slide("e2a", "example", "Example 2: two source charges", 2,
              ("the book's example; we place q₁ directly above q₂, as its distances show.", "which charges repel "
               "q₂? (q₃: both negative.)", "one force from each charge."),
              [T(f"$q_1 = +{ts['n1']}e$, $q_2 = -{ts['n2']}e$, $q_3 = -{ts['n3']}e$."),
               T(f"$d = {ts['d']}$ m."),
               T("$q_3$ is $2d$ left of $q_2$; $q_1$ is $d$ above $q_2$."),
               T("Find the net force on $q_2$.")], diagram="d_geo"),
        slide("e2b", "example", "Example 2: each force", 3,
              ("use sizes only; decide each direction from the signs.", "why does F₂₃ point right? (Like charges "
               "repel.)", "q₃ pushes right, q₁ pulls up."),
              [EQ(f"F_{{23}} = k\\frac{{|q_2 q_3|}}{{(2d)^2}} = \\frac{{({ts['k']})({ts['q2']})({ts['q3']})}}"
                  f"{{({ts['r23']})^2}}"),
               EQ(f"F_{{23}} = {ts['f23f']}\\;\\mathrm{{N}}\\;(+x)"),
               EQ("F_{21} = k\\frac{|q_2 q_1|}{d^2}"),
               EQ(f"F_{{21}} = \\frac{{({ts['k']})({ts['q2']})({ts['q1']})}}{{({ts['r21']})^2}} = {ts['f21f']}"
                  "\\;\\mathrm{N}\\;(+y)")]),
        slide("e2c", "example", "Example 2: net force", 3,
              (f"the book prints {ts['bang']} degrees above the −x-axis; repulsion from q₃ makes it +x.", "is the "
               "net force bigger than each part? (Yes.)", "Pythagoras and inverse tangent."),
              [EQ(f"F = \\sqrt{{F_{{23}}^2 + F_{{21}}^2}} = {ts['F']}\\;\\mathrm{{N}}", answer=True),
               EQ(f"\\theta = \\tan^{{-1}}\\frac{{F_{{21}}}}{{F_{{23}}}} = {ts['ang']}^\\circ",
                  answer=True),
               T("It points up and to the right."),
               T(f"The book prints {ts['bang']}° above $-x$."),
               T("But $q_3$ repels $q_2$, so $F_x$ is +.")],
              diagram="d_geo"),
        slide("e3a", "example", "Example 3: two point charges", 1,
              ("our own example.", "attract or repel? (Attract: opposite signs.)", "use sizes in Coulomb's law."),
              [T(f"$q_1 = +{pr['q1']}$ μC and $q_2 = {pr['q2']}$ μC are {pr['r']} m apart."),
               T("Find the force between them.")]),
        slide("e3b", "example", "Example 3: solution", 2,
              ("convert microcoulombs to coulombs first.", "would doubling r change F much? (A quarter.)",
               "kq₁q₂/r²."),
              [EQ(f"F = ({pr['k']})\\frac{{({pr['q1s']})({pr['q2s']})}}{{({pr['r']})^2}}"),
               EQ(f"F = {pr['F']}\\;\\mathrm{{N}}\\;\\text{{(attractive)}}", answer=True)]),

        slide("y01", "example", "Your turn: two protons", 2,
              ("our own exercise: two protons inside a nucleus.", "attract or repel? (Repel.)", "same as hydrogen, "
               "much closer."),
              [T(f"Two protons are ${pp['r']}$ m apart in a nucleus."),
               T("Find the electric force between them.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("a big force for two tiny particles; another force holds the nucleus together.", "why so large? "
               "(r is tiny and squared.)", "ke²/r²."),
              [EQ(f"F = ({pp['k']})\\frac{{({pp['e']})^2}}{{({pp['r']})^2}}"),
               EQ(f"F = {pp['F']}\\;\\mathrm{{N}}\\;\\text{{(repulsive)}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the electric field.", "what happens to F if r doubles? (A quarter.)", "kq₁q₂/r², then add "
               "vectors."),
              [T("Coulomb's law: $F = k|q_1q_2|/r^2$, along the line joining the charges."),
               T("Like charges repel; unlike charges attract."),
               T("Several charges: add the forces as vectors.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 and 2 are the book's; example 3 "
               "and the exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the electric force, both qualitatively and quantitatively.",
                   "Calculate the force that charges exert on each other.",
                   "Determine the direction of the electric force for different source charges.",
                   "Correctly describe and apply the superposition principle for multiple source charges."],
                  slides,
                  [claim("c_law", "Coulomb's law: F = |q1 q2| / (4 pi eps0 r^2), with eps0 = 8.85 x 10^-12 "
                                  "C^2/(N m^2) and k = 8.99 x 10^9 N m^2/C^2."),
                   claim("c_dir", "The force acts along the line joining the charges; like charges repel and unlike "
                                  "charges attract; the forces on the two charges are equal and opposite."),
                   claim("c_super", "The net force on a charge is the vector sum of the forces from each source "
                                    "charge (superposition).")],
                  [drawing("d_law", "e_charges", "Two like charges a distance r apart repel equally.", **law),
                   drawing("d_geo", "e_charges", "Example 2 (not to scale): q3 at the origin, q2 at 2d, q1 a distance "
                           "d above q2.", **geo)])
