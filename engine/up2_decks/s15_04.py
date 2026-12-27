"""15.4 RLC Series Circuits with AC (University Physics Vol. 2, 15.4). Our own words; the example is the book's, the
low-frequency exercise is ours, with values in assets/up2/data/ch15.json, and every number on a slide is computed
below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "15.04"
TITLE = "RLC Series Circuits with AC"


def solve(f: float) -> dict:
    p = data(15)["rlc"]
    w = 2 * math.pi * f
    xc, xl = 1 / (w * p["C"]), w * p["L"]
    z = math.hypot(p["R"], xl - xc)
    phi = math.atan((xl - xc) / p["R"])
    return {"f": f, "fpi": 2 * f, "V0": sf(p["V0"], 3), "R": sf(p["R"], 3), "Ls": sci(p["L"], 3), "Cs": sci(p["C"], 3),
            "XC": sf(xc, 3), "XL": sf(xl, 3), "Z": sf(z, 3), "I0": sci(p["V0"] / z, 3), "phi": sf(phi, 3),
            "xc": xc, "xl": xl, "r": p["R"]}


def spec() -> dict:
    a = solve(data(15)["rlc"]["f"])
    b = solve(data(15)["own"]["rlc_f"])
    slides = [
        slide("s01", "intro", "RLC Series Circuits\nwith AC", 2, ("put R, L and C in one loop and their effects "
              "combine, but not by simple adding.", "why can't we just add R, X_L and X_C? (Their voltages peak at "
              "different times.)", "combine with a right triangle."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("impedance plays the role of resistance for the whole circuit.", "what unit is impedance? (Ohms.)",
               "impedance and phase."),
              [T("Find the impedance of a series RLC circuit and its current amplitude."),
               T("Find the phase angle between the current and the source voltage.")]),

        slide("k01", "concepts", "Impedance", 3,
              ("the same current flows through all three parts; their voltages peak at different times.", "what is Z "
               "if X_L equals X_C? (Just R.)", "Z is the circuit's total opposition."),
              [EQ("Z = \\sqrt{R^2 + (X_L - X_C)^2}, \\qquad I_0 = \\frac{V_0}{Z}"),
               EQ("i(t) = I_0\\sin(\\omega t - \\phi)"),
               T("$Z$: impedance, in ohms; $X_L = \\omega L$, $X_C = 1/(\\omega C)$; $\\phi$: phase angle (next slide).", "imp")], diagram="d_acrlc"),
        slide("k02", "concepts", "Phase angle", 2,
              ("draw each voltage as an arrow: R along the current, L up, C down; the source voltage is their sum.",
               "if X_C is bigger, which way does phi go? (Negative: current leads.)", "a right triangle of voltages."),
              [EQ("\\tan\\phi = \\frac{X_L - X_C}{R}"),
               T("$\\phi > 0$: the current lags the voltage (inductor wins); $\\phi < 0$: it leads (capacitor wins).", "phase")],
              diagram="d_phasor"),

        slide("e1a", "example", "Example 1: an RLC circuit", 1,
              ("the book's example.", "which do we need first? (The two reactances.)", "reactances, then Z."),
              [T(f"A {a['f']}\u00a0Hz source of amplitude {a['V0']}\u00a0V drives three parts in series:"),
               T(f"$R$ = {a['R']}\u00a0Ω, $L$ = ${a['Ls']}$\u00a0H, $C$ = ${a['Cs']}$\u00a0F."),
               T("Find $X_C$, $X_L$, $Z$, the current amplitude and the phase angle.")], diagram="d_acrlc"),
        slide("e1b", "example", "Example 1: reactances and Z", 2,
              ("omega is two pi f; then each reactance.", "which reactance is bigger here? (X_L.)",
               "triangle with sides R and X_L - X_C."),
              [EQ(f"X_C = \\frac{{1}}{{({a['fpi']}\\pi)({a['Cs']})}} = {a['XC']}\\;\\Omega, \\qquad "
                  f"X_L = ({a['fpi']}\\pi)({a['Ls']}) = {a['XL']}\\;\\Omega", answer=True),
               EQ(f"Z = \\sqrt{{{a['R']}^2 + ({a['XL']} - {a['XC']})^2}} = {a['Z']}\\;\\Omega", answer=True)]),
        slide("e1c", "example", "Example 1: current and phase", 2,
              ("phi is positive, so the current lags: this circuit acts mainly like an inductor.", "what would make "
               "phi zero? (X_L = X_C.)", "V over Z, then the angle."),
              [EQ(f"I_0 = \\frac{{V_0}}{{Z}} = \\frac{{{a['V0']}}}{{{a['Z']}}} = {a['I0']}\\;\\mathrm{{A}}", answer=True),
               EQ(f"\\phi = \\tan^{{-1}}\\frac{{{a['XL']} - {a['XC']}}}{{{a['R']}}} = {a['phi']}\\;\\mathrm{{rad}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: a lower frequency", 2,
              ("our own exercise: the same circuit at a lower frequency.", "which reactance grows at low frequency? "
               "(X_C.)", "same steps, new omega."),
              [T(f"Drive the circuit of Example 1 at {b['f']} Hz instead. Find $X_C$, $X_L$, $Z$, $I_0$ and $\\phi$.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("now the capacitor wins, so phi is negative and the current leads.", "is the current bigger or smaller "
               "than before? (Smaller: Z grew.)", "capacitor wins at low frequency."),
              [EQ(f"X_C = {b['XC']}\\;\\Omega, \\quad X_L = {b['XL']}\\;\\Omega, \\quad Z = {b['Z']}\\;\\Omega",
                  answer=True),
               EQ(f"I_0 = {b['I0']}\\;\\mathrm{{A}}, \\qquad \\phi = {b['phi']}\\;\\mathrm{{rad}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the power such a circuit takes.", "what replaces R for the whole circuit? (Z.)",
               "Z and phi from a triangle."),
              [T("$Z = \\sqrt{R^2 + (X_L - X_C)^2}$, $I_0 = V_0/Z$."),
               T("$\\tan\\phi = (X_L - X_C)/R$: $\\phi > 0$ current lags, $\\phi < 0$ current leads.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the example is the book's; the exercise is "
               "ours.", "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe how the current varies in a resistor, a capacitor, and an inductor while in series with "
                   "an ac power source.",
                   "Use phasors to understand the phase angle of a resistor, capacitor, and inductor ac circuit and to "
                   "understand what that phase angle means.",
                   "Calculate the impedance of a circuit."],
                  slides,
                  [claim("imp", "A series RLC circuit on ac has impedance Z = sqrt(R^2 + (X_L - X_C)^2) and current "
                                "amplitude V0/Z; the current is I0 sin(omega t - phi)."),
                   claim("phase", "tan phi = (X_L - X_C)/R; the current lags for positive phi and leads for negative "
                                  "phi.")],
                  [drawing("d_acrlc", "e_circuit", "An ac source with R, C and L in series.", mode="acrlc",
                           labels=["$R$", "$C$", "$L$"], battery="$v(t)$"),
                   drawing("d_phasor", "e_phasor", "Phasors for Example 1: V_R along the current, V_L up, V_C down, and "
                                                   "their sum V_0 at angle phi.",
                           vr=a["r"], vl=a["xl"], vc=a["xc"],
                           labels=["$I$", "$V_R$", "$V_L$", "$V_C$", "$V_0$", "$\\phi$"])])
