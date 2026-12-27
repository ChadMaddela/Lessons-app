"""15.5 Power in an AC Circuit (University Physics Vol. 2, 15.5). Our own words; the generator example, its rms-voltage
exercise and the meter exercise are the book's (the book prints the power as 0.801 W; it is 0.800 W), with values in
assets/up2/data/ch15.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, lesson, sci, sf, slide

ID = "15.05"
TITLE = "Power in an AC Circuit"


def gen() -> dict:
    p = data(15)["power"]
    xl, xc = p["w"] * p["L"], 1 / (p["w"] * p["C"])
    z = math.hypot(p["R"], xl - xc)
    vrms = p["V0"] / math.sqrt(2)
    irms = vrms / z
    return {"V0": sf(p["V0"], 3), "w": sci(p["w"], 3), "Ls": sci(p["L"], 3), "Cs": sci(p["C"], 3), "R": sf(p["R"], 3),
            "Vrms": sf(vrms, 3), "XL": sf(xl, 3), "XC": sf(xc, 3), "Z": sf(z, 3), "cos": sf(p["R"] / z, 3),
            "Irms": sf(irms, 3), "P": sf(irms ** 2 * p["R"], 3), "VR": sf(irms * p["R"], 3), "VL": sf(irms * xl, 3),
            "VC": sf(irms * xc, 3)}


def meter() -> dict:
    p = data(15)["meter"]
    return {"f": p["f"], "Vrms": sf(p["Vrms"], 3), "V0": sf(p["Vrms"] * math.sqrt(2), 3), "wpi": 2 * p["f"]}


def spec() -> dict:
    g, m = gen(), meter()
    slides = [
        slide("s01", "intro", TITLE, 2, ("on ac, energy flows into capacitors and inductors and comes back; only the "
              "resistor keeps it.", "where does the electricity bill's energy go? (Mostly heat and work in "
              "resistive parts.)", "only R uses energy."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("average power uses rms values and one extra factor.", "what is that factor? (The power factor, cos "
               "phi.)", "rms and power factor."),
              [T("Find the average power of an ac circuit from rms current and voltage."),
               T("Use the power factor $\\cos\\phi$.")]),

        slide("k01", "concepts", "Average power", 3,
              ("the power swings within each cycle; we want its average.", "what is cos phi for a pure resistor? "
               "(One.)", "rms times rms times cos phi."),
              [EQ("P_{\\mathrm{ave}} = I_{\\mathrm{rms}}V_{\\mathrm{rms}}\\cos\\phi, \\qquad \\cos\\phi = \\frac{R}{Z}"),
               T("$\\cos\\phi$: power factor. A pure capacitor or inductor has $\\phi = \\pm\\pi/2$, so it takes no "
                 "average power.", "pow")]),
        slide("k02", "concepts", "Only the resistor", 2,
              ("the same answer, written with the resistor alone.", "why only R? (C and L give back what they "
               "store.)", "I rms squared R."),
              [EQ("P_{\\mathrm{ave}} = I_{\\mathrm{rms}}^2 R"),
               T("Each part's rms voltage is $I_{\\mathrm{rms}}$ times its own $R$ or $X$.", "pow")]),

        slide("e1a", "example", "Example 1: a generator's output", 1,
              ("the book's example.", "what is the rms voltage? (Peak over root two.)", "rms, Z, then power."),
              [T(f"$v(t) = ({g['V0']}\\ \\mathrm{{V}})\\sin[({g['w']}\\ \\mathrm{{rad/s}})t]$ drives, in series:"),
               T(f"$L$ = ${g['Ls']}$\u00a0H, $C$ = ${g['Cs']}$\u00a0F, $R$ = {g['R']}\u00a0Ω."),
               T("Find the rms voltage, the impedance and the average power.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("the reactances partly cancel, so Z is only a little more than R.", "what is the power factor? (R over Z.)",
               "rms, Z, then I squared R."),
              [EQ(f"V_{{\\mathrm{{rms}}}} = \\frac{{{g['V0']}}}{{\\sqrt{{2}}}} = {g['Vrms']}\\;\\mathrm{{V}}", answer=True),
               EQ(f"X_L = {g['XL']}\\;\\Omega, \\quad X_C = {g['XC']}\\;\\Omega, \\quad Z = \\sqrt{{{g['R']}^2 + "
                  f"({g['XL']} - {g['XC']})^2}} = {g['Z']}\\;\\Omega", answer=True),
               EQ(f"I_{{\\mathrm{{rms}}}} = \\frac{{V_{{\\mathrm{{rms}}}}}}{{Z}} = {g['Irms']}\\;\\mathrm{{A}}, \\qquad "
                  f"P_{{\\mathrm{{ave}}}} = I_{{\\mathrm{{rms}}}}^2 R = ({g['Irms']}^2)({g['R']}) = {g['P']}\\;\\mathrm{{W}}",
                  answer=True)]),
        slide("e1c", "example", "Example 1: power factor", 2,
              ("the same power, found the other way.", "does the current lead or lag here? (Lead: the capacitor "
               "wins.)", "R over Z."),
              [EQ(f"\\cos\\phi = \\frac{{R}}{{Z}} = \\frac{{{g['R']}}}{{{g['Z']}}} = {g['cos']}", answer=True),
               EQ(f"P_{{\\mathrm{{ave}}}} = I_{{\\mathrm{{rms}}}}V_{{\\mathrm{{rms}}}}\\cos\\phi = ({g['Irms']})"
                  f"({g['Vrms']})({g['cos']}) = {g['P']}\\;\\mathrm{{W}}"),
               T("$X_C > X_L$, so $\\phi < 0$: the current leads the voltage.")]),
        slide("e2a", "example", "Example 2: each part's voltage", 1,
              ("the book's exercise on the same circuit.", "will the three voltages add up to the source? (No.)",
               "current first."),
              [T("For the circuit of Example 1, find the rms voltage across $R$, $C$ and $L$.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("the parts' voltages peak at different times, so they need not add to the source's.", "which is "
               "biggest? (The capacitor's.)", "same current, different X."),
              [EQ(f"I_{{\\mathrm{{rms}}}} = \\frac{{{g['Vrms']}}}{{{g['Z']}}} = {g['Irms']}\\;\\mathrm{{A}}"),
               EQ(f"V_R = {g['VR']}\\;\\mathrm{{V}}, \\quad V_C = {g['VC']}\\;\\mathrm{{V}}, \\quad V_L = {g['VL']}"
                  "\\;\\mathrm{V}", answer=True),
               T(f"$V_C$ and $V_L$ are each larger than the source's {g['Vrms']} V; the three do not add up "
                 "because they peak at different times.")]),

        slide("y01", "example", "Your turn: reading a meter", 1,
              ("the book's exercise.", "does a meter show peak or rms? (Rms.)", "peak from rms."),
              [T(f"An ac voltmeter across a {m['f']} Hz generator reads {m['Vrms']} V. Write the generator's emf "
                 "$v(t)$.")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("multiply the reading by root two to get the peak.", "what is omega? (Two pi times the frequency.)",
               "rms times root two."),
              [EQ(f"V_0 = \\sqrt{{2}}({m['Vrms']}) = {m['V0']}\\;\\mathrm{{V}}, \\qquad \\omega = 2\\pi({m['f']}) = "
                  f"{m['wpi']}\\pi\\;\\mathrm{{rad/s}}", answer=True),
               EQ(f"v(t) = ({m['V0']}\\;\\mathrm{{V}})\\sin {m['wpi']}\\pi t", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the frequency at which the current is largest.", "power factor? (R over Z.)",
               "only the resistor uses energy."),
              [T("$P_{\\mathrm{ave}} = I_{\\mathrm{rms}}V_{\\mathrm{rms}}\\cos\\phi = I_{\\mathrm{rms}}^2 R$."),
               T("$\\cos\\phi = R/Z$; C and L take no average power.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the examples and exercise are the book's.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe how average power from an ac circuit can be written in terms of peak current and voltage "
                   "and of rms current and voltage.",
                   "Determine the relationship between the phase angle of the current and voltage and the average "
                   "power, known as the power factor."],
                  slides,
                  [claim("pow", "The average power of an ac circuit is I_rms V_rms cos(phi) = I_rms^2 R, with power "
                                "factor cos(phi) = R/Z; capacitors and inductors take no average power.")],
                  [])
