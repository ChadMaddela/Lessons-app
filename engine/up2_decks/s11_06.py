"""11.6 Force and Torque on a Current Loop (University Physics Vol. 2, 11.6). Our own words; the circular-loop example
is the book's, the coil exercise is ours, with values in assets/up2/data/ch11.json, and every number on a slide is
computed below. The book's short exercise swaps its answers; the slides follow tau = mu B sin(theta) and
U = -mu B cos(theta)."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "11.06"
TITLE = "Force and Torque on a Current Loop"


def loop() -> dict:
    """The book's example: a circular loop at an angle to a uniform field."""
    p = data(11)["loop"]
    mu = p["I"] * math.pi * p["r"] ** 2
    a = math.radians(p["angle"])
    return {"r": sf(p["r"] * 100, 2), "I": sf(p["I"] * 1000, 2), "B": sf(p["B"], 2), "a": sf(p["angle"], 2),
            "Is": sci(p["I"], 2), "rs": sf(p["r"], 2), "mu": sci(mu, 2), "tau": sci(mu * p["B"] * math.sin(a), 2),
            "U": sci(-mu * p["B"] * math.cos(a), 2)}


def turn() -> dict:
    """Our exercise: a rectangular coil of many turns; its largest torque."""
    o = data(11)["own"]
    area = o["coil_a_cm"] * o["coil_b_cm"] * 1e-4
    mu = o["coil_N"] * o["coil_I"] * area
    return {"N": str(o["coil_N"]), "a": sf(o["coil_a_cm"], 2), "b": sf(o["coil_b_cm"], 2), "I": sf(o["coil_I"], 2),
            "B": sf(o["coil_B"], 2), "A": sci(area, 2), "mu": sf(mu, 2), "tau": sci(mu * o["coil_B"], 2)}


