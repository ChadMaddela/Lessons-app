"""16.2 Maxwell's Equations and Electromagnetic Waves (University Physics Vol. 2, 16.2). Our own words; the book has no
numerical example here, so the charging-capacitor example and the plate exercise are ours (the book works the same
capacitor with symbols), with values in assets/up2/data/ch16.json, and every number on a slide is computed below. The
book prints the Ampere-Maxwell law with an extra epsilon_0 I term; we write it as its own earlier line does."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, lesson, sci, sf, slide

ID = "16.02"
TITLE = "Maxwell's Equations and Electromagnetic Waves"


def cap() -> dict:
    """Our example: a capacitor charging through a resistor; the displacement current equals the wire current."""
    o = data(16)["own"]["cap"]
    i0 = o["V0"] / o["R"]
    return {"V0": o["V0"], "R": sci(o["R"], 2), "Rk": sf(o["R"] / 1000, 2), "i0": sci(i0, 2),
            "i1": sci(i0 * math.exp(-1), 2)}


def plates() -> dict:
    """Our exercise: the displacement current from a field growing at a steady rate between plates."""
    k, o = data(16)["const"], data(16)["own"]["plates"]
    return {"eps": sci(k["eps0"], 3), "A": sf(o["A"], 2), "rate": sci(o["dEdt"], 2),
            "Id": sci(k["eps0"] * o["A"] * o["dEdt"], 2)}


def spec() -> dict:
    a, p = cap(), plates()
    slides = [
        slide("s01", "intro", "Maxwell's Equations and\nElectromagnetic Waves", 2,
              ("four equations hold all of electricity and magnetism, and together they predict light.",
               "what do a radio, a phone and a lamp have in common? (They all send out electromagnetic waves.)",
               "four rules, one wave."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one missing term in Ampère's law leads straight to light.", "can a magnetic field come from "
               "something other than a current? (Yes: a changing electric field.)", "fix, collect, predict."),
              [T("Explain the displacement current that Maxwell added to Ampère's law."),
               T("State Maxwell's four equations in words."),
               T("Explain why they predict electromagnetic waves.")]),

        slide("k01", "concepts", "A changing E field acts like a current", 3,
              ("while a capacitor charges, no charge crosses the gap, yet the field there grows. Maxwell treated that "
               "growing field as a current.", "does a magnetic field circle the gap? (Yes, just as around the wire.)",
               "changing E makes B."),
              [EQ("I_d = \\varepsilon_0\\frac{d\\Phi_E}{dt}, \\qquad \\Phi_E = EA"),
               EQ("\\oint \\vec{B}\\cdot d\\vec{s} = \\mu_0\\left(I + I_d\\right)"),
               T("$I_d$: displacement current; $\\Phi_E$: electric flux through the area $A$; "
                 "$\\varepsilon_0$: permittivity of free space.", "disp"),
               T("Between capacitor plates no charge flows, but $I_d$ equals the current in the wires.", "disp")]),
        slide("k02", "concepts", "Maxwell's equations: the electric field", 2,
              ("Gauss's law and Faraday's law are from earlier chapters.", "what makes an electric field? (Charges, "
               "and a changing magnetic field.)", "charges and changing B."),
              [EQ("\\oint \\vec{E}\\cdot d\\vec{A} = \\frac{Q_{\\mathrm{in}}}{\\varepsilon_0}, \\qquad "
                  "\\oint \\vec{E}\\cdot d\\vec{s} = -\\frac{d\\Phi_B}{dt}"),
               T("Gauss's law (left): field lines start and end on charges.", "maxwell"),
               T("Faraday's law (right): a changing magnetic flux makes a circling electric field.", "maxwell"),
               T("$Q_{\\mathrm{in}}$: charge inside a closed surface; $dA$: a small patch of that surface; $ds$: a "
                 "small step around a closed loop; $\\Phi_B$: magnetic flux.", "maxwell")]),
        slide("k03", "concepts", "Maxwell's equations: the magnetic field", 2,
              ("the second pair mirrors the first.", "is there a magnetic charge? (None has been found.)",
               "no magnetic charges; currents and changing E."),
              [EQ("\\oint \\vec{B}\\cdot d\\vec{A} = 0, \\qquad "
                  "\\oint \\vec{B}\\cdot d\\vec{s} = \\mu_0 I + \\mu_0\\varepsilon_0\\frac{d\\Phi_E}{dt}"),
               T("Gauss's law for magnetism (left): field lines have no ends (no magnetic charges).", "maxwell"),
               T("Ampère-Maxwell law (right): currents and a changing electric flux make a circling magnetic field.",
                 "maxwell"),
               T("$I$: current through the loop; $\\mu_0$: permeability of free space.", "maxwell")]),
        slide("k04", "concepts", "The prediction: electromagnetic waves", 3,
              ("each changing field makes the other, so the pair can keep going with no charges or wires.",
               "what speed did Maxwell find? (The measured speed of light.)", "fields that carry each other."),
              [T("A changing E makes a changing B, which makes a changing E, and so on: the pair travels as a wave.",
                 "wave"),
               T("Maxwell found the wave's speed equals the speed of light: light is an electromagnetic wave.",
                 "wave"),
               T("Hertz later made and detected such waves with sparks from an LC circuit, tuned to "
                 "$f_0 = 1/(2\\pi\\sqrt{LC})$ ($L$: inductance; $C$: capacitance).", "hertz")]),

        slide("e1a", "example", "Example 1: a charging capacitor", 1,
              ("our own example, with the book's set-up.", "when does the field between the plates change "
               "fastest? (Right after the switch closes.)", "the gap carries the same current as the wire."),
              [T(f"A battery of $V_0$ = {a['V0']} V charges a capacitor through a resistor $R$ = "
                 f"{a['Rk']} kΩ."),
               T("The current falls as $I = (V_0/R)\\,e^{-t/RC}$, and $I_d$ in the gap equals it."),
               T("Find $I_d$ at $t=0$, just after the switch closes, and at $t=RC$, one time constant later. "
                 "You do not need $C$ itself.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("the field grows fastest at the start, so the displacement current and its magnetic field are "
               "largest then.", "what happens to the magnetic field in the gap when the capacitor is full? "
               "(It vanishes.)", "biggest at the start."),
              [EQ(f"t = 0: \\quad I_d = \\frac{{V_0}}{{R}} = \\frac{{{a['V0']}}}{{{a['R']}}} = {a['i0']}\\;\\mathrm{{A}}",
                  answer=True),
               EQ(f"t = RC: \\quad I_d = \\frac{{V_0}}{{R}}e^{{-1}} = ({a['i0']})e^{{-1}} = {a['i1']}\\;\\mathrm{{A}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: a growing field", 2,
              ("our own exercise.", "what is the flux through the plates? (E times the area.)",
               "epsilon zero, times area, times rate."),
              [T(f"The field between two plates of area $A$ = {p['A']} m² grows at a steady rate "
                 f"$dE/dt = {p['rate']}$ V/(m·s)."),
               T("Find the displacement current between the plates.")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("even a fast-changing field gives only a modest current.", "which constant makes it small? "
               "(Epsilon zero.)", "epsilon zero times area times rate."),
              [EQ(f"I_d = \\varepsilon_0 A\\frac{{dE}}{{dt}} = ({p['eps']})({p['A']})({p['rate']}) = "
                  f"{p['Id']}\\;\\mathrm{{A}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the waves themselves.", "what did Maxwell add? (The displacement current.)",
               "four equations, one wave."),
              [T("$I_d = \\varepsilon_0\\,d\\Phi_E/dt$ completes Ampère's law."),
               T("Gauss (E and B), Faraday and Ampère-Maxwell are Maxwell's four equations."),
               T("Changing E and B fields carry each other as a wave at the speed of light.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the examples are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain Maxwell's correction of Ampère's law by including the displacement current.",
                   "State and apply Maxwell's equations in integral form.",
                   "Describe how the symmetry between changing electric and changing magnetic fields explains "
                   "Maxwell's prediction of electromagnetic waves.",
                   "Describe how Hertz confirmed Maxwell's prediction of electromagnetic waves."],
                  slides,
                  [claim("disp", "A changing electric flux acts as a displacement current I_d = epsilon_0 dPhi_E/dt in "
                                 "Ampere's law; in a charging capacitor it equals the wire current."),
                   claim("maxwell", "Maxwell's equations are Gauss's law for E and for B, Faraday's law and the "
                                    "Ampere-Maxwell law."),
                   claim("wave", "Changing electric and magnetic fields sustain each other as a wave travelling at "
                                 "the speed of light."),
                   claim("hertz", "Hertz produced and detected electromagnetic waves with spark-gap LC circuits "
                                  "resonating at f0 = 1/(2 pi sqrt(LC)).")],
                  [])
