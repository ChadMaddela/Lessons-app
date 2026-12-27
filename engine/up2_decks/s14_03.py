"""14.3 Self-Inductance and Inductors (University Physics Vol. 2, 14.3). Our own words; the 50-turn coil and the
tight-solenoid exercise are the book's (its N follows from length over wire diameter), the 1000-turn solenoid is ours,
with values in assets/up2/data/ch14.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, lesson, sci, sf, slide

ID = "14.03"
TITLE = "Self-Inductance and Inductors"


def _mu() -> tuple[float, str]:
    k = data(14)["const"]["k_mu"]
    return 4 * math.pi * k, f"4\\pi\\times 10^{{{round(math.log10(k))}}}"


def coil() -> dict:
    p = data(14)["coil"]
    rate = p["I"] / p["dt"]
    L = p["emf"] / rate
    return {"emf": sf(p["emf"], 2), "N": p["N"], "I": sf(p["I"], 2), "dt": sf(p["dt"], 2), "rate": sf(rate, 2),
            "L": sf(L, 2), "phi": sci(L * p["I"] / p["N"], 2)}


def solenoid() -> dict:
    o, (m, ms) = data(14)["own"], _mu()
    area = math.pi * o["sol_r"] ** 2
    return {"N": o["sol_N"], "l": sf(o["sol_l"], 2), "r": sf(o["sol_r"] * 100, 2), "A": sci(area, 3), "mu": ms,
            "L": sci(m * o["sol_N"] ** 2 * area / o["sol_l"], 2)}


def tight() -> dict:
    p, (m, ms) = data(14)["tight"], _mu()
    N = round(p["l_cm"] / p["d_cm"])
    A, l = p["A_cm2"] * 1e-4, p["l_cm"] / 100
    L = m * N ** 2 * A / l
    return {"d": sf(p["d_cm"], 2), "A": sf(p["A_cm2"], 2), "As": sci(A, 2), "l": sf(p["l_cm"], 2), "ls": sf(l, 2),
            "I": sf(p["I"], 2), "dt": sf(p["dt"], 2), "N": N, "mu": ms, "L": sci(L, 2),
            "rate": sf(p["I"] / p["dt"], 2), "emf": sci(L * p["I"] / p["dt"], 2)}


def spec() -> dict:
    cl, so, tg = coil(), solenoid(), tight()
    slides = [
        slide("s01", "intro", "Self-Inductance\nand Inductors", 2, ("a coil fights changes in its own current.",
              "why does a switch spark when a motor is turned off? (The coil tries to keep the current going.)",
              "a coil resists change."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("L tells how strongly a coil resists a change in its current.", "does an inductor resist current or "
               "the change in current? (The change.)", "L and its uses."),
              [T("Relate the rate of change of current to the emf it induces in the same circuit."),
               T("Find the inductance of a solenoid.")]),

        slide("k01", "concepts", "Self-inductance", 3,
              ("the coil's own changing flux induces an emf that opposes the change.", "what happens with a steady "
               "current? (No emf.)", "L times the rate of change."),
              [EQ("\\varepsilon = -L\\,\\frac{dI}{dt}, \\qquad L = \\frac{N\\Phi_m}{I}"),
               T("An inductor is a coil used for its $L$; it opposes changes in current, not current itself.", "self"),
               T("Unit: henry (H).", "self")]),
        slide("k02", "concepts", "Inductance of a solenoid", 2,
              ("more turns help twice: more flux and more turns to catch it.", "double the turns, same length? "
               "(Four times L.)", "N squared."),
              [EQ("L = \\frac{\\mu_0 N^2 A}{l}"),
               T("$N$: turns; $A$: cross-section; $l$: length.", "sol")]),

        slide("e1a", "example", "Example 1: a coil", 1,
              ("the book's example.", "what is the rate of change of current? (Current over time.)", "rate first."),
              [T(f"A {cl['N']}-turn coil's current rises steadily from zero to {cl['I']} A in {cl['dt']} s, and the "
                 f"induced emf is {cl['emf']} V."),
               T("Find $L$ and the flux through each turn at the final current.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("L is the emf per unit rate of change.", "is this a large inductance? (Moderate.)", "emf over rate."),
              [EQ(f"\\frac{{dI}}{{dt}} = \\frac{{{cl['I']}}}{{{cl['dt']}}} = {cl['rate']}\\;\\mathrm{{A/s}}, \\qquad "
                  f"L = \\frac{{|\\varepsilon|}}{{dI/dt}} = \\frac{{{cl['emf']}}}{{{cl['rate']}}} = {cl['L']}"
                  "\\;\\mathrm{H}", answer=True),
               EQ(f"\\Phi_m = \\frac{{LI}}{{N}} = \\frac{{({cl['L']})({cl['I']})}}{{{cl['N']}}} = {cl['phi']}"
                  "\\;\\mathrm{Wb}", answer=True)]),
        slide("e2a", "example", "Example 2: a solenoid", 1,
              ("our own example.", "what is A? (Pi r squared.)", "area first."),
              [T(f"A solenoid {so['l']} m long and {so['r']} cm in radius has {so['N']} turns. Find its inductance.")]),
        slide("e2b", "example", "Example 2: solution", 1,
              ("square the turns.", "and half as long, same turns? (Twice L.)", "mu0 N squared A over l."),
              [EQ(f"L = \\frac{{\\mu_0 N^2 A}}{{l}} = \\frac{{({so['mu']})({so['N']})^2({so['A']})}}{{{so['l']}}} = "
                  f"{so['L']}\\;\\mathrm{{H}}", answer=True)]),

        slide("y01", "example", "Your turn: a tight solenoid", 2,
              ("the book's exercise.", "how many turns fit? (Length over wire diameter.)", "count turns first."),
              [T(f"Wire {tg['d']} cm thick is wound tightly on a {tg['l']} cm tube of cross-section {tg['A']} cm²."),
               T(f"Find $L$, and the emf when the current falls steadily from {tg['I']} A to zero in {tg['dt']} s.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("one turn per wire thickness.", "would thinner wire raise L? (Yes: more turns.)", "N, L, then emf."),
              [EQ(f"N = \\frac{{{tg['l']}}}{{{tg['d']}}} = {tg['N']}, \\qquad L = \\frac{{({tg['mu']})({tg['N']})^2"
                  f"({tg['As']})}}{{{tg['ls']}}} = {tg['L']}\\;\\mathrm{{H}}", answer=True),
               EQ(f"|\\varepsilon| = L\\left|\\frac{{dI}}{{dt}}\\right| = ({tg['L']})({tg['rate']}) = {tg['emf']}"
                  "\\;\\mathrm{V}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the energy stored in an inductor.", "what does an inductor oppose? (Changes in current.)",
               "coils resist change."),
              [T("$\\varepsilon = -L\\,dI/dt$; $L = N\\Phi_m/I$, in henries."),
               T("Solenoid: $L = \\mu_0 N^2 A/l$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 and the exercise are the book's; "
               "example 2 is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Correlate the rate of change of current to the induced emf created by that current in the same "
                   "circuit.",
                   "Derive the self-inductance for a cylindrical solenoid.",
                   "Derive the self-inductance for a rectangular toroid."],
                  slides,
                  [claim("self", "A changing current induces an emf -L dI/dt in its own circuit, L = N Phi / I; an "
                                 "inductor opposes changes in current."),
                   claim("sol", "A long solenoid has L = mu0 N^2 A / l.")],
                  [])
