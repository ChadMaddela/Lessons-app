"""16.4 Wave Speed on a Stretched String (OpenStax 16.4). Our own words and drawings. Book values come from
assets/up1/data/ch16.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "16.04"
TITLE = "Wave Speed on a Stretched String"
MU = "\\;\\mathrm{kg/m}"


def guitar() -> dict:
    """The book's example: high E string, mu = 3.09e-4 kg/m at 56.40 N; low E string, mu = 5.78e-3 kg/m.
    v = sqrt(F_T / mu); the low E tension for the same speed is mu v^2 (the book: 427.23 m/s, 1055.00 N).
    The book's exercise: doubling the tension multiplies v by sqrt 2 (no answer printed)."""
    gt = data(16)["guitar"]
    v = math.sqrt(gt["FT"] / gt["mu_hi"])
    F_lo = gt["mu_lo"] * v ** 2
    v2 = math.sqrt(2 * gt["FT"] / gt["mu_hi"])
    return {"mh": sci(gt["mu_hi"], 3), "ml": sci(gt["mu_lo"], 3), "F": sf(gt["FT"], 4), "v": sf(v, 3), "v4": sf(v, 4),
            "ratio": sf(gt["mu_lo"] / gt["mu_hi"], 3), "Flo": sf(F_lo, 4), "F2": sf(2 * gt["FT"], 4),
            "v2": sf(v2, 3), "r2": sf(math.sqrt(2), 3)}


def spec() -> dict:
    gt = guitar()
    slides = [
        slide("s01", "intro", TITLE, 2, ("tighten a guitar string and its note goes up: the wave on it moves faster.",
              "which string sounds lower, a thick one or a thin one? (Thick.)", "tension and mass set the speed."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one formula, two quantities.", "what would make a wave go faster: more pull or more mass? (More "
               "pull.)", "v = √(F_T/μ)."),
              [T("Find what sets the speed of a wave on a string."),
               T("Write the formula for that speed, and the like for other media.")]),

        slide("k01", "concepts", "Tension and linear density", 3,
              ("the tension pulls the string back; the mass resists being moved.", "a long rope and a short piece of the same rope: "
               "same μ? (Yes: same mass per metre.)", "μ = mass per length."),
              [T("Tension $F_T$: the pull along the string (N).", "c_factors"),
               T("Linear density: the mass per unit length.", "c_factors"),
               EQ("\\mu = \\frac{m}{l}\\quad(\\mathrm{kg/m})"),
               T("Larger $F_T$: faster. Larger μ: slower.", "c_factors")]),
        slide("k02", "concepts", "Where the speed comes from", 3,
              ("the tension pulls along the string at each end of a small piece; because the string bends, the two "
               "pulls do not cancel.", "if the string were straight, would there be a net force? (No.)",
               "bent string ⇒ net force ⇒ wave equation."),
              [T("A small piece $\\Delta x$ has mass $\\mu\\,\\Delta x$.", "c_derive"),
               T("Newton's second law on it gives:", "c_derive"),
               EQ("\\frac{\\partial^2 y}{\\partial x^2} = \\frac{\\mu}{F_T}\\,\\frac{\\partial^2 y}{\\partial t^2}"),
               T("Compare with the wave equation: $1/v^2 = \\mu/F_T$.", "c_derive")], diagram="d_elem"),
        slide("k03", "concepts", "The speed on a string", 3,
              ("the same idea works in any medium: stiffness over inertia.", "for sound, what plays the part of "
               "tension? (The bulk modulus.)", "v = √(stiffness/inertia)."),
              [EQ("v = \\sqrt{\\frac{F_T}{\\mu}}"),
               T("Other media: $v = \\sqrt{\\beta/\\rho}$ (β: bulk modulus, ρ: density).", "c_media"),
               T("The pattern: square root of stiffness over inertia.", "c_media")]),

        slide("e1a", "example", "Example: guitar strings", 2,
              ("the book's example: the thinnest and the thickest strings of a guitar.", "the thick string has more "
               "μ; must its tension be larger or smaller for the same speed? (Larger.)", "v from F_T and μ."),
              [T(f"High E string: μ = ${gt['mh']}$ kg/m, at a tension of {gt['F']} N."),
               T(f"Low E string: μ = ${gt['ml']}$ kg/m."),
               T("(a) Find the wave speed on the high E string."),
               T("(b) What tension gives the low E string the same speed?")]),
        slide("e1b", "example", "Example: solution", 4,
              (f"μ is {gt['ratio']} times larger, so the tension must be {gt['ratio']} times larger too.",
               "which string is under more tension? (The low E.)", "v = √(F_T/μ); F_T = μv²."),
              [EQ(f"v = \\sqrt{{\\frac{{{gt['F']}}}{{{gt['mh']}}}}} = {gt['v']}\\;\\mathrm{{m/s}}", answer=True),
               EQ("v = \\sqrt{\\frac{F_T}{\\mu}} \\;\\Rightarrow\\; F_T = \\mu v^2"),
               EQ(f"F_T = ({gt['ml']})({gt['v4']})^2 = {gt['Flo']}\\;\\mathrm{{N}}", answer=True)]),

        slide("y01", "example", "Your turn: double the tension", 2,
              ("the book's question, which prints no answer; we add the number.", "does v double? (No.)",
               "v ∝ √F_T."),
              [T("The high E string's tension is doubled."),
               T("(a) By what factor does the wave speed change?"),
               T(f"(b) Find the new speed (it was {gt['v']} m/s).")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the square root halves the effect.", "how would you double v? (Four times the tension.)",
               "factor √2."),
              [EQ(f"\\frac{{v_2}}{{v_1}} = \\sqrt{{\\frac{{2F_T}}{{F_T}}}} = \\sqrt{{2}} = {gt['r2']}", answer=True),
               EQ(f"v_2 = \\sqrt{{\\frac{{{gt['F2']}}}{{{gt['mh']}}}}} = {gt['v2']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the energy a wave carries.", "a heavier string at the same tension: faster or slower? "
               "(Slower.)", "v = √(F_T/μ)."),
              [T("$\\mu = m/l$: mass per length."),
               T("$v = \\sqrt{F_T/\\mu}$ on a string."),
               T("In general: the root of stiffness over inertia, e.g. $\\sqrt{\\beta/\\rho}$.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example and the exercise are "
               "the book's guitar strings.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Determine the factors that affect the speed of a wave on a string.",
                   "Write a mathematical expression for the speed of a wave on a string and generalize these concepts "
                   "for other media."],
                  slides,
                  [claim("c_factors", "The speed of a wave on a string depends on the tension F_T and the linear "
                                      "density mu = m/l."),
                   claim("c_derive", "Applying Newton's second law to a small element of string gives "
                                     "d2y/dx2 = (mu/F_T) d2y/dt2, so 1/v^2 = mu/F_T."),
                   claim("c_media", "The wave speed on a string is v = sqrt(F_T/mu); for a fluid, v = "
                                    "sqrt(beta/rho): in general the square root of an elastic property over an "
                                    "inertial property.")],
                  [drawing("d_elem", "string_element", "A small piece of a string bent by a wave; the tension pulls "
                                                       "along the string at each end.")])
