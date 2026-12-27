"""11.4 Motion of a Charged Particle in a Magnetic Field (University Physics Vol. 2, 11.4). Our own words; the beam
deflector, the falling proton and the helix are the book's, the exercise is ours, with values in
assets/up2/data/ch11.json, and every number on a slide is computed below. The book prints T = 2.6 x 10^-6 s and then
uses 2.61 x 10^-6 s; the 2 s.f. value is used throughout."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "11.04"
TITLE = "Motion of a Charged Particle in a Magnetic Field"


def deflector() -> dict:
    """The book's beam deflector: alpha particles turned through a quarter circle."""
    p = data(11)["deflector"]
    t = 2 * math.pi * p["m"] / (p["q"] * p["B"])
    return {"m": sci(p["m"], 3), "q": sci(p["q"], 2), "B": sf(p["B"], 2), "T": sci(t, 2), "t": sci(t / 4, 2)}


def drop() -> dict:
    """The book's proton falling through a west-to-east field: force and weight compared."""
    p, k = data(11)["proton_drop"], data(11)["const"]
    f = k["e"] * p["v"] * p["B"]
    return {"B": sf(p["B"], 2), "v": sci(p["v"], 2), "e": sci(k["e"], 4), "mp": sci(k["mp"], 3), "g": sf(k["g"], 2),
            "F": sci(f, 2), "r": sci(k["mp"] * k["g"] / f, 2)}


def helix() -> dict:
    """The book's helix: the angle at which the pitch equals the radius (tan theta = 2 pi)."""
    p = data(11)["helix"]
    return {"B": sci(p["B"], 2), "v": sci(p["v"], 2), "th": sf(math.degrees(math.atan(2 * math.pi)), 3)}


def turn() -> dict:
    """Our exercise: a proton moving perpendicular to a uniform field."""
    o, k = data(11)["own"], data(11)["const"]
    r = k["mp"] * o["circ_v"] / (k["e"] * o["circ_B"])
    t = 2 * math.pi * k["mp"] / (k["e"] * o["circ_B"])
    return {"v": sci(o["circ_v"], 2), "B": sf(o["circ_B"], 2), "mp": sci(k["mp"], 3), "e": sci(k["e"], 4),
            "r": sf(r * 100, 2), "T": sci(t, 2)}


