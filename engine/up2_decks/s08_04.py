"""8.4 Energy Stored in a Capacitor (University Physics Vol. 2, 8.4). Our own words; the network and defibrillator
examples are the book's, the exercise is ours, with values in assets/up2/data/ch08.json, and every number on a slide
is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "08.04"
TITLE = "Energy Stored in a Capacitor"


def network() -> dict:
    """The book's 12/2/4 uF network on 12 V: energy in each capacitor (uF x V^2 gives uJ)."""
    n = data(8)["net"]
    c1, c2, c3 = n["C_uF"]
    v = n["V"]
    c23 = c2 + c3
    ceq = 1 / (1 / c1 + 1 / c23)
    q = ceq * v
    v1, v23 = q / c1, q / c23
    u = [0.5 * c1 * v1 ** 2, 0.5 * c2 * v23 ** 2, 0.5 * c3 * v23 ** 2]
    return {"c1": sf(c1, 3), "c2": sf(c2, 2), "c3": sf(c3, 2), "V": sf(v, 3), "C": sf(ceq, 2), "V1": sf(v1, 2),
            "V23": sf(v23, 2), "U": [sf(x, 2) for x in u], "Ut": sf(sum(u), 2), "Uc": sf(0.5 * ceq * v ** 2, 2)}


def defib() -> dict:
    """The book's defibrillator: C = 2U/V^2."""
    p = data(8)["defib"]
    cap = 2 * p["U"] / p["V"] ** 2
    return {"U": sf(p["U"], 3), "V": sf(p["V"] / 1000, 3), "C": sf(cap * 1e6, 3)}


def turn() -> dict:
    """Our exercise: energy and charge of one capacitor on a battery."""
    o = data(8)["own"]
    cap, v = o["en_C_uF"], o["en_V"]
    return {"C": sf(cap, 3), "V": sf(v, 3), "U": sf(0.5 * cap * 1e-6 * v ** 2 * 1000, 3), "Q": sf(cap * v, 3)}


