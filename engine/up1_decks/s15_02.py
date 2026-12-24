"""15.2 Simple Harmonic Motion (OpenStax 15.2). Our own words and drawings. Book values come from
assets/up1/data/ch15.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "15.02"
TITLE = "Simple Harmonic Motion"
N = 60


def ultrasound() -> dict:
    """The book's example: an ultrasound device's period is 0.400 microseconds; f = 1 / T."""
    t = data(15)["ultrasound"]["T_us"]
    return {"T": sf(t, 3), "Ts": sci(t * 1e-6, 3), "f": sci(1 / (t * 1e-6), 3), "MHz": sf(1 / t, 3)}


def block() -> dict:
    """The book's block on a spring: m = 2.00 kg, k = 32.00 N/m, released from rest at x = A = 0.02 m.
    omega = sqrt(k / m), T = 2 pi / omega, f = 1 / T, v_max = A omega, a_max = A omega^2. The book prints
    v(t) with 0.8 m/s where its own v_max is 0.08 m/s."""
    b = data(15)["block"]
    G = data(15)["g"]
    w = math.sqrt(b["k"] / b["m"])
    T_ = 2 * math.pi / w
    vmax, amax = b["A"] * w, b["A"] * w ** 2
    dL = b["m"] * G / b["k"]
    assert abs(vmax - 0.08) < 1e-12 and abs(amax - 0.32) < 1e-12
    return {"m": sf(b["m"], 3), "k": sf(b["k"], 4), "A": g(b["A"]), "w": sf(w, 3), "T": sf(T_, 3),
            "f": sf(1 / T_, 3), "vmax": g(round(vmax, 6)), "amax": g(round(amax, 6)), "book_v": g(b["book_v"]),
            "g": sf(G, 3), "dL": sf(dL, 3)}


def curves() -> dict:
    """Graph points: x = A cos(2 pi t / T) for two periods with A = 1 and T = 1 (the ticks are written as A and
    T); the same curve shifted by a quarter period; and x, v, a each scaled to its own maximum."""
    ts = [2 * i / N for i in range(N + 1)]
    x = [math.cos(2 * math.pi * t) for t in ts]
    xs = [math.cos(2 * math.pi * t - math.pi / 2) for t in ts]
    v = [-math.sin(2 * math.pi * t) for t in ts]
    a = [-math.cos(2 * math.pi * t) for t in ts]
    xt = [[0.5, "$T/2$"], [1.0, "$T$"], [1.5, "$3T/2$"], [2.0, "$2T$"]]
    yt = [[1, "$A$"], [-1, "$-A$"]]
    M = N // 2 + 1
    t1 = ts[:M]
    return {"x": [["", ts, x, "red"]], "shift": [["$\\phi = 0$", ts, x, "red", 30, "left"],
                                                 ["$\\phi = -\\pi/2$", ts, xs, "blue", 8, "left"]],
            "xva": [["$x$", t1, x[:M], "red", 0, "left"], ["$v$", t1, v[:M], "blue", 22, "left"],
                    ["$a$", t1, a[:M], "grey", 15, "left"]], "xt": xt, "yt": yt,
            "xt1": [[0.25, "$T/4$"], [0.5, "$T/2$"], [0.75, "$3T/4$"], [1.0, "$T$"]]}


def spec() -> dict:
    us, bl, cu = ultrasound(), block(), curves()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a mass on a spring, a guitar string, a swing: each repeats the same "
              "motion again and again.", "name something that goes back and forth. (A swing, a clock pendulum.)",
              "repeating motion has a pattern we can write down."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the first goals are words, the rest are equations.", "what does 'period' mean in daily "
               "life? (How often something repeats.)", "words first, then equations."),
              [T("Define the period and the frequency of an oscillation."),
               T("List the features of simple harmonic motion."),
               T("Explain the phase shift."),
               T("Write the equations of motion of a mass on a spring."),
               T("Describe the motion of a mass on a vertical spring.")]),

        slide("k01", "concepts", "Period and frequency", 3,
              ("one cycle = one full trip out and back. T counts seconds per cycle; f counts cycles per second.",
               "a heart beats faster: does its period grow or shrink? (Shrink.)", "T = time per cycle, f = 1/T."),
              [T("Period $T$: the time for one full cycle (s).", "c_period"),
               T("Frequency $f$: the number of cycles each second (Hz).", "c_period"),
               EQ("f = \\frac{1}{T}, \\qquad 1\\;\\mathrm{Hz} = 1\\;\\mathrm{s}^{-1}"),
               T("A shorter period means a higher frequency.", "c_period")]),
        slide("e1a", "example", "Example 1: ultrasound", 2,
              ("the book's example: medical ultrasound vibrates very fast.", "is the frequency large or small? "
               "(Large: the period is tiny.)", "f = 1/T; watch the micro."),
              [T(f"An ultrasound device makes sound with a period of {us['T']} µs."),
               T("Find its frequency."),
               T("1 µs = $10^{-6}$ s.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("change µs to seconds first.", "how many megahertz is that? (MHz = 10⁶ Hz.)", "f = 1/T."),
              [EQ(f"T = {us['T']}\\;\\mu\\mathrm{{s}} = {us['Ts']}\\;\\mathrm{{s}}"),
               EQ(f"f = \\frac{{1}}{{T}} = \\frac{{1}}{{{us['Ts']}}} = {us['f']}\\;\\mathrm{{Hz}}", answer=True),
               T(f"That is {us['MHz']} MHz.")]),

        slide("k02", "concepts", "Simple harmonic motion", 3,
              ("pull the block and let go: the spring pulls it back, it overshoots, and repeats.", "where is the "
               "block fastest? (At x = 0.)", "force ∝ −x ⇒ SHM."),
              [T("A spring pulls back with $F = -kx$ (no friction).", "c_shm"),
               T("Restoring force proportional to $x$: simple harmonic motion (SHM).", "c_shm"),
               T("The block swings between $x = +A$ and $x = -A$; $A$ is the amplitude.", "c_shm"),
               T("The period does not depend on the amplitude.", "c_shm")], diagram="d_spring"),
        slide("k03", "concepts", "Position against time", 3,
              ("the graph of SHM is a cosine curve.", "what is x at t = T/2? (−A.)", "x = A cos(ωt + φ)."),
              [EQ("x(t) = A\\cos(\\omega t + \\phi)"),
               T("$A$: amplitude. $\\omega = 2\\pi/T = 2\\pi f$: angular frequency.", "c_xt"),
               T("$\\phi$: phase shift, set by where the motion starts.", "c_xt")], diagram="d_xt"),
        slide("k04", "concepts", "The phase shift", 2,
              ("released from rest at +A: φ = 0. Started at 0 moving right: the curve shifts.", "which curve starts "
               "at x = 0? (The blue one.)", "φ slides the curve along t."),
              [T("$\\phi$ moves the whole curve left or right.", "c_xt"),
               T("From rest at $+A$: $\\phi = 0$.", "c_xt"),
               T("From 0, moving to $+x$: $\\phi = -\\pi/2$.", "c_xt")], diagram="d_shift"),
        slide("k05", "concepts", "Velocity and acceleration", 3,
              ("take the slope of x to get v, and the slope of v to get a.", "where is a largest? (At the ends, "
               "x = ±A.)", "v is largest where x is zero; a is opposite to x."),
              [EQ("v(t) = -A\\omega\\sin(\\omega t + \\phi)"),
               EQ("a(t) = -A\\omega^2\\cos(\\omega t + \\phi)"),
               T("Largest: $v_{\\max} = A\\omega$, $a_{\\max} = A\\omega^2$.", "c_va"),
               T("$v = 0$ at the ends; $|v|$ is largest at $x = 0$.", "c_va"),
               T("$a = -\\omega^2 x$: always toward equilibrium.", "c_va")], diagram="d_xva"),
        slide("k06", "concepts", "The spring sets ω", 3,
              ("put a = −ω²x into F = ma = −kx.", "heavier block: longer or shorter period? (Longer.)",
               "ω = √(k/m)."),
              [EQ("ma = -kx \\;\\Rightarrow\\; -m\\omega^2 x = -kx"),
               EQ("\\omega = \\sqrt{\\frac{k}{m}}, \\quad T = 2\\pi\\sqrt{\\frac{m}{k}}, \\quad "
                  "f = \\frac{1}{2\\pi}\\sqrt{\\frac{k}{m}}"),
               T("Stiffer spring: higher frequency. Heavier block: lower.", "c_omega")]),

        slide("e2a", "example", "Example 2: a block on a spring", 2,
              ("the book's example; it starts from rest at +A, so φ = 0.", "what is the phase shift? (0.)",
               "ω first; everything else follows."),
              [T(f"A {bl['m']} kg block on a frictionless floor is tied to a spring, $k$ = {bl['k']} N/m."),
               T(f"It is pulled to $x$ = {bl['A']} m and released from rest."),
               T("Find ω, $T$, $f$, $v_{\\max}$, $a_{\\max}$ and the equations of motion.")], diagram="d_spring"),
        slide("e2b", "example", "Example 2: ω, T and f", 3,
              ("units: √((N/m)/kg) = s⁻¹.", "does the amplitude change T? (No.)", "ω = √(k/m)."),
              [EQ(f"\\omega = \\sqrt{{\\frac{{k}}{{m}}}} = \\sqrt{{\\frac{{{bl['k']}}}{{{bl['m']}}}}} = "
                  f"{bl['w']}\\;\\mathrm{{s}}^{{-1}}", answer=True),
               EQ(f"T = \\frac{{2\\pi}}{{\\omega}} = \\frac{{2\\pi}}{{{bl['w']}}} = {bl['T']}\\;\\mathrm{{s}}",
                  answer=True),
               EQ(f"f = \\frac{{1}}{{T}} = {bl['f']}\\;\\mathrm{{Hz}}", answer=True)]),
        slide("e2c", "example", "Example 2: speed, acceleration, equations", 4,
              (f"the book prints {bl['book_v']} m/s in v(t); its own v_max is {bl['vmax']} m/s, as here.",
               "where is the block when a = +a_max? (At x = −A.)", "v_max = Aω, a_max = Aω²."),
              [EQ(f"v_{{\\max}} = A\\omega = ({bl['A']})({bl['w']}) = {bl['vmax']}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"a_{{\\max}} = A\\omega^2 = ({bl['A']})({bl['w']})^2 = {bl['amax']}\\;\\mathrm{{m/s}}^2",
                  answer=True),
               T("With $t$ in seconds:"),
               EQ(f"x = ({bl['A']}\\;\\mathrm{{m}})\\cos({bl['w']}t)"),
               EQ(f"v = -({bl['vmax']}\\;\\mathrm{{m/s}})\\sin({bl['w']}t)"),
               EQ(f"a = -({bl['amax']}\\;\\mathrm{{m/s}}^2)\\cos({bl['w']}t)")]),

        slide("k07", "concepts", "A vertical spring", 3,
              ("hang a block: the spring stretches until kΔL = mg. That is the new equilibrium.", "does gravity change "
               "the period? (No: it only moves the centre.)", "gravity shifts the centre, not T."),
              [T("At rest: $k\\Delta L = mg$, so $\\Delta L = mg/k$.", "c_vert"),
               T("Measure $y$ from this new equilibrium (down is +).", "c_vert"),
               T("Then $F_{\\mathrm{net}} = -ky$: the same SHM, same $T$.", "c_vert")], diagram="d_vert"),

        slide("y01", "example", "Your turn: hang the block", 2,
              ("our own follow-up to example 2: hang the same block on the same spring.", "will it oscillate "
               "faster when hung? (No: same m and k.)", "ΔL = mg/k; T = 2π√(m/k)."),
              [T(f"The {bl['m']} kg block now hangs from the same spring ($k$ = {bl['k']} N/m)."),
               T(f"(a) How far does the spring stretch at rest? Use $g$ = {bl['g']} m/s²."),
               T("(b) It is pulled down and let go. What is its period?")], diagram="d_vert"),
        slide("y02", "example", "Your turn: answer", 2,
              ("gravity only moves the centre of the motion.", "what if the spring were stiffer? (ΔL and T both "
               "shrink.)", "ΔL = mg/k; T unchanged."),
              [EQ(f"\\Delta L = \\frac{{mg}}{{k}} = \\frac{{({bl['m']})({bl['g']})}}{{{bl['k']}}} = "
                  f"{bl['dL']}\\;\\mathrm{{m}}", answer=True),
               EQ(f"T = 2\\pi\\sqrt{{\\frac{{m}}{{k}}}} = {bl['T']}\\;\\mathrm{{s}}", answer=True),
               T("The same period as on the floor.")]),

        slide("z01", "close", "Summary", 2,
              ("next: the energy of an oscillator.", "what sets ω for a spring? (k and m.)",
               "F = −kx ⇒ cosine motion."),
              [T("$f = 1/T$; $\\omega = 2\\pi f$."),
               T("$x = A\\cos(\\omega t + \\phi)$; $v_{\\max} = A\\omega$, $a_{\\max} = A\\omega^2$."),
               T("$\\omega = \\sqrt{k/m}$; gravity only shifts the centre.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "ultrasound and block on a spring; the hanging block is our follow-up.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define the terms period and frequency.",
                   "List the characteristics of simple harmonic motion.",
                   "Explain the concept of phase shift.",
                   "Write the equations of motion for the system of a mass and spring undergoing simple harmonic "
                   "motion.",
                   "Describe the motion of a mass oscillating on a vertical spring."],
                  slides,
                  [claim("c_period", "The period T is the time for one oscillation; the frequency f = 1/T is the "
                                     "number of oscillations per unit time, in hertz (1 Hz = 1 s^-1)."),
                   claim("c_shm", "Simple harmonic motion is oscillation in which the restoring force is "
                                  "proportional to the displacement, F = -kx; its period does not depend on the "
                                  "amplitude A."),
                   claim("c_xt", "In SHM, x(t) = A cos(omega t + phi), with angular frequency omega = 2 pi / T and "
                                 "phase shift phi set by the initial conditions."),
                   claim("c_va", "v(t) = -A omega sin(omega t + phi) and a(t) = -A omega^2 cos(omega t + phi); "
                                 "v_max = A omega at equilibrium and a_max = A omega^2 at the turning points."),
                   claim("c_omega", "For a mass on a spring, omega = sqrt(k/m), T = 2 pi sqrt(m/k)."),
                   claim("c_vert", "For a vertical spring, gravity shifts the equilibrium by mg/k; about the new "
                                   "equilibrium the net force is -ky and the motion is SHM with the same period.")],
                  [drawing("d_spring", "spring_amp", "A block on a spring: equilibrium at 0, turning points at ±A.",
                           at=0.6, force="$F = -kx$"),
                   drawing("d_xt", "graph", "Position against time for SHM released from rest at +A.",
                           curves=cu["x"], xlabel="$t$", ylabel="$x$", xticks=cu["xt"], yticks=cu["yt"]),
                   drawing("d_shift", "graph", "Two SHM curves differing only in phase.", curves=cu["shift"],
                           xlabel="$t$", ylabel="$x$", xticks=cu["xt"], yticks=cu["yt"]),
                   drawing("d_xva", "graph", "x, v and a against time, each scaled to its own maximum.",
                           curves=cu["xva"], xlabel="$t$", ylabel="", xticks=cu["xt1"]),
                   drawing("d_vert", "spring_vertical", "A spring relaxed, at equilibrium with a block, and pulled "
                           "down further.")])
