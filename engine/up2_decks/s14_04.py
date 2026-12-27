"""14.4 Energy in a Magnetic Field (University Physics Vol. 2, 14.4). Our own words; the 0.040 H inductor exercise is
the book's, the solenoid energy check and energy-density exercise are ours, with values in
assets/up2/data/ch14.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, lesson, sci, sf, slide

ID = "14.04"
TITLE = "Energy in a Magnetic Field"


def _mu() -> tuple[float, str]:
    k = data(14)["const"]["k_mu"]
    return 4 * math.pi * k, f"4\\pi\\times 10^{{{round(math.log10(k))}}}"


def coil() -> dict:
    p = data(14)["coil"]
    L = p["emf"] / (p["I"] / p["dt"])
    return {"L": sf(L, 2), "I": sf(p["I"], 2), "U": sf(0.5 * L * p["I"] ** 2, 2)}


def solenoid() -> dict:
    o, (m, ms) = data(14)["own"], _mu()
    A, l, N, I = math.pi * o["sol_r"] ** 2, o["sol_l"], o["sol_N"], o["sol_I"]
    L = m * N ** 2 * A / l
    B = m * N / l * I
    u = B ** 2 / (2 * m)
    return {"N": N, "l": sf(l, 2), "r": sf(o["sol_r"] * 100, 2), "I": sf(I, 2), "L": sci(L, 3), "U": sci(0.5 * L * I ** 2, 2),
            "n": sci(N / l, 2), "B": sci(B, 2), "u": sci(u, 2), "V": sci(A * l, 2), "uV": sci(u * A * l, 2), "mu": ms}


def density() -> dict:
    o, (m, ms) = data(14)["own"], _mu()
    return {"B": sf(o["u_B"], 2), "u": sci(o["u_B"] ** 2 / (2 * m), 2), "mu": ms}


def spec() -> dict:
    cl, so, dn = coil(), solenoid(), density()
    slides = [
        slide("s01", "intro", TITLE, 2, ("building up a current in an inductor takes work; that energy sits in the "
              "magnetic field.", "where does the energy go when you switch on a coil? (Into its field.)",
              "fields store energy."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("two forms of one idea: energy in the inductor, energy per volume in the field.", "is there energy in "
               "empty space with a field? (Yes.)", "inductor and field energy."),
              [T("Find the energy stored in an inductor."),
               T("Use the energy density of a magnetic field.")]),

        slide("k01", "concepts", "Energy in an inductor", 3,
              ("like a capacitor's half C V squared.", "double the current? (Four times the energy.)",
               "half L I squared."),
              [EQ("U = \\tfrac{1}{2}LI^2"),
               T("This is the work done against the back emf while the current grows.", "en")]),
        slide("k02", "concepts", "Energy density", 2,
              ("the energy is spread through the field, most where B is strong.", "where is the energy of a solenoid? "
               "(Inside it.)", "stronger field, much more stored energy."),
              [EQ("u_m = \\frac{B^2}{2\\mu_0}"),
               T("$u_m$: energy per cubic metre.", "den"),
               T("Coaxial cable (a wire of radius $R_1$ inside a tube of radius $R_2$): adding up $u_m$ between them "
                 "gives $L/l = (\\mu_0/2\\pi)\\ln(R_2/R_1)$.", "den")]),

        slide("e1a", "example", "Example 1: the coil of 14.3", 1,
              ("the book's exercise.", "which formula? (Half L I squared.)", "one line."),
              [T(f"The {cl['L']} H coil of section 14.3 carries {cl['I']} A. How much energy does it store?")]),
        slide("e1b", "example", "Example 1: solution", 1,
              ("square the current, then halve.", "and at double the current? (Four times.)",
               "energy grows with current squared."),
              [EQ(f"U = \\tfrac{{1}}{{2}}LI^2 = \\tfrac{{1}}{{2}}({cl['L']})({cl['I']})^2 = {cl['U']}\\;\\mathrm{{J}}",
                  answer=True)]),
        slide("e2a", "example", "Example 2: two ways", 1,
              ("our own example: the solenoid of section 14.3.", "should both ways agree? (Yes.)",
               "inductor or field."),
              [T(f"The {so['N']}-turn solenoid ({so['l']} m long, radius {so['r']} cm, $L$ = ${so['L']}$ H) carries "
                 f"{so['I']} A."),
               T("Find the stored energy from $\\frac{1}{2}LI^2$, then from the field's energy density.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the field is uniform inside, so energy is density times volume.", "do they match? (Yes.)",
               "two routes, one answer."),
              [EQ(f"U = \\tfrac{{1}}{{2}}LI^2 = \\tfrac{{1}}{{2}}({so['L']})({so['I']}^2) = {so['U']}\\;\\mathrm{{J}}",
                  answer=True),
               T("$n = N/l$: turns per metre."),
               EQ(f"B = \\mu_0 n I = ({so['mu']})({so['n']})({so['I']}) = {so['B']}\\;\\mathrm{{T}}"),
               EQ(f"u_m = \\frac{{B^2}}{{2\\mu_0}} = {so['u']}\\;\\mathrm{{J/m^3}}"),
               EQ(f"U = u_m (Al) = ({so['u']})({so['V']}) = {so['uV']}\\;\\mathrm{{J}}", answer=True)]),

        slide("y01", "example", "Your turn: a strong field", 1,
              ("our own exercise.", "how big is a one-tesla field's energy? (Guess first.)", "field energy grows with B squared."),
              [T(f"Find the energy density of a {dn['B']} T magnetic field.")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("a strong field stores a lot of energy per cubic metre.", "why are big magnets dangerous to switch "
               "off fast? (Lots of energy released.)", "a strong magnet holds a lot of energy."),
              [EQ(f"u_m = \\frac{{B^2}}{{2\\mu_0}} = \\frac{{({dn['B']})^2}}{{2({dn['mu']})}} = {dn['u']}"
                  "\\;\\mathrm{J/m^3}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: circuits with a resistor and an inductor.", "energy in an inductor? (Half L I squared.)",
               "energy lives in the field."),
              [T("$U = \\frac{1}{2}LI^2$."),
               T("Field energy density $u_m = B^2/(2\\mu_0)$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 is the book's exercise; example 2 "
               "and the exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how energy can be stored in a magnetic field.",
                   "Derive the equation for energy stored in a coaxial cable given the magnetic energy density."],
                  slides,
                  [claim("en", "An inductor carrying current I stores energy L I^2 / 2, the work done against its back "
                               "emf while the current grew."),
                   claim("den", "A magnetic field stores energy B^2/(2 mu0) per unit volume; a coaxial cable has "
                                "L/l = (mu0/2 pi) ln(R2/R1).")],
                  [])
