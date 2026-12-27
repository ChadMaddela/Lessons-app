"""14.2 Mutual Inductance (University Physics Vol. 2, 14.2). Our own words; the solenoid-and-coil example and its
exercise are the book's, with values in assets/up2/data/ch14.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, lesson, sci, sf, slide

ID = "14.02"
TITLE = "Mutual Inductance"


def mutual() -> dict:
    p, k = data(14)["mutual"], data(14)["const"]["k_mu"]
    m = 4 * math.pi * k * p["N1"] * p["N2"] * math.pi * p["R1"] ** 2 / p["l1"]
    w = p["w_pi"] * math.pi
    return {"N1": p["N1"], "N2": p["N2"], "l": sf(p["l1"] * 100, 3), "ls": sf(p["l1"], 3), "R": sf(p["R1"] * 100, 3),
            "Rs": sf(p["R1"], 3), "dI": sf(p["dIdt"], 3), "M": sci(m, 3), "emf": sci(m * p["dIdt"], 3),
            "I0": sf(p["I0"], 2), "wpi": p["w_pi"], "emax": sci(m * p["I0"] * w, 3),
            "mu": f"4\\pi\\times 10^{{{round(math.log10(k))}}}"}


def spec() -> dict:
    mt = mutual()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a changing current in one coil makes an emf in a nearby coil: the idea "
              "behind transformers and phone chargers.", "how does a phone charge without a plug touching it? "
              "(One coil induces current in another.)", "one coil drives another."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one number, M, links two coils.", "does a steady current in coil 1 make an emf in coil 2? (No.)",
               "M links two coils."),
              [T("Relate the emf in one circuit to the changing current in another."),
               T("Describe when mutual inductance is wanted and when it is not.")]),

        slide("k01", "concepts", "Mutual inductance", 3,
              ("coil 1's changing current changes the flux through coil 2; the emf's sign also depends on which way "
               "the coils are wound.", "if coil 1's current changes twice as fast? (Twice the emf.)",
               "M times the rate of change."),
              [EQ("\\varepsilon_2 = -M\\,\\frac{dI_1}{dt}, \\qquad M = \\frac{N_2 \\Phi_{21}}{I_1}"),
               T("$\\Phi_{21}$: flux through one turn of coil 2 due to coil 1.", "mut"),
               T("$M_{21} = M_{12}$: coil 1 acting on coil 2 gives the same $M$ as coil 2 acting on coil 1.", "mut"),
               T("Unit: henry, 1 H = 1 V·s/A.", "mut")]),
        slide("k02", "concepts", "Wanted and unwanted", 2,
              ("transformers need large M; nearby wires should have small M.", "how do heater coils avoid it? "
               "(Wound in opposite directions.)", "use it or cancel it."),
              [T("Wanted: transformers, wireless chargers, induction cooktops.", "use"),
               T("Unwanted: stray emfs in nearby circuits; winding coils in opposite directions cancels it.", "use")]),

        slide("e1a", "example", "Example 1: a coil around a solenoid", 1,
              ("the book's example.", "does the outer coil's radius matter? (No: the field is only inside the "
               "solenoid.)", "flux is the solenoid's."),
              [T(f"A solenoid of {mt['N1']} turns, {mt['l']} cm long and {mt['R']} cm in radius sits inside a "
                 f"{mt['N2']}-turn coil."),
               T(f"Find $M$, and the emf in the coil when the solenoid's current changes at {mt['dI']} A/s.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("the solenoid's field times its area gives the flux through each outer turn.", "why the minus sign? "
               "(The emf opposes the change.)", "M, then emf."),
              [EQ(f"M = \\frac{{\\mu_0 N_1 N_2 \\pi R_1^2}}{{l_1}} = \\frac{{({mt['mu']})({mt['N1']})({mt['N2']})"
                  f"\\pi({mt['Rs']}^2)}}{{{mt['ls']}}} = {mt['M']}\\;\\mathrm{{H}}", answer=True),
               EQ(f"\\varepsilon_2 = -M\\frac{{dI_1}}{{dt}} = -({mt['M']})({mt['dI']}) = -{mt['emf']}\\;\\mathrm{{V}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: an AC current", 2,
              ("the book's exercise.", "when is the rate of change largest? (When the sine crosses zero.)",
               "peak rate is I0 omega."),
              [T(f"The solenoid of Example 1 carries $I = ({mt['I0']}\\ \\mathrm{{A}})\\sin({mt['wpi']}\\pi t)$, with "
                 "$t$ in seconds."),
               T(f"Compare with $I = I_0\\sin\\omega t$: $I_0$ = {mt['I0']} A, ω = {mt['wpi']}π rad/s. Find the "
                 "largest emf in the outer coil.")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("dI/dt peaks at I0 times omega.", "and at double the frequency? (Double the emf.)",
               "the faster the current swings, the bigger the push in the other coil."),
              [EQ(f"\\varepsilon_{{\\mathrm{{max}}}} = M I_0 \\omega = ({mt['M']})({mt['I0']})({mt['wpi']}\\pi) = "
                  f"{mt['emax']}\\;\\mathrm{{V}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: self-inductance, a coil acting on itself.", "unit of M? (The henry.)", "coils talk through M."),
              [T("$\\varepsilon_2 = -M\\,dI_1/dt$; $M$ in henries, the same both ways."),
               T("Solenoid in a coil: $M = \\mu_0 N_1 N_2 \\pi R_1^2/l_1$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the example and exercise are the book's.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Correlate two nearby circuits that carry time-varying currents with the emf induced in each "
                   "circuit.",
                   "Describe examples in which mutual inductance may or may not be desirable."],
                  slides,
                  [claim("mut", "The emf in coil 2 is -M dI1/dt, with M = N2 Phi21 / I1 the same in both directions; "
                                "the unit is the henry (V s/A)."),
                   claim("use", "Mutual inductance is used in transformers and wireless chargers; stray coupling is "
                                "reduced by counter-winding coils.")],
                  [])
