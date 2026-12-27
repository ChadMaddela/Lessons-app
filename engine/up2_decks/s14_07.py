"""14.7 RLC Series Circuits (University Physics Vol. 2, 14.7). Our own words; the overdamped exercise is the book's,
the underdamped case and the critical-resistance exercise are ours, with values in assets/up2/data/ch14.json, and
every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "14.07"
TITLE = "RLC Series Circuits"


def rlc() -> dict:
    p = data(14)["rlc"]
    w0 = 1 / math.sqrt(p["L"] * p["C"])
    g = p["R"] / (2 * p["L"])
    r2 = data(14)["own"]["rlc_R"]
    g2 = r2 / (2 * p["L"])
    return {"L": sf(p["L"] * 1e3, 2), "Ls": sci(p["L"], 2), "C": sf(p["C"] * 1e6, 2), "Cs": sci(p["C"], 2),
            "R": sf(p["R"], 3), "q0": sci(p["q0"], 2), "w0": sci(w0, 3), "g": sci(g, 2),
            "E": sf(p["q0"] ** 2 / (2 * p["C"]), 2), "R2": sf(r2, 2), "g2": sci(g2, 2),
            "w2": sci(math.sqrt(w0 ** 2 - g2 ** 2), 2), "Rc": sf(2 * math.sqrt(p["L"] / p["C"]), 2)}


def spec() -> dict:
    r = rlc()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a resistor turns the LC oscillation into a dying one, like a spring in "
              "oil.", "why does a bell stop ringing? (Friction takes the energy.)", "resistance damps."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the frequency drops a little and the swings die away.", "can the resistance stop oscillation "
               "altogether? (Yes, if large.)", "damped oscillation."),
              [T("Find the angular frequency of an RLC series circuit."),
               T("Tell underdamped, critically damped and overdamped circuits apart.")]),

        slide("k01", "concepts", "Damped oscillation", 3,
              ("the resistor removes energy each cycle, so the amplitude shrinks.", "which part acts like friction? "
               "(The resistor.)", "shrinking swings."),
              [EQ("q = q_0\\,e^{-Rt/(2L)}\\cos(\\omega' t + \\phi)"),
               EQ("\\omega' = \\sqrt{\\frac{1}{LC} - \\left(\\frac{R}{2L}\\right)^2}"),
               T("Like a mass on a spring with drag: $L$ ~ mass, $1/C$ ~ spring constant, $R$ ~ drag constant.",
                 "damp")],
              diagram="d_rlc"),
        slide("k02", "concepts", "Three cases", 2,
              ("compare one over root L C with R over two L.", "which case returns to zero fastest without swinging? "
               "(Critical.)", "compare the two rates."),
              [T("$1/\\sqrt{LC} > R/(2L)$: underdamped (dying oscillations).", "cases"),
               T("Equal: critically damped. $1/\\sqrt{LC} < R/(2L)$: overdamped (no oscillation, slow decay).", "cases")]),

        slide("e1a", "example", "Example 1: a heavy damping", 1,
              ("the book's exercise.", "compare the two rates. (Which is bigger?)", "classify, then energy."),
              [T(f"$L$ = {r['L']} mH, $C$ = {r['C']} μF and $R$ = {r['R']} Ω in series; the capacitor starts with "
                 f"${r['q0']}$ C."),
               T("Is the circuit underdamped or overdamped? How much energy does the resistor take in all?")],
              diagram="d_rlc"),
        slide("e1b", "example", "Example 1: solution", 2,
              ("R over two L is bigger, so no oscillation; all the stored energy ends as heat.", "does the type of "
               "damping change the total heat? (No.)", "classify, then energy."),
              [EQ(f"\\frac{{1}}{{\\sqrt{{LC}}}} = {r['w0']}\\;\\mathrm{{s^{{-1}}}} < \\frac{{R}}{{2L}} = {r['g']}"
                  "\\;\\mathrm{s^{-1}} \\;\\Rightarrow\\; \\text{overdamped}", answer=True),
               EQ(f"E = \\frac{{q_0^2}}{{2C}} = \\frac{{({r['q0']})^2}}{{2({r['Cs']})}} = {r['E']}\\;\\mathrm{{J}}",
                  answer=True)]),
        slide("e2a", "example", "Example 2: light damping", 1,
              ("our own example: the same L and C with a small R.", "now which rate is bigger? (One over root L C.)",
               "underdamped."),
              [T(f"The same circuit with $R$ = {r['R2']} Ω. Is it underdamped? Find ω′.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("now one over root L C wins, so the charge swings back and forth as it dies away.", "is the new "
               "frequency close to the undamped one? (Yes, a little lower.)", "light damping: it still swings."),
              [EQ(f"\\frac{{1}}{{\\sqrt{{LC}}}} = {r['w0']}\\;\\mathrm{{s^{{-1}}}} > \\frac{{R}}{{2L}} = {r['g2']}"
                  "\\;\\mathrm{s^{-1}} \\;\\Rightarrow\\; \\text{underdamped}", answer=True),
               EQ(f"\\omega' = \\sqrt{{({r['w0']})^2 - ({r['g2']})^2}} = {r['w2']}\\;\\mathrm{{rad/s}}", answer=True),
               T("$1/\\sqrt{LC}$ is kept to three figures as a step on the way.")]),

        slide("y01", "example", "Your turn: critical resistance", 2,
              ("our own exercise.", "set the two rates equal. (Solve for R.)", "equal rates."),
              [T("For the $L$ and $C$ of Example 1, what resistance makes the circuit critically damped?")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("above this the circuit is overdamped, below it underdamped.", "where does Example 1's resistor sit? "
               "(Above: overdamped.)", "just enough resistance to stop the swinging."),
              [EQ(f"\\frac{{R}}{{2L}} = \\frac{{1}}{{\\sqrt{{LC}}}} \\;\\Rightarrow\\; R = 2\\sqrt{{\\frac{{L}}{{C}}}} = "
                  f"{r['Rc']}\\;\\Omega", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("end of chapter 14.", "what does R do to an LC oscillation? (Damps it.)", "under, critical, over."),
              [T("$q = q_0 e^{-Rt/(2L)}\\cos(\\omega' t + \\phi)$, $\\omega' = \\sqrt{1/LC - (R/(2L))^2}$."),
               T("Compare $1/\\sqrt{LC}$ with $R/(2L)$ to classify the damping.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 is the book's exercise; example 2 and "
               "the exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Determine the angular frequency of oscillation for a resistor, inductor, capacitor (RLC) series "
                   "circuit.",
                   "Relate the RLC circuit to a damped spring oscillation."],
                  slides,
                  [claim("damp", "In a series RLC circuit q = q0 e^(-Rt/2L) cos(omega' t + phi), with omega' = "
                                 "sqrt(1/LC - (R/2L)^2), like a damped mass on a spring."),
                   claim("cases", "The circuit is underdamped if 1/sqrt(LC) > R/2L, critically damped if equal and "
                                  "overdamped if less.")],
                  [drawing("d_rlc", "e_circuit", "A charged capacitor C, switch S, resistor R and inductor L in series.",
                           mode="rlc", labels=["$S$", "$R$", "$C$", "$L$"])])
