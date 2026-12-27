"""14.6 Oscillations in an LC Circuit (University Physics Vol. 2, 14.6). Our own words; the example and the exercise
are the book's, with values in assets/up2/data/ch14.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "14.06"
TITLE = "Oscillations in an LC Circuit"


def lc() -> dict:
    p = data(14)["lc"]
    w = 1 / math.sqrt(p["L"] * p["C"])
    T_ = 2 * math.pi / w
    return {"L": sci(p["L"], 2), "C": sci(p["C"], 2), "Cu": sf(p["C"] * 1e6, 2), "q0": sci(p["q0"], 2),
            "w": sci(w, 2), "I0": sci(w * p["q0"], 2), "T": sci(T_, 2), "T4": sci(T_ / 4, 2)}


def ex() -> dict:
    p = data(14)["lc_ex"]
    C = 1 / (p["w"] ** 2 * p["L"])
    return {"w": sci(p["w"], 2), "L": sf(p["L"], 2), "C": sci(C, 2), "Cu": sf(C * 1e6, 2),
            "w2": sci(p["w"] / math.sqrt(2), 2)}


def spec() -> dict:
    o, e = lc(), ex()
    slides = [
        slide("s01", "intro", "Oscillations in\nan LC Circuit", 2, ("energy swings back and forth between a capacitor "
              "and an inductor, like a mass on a spring.", "where is the tuning circuit in a radio? (An LC circuit.)",
              "energy sloshes between C and L."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one frequency, set by L and C.", "does the oscillation die away with no resistor? (No.)",
               "charge and current oscillate."),
              [T("Explain why charge and current oscillate in an LC circuit."),
               T("Find the frequency, the peak current and the charge at any time.")]),

        slide("k01", "concepts", "The oscillation", 3,
              ("the capacitor discharges through the coil; the coil keeps the current going and charges it the other "
               "way.", "what plays the part of the mass? (The inductor.)", "like a spring and mass."),
              [EQ("\\omega = \\frac{1}{\\sqrt{LC}}, \\qquad q = q_0\\cos(\\omega t + \\phi)"),
               EQ("i = -\\omega q_0\\sin(\\omega t + \\phi), \\qquad I_0 = \\omega q_0"),
               T("$i$: current at time $t$; $\\phi$: phase, set by the starting conditions.", "lc")], diagram="d_lc"),
        slide("k02", "concepts", "Energy", 2,
              ("all electric at the start, all magnetic a quarter period later.", "where is the energy when the "
               "current peaks? (All in the inductor.)", "electric to magnetic and back."),
              [EQ("\\frac{q^2}{2C} + \\frac{1}{2}Li^2 = \\frac{q_0^2}{2C} = \\frac{1}{2}LI_0^2"),
               T("With no resistance the total stays constant.", "lc")]),

        slide("e1a", "example", "Example 1: an LC circuit", 1,
              ("the book's example.", "when is the capacitor first empty? (A quarter period.)", "omega first."),
              [T(f"A capacitor $C$ = {o['Cu']} μF holding ${o['q0']}$ C is connected to an inductor "
                 f"$L$ = ${o['L']}$ H."),
               T("Find ω, the largest current, the period and the time until the capacitor first fully discharges.")],
              diagram="d_lc"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("each answer follows from omega.", "write q(t). (q0 cos omega t.)", "omega, then the rest."),
              [EQ(f"\\omega = \\frac{{1}}{{\\sqrt{{LC}}}} = \\frac{{1}}{{\\sqrt{{({o['L']})({o['C']})}}}} = {o['w']}"
                  "\\;\\mathrm{rad/s}", answer=True),
               EQ(f"I_0 = \\omega q_0 = ({o['w']})({o['q0']}) = {o['I0']}\\;\\mathrm{{A}}", answer=True),
               EQ(f"T = \\frac{{2\\pi}}{{\\omega}} = {o['T']}\\;\\mathrm{{s}}, \\qquad t_{{\\mathrm{{empty}}}} = \\frac{{T}}{{4}} = {o['T4']}"
                  "\\;\\mathrm{s}", answer=True)]),

        slide("y01", "example", "Your turn: tuning", 2,
              ("the book's exercise.", "what does adding a parallel capacitor do to C? (Doubles it.)",
               "solve for C, then double it."),
              [T(f"An LC circuit with $L$ = {e['L']} H must oscillate at ω = ${e['w']}$ rad/s. What $C$ is needed?"),
               T("A second, identical capacitor is then added in parallel. What is the new ω?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("doubling C divides omega by root two.", "how would you raise the frequency? (Smaller L or C.)",
               "one over root L C."),
              [EQ(f"C = \\frac{{1}}{{\\omega^2 L}} = \\frac{{1}}{{({e['w']})^2({e['L']})}} = {e['C']}\\;\\mathrm{{F}}",
                  answer=True),
               EQ(f"\\omega_2 = \\frac{{\\omega}}{{\\sqrt{{2}}}} = {e['w2']}\\;\\mathrm{{rad/s}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: adding a resistor, which damps the oscillation.", "frequency of an LC circuit? (One over root "
               "L C.)", "energy swings between C and L."),
              [T("$\\omega = 1/\\sqrt{LC}$; $q = q_0\\cos(\\omega t + \\phi)$; $I_0 = \\omega q_0$."),
               T("Energy moves between capacitor and inductor; the total stays constant.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the example and exercise are the book's.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain why charge or current oscillates between a capacitor and inductor, respectively, when "
                   "wired in series.",
                   "Describe the relationship between the charge and current oscillating between a capacitor and "
                   "inductor wired in series."],
                  slides,
                  [claim("lc", "In an LC circuit charge oscillates as q0 cos(omega t + phi) with omega = 1/sqrt(LC); "
                               "the current peaks at omega q0 and the total energy q0^2/2C stays constant.")],
                  [drawing("d_lc", "e_circuit", "A charged capacitor C, switch S and inductor L in a loop.", mode="lc",
                           labels=["$S$", "$C$", "$L$"])])