def spec() -> dict:
    df, dr, hx, ty = deflector(), drop(), helix(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("the magnetic force bends a moving charge into a circle.", "does the force "
              "speed the charge up? (No: it only turns it.)", "B turns, never speeds up."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("circle when v is perpendicular to B, helix otherwise.", "what force keeps something on a circle? "
               "(A centripetal force.)", "circles and helices."),
              [T("Explain why a charge in a uniform field moves in a circle."),
               T("Find the radius and period of the motion.")]),

        slide("k01", "concepts", "Circular motion", 3,
              ("the force is always perpendicular to v, so it does no work and the speed stays the same.",
               "faster particle: bigger or smaller circle? (Bigger.)", "magnetic force is centripetal."),
              [T("$\\vec{F} \\perp \\vec{v}$, so the speed and kinetic energy stay constant.", "circle"),
               EQ("qvB = \\frac{mv^2}{r} \\;\\Rightarrow\\; r = \\frac{mv}{qB}"),
               T("For a positive charge in $\\vec{B}$ into the page the motion is counter-clockwise.", "circle")],
              diagram="d_circle"),
        slide("k02", "concepts", "Period", 2,
              ("a faster particle runs a bigger circle in the same time.", "does T depend on speed? (No.)",
               "same time per turn."),
              [EQ("T = \\frac{2\\pi r}{v} = \\frac{2\\pi m}{qB}"),
               T("The period does not depend on the speed.", "period")]),
        slide("k03", "concepts", "Helix", 3,
              ("split v into a part along B and a part across it; the across part circles, the along part drifts.",
               "what traps particles in the Van Allen belts? (Earth's field.)", "circle plus drift."),
              [EQ("v_{\\perp} = v\\sin\\theta, \\quad v_{\\parallel} = v\\cos\\theta, \\quad r = \\frac{mv_{\\perp}}"
                  "{qB}, \\quad p = v_{\\parallel}T"),
               T("The pitch $p$ is the distance between turns.", "helix"),
               T("Earth's field traps charged particles; the aurora is light from where they hit the "
                 "air.", "helix")]),

        slide("e1a", "example", "Example 1: beam deflector", 1,
              ("the book's example.", "which formula gives the time? (The period.)", "a quarter of T."),
              [T(f"Alpha particles ($m$ = ${df['m']}$ kg, $q$ = ${df['q']}$ C) enter a {df['B']} T field."),
               T("They turn through a quarter circle. How long are they in the field?")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("a quarter turn takes a quarter period.", "do we need the speed? (No.)", "T, then divide by four."),
              [EQ(f"T = \\frac{{2\\pi m}}{{qB}} = \\frac{{2\\pi({df['m']})}}{{({df['q']})({df['B']})}} = {df['T']}"
                  "\\;\\mathrm{s}"),
               EQ(f"t = \\frac{{T}}{{4}} = {df['t']}\\;\\mathrm{{s}}", answer=True)]),
        slide("e2a", "example", "Example 2: force or weight?", 1,
              ("the book's example: compare the magnetic force with gravity.", "guess: which is bigger? (The "
               "magnetic force, by far.)", "qvB against mg."),
              [T(f"A proton falls straight down at ${dr['v']}$ m/s through a {dr['B']} T field pointing east."),
               T("Find the magnetic force and compare it with the proton's weight.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("down crossed with east points south.", "can we ignore gravity here? (Yes.)", "qvB, then the "
               "ratio."),
              [EQ(f"F = evB = ({dr['e']})({dr['v']})({dr['B']}) = {dr['F']}\\;\\mathrm{{N}}\\ \\text{{(south)}}",
                  answer=True),
               T("With $x$ east, $y$ north, $z$ up: $(-\\hat{k})\\times\\hat{i} = -\\hat{j}$, which is south.", "circle"),
               EQ(f"\\frac{{m_pg}}{{F}} = \\frac{{({dr['mp']})({dr['g']})}}{{{dr['F']}}} = {dr['r']}", answer=True)]),
        slide("e3a", "example", "Example 3: helix", 1,
              ("the book's example.", "does the answer depend on B or v? (No.)", "set pitch equal to radius."),
              [T(f"A proton moves at ${hx['v']}$ m/s in a ${hx['B']}$ T field."),
               T("At what angle θ to $\\vec{B}$ does the pitch equal the radius?")]),
        slide("e3b", "example", "Example 3: solution", 2,
              ("write both lengths and cancel what they share.", "why does B cancel? (Both lengths have m over qB.)",
               "tan theta = two pi."),
              [EQ("v\\cos\\theta\\,\\frac{2\\pi m}{qB} = \\frac{mv\\sin\\theta}{qB} \\;\\Rightarrow\\; "
                  "\\tan\\theta = 2\\pi"),
               EQ(f"\\theta = {hx['th']}^{{\\circ}}", answer=True)]),

        slide("y01", "example", "Your turn: a proton circle", 2,
              ("our own exercise.", "which two formulas? (r and T.)", "r = mv/qB."),
              [T(f"A proton moves at ${ty['v']}$ m/s perpendicular to a {ty['B']} T field."),
               T(f"Find the radius and the period ($m_p$ = ${ty['mp']}$ kg, $e$ = ${ty['e']}$ C).")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("metres into centimetres at the end.", "double the speed: what happens to T? (Nothing.)",
               "r, then T."),
              [EQ(f"r = \\frac{{m_pv}}{{eB}} = \\frac{{({ty['mp']})({ty['v']})}}{{({ty['e']})({ty['B']})}} = "
                  f"{ty['r']}\\;\\mathrm{{cm}}", answer=True),
               EQ(f"T = \\frac{{2\\pi m_p}}{{eB}} = {ty['T']}\\;\\mathrm{{s}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the force on a wire carrying current.", "does B change a particle's speed? (No.)",
               "r = mv/qB."),
              [T("$r = mv/(qB)$; $T = 2\\pi m/(qB)$, the same at any speed."),
               T("At an angle to $\\vec{B}$: a helix with pitch $p = v_{\\parallel}T$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 to 3 are the book's; the exercise "
               "is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how a charged particle in an external magnetic field undergoes circular motion.",
                   "Describe how to determine the radius of the circular motion of a charged particle in a "
                   "magnetic field."],
                  slides,
                  [claim("circle", "The magnetic force is perpendicular to the velocity, does no work and keeps the "
                                   "speed constant; with v perpendicular to B the path is a circle of radius mv/(qB)."),
                   claim("period", "The period of the circular motion, 2 pi m/(qB), does not depend on the speed."),
                   claim("helix", "With v at an angle to B the path is a helix whose pitch is the parallel speed times "
                                  "the period; Earth's field traps charged particles in the Van Allen belts and the "
                                  "aurora comes from them striking the atmosphere.")],
                  [drawing("d_circle", "m_field", "A positive charge circling in a field into the page; F points to the "
                                                  "centre.", mode="circle",
                           labels=["$\\vec{B}$ into page", "$\\vec{v}$", "$\\vec{F}$", "$r$"])])
