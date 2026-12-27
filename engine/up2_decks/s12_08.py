"""12.8 Magnetism in Matter (University Physics Vol. 2, 12.8). Our own words; the dipole energy and iron-core
examples and the exercise are the book's (the iron fields are read from its magnetization graph), with values in
assets/up2/data/ch12.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, lesson, p10, sci, sf, slide

ID = "12.08"
TITLE = "Magnetism in Matter"


def _mu0() -> tuple[float, str]:
    k = data(12)["const"]["k_mu"]
    return 4 * math.pi * k, f"4\\pi\\times 10^{{{round(math.log10(k))}}}"


def dipole() -> dict:
    """The book's example: flipping an atomic moment in 1.0 T versus thermal energy at 300 K."""
    p, kB = data(12)["dipole"], data(12)["const"]["kB"]
    du, ut = 2 * p["mu"] * p["B"], kB * p["T"]
    return {"mu": sci(p["mu"], 2), "B": sf(p["B"], 2), "T": sf(p["T"], 3), "kB": sci(kB, 3), "dU": sci(du, 2),
            "UT": sci(ut, 2), "ratio": sf(ut / du, 2)}


def iron(i: int) -> dict:
    """The book's example (i = 0) and exercise (i = 1): a solenoid with an iron core."""
    p, (m, ms) = data(12)["iron"], _mu0()
    n = p["n_cm"] * 100
    b0 = m * n * p["I"][i]
    chi = p["B"][i] / b0 - 1
    return {"n": sci(n, 2), "ncm": sf(p["n_cm"], 2), "I": sf(p["I"][i], 2), "B0": sci(b0, 2), "B": sf(p["B"][i], 2),
            "chi": sci(chi, 2), "mu": ms}


def chis() -> dict:
    c = data(12)["chi"]
    return {k: sci(v, 2) for k, v in c.items() if not k.startswith("ferro")} | {
        "lo": p10(c["ferro_lo"]), "hi": p10(c["ferro_hi"])}


