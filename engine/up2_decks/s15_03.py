"""15.3 Simple AC Circuits (University Physics Vol. 2, 15.3). Our own words; the example and the exercise are the
book's, with values in assets/up2/data/ch15.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "15.03"
TITLE = "Simple AC Circuits"


def one(V0: float, f: float) -> dict:
    p = data(15)["simple"]
    w = 2 * math.pi * f
    xc, xl = 1 / (w * p["C"]), w * p["L"]

    def amp(i: float) -> str:
        return sci(i, 2) if i < 0.1 else sf(i, 2)
    return {"V0": sf(V0, 2), "f": f, "wpi": 2 * f, "R": p["R"], "C": sf(p["C"] * 1e6, 2), "Cs": sci(p["C"], 2),
            "L": sf(p["L"] * 1e3, 2), "Ls": sci(p["L"], 2), "XC": sf(xc, 3), "XL": sf(xl, 2), "IR": amp(V0 / p["R"]),
            "IC": amp(V0 / xc), "IL": amp(V0 / xl)}


def spec() -> dict:
    a = one(data(15)["simple"]["V0"], data(15)["simple"]["f"])
    b = one(data(15)["simple_ex"]["V0"], data(15)["simple_ex"]["f"])
    slides = [
        slide("s01", "intro", TITLE, 2, ("a capacitor and an inductor each push back against ac, in opposite ways.",
              "can current flow 'through' a capacitor on ac? (It charges and discharges, so current flows in the "
              "wires.)", "R, C and L on ac."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one idea per part: how big the current is and when it peaks.", "which part ignores frequency? "
               "(The resistor.)", "size and timing."),
              [T("Find the current through a resistor, a capacitor or an inductor on ac."),
               T("Use reactance, and say whether the current leads or lags the voltage.")]),

        slide("k01", "concepts", "Capacitor on ac", 3,
              ("the capacitor must charge before its voltage rises, so the current peaks a quarter cycle early.",
               "does a capacitor block high or low frequencies? (Low.)", "capacitor: current leads."),
              [EQ("X_C = \\frac{1}{\\omega C}, \\qquad I_0 = \\frac{V_0}{X_C}"),
               T("$X_C$: capacitive reactance, in ohms; it falls as the frequency rises.", "cap"),
               T("The current leads the voltage by a quarter cycle ($\\pi/2$).", "cap")], diagram="d_c"),
        slide("k02", "concepts", "Inductor on ac", 3,
              ("the inductor fights changes, so its current peaks a quarter cycle late.", "does an inductor block "
               "high or low frequencies? (High.)", "inductor: current lags."),
              [EQ("X_L = \\omega L, \\qquad I_0 = \\frac{V_0}{X_L}"),
               T("$X_L$: inductive reactance, in ohms; it rises with the frequency.", "ind"),
               T("The current lags the voltage by a quarter cycle ($\\pi/2$).", "ind")], diagram="d_l"),
        slide("k03", "concepts", "Rms values", 2,
              ("meters show rms values, the steady values that heat a resistor equally.", "is the rms voltage bigger "
               "or smaller than the peak? (Smaller.)", "peak over root two."),
              [EQ("V_{\\mathrm{rms}} = \\frac{V_0}{\\sqrt{2}}, \\qquad I_{\\mathrm{rms}} = \\frac{I_0}{\\sqrt{2}}"),
               T("A meter reading of an ac voltage or current is its rms value.", "rms")]),

        slide("e1a", "example", "Example 1: three parts", 1,
              ("the book's example: the same source on each part in turn.", "which part's current depends on "
               "frequency? (C and L.)", "one source, three parts."),
              [T(f"A {a['V0']} V amplitude, {a['f']} Hz source is connected in turn to a {a['R']}\u00a0Ω resistor, a "
                 f"{a['C']}\u00a0μF capacitor and a {a['L']}\u00a0mH inductor."),
               T("Find the current amplitude in each and write each current.")]),
        slide("e1b", "example", "Example 1: resistor and capacitor", 2,
              ("reactance first, then voltage over reactance.", "is the capacitor's current smaller than the "
               "resistor's? (Yes: higher reactance.)", "reactance, then current."),
              [EQ(f"\\text{{Resistor: }} I_0 = \\frac{{{a['V0']}}}{{{a['R']}}} = {a['IR']}\\;\\mathrm{{A}}, \\quad "
                  f"i_R = ({a['IR']}\\;\\mathrm{{A}})\\sin {a['wpi']}\\pi t", answer=True),
               EQ(f"X_C = \\frac{{1}}{{({a['wpi']}\\pi)({a['Cs']})}} = {a['XC']}\\;\\Omega, \\quad I_0 = "
                  f"\\frac{{{a['V0']}}}{{{a['XC']}}} = {a['IC']}\\;\\mathrm{{A}}", answer=True),
               EQ(f"i_C = ({a['IC']}\\;\\mathrm{{A}})\\sin({a['wpi']}\\pi t + \\pi/2)")]),
        slide("e1c", "example", "Example 1: inductor", 1,
              ("a small inductor has a small reactance at mains frequency.", "and at a much higher frequency? "
               "(Bigger reactance, less current.)", "small reactance, big current."),
              [EQ(f"X_L = ({a['wpi']}\\pi)({a['Ls']}) = {a['XL']}\\;\\Omega, \\quad I_0 = \\frac{{{a['V0']}}}{{{a['XL']}}}"
                  f" = {a['IL']}\\;\\mathrm{{A}}", answer=True),
               EQ(f"i_L = ({a['IL']}\\;\\mathrm{{A}})\\sin({a['wpi']}\\pi t - \\pi/2)")]),

        slide("y01", "example", "Your turn: a new source", 2,
              ("the book's exercise.", "which reactance goes up with frequency? (The inductor's.)",
               "recompute each reactance."),
              [T(f"Repeat Example 1 with a {b['V0']} V amplitude, {b['f']} Hz source. Find each current "
                 "amplitude.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the resistor's current only doubles; the capacitor's grows more, the inductor's less.", "why? "
               "(Reactances change with frequency.)", "frequency changes C and L."),
              [EQ(f"I_R = \\frac{{{b['V0']}}}{{{b['R']}}} = {b['IR']}\\;\\mathrm{{A}}", answer=True),
               EQ(f"X_C = {b['XC']}\\;\\Omega,\\; I_C = {b['IC']}\\;\\mathrm{{A}}; \\qquad X_L = {b['XL']}\\;\\Omega,"
                  f"\\; I_L = {b['IL']}\\;\\mathrm{{A}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: all three parts in one series circuit.", "which part's current leads? (The capacitor's.)",
               "C leads, L lags."),
              [T("$X_C = 1/(\\omega C)$, current leads; $X_L = \\omega L$, current lags; $R$ in step."),
               T("$V_{\\mathrm{rms}} = V_0/\\sqrt{2}$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the example and exercise are the book's.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Compare the timing of the current with the source voltage for a resistor, a capacitor and an "
                   "inductor on ac.",
                   "Define the reactance for a resistor, capacitor, and inductor to help understand how current in "
                   "the circuit behaves compared with each of these devices."],
                  slides,
                  [claim("cap", "A capacitor on ac has reactance 1/(omega C); its current leads the voltage by pi/2."),
                   claim("ind", "An inductor on ac has reactance omega L; its current lags the voltage by pi/2."),
                   claim("rms", "Rms values are the peak values over root two; a resistor's current is in phase "
                                "with its voltage.")],
                  [drawing("d_c", "e_circuit", "An ac source connected to a capacitor.", mode="ac1", element="C",
                           labels=["$C$"], battery="$v(t)$"),
                   drawing("d_l", "e_circuit", "An ac source connected to an inductor.", mode="ac1", element="L",
                           labels=["$L$"], battery="$v(t)$")])
