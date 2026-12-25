"""5.5 Electric Field (University Physics Vol. 2, 5.5). Our own words; the helium example and the two-charge
results are the book's, the second example and the exercise are ours, with values in assets/up2/data/ch05.json, and
every number on a slide is computed below. The book's helium example uses e = 1.6 x 10^-19 C."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "05.05"
TITLE = "Electric Field"


def helium() -> dict:
    """The book's example: field of the helium nucleus (charge 2e) at the electron's distance."""
    c, h = data(5)["const"], data(5)["helium"]
    q = h["Z"] * h["e"]
    return {"Z": g(h["Z"]), "e": sci(h["e"], 2), "r": sci(h["r"], 3), "eps": sci(c["eps0"], 3),
            "E": sci(q / (4 * math.pi * c["eps0"] * h["r"] ** 2), 3), "bE": sci(h["book_E"], 2)}


def point() -> dict:
    """Our example: field of a point charge, and the force on an electron placed there."""
    c, o = data(5)["const"], data(5)["own"]
    q = o["pt_q_nC"] * 1e-9
    e_f = c["k"] * q / o["pt_r"] ** 2
    return {"qn": sf(o["pt_q_nC"], 3), "q": sci(q, 3), "r": sf(o["pt_r"], 3), "k": sci(c["k"], 3),
            "E": sf(e_f, 3), "Ef": sf(e_f, 4), "e": sci(c["e"], 4), "F": sci(c["e"] * e_f, 3)}


def midpoint() -> dict:
    """Our exercise: field midway between +q and -q a distance d apart (both fields point toward -q)."""
    c, o = data(5)["const"], data(5)["own"]
    q, half = o["mid_q_nC"] * 1e-9, o["mid_d"] / 2
    one = c["k"] * q / half ** 2
    return {"qn": sf(o["mid_q_nC"], 3), "d": sf(o["mid_d"], 3), "half": sf(half, 3), "k": sci(c["k"], 3),
            "q": sci(q, 3), "one": sci(one, 4), "E": sci(2 * one, 3)}


def spec() -> dict:
    he, pt, md = helium(), point(), midpoint()
    single = {"items": [[0, 0, "+", "$+q$", "below"], [3.6, 0, "-", "$-q$", "below"]],
              "arrows": [[0.4, 0, 1.4, 0, "red"], [-0.4, 0, -1.4, 0, "red"], [0, 0.4, 0, 1.4, "red"],
                         [4.6, 0, 4.0, 0, "blue"], [2.6, 0, 3.2, 0, "blue"], [3.6, 1.0, 3.6, 0.4, "blue"]],
              "texts": [[0, -1.3, "away from +", "grey"], [3.6, -1.3, "toward −", "grey"]],
              "bounds": [-1.6, 5.0, -1.7, 1.7]}
    two = {"items": [[-1.2, 0, "+", "$+q$", "below"], [1.2, 0, "+", "$+q$", "below"], [0, 2.0, "", "$P$", "left"]],
           "arrows": [[0, 2.0, 0.55, 2.92, "blue"], [0, 2.0, -0.55, 2.92, "blue"],
                      [0, 2.0, 0, 3.4, "red", "$\\vec{E}$", "right"]],
           "dashed": [[-1.2, 0, 0, 2.0], [1.2, 0, 0, 2.0], [0, 0, 0, 2.0]],
           "texts": [[0.25, 1.0, "$z$", "grey"], [0, -0.7, "$d$", "grey"]], "bounds": [-2.2, 2.2, -1.0, 3.7]}
    pm = {"items": [[-1.2, 0, "+", "$+q$", "below"], [1.2, 0, "-", "$-q$", "below"], [0, 2.0, "", "$P$", "left"]],
          "arrows": [[0, 2.0, 0.55, 2.92, "blue"], [0, 2.0, 0.55, 1.08, "blue"],
                     [0, 2.0, 1.1, 2.0, "red", "$\\vec{E}$", "right"]],
          "dashed": [[-1.2, 0, 0, 2.0], [1.2, 0, 0, 2.0], [0, 0, 0, 2.0]],
          "texts": [[-0.25, 1.0, "$z$", "grey"], [0, -0.7, "$d$", "grey"]], "bounds": [-2.2, 2.2, -1.0, 3.7]}
    slides = [
        slide("s01", "intro", TITLE, 2, ("a charge changes the space around it; another charge put there feels a "
              "push or pull.", "does the field need a second charge to exist? (No.)", "field = force per unit "
              "charge."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("gravity works the same way: Earth's field is g, force per kilogram.", "what are the units of g? "
               "(N/kg.)", "E is like g, for charge."),
              [T("Explain what an electric field is."),
               T("Find the field of one or more point charges."),
               T("Find the force on a charge placed in a field.")]),

        slide("k01", "concepts", "What is an electric field?", 3,
              ("the field is a property of space set up by the source charges.", "a negative charge in a field "
               "pointing right: which way is the force? (Left.)", "F = QE."),
              [T("Source charges set up a field $\\vec{E}$ in the space around them.", "c_field"),
               EQ("\\vec{F} = Q\\vec{E}"),
               T("$Q$: the charge placed in the field.", "c_field"),
               T("$\\vec{E}$ is force per unit charge (N/C). On a − charge, $\\vec{F}$ is opposite to $\\vec{E}$.",
                 "c_field")]),
        slide("k02", "concepts", "Field of a point charge", 3,
              ("same form as Coulomb's law with one charge removed.", "which way does E point near an electron? "
               "(Toward it.)", "away from +, toward −."),
              [EQ("E = k\\frac{|q|}{r^2}"),
               T("$\\vec{E}$ points away from a + charge and toward a − charge.", "c_point"),
               T("It gets weaker with distance squared.", "c_point")], diagram="d_single"),
        slide("k03", "concepts", "Several charges: add the fields", 2,
              ("each charge makes its own field; they add as vectors.", "can two fields cancel? (Yes.)",
               "superposition again."),
              [T("Find the field of each charge alone, then add them as vectors.", "c_sum"),
               EQ("\\vec{E} = \\sum_i k\\frac{q_i}{r_i^2}\\hat{r}_i"),
               T("$\\hat{r}_i$: unit arrow from charge $i$ toward the point. Keep the sign of $q_i$.", "c_sum")]),
        slide("k04", "concepts", "Two equal charges", 3,
              ("the book's result. Sideways parts cancel by symmetry; upward parts add.", "far away, what does it "
               "look like? (One charge 2q.)", "symmetry kills the sideways parts."),
              [T("Point $P$ is a height $z$ above the middle of two charges $+q$, $d$ apart.", "c_two"),
               EQ("E = k\\frac{2qz}{[z^2 + (d/2)^2]^{3/2}}"),
               T("Far away ($z \\gg d$): $E \\to k(2q)/z^2$.", "c_two")], diagram="d_two"),
        slide("k05", "concepts", "A + and − pair", 3,
              ("now the upward parts cancel and the sideways parts add, pointing from + toward −.", "does it fall "
               "off faster than one charge? (Yes.)", "a pair's field dies away quickly."),
              [T("Make the right charge $-q$: at $P$ the field points from $+q$ toward $-q$.", "c_two"),
               EQ("E = k\\frac{qd}{[z^2 + (d/2)^2]^{3/2}}"),
               T("Far away: $E \\approx kqd/z^3$; it falls off faster, as $1/z^3$.", "c_two")], diagram="d_pm"),

        slide("e1a", "example", "Example 1: the helium nucleus", 1,
              ("the book's example: a helium ion with one electron.", "what is the charge of the nucleus? (2e.)",
               "two protons."),
              [T(f"The electron of a helium ion is ${he['r']}$ m from the nucleus (charge {he['Z']}$e$)."),
               T("Find the field of the nucleus there.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              (f"the book uses e = {he['e']} C and gets {he['bE']} N/C.", "which way does E point? (Outward.)",
               "huge field, tiny distance."),
              [EQ("E = \\frac{1}{4\\pi\\varepsilon_0}\\frac{2e}{r^2}"),
               EQ(f"= \\frac{{2({he['e']})}}{{4\\pi({he['eps']})({he['r']})^2}}"),
               EQ(f"E = {he['E']}\\;\\mathrm{{N/C}}\\;\\text{{(outward)}}", answer=True)]),
        slide("e2a", "example", "Example 2: field and force", 1,
              ("our own example.", "which way is the force on the electron? (Toward the charge.)",
               "first E, then F = eE."),
              [T(f"A charge of +{pt['qn']} nC is fixed in place."),
               T(f"Find $E$ at {pt['r']} m from it, and the force on an electron there.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the electron is negative, so the force is opposite to E.", "would a proton feel the same size of "
               "force? (Yes, opposite way.)", "F = eE."),
              [EQ(f"E = ({pt['k']})\\frac{{{pt['q']}}}{{({pt['r']})^2}} = {pt['Ef']}\\;\\mathrm{{N/C}}"),
               EQ(f"F = eE = ({pt['e']})({pt['Ef']})"),
               EQ(f"F = {pt['F']}\\;\\mathrm{{N}}\\;\\text{{(toward the charge)}}", answer=True)]),

        slide("y01", "example", "Your turn: midway between + and −", 2,
              ("our own exercise.", "do the two fields add or cancel at the midpoint? (Add.)", "both point toward "
               "the − charge."),
              [T(f"$+{md['qn']}$ nC and $-{md['qn']}$ nC are {md['d']} m apart."),
               T("Find the field at the midpoint.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("each charge is half the distance away.", "what if both were positive? (Zero.)", "double one field."),
              [EQ(f"E_1 = E_2 = ({md['k']})\\frac{{{md['q']}}}{{({md['half']})^2}} = {md['one']}\\;\\mathrm{{N/C}}"),
               EQ(f"E = 2E_1 = {md['E']}\\;\\mathrm{{N/C}}\\;\\text{{(toward the − charge)}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: fields of spread-out charge.", "units of E? (N/C.)", "F = QE; add fields as vectors."),
              [T("$\\vec{F} = Q\\vec{E}$; $E$ is force per unit charge (N/C)."),
               T("Point charge: $E = k|q|/r^2$, away from + and toward −."),
               T("Several charges: add the fields as vectors.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 and the two-charge results are the "
               "book's; example 2 and the exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the purpose of the electric field concept.",
                   "Describe the properties of the electric field.",
                   "Calculate the field of a collection of source charges of either sign."],
                  slides,
                  [claim("c_field", "The electric field is the force per unit charge, F = QE, in N/C; it exists "
                                    "whether or not a test charge is present."),
                   claim("c_point", "A point charge's field has magnitude q / (4 pi eps0 r^2), pointing away from "
                                    "positive and toward negative charges."),
                   claim("c_sum", "The field of several charges is the vector sum of their fields."),
                   claim("c_two", "Above the midpoint of two equal charges E = (1/4 pi eps0) 2qz / [z^2 + (d/2)^2]"
                                  "^(3/2); for +q and -q E = (1/4 pi eps0) qd / [z^2 + (d/2)^2]^(3/2), about "
                                  "qd / (4 pi eps0 z^3) far away.")],
                  [drawing("d_single", "e_charges", "The field points away from a + charge and toward a − charge.",
                           **single),
                   drawing("d_pm", "e_charges", "A + and − pair: the up-down parts cancel at P; the field "
                           "points from + toward −.", **pm),
                   drawing("d_two", "e_charges", "Two equal charges: the sideways parts of their fields cancel at P.",
                           **two)])
