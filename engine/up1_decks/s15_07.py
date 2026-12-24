"""15.7 Forced Oscillations (OpenStax 15.7). Our own words and drawings. The section has no worked example; ours
drive the damped oscillator of 15.6 with the assumed values in assets/up1/data/ch15.json under "own". The book's
quality-factor formulas are not dimensionally right, so the quality factor is left out. Every number on a slide
is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "15.07"
TITLE = "Forced Oscillations"
N = 200


def amp(F0: float, m: float, k: float, b: float, w: float) -> float:
    """Steady-state amplitude A = F0 / sqrt(m^2 (w^2 - w0^2)^2 + b^2 w^2)."""
    w0 = math.sqrt(k / m)
    return F0 / math.sqrt(m ** 2 * (w ** 2 - w0 ** 2) ** 2 + b ** 2 * w ** 2)


def driven() -> dict:
    """Our example: the 15.6 oscillator (m = 0.50 kg, k = 50 N/m, b = 1.0 kg/s) driven with F0 = 2.0 N. At
    w = w0, A = F0 / (b w0); at w = 5.0 rad/s, the full formula; very slow driving gives A -> F0 / k. Your turn:
    double the damping (b = 2.0 kg/s) and the resonance amplitude halves."""
    o, f = data(15)["own"]["damped"], data(15)["own"]["forced"]
    m, k, b, F0, w = o["m"], o["k"], o["b"], f["F0"], f["w"]
    w0 = math.sqrt(k / m)
    ares = amp(F0, m, k, b, w0)
    assert abs(ares - F0 / (b * w0)) < 1e-12
    a5 = amp(F0, m, k, b, w)
    a_res2 = amp(F0, m, k, f["b2"], w0)
    return {"m": sf(m, 2), "k": sf(k, 2), "b": sf(b, 2), "F0": sf(F0, 2), "w0": sf(w0, 3), "w": sf(w, 2),
            "ares": sf(ares, 2), "a5": sf(a5, 3), "stat": sf(F0 / k, 2), "b2": sf(f["b2"], 2),
            "ares2": sf(a_res2, 2), "w2": sf(w ** 2, 2), "w02": sf(w0 ** 2, 3), "gain": sf(ares / (F0 / k), 2)}


def curves() -> dict:
    """Resonance curves A(w) for the example oscillator with b, 2b and 4b; the peak sits near w0."""
    o, f = data(15)["own"]["damped"], data(15)["own"]["forced"]
    m, k, b, F0 = o["m"], o["k"], o["b"], f["F0"]
    w0 = math.sqrt(k / m)
    ws = [2 * w0 * i / N for i in range(N + 1)]
    out = []
    for mult, name, colour, i in ((1, "$b$", "red", 108), (2, "$2b$", "blue", 112), (4, "$4b$", "grey", 150)):
        out.append([name, ws, [amp(F0, m, k, mult * b, w) for w in ws], colour, i, "left"])
    return {"curves": out, "xt": [[w0, "$\\omega_0$"]]}


def spec() -> dict:
    o, cu = driven(), curves()
    slides = [
        slide("s01", "intro", TITLE, 2, ("push a child on a swing: push at the right moments and it goes higher and "
              "higher.", "when should you push a swing? (Once each swing, as it moves away.)",
              "push in step ⇒ big motion."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("we add a push that repeats to the damped spring.", "what is a natural frequency? (The frequency it "
               "swings at by itself.)", "drive it, then watch the amplitude."),
              [T("Define forced oscillations."),
               T("Write the equation of motion of a forced, damped oscillator."),
               T("Explain resonance and how damping changes it."),
               T("List the features of a system at resonance.")]),

        slide("k01", "concepts", "A driving force", 3,
              ("an outside force pushes back and forth at its own ω. After a while the system follows that ω, "
               "not its own.", "at whose frequency does it end up moving? (The driver's.)", "forced: it moves at "
               "the driver's ω."),
              [T("A periodic force $F_0\\sin\\omega t$ drives it; ω is now the driver's.", "c_forced"),
               EQ("m\\frac{d^2x}{dt^2} + b\\frac{dx}{dt} + kx = F_0\\sin\\omega t"),
               T("Once steady, $x = A\\cos(\\omega t + \\phi)$ at the driver's ω.", "c_forced"),
               T("$\\omega_0 = \\sqrt{k/m}$ is its natural angular frequency.", "c_forced")], diagram="d_damper"),
        slide("k02", "concepts", "How big is the motion?", 3,
              ("the amplitude depends on how far ω is from ω₀, and on b.", "at ω = ω₀, which term in the root "
               "vanishes? (The first.)", "A largest near ω₀."),
              [EQ("A = \\frac{F_0}{\\sqrt{m^2(\\omega^2 - \\omega_0^2)^2 + b^2\\omega^2}}"),
               T("Driving at the natural frequency, $\\omega = \\omega_0$:", "c_amp"),
               EQ("A(\\omega_0) = \\frac{F_0}{b\\,\\omega_0}"),
               T("Resonance: for light damping this is almost the peak.", "c_amp")]),
        slide("k03", "concepts", "Resonance and damping", 3,
              ("each curve is the same oscillator with a different damper.", "what happens to the peak with less "
               "damping? (Taller and narrower.)", "small b: tall, sharp peak."),
              [T("The amplitude peaks near $\\omega_0$.", "c_res"),
               T("Less damping: a taller, narrower peak.", "c_res"),
               T("More damping: a lower, wider peak.", "c_res"),
               T("Far from $\\omega_0$ the response is small.", "c_res")], diagram="d_res"),

        slide("e1a", "example", "Example: driving the damped spring", 2,
              ("our example: the oscillator from 15.6, now driven.", "which driving ω gives the biggest motion? "
               "(ω₀.)", "A formula at two values of ω."),
              [T(f"$m$ = {o['m']} kg, $k$ = {o['k']} N/m, $b$ = {o['b']} kg/s; driving force $F_0$ = {o['F0']} N."),
               T("(a) Find the amplitude at resonance."),
               T(f"(b) Find the amplitude when driven at ω = {o['w']} rad/s."),
               T("(c) Compare with the stretch $F_0/k$ from a steady push.")]),
        slide("e1b", "example", "Example: solution", 4,
              (f"at resonance the motion is {o['gain']} times the steady-push stretch.", "why is (b) so much "
               "smaller? (ω is far from ω₀.)", "A(ω₀) = F₀/(bω₀)."),
              [EQ(f"\\omega_0 = \\sqrt{{\\frac{{{o['k']}}}{{{o['m']}}}}} = {o['w0']}\\;\\mathrm{{rad/s}}, \\quad "
                  f"A(\\omega_0) = \\frac{{{o['F0']}}}{{({o['b']})({o['w0']})}} = {o['ares']}\\;\\mathrm{{m}}",
                  answer=True),
               EQ(f"A = \\frac{{{o['F0']}}}{{\\sqrt{{({o['m']})^2({o['w2']} - {o['w02']})^2 + ({o['b']})^2({o['w']})^2}}}}"
                  f" = {o['a5']}\\;\\mathrm{{m}}", answer=True),
               EQ(f"\\frac{{F_0}}{{k}} = \\frac{{{o['F0']}}}{{{o['k']}}} = {o['stat']}\\;\\mathrm{{m}}", answer=True)]),

        slide("y01", "example", "Your turn: a stronger damper", 2,
              ("our own question, same oscillator and driver.", "more damping: larger or smaller peak? (Smaller.)",
               "A(ω₀) = F₀/(bω₀)."),
              [T(f"The damper is changed to $b$ = {o['b2']} kg/s."),
               T(f"Find the amplitude at resonance ($F_0$ = {o['F0']} N, $\\omega_0$ = {o['w0']} rad/s).")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("A(ω₀) is inversely proportional to b.", "how do engineers keep bridges from resonating? (Add "
               "damping.)", "bigger b, smaller peak."),
              [EQ(f"A(\\omega_0) = \\frac{{F_0}}{{b\\,\\omega_0}} = \\frac{{{o['F0']}}}{{({o['b2']})({o['w0']})}} = "
                  f"{o['ares2']}\\;\\mathrm{{m}}", answer=True),
               T(f"Smaller than {o['ares']} m: more damping, lower peak.")]),

        slide("z01", "close", "Summary", 2,
              ("this ends oscillations; next chapter: waves.", "how can a singer break a glass? (Sing at the glass's "
               "natural frequency: resonance.)", "drive at ω₀ ⇒ resonance."),
              [T("A driven oscillator moves at the driver's ω."),
               T("$A$ depends on how close ω is to $\\omega_0$, and on $b$."),
               T("Resonance at $\\omega \\approx \\omega_0$; less damping, taller peak.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the section has no worked "
               "example, so the values are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define forced oscillations.",
                   "List the equations of motion associated with forced oscillations.",
                   "Explain the concept of resonance and its impact on the amplitude of an oscillator.",
                   "List the characteristics of a system oscillating in resonance."],
                  slides,
                  [claim("c_forced", "A forced oscillator is driven by a periodic force; in the steady state it "
                                     "oscillates at the driving frequency, not its natural frequency "
                                     "omega_0 = sqrt(k/m)."),
                   claim("c_amp", "The steady-state amplitude is A = F0 / sqrt(m^2 (omega^2 - omega_0^2)^2 + "
                                  "b^2 omega^2); at omega = omega_0 it is F0 / (b omega_0), close to the peak for light damping."),
                   claim("c_res", "The amplitude peaks near the natural frequency (resonance); smaller damping gives "
                                  "a taller and narrower resonance peak.")],
                  [drawing("d_damper", "damper", "A damped spring driven by an outside force.",
                           force="$F_0\\sin\\omega t$"),
                   drawing("d_res", "graph", "Amplitude against driving frequency for three damping constants.",
                           curves=cu["curves"], xlabel="$\\omega$", ylabel="$A$", xticks=cu["xt"])])