def spec() -> dict:
    lp, ty = loop(), turn()
    slides = [
        slide("s01", "intro", "Force and Torque\non a Current Loop", 2, ("a loop in a field feels no net push but does feel a twist: that is a "
              "motor.", "what turns a motor's shaft? (Torque on its coils.)", "no push, but a twist."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("net force, net torque, then the magnetic moment that sums it up.", "can forces that cancel still "
               "twist? (Yes: a couple.)", "force, torque, moment."),
              [T("Find the net force on a current loop in a uniform field."),
               T("Find the torque on the loop."),
               T("Define the magnetic dipole moment.")]),

        slide("k01", "concepts", "Magnetic moment", 3,
              ("a current loop behaves like a small bar magnet; its moment points by the right-hand rule.",
               "more turns: bigger or smaller moment? (Bigger.)", "mu = N I A."),
              [T("Curl the fingers along the current; the thumb gives $\\vec{\\mu}$.", "moment"),
               EQ("\\vec{\\mu} = NIA\\,\\hat{n}"),
               T("$N$: number of turns; $A$: loop area; $\\hat{n}$: unit vector along the thumb.", "moment"),
               T("In a uniform field the forces on the sides cancel: no net force.", "moment")]),
        slide("k02", "concepts", "Torque", 3,
              ("equal and opposite forces on two sides form a couple that turns the loop toward B.", "when is the "
               "torque largest? (Moment perpendicular to B.)", "mu cross B."),
              [EQ("\\vec{\\tau} = \\vec{\\mu}\\times\\vec{B}, \\qquad \\tau = \\mu B\\sin\\theta"),
               T("θ: the angle between $\\vec{\\mu}$ and $\\vec{B}$; ⊙ out of the page, ⊗ into it.", "torque"),
               T("The torque turns $\\vec{\\mu}$ toward $\\vec{B}$; it is largest when $\\vec{\\mu} \\perp \\vec{B}$, zero when aligned.",
                 "torque")], diagram="d_loop"),
        slide("k03", "concepts", "Energy", 2,
              ("the loop has least energy when its moment lines up with B.", "highest energy? (Pointing against "
               "B.)", "aligned is lowest."),
              [EQ("U = -\\vec{\\mu}\\cdot\\vec{B} = -\\mu B\\cos\\theta"),
               T("Lowest $U$ when aligned with $\\vec{B}$; highest when opposite.", "energy")]),

        slide("e1a", "example", "Example 1: a circular loop", 1,
              ("the book's example.", "what is the area of a circle? (Pi r squared.)", "mu, then tau and U."),
              [T(f"A loop of radius {lp['r']} cm carries {lp['I']} mA in a {lp['B']} T field."),
               T(f"Its moment is at {lp['a']}° to the field. Find μ, the torque and the energy.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("centimetres and milliamperes into SI first.", "is U negative or positive here? (Negative: nearly "
               "aligned.)", "mu, tau, U."),
              [EQ(f"\\mu = I\\pi r^2 = ({lp['Is']})\\pi({lp['rs']})^2 = {lp['mu']}\\;\\mathrm{{A}}\\cdot\\mathrm{{m}}^2",
                  answer=True),
               EQ(f"\\tau = \\mu B\\sin\\theta = ({lp['mu']})({lp['B']})\\sin {lp['a']}^{{\\circ}} = {lp['tau']}\\;\\mathrm{{N}}\\cdot\\mathrm{{m}}", answer=True),
               EQ(f"U = -\\mu B\\cos\\theta = -({lp['mu']})({lp['B']})\\cos {lp['a']}^{{\\circ}} = {{{lp['U']}}}\\;\\mathrm{{J}}", answer=True)]),

        slide("y01", "example", "Your turn: a motor coil", 2,
              ("our own exercise.", "at what angle is the torque largest? (Ninety degrees.)", "mu = N I A."),
              [T(f"A coil of {ty['N']} turns, {ty['a']} cm × {ty['b']} cm, carries {ty['I']} A in a {ty['B']} T "
                 "field."),
               T("Find its magnetic moment and the largest torque on it.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("square centimetres into square metres first.", "how could you double the torque? (Double N, I, A "
               "or B.)", "N I A, then times B."),
              [EQ(f"\\mu = NIA = ({ty['N']})({ty['I']})({ty['A']}) = {ty['mu']}\\;\\mathrm{{A}}\\cdot\\mathrm{{m}}^2",
                  answer=True),
               EQ(f"\\tau_{{\\mathrm{{max}}}} = \\mu B = {ty['tau']}\\;\\mathrm{{N}}\\cdot\\mathrm{{m}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the Hall effect, a sideways voltage in a conductor.", "net force on a loop in uniform B? "
               "(Zero.)", "tau = mu cross B."),
              [T("$\\vec{\\mu} = NIA\\,\\hat{n}$; no net force in a uniform field."),
               T("$\\tau = \\mu B\\sin\\theta$; $U = -\\mu B\\cos\\theta$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 is the book's; the exercise is ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Evaluate the net force on a current loop in an external magnetic field.",
                   "Evaluate the net torque on a current loop in an external magnetic field.",
                   "Define the magnetic dipole moment of a current loop."],
                  slides,
                  [claim("moment", "A current loop has magnetic dipole moment mu = N I A along its normal by the "
                                   "right-hand rule; in a uniform field the net force on it is zero."),
                   claim("torque", "The torque on a current loop is tau = mu x B, of size mu B sin(theta): largest when "
                                   "the moment is perpendicular to B and zero when aligned or opposite."),
                   claim("energy", "The potential energy is U = -mu . B: lowest when the moment is aligned with B and "
                                   "highest when opposite.")],
                  [drawing("d_loop", "m_field", "A current loop seen edge-on in a field to the right; equal and opposite "
                                                "forces turn its moment toward B.", mode="loop",
                           labels=["$\\vec{B}$", "$\\vec{\\mu}$", "$\\theta$", "$\\vec{F}$"])])
