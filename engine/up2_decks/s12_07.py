"""12.7 Solenoids and Toroids (University Physics Vol. 2, 12.7). Our own words; the solenoid example is the book's,
the toroid exercise is ours, with values in assets/up2/data/ch12.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "12.07"
TITLE = "Solenoids and Toroids"


def _mu0() -> tuple[float, str]:
    k = data(12)["const"]["k_mu"]
    return 4 * math.pi * k, f"4\\pi\\times 10^{{{round(math.log10(k))}}}"


def solenoid() -> dict:
    """The book's example: a 14 cm solenoid of 300 turns carrying 0.41 A."""
    p, (m, ms) = data(12)["solenoid"], _mu0()
    n = p["N"] / (p["L_cm"] / 100)
    return {"N": p["N"], "d": sf(p["d_cm"], 2), "L": sf(p["L_cm"], 2), "Ls": sf(p["L_cm"] / 100, 2),
            "I": sf(p["I"], 2), "n": sci(n, 3), "B": sci(m * n * p["I"], 2), "mu": ms}


def toroid() -> dict:
    """Our exercise: a toroid of 500 turns."""
    o, k = data(12)["own"], data(12)["const"]["k_mu"]
    return {"N": o["tor_N"], "I": sf(o["tor_I"], 2), "r": sf(o["tor_r"] * 100, 2), "rs": sf(o["tor_r"], 2),
            "B": sci(2 * k * o["tor_N"] * o["tor_I"] / o["tor_r"], 2), "k2": sci(2 * k, 1)}


def spec() -> dict:
    sl, tr = solenoid(), toroid()
    slides = [
        slide("s01", "intro", TITLE, 2, ("coils of wire make strong, even fields.", "where are coils used? (Motors, "
              "MRI machines, door locks.)", "many loops add up."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("two coil shapes, one idea: Ampère's law.", "is the field inside a long coil even? (Nearly.)",
               "solenoid and toroid."),
              [T("Find the field inside a long solenoid."),
               T("Find the field inside a toroid.")]),

        slide("k01", "concepts", "Solenoid", 3,
              ("a long, tightly wound coil: strong even field inside, almost none outside.", "does the radius of the "
               "coil matter? (No, only turns per length.)", "turns per metre times current."),
              [EQ("B = \\mu_0 n I, \\qquad n = \\frac{N}{L}"),
               T("$n$: turns per metre. Inside the field is uniform and along the axis; outside it is nearly zero.",
                 "sol"),
               T("Right hand: fingers along $I$ in the turns, thumb along $\\vec{B}$.", "sol")], diagram="d_sol"),
        slide("k02", "concepts", "Toroid", 2,
              ("a solenoid bent into a ring: the field circles inside the ring.", "is the field the same across the "
               "ring? (No: weaker on the outer side.)", "a solenoid in a circle."),
              [EQ("B = \\frac{\\mu_0 N I}{2\\pi r}"),
               EQ(f"\\frac{{\\mu_0}}{{2\\pi}} = {sci(2 * data(12)['const']['k_mu'], 1)}\\;\\mathrm{{T}}\\cdot\\mathrm{{m/A}}"),
               T("$r$: distance from the centre of the ring. The field is inside the windings only.", "tor")],
              diagram="d_tor"),

        slide("e1a", "example", "Example 1: a solenoid", 1,
              ("the book's example.", "what do we find first? (Turns per metre.)", "n, then B."),
              [T(f"A solenoid {sl['L']} cm long and {sl['d']} cm across has {sl['N']} turns and carries {sl['I']} A."),
               T("Find the field inside it.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("the diameter is not needed.", "how could we double B? (Double the current or the turns per metre.)",
               "n times I times mu0."),
              [EQ(f"n = \\frac{{N}}{{L}} = \\frac{{{sl['N']}}}{{{sl['Ls']}\\;\\mathrm{{m}}}} = {sl['n']}"
                  "\\;\\mathrm{turns/m}"),
               EQ(f"B = \\mu_0 n I = ({sl['mu']})({sl['n']})({sl['I']}) = {sl['B']}\\;\\mathrm{{T}}", answer=True)]),

        slide("y01", "example", "Your turn: a toroid", 2,
              ("our own exercise.", "which formula? (The toroid one.)", "mu0 N I over two pi r."),
              [T(f"A toroid has {tr['N']} turns and carries {tr['I']} A."),
               T(f"Find $B$ inside the windings, {tr['r']} cm from its centre.")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("substitute mu0 over two pi from the toroid slide.", "and at a larger r? (Smaller B.)",
               "same as a long wire with N I."),
              [EQ(f"B = \\frac{{\\mu_0 N I}}{{2\\pi r}} = \\frac{{({tr['k2']})({tr['N']})({tr['I']})}}{{{tr['rs']}}} = "
                  f"{tr['B']}\\;\\mathrm{{T}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: magnetism in materials.", "field inside a solenoid? (mu0 n I.)", "coils make even fields."),
              [T("Solenoid: $B = \\mu_0 n I$ inside, about zero outside."),
               T("Toroid: $B = \\mu_0 N I/(2\\pi r)$ inside the windings.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 is the book's; the exercise is ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Establish a relationship for how the magnetic field of a solenoid varies with distance and current "
                   "by using both the Biot-Savart law and Ampère's law.",
                   "Establish a relationship for how the magnetic field of a toroid varies with distance and current "
                   "by using Ampère's law."],
                  slides,
                  [claim("sol", "Inside a long solenoid B = mu0 n I, uniform and along the axis; outside it is nearly "
                                "zero. The right-hand rule gives its direction."),
                   claim("tor", "Inside a toroid B = mu0 N I/(2 pi r), circling within the windings; outside it is "
                                "zero.")],
                  [drawing("d_sol", "m_source", "A solenoid with current I in its turns and the uniform field B inside.",
                           mode="solenoid", labels=["$\\vec{B}$", "$I$"]),
                   drawing("d_tor", "m_source", "A toroid: the field circles inside the windings at distance r from "
                                                "the centre.", mode="toroid", labels=["$\\vec{B}$", "$r$"])])