def spec() -> dict:
    dp, fe, fy, ch = dipole(), iron(0), iron(1), chis()
    slides = [
        slide("s01", "intro", TITLE, 2, ("atoms are tiny magnets; materials respond to a field in three ways.",
              "why does a magnet pick up iron but not aluminium? (Iron's atoms line up strongly.)",
              "materials can strengthen or weaken a field."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("three kinds of magnetic material.", "is water magnetic? (Very weakly, and it is pushed away.)",
               "para, dia, ferro."),
              [T("Tell paramagnetic, diamagnetic and ferromagnetic materials apart."),
               T("Use the susceptibility to find the field inside a material.")]),

        slide("k01", "concepts", "Susceptibility", 3,
              ("the material adds its own field to the applied field B0.", "what does a negative chi mean? (The "
               "material weakens the field.)", "chi tells how much the material adds."),
              [EQ("B = (1 + \\chi)\\,B_0"),
               T("$B_0$: field without the material (for example $\\mu_0 n I$ in a solenoid); χ: magnetic "
                 "susceptibility, no units.", "chi"),
               T("χ > 0: the field is strengthened; χ < 0: weakened.", "chi")]),
        slide("k02", "concepts", "Three kinds", 3,
              ("para: atoms line up a little; dia: a small opposite response; ferro: domains line up strongly.",
               "which kind makes a permanent magnet? (Ferromagnetic.)", "weak, opposite, strong."),
              [T(f"Paramagnetic: small χ > 0 (aluminium ${ch['aluminum']}$, liquid oxygen ${ch['oxygen_liquid']}$).",
                 "kinds"),
               T(f"Diamagnetic: small χ < 0 (bismuth ${ch['bismuth']}$, water ${ch['water']}$).",
                 "kinds"),
               T(f"Ferromagnetic: χ from ${ch['lo']}$ to ${ch['hi']}$ (iron, nickel, cobalt).", "kinds")]),
        slide("k03", "concepts", "Domains and hysteresis", 2,
              ("in iron, regions called domains line up with the field; some stay lined up when it is removed.",
               "why does a paper clip stay magnetized? (Its domains stay aligned.)", "iron remembers."),
              [T("Ferromagnets contain domains: small regions where all the atomic moments point the same way.",
                 "dom"),
               T("$B$ depends on the material's history (hysteresis); some alignment stays when $B_0$ is removed.",
                 "dom")]),

        slide("e1a", "example", "Example 1: one atom in a field", 1,
              ("the book's example: why paramagnetism is weak.", "which is bigger, magnetic or thermal energy? "
               "(Guess first.)", "compare two energies."),
              [T(f"An atom has moment μ = ${dp['mu']}$ A·m² in a field of {dp['B']} T at {dp['T']} K."),
               T("Compare the energy to flip it with the thermal energy $k_B T$ (Boltzmann constant $k_B$).")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("thermal jostling wins easily, so only a few atoms line up.", "what would help alignment? (Lower "
               "temperature or stronger field.)", "heat scrambles the atoms."),
              [EQ("U = -\\vec{\\mu}\\cdot\\vec{B}: \\text{ aligned } -\\mu B, \\text{ opposed } +\\mu B"),
               EQ(f"\\Delta U = 2\\mu B = 2({dp['mu']})({dp['B']}) = {dp['dU']}\\;\\mathrm{{J}}"),
               EQ(f"k_B T = ({dp['kB']})({dp['T']}) = {dp['UT']}\\;\\mathrm{{J}}"),
               EQ(f"\\frac{{k_B T}}{{\\Delta U}} \\approx {dp['ratio']}", answer=True)]),
        slide("e2a", "example", "Example 2: an iron core", 1,
              ("the book's example; the iron's B is read from a measured graph.", "will chi be large? (Iron: yes.)",
               "B0, then chi."),
              [T(f"A solenoid with {fe['ncm']} turns/cm carries {fe['I']} A. With an iron core, the measured field "
                 f"is {fe['B']} T."),
               T("Find $B_0$ (no core) and the susceptibility of the iron.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("divide the measured field by the empty-coil field.", "how many times stronger with iron? (Thousands.)",
               "B over B0, minus one."),
              [EQ(f"n = {fe['ncm']}\\;\\mathrm{{turns/cm}} = {fe['n']}\\;\\mathrm{{turns/m}}"),
               EQ(f"B_0 = \\mu_0 n I = ({fe['mu']})({fe['n']})({fe['I']}) = {fe['B0']}\\;\\mathrm{{T}}"),
               EQ(f"\\chi = \\frac{{B}}{{B_0}} - 1 = \\frac{{{fe['B']}}}{{{fe['B0']}}} - 1 = {fe['chi']}",
                  answer=True)]),

        slide("y01", "example", "Your turn: a smaller current", 2,
              ("the book's exercise.", "does chi stay the same for iron? (No: it depends on B0.)", "same steps."),
              [T(f"The same coil carries {fy['I']} A, and the iron core now gives {fy['B']} T."),
               T("Find $B_0$ and χ.")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("iron's chi changes with the field: it is not a constant.", "why? (Domains line up unevenly.)",
               "ferro chi varies."),
              [EQ(f"B_0 = ({fy['mu']})({fy['n']})({fy['I']}) = {fy['B0']}\\;\\mathrm{{T}}"),
               EQ(f"\\chi = \\frac{{{fy['B']}}}{{{fy['B0']}}} - 1 = {fy['chi']}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("end of chapter 12.", "which material makes the best electromagnet core? (Ferromagnetic.)",
               "three responses to a field."),
              [T("$B = (1+\\chi)B_0$: para χ small > 0, dia χ small < 0, ferro χ very large."),
               T("Ferromagnets have domains and hysteresis.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the examples and exercise are the book's.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Classify magnetic materials as paramagnetic, diamagnetic, or ferromagnetic, based on their "
                   "response to a magnetic field.",
                   "Sketch how magnetic dipoles align with the magnetic field in each type of substance.",
                   "Define hysteresis and magnetic susceptibility, which determines the type of magnetic material."],
                  slides,
                  [claim("chi", "In a material the field is B = (1 + chi) B0; chi > 0 strengthens and chi < 0 weakens "
                                "the applied field."),
                   claim("kinds", "Paramagnetic materials have small positive chi, diamagnetic small negative chi, "
                                  "and ferromagnetic very large chi."),
                   claim("dom", "Ferromagnets contain domains of aligned moments; their B depends on history "
                                "(hysteresis) and some alignment remains when the applied field is removed.")],
                  [])