def spec() -> dict:
    nw, df, ty = network(), defib(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("charging a capacitor takes work; that work is stored as energy.",
              "where does a camera flash get its burst? (A charged capacitor.)", "a capacitor stores energy."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one formula in three forms, plus energy per volume.", "what do you need to know? (Any two of Q, C "
               "and V.)", "U from C and V."),
              [T("Find the energy stored in a capacitor."),
               T("Find the energy stored in a network of capacitors."),
               T("Relate the energy to the electric field between the plates.")]),

        slide("k01", "concepts", "Stored energy", 3,
              ("each bit of charge is pushed against the voltage already there; adding it all up gives one half.",
               "if V doubles, what happens to U? (Four times.)", "U is half C V squared."),
              [T("Work done while charging is stored as energy $U$:", "u_cap"),
               EQ("U = \\frac{1}{2}CV^2 = \\frac{Q^2}{2C} = \\frac{1}{2}QV"),
               T("Use whichever form matches what you know.", "u_cap")]),
        slide("k02", "concepts", "Energy in the field", 2,
              ("the energy sits in the field between the plates.", "where is the energy stored? (In the "
               "field.)", "more field, more energy."),
              [T("Energy per unit volume (energy density) in a field $E$:", "u_density"),
               EQ("u_E = \\frac{1}{2}\\varepsilon_0 E^2"),
               T("$\\varepsilon_0$ is the permittivity of free space.", "u_density"),
               T("Check for plates: $u_E \\times Ad = \\tfrac{1}{2}\\varepsilon_0 (V/d)^2 Ad = \\tfrac{1}{2}CV^2$.",
                 "u_density")]),

        slide("e1a", "example", "Example 1: energy in a network", 1,
              ("the book's network from section 8.3.", "which capacitor do you think stores the most? (Check "
               "after.)", "use each V from 8.3."),
              [T(f"$C_1$ = {nw['c1']}\u00a0μF in series with $C_2$ = {nw['c2']}\u00a0μF and $C_3$ = {nw['c3']}\u00a0μF "
                 f"in parallel, on {nw['V']}\u00a0V."),
               T(f"From 8.3: $V_1$ = {nw['V1']} V, $V_2 = V_3$ = {nw['V23']} V. Find each $U$.")],
              diagram="d_net"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("same formula for each; microfarads times volts squared give microjoules; the total matches the one "
               "equivalent capacitor.", "does the total equal "
               "half C V squared for the whole? (Yes.)", "add the energies."),
              [EQ(f"U_1 = \\tfrac{{1}}{{2}}({nw['c1']})({nw['V1']})^2 = {nw['U'][0]}\\;\\mu\\mathrm{{J}}"),
               EQ(f"U_2 = \\tfrac{{1}}{{2}}({nw['c2']})({nw['V23']})^2 = {nw['U'][1]}\\;\\mu\\mathrm{{J}}, \\quad "
                  f"U_3 = \\tfrac{{1}}{{2}}({nw['c3']})({nw['V23']})^2 = {nw['U'][2]}\\;\\mu\\mathrm{{J}}"),
               EQ(f"U = U_1 + U_2 + U_3 = {nw['Ut']}\\;\\mu\\mathrm{{J}}", answer=True),
               EQ(f"\\text{{Check: }} \\tfrac{{1}}{{2}}CV^2 = \\tfrac{{1}}{{2}}({nw['C']})({nw['V']})^2 = {nw['Uc']}"
                  "\\;\\mu\\mathrm{J}")]),
        slide("e2a", "example", "Example 2: a defibrillator", 1,
              ("the book's example: a big capacitor dumps its energy through the chest.", "which form of the "
               "formula fits? (U and V known: half C V squared.)", "solve for C."),
              [T(f"A defibrillator stores {df['U']} J at {df['V']} kV."),
               T("Find its capacitance.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("rearrange, then put in the numbers in base units.", "is that a big capacitor? (Yes, microfarads "
               "at kilovolts.)", "C is two U over V squared."),
              [EQ("C = \\frac{2U}{V^2}"),
               EQ(f"C = \\frac{{2({df['U']})}}{{({df['V']}\\times 10^{{3}})^2}} = {df['C']}\\;\\mu\\mathrm{{F}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: one capacitor", 2,
              ("our own exercise.", "which two forms do you need? (Half C V squared, and Q = CV.)",
               "U and Q from C and V."),
              [T(f"A {ty['C']} μF capacitor is charged by a {ty['V']} V battery."),
               T("Find the stored energy and the charge.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("put microfarads in as farads.", "check with half Q V: same? (Yes.)", "half C V squared."),
              [EQ(f"U = \\tfrac{{1}}{{2}}({ty['C']}\\times 10^{{-6}})({ty['V']})^2 = {ty['U']}\\;\\mathrm{{mJ}}",
                  answer=True),
               EQ(f"Q = CV = {ty['Q']}\\;\\mu\\mathrm{{C}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: what happens when we fill the gap with an insulator.", "three forms of U? (Half C V squared, Q "
               "squared over two C, half Q V.)", "energy lives in the field."),
              [T("$U = \\tfrac{1}{2}CV^2 = Q^2/2C = \\tfrac{1}{2}QV$."),
               T("Energy density in a field: $u_E = \\tfrac{1}{2}\\varepsilon_0 E^2$."),
               T("A network's energy is the sum over its capacitors.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 and 2 are the book's; the "
               "exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how energy is stored in a capacitor.",
                   "Use energy relations to determine the energy stored in a capacitor network."],
                  slides,
                  [claim("u_cap", "The energy stored in a capacitor equals the work done charging it: U = CV^2/2 = "
                                  "Q^2/(2C) = QV/2."),
                   claim("u_density", "The energy density of an electric field in vacuum is u_E = eps0 E^2 / 2.")],
                  [drawing("d_net", "e_caps", "Example 1: C1 in series with C2 and C3 in parallel.", mode="network",
                           labels=["$C_1$", "$C_2$", "$C_3$"], battery="$V$")])
