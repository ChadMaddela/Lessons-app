"""15.6 Damped Oscillations (OpenStax 15.6). Our own words and drawings. The section has no worked example; ours
use the assumed values in assets/up1/data/ch15.json under "own". Every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "15.06"
TITLE = "Damped Oscillations"
N = 160


def oscillator() -> dict:
    """Our example: m = 0.50 kg, k = 50 N/m, b = 1.0 kg/s. omega_0 = sqrt(k/m), gamma = b / 2m,
    omega = sqrt(omega_0^2 - gamma^2), b_c = sqrt(4 m k); the amplitude halves when e^(-gamma t) = 1/2,
    t = ln 2 / gamma."""
    o = data(15)["own"]["damped"]
    m, k, b = o["m"], o["k"], o["b"]
    w0 = math.sqrt(k / m)
    gam = b / (2 * m)
    w = math.sqrt(w0 ** 2 - gam ** 2)
    bc = math.sqrt(4 * m * k)
    assert b < bc
    return {"m": sf(m, 2), "k": sf(k, 2), "b": sf(b, 2), "w0": sf(w0, 3), "gam": sf(gam, 2), "w": sf(w, 3),
            "w02": sf(w0 ** 2, 3), "gam2": sf(gam ** 2, 3), "bc": sf(bc, 3), "th": sf(math.log(2) / gam, 3),
            "pc": sf(100 * (w0 - w) / w0, 1)}


def shock() -> dict:
    """Our own: a car's share on one wheel, m = 300 kg on a spring k = 3.0e4 N/m; critical damping
    b_c = sqrt(4 m k)."""
    s = data(15)["own"]["shock"]
    return {"m": sf(s["m"], 3), "k": sci(s["k"], 2), "bc": sci(math.sqrt(4 * s["m"] * s["k"]), 3)}


def curves() -> dict:
    """Graph points with omega_0 = 1, released from rest at x = 1: an underdamped curve (gamma = 0.1) with its
    envelope +-e^(-gamma t); and the three cases gamma = 0.2 (under), 1 (critical) and 2 (over)."""
    def under(z, t):
        wd = math.sqrt(1 - z * z)
        return math.exp(-z * t) * (math.cos(wd * t) + z / wd * math.sin(wd * t))

    def over(z, t):
        r1, r2 = -z + math.sqrt(z * z - 1), -z - math.sqrt(z * z - 1)
        return (r2 * math.exp(r1 * t) - r1 * math.exp(r2 * t)) / (r2 - r1)

    ts = [30 * i / N for i in range(N + 1)]
    env = [math.exp(-0.1 * t) for t in ts]
    damped = [["$x$", ts, [under(0.1, t) for t in ts], "red", 8, "left"],
              ["$A_0 e^{-bt/2m}$", ts, env, "grey", 60, "left"], ["", ts, [-e for e in env], "grey"]]
    t3 = [15 * i / N for i in range(N + 1)]
    cases = [["under", t3, [under(0.2, t) for t in t3], "red", 38, "left"],
             ["critical", t3, [(1 + t) * math.exp(-t) for t in t3], "blue", 30, "left"],
             ["over", t3, [over(2.0, t) for t in t3], "grey", 22, "left"]]
    return {"damped": damped, "cases": cases}


def spec() -> dict:
    o, s, cu = oscillator(), shock(), curves()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a plucked string fades; a swing stops if nobody pushes. Friction takes the "
              "energy.", "name something that stops oscillating by itself. (A swing, a guitar string.)",
              "real oscillators lose energy."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("we add a friction force to the spring.", "why are undamped oscillators rare? (There is almost "
               "always some friction.)", "SHM plus a drag force."),
              [T("Describe the motion of damped harmonic motion."),
               T("Write the equation of motion for damped harmonic oscillations."),
               T("Tell underdamped, critically damped and overdamped motion apart.")]),

        slide("k01", "concepts", "A damping force", 3,
              ("a damper is a piston in oil: the faster it moves, the harder the oil pushes back.", "which way does "
               "the damping force point? (Against the velocity.)", "F = −bv."),
              [T("Drag $F = -bv$: it grows with speed.", "c_damp"),
               T("$b$: the damping constant (kg/s).", "c_damp"),
               T("Newton's second law with the spring force:", "c_damp"),
               EQ("m\\frac{d^2x}{dt^2} + b\\frac{dx}{dt} + kx = 0")], diagram="d_damper"),
        slide("k02", "concepts", "Underdamped motion", 3,
              ("with small b it still oscillates, but the amplitude shrinks exponentially.", "is the new ω larger or "
               "smaller than ω₀? (Smaller.)", "a cosine inside a shrinking envelope."),
              [EQ("x(t) = A_0 e^{-bt/2m}\\cos(\\omega t + \\phi)"),
               EQ("\\omega = \\sqrt{\\omega_0^2 - \\left(\\frac{b}{2m}\\right)^2}, \\quad \\omega_0 = \\sqrt{\\frac{k}{m}}"),
               T("The amplitude decays; ω is a little below ω₀.", "c_under")], diagram="d_decay"),
        slide("k03", "concepts", "Three kinds of damping", 3,
              ("critical damping returns fastest without overshooting: car shock absorbers aim for it.", "which "
               "curve crosses zero? (Underdamped.)", "compare b with √(4mk)."),
              [T("Underdamped, $b < \\sqrt{4mk}$: oscillates while it decays.", "c_cases"),
               T("Critically damped, $b = \\sqrt{4mk}$: back to 0 fastest, no swing.", "c_cases"),
               T("Overdamped, $b > \\sqrt{4mk}$: creeps back slowly, no swing.", "c_cases")], diagram="d_cases"),

        slide("e1a", "example", "Example: a damped spring", 2,
              ("our example.", "what do we compare b with? (√(4mk).)", "ω₀ first."),
              [T(f"A {o['m']} kg block on a spring, $k$ = {o['k']} N/m, has a damper with $b$ = {o['b']} kg/s."),
               T("(a) Find ω₀ and the damped ω."),
               T("(b) Find the critical damping constant. Which case is this?"),
               T("(c) How long until the amplitude is halved?")], diagram="d_damper"),
        slide("e1b", "example", "Example: (a) and (b)", 4,
              ("b/2m has units of 1/s.", f"is the change in ω big? (No: {o['pc']} %.)", "ω = √(ω₀² − (b/2m)²)."),
              [EQ(f"\\omega_0 = \\sqrt{{\\frac{{{o['k']}}}{{{o['m']}}}}} = {o['w0']}\\;\\mathrm{{rad/s}}, \\quad "
                  f"\\frac{{b}}{{2m}} = \\frac{{{o['b']}}}{{2({o['m']})}} = {o['gam']}\\;\\mathrm{{s}}^{{-1}}"),
               EQ(f"\\omega = \\sqrt{{{o['w02']} - {o['gam2']}}} = {o['w']}\\;\\mathrm{{rad/s}}", answer=True),
               EQ(f"b_c = \\sqrt{{4mk}} = \\sqrt{{4({o['m']})({o['k']})}} = {o['bc']}\\;\\mathrm{{kg/s}}", answer=True),
               T(f"$b$ = {o['b']} kg/s is less than $b_c$: underdamped.")]),
        slide("e1c", "example", "Example: (c) half the amplitude", 3,
              ("take the natural log of both sides.", "does halving take longer with less damping? (Yes.)",
               "e^(−bt/2m) = ½."),
              [EQ("e^{-bt/2m} = \\tfrac{1}{2} \\;\\Rightarrow\\; t = \\frac{2m\\,(\\ln 2)}{b}"),
               EQ(f"t = \\frac{{(\\ln 2)}}{{{o['gam']}}} = {o['th']}\\;\\mathrm{{s}}", answer=True)]),

        slide("y01", "example", "Your turn: a car's shock absorber", 2,
              ("our own numbers for one wheel of a car.", "why would a car want critical damping? (No bouncing, quick "
               "return.)", "b_c = √(4mk)."),
              [T(f"One wheel carries {s['m']} kg on a spring of $k = {s['k']}$ N/m."),
               T("What damping constant makes it critically damped?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the same formula, bigger numbers.", "with a worn shock (smaller b), what happens? (The car bounces.)",
               "b_c = √(4mk)."),
              [EQ(f"b_c = \\sqrt{{4mk}} = \\sqrt{{4({s['m']})({s['k']})}} = {s['bc']}\\;\\mathrm{{kg/s}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: driving an oscillator, and resonance.", "which case returns fastest without swinging? "
               "(Critical.)", "F = −bv drains the energy."),
              [T("$m\\,d^2x/dt^2 + b\\,dx/dt + kx = 0$."),
               T("Underdamped: $x = A_0e^{-bt/2m}\\cos(\\omega t + \\phi)$."),
               T("Compare $b$ with $\\sqrt{4mk}$: under, critical, over.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the section has no worked "
               "example, so the values are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the motion of damped harmonic motion.",
                   "Write the equations of motion for damped harmonic oscillations.",
                   "Distinguish underdamped, critically damped and overdamped motion."],
                  slides,
                  [claim("c_damp", "A damping force proportional to velocity, F = -bv, gives the equation of motion "
                                   "m x'' + b x' + k x = 0."),
                   claim("c_under", "For small damping, x = A0 e^(-bt/2m) cos(omega t + phi) with "
                                    "omega = sqrt(omega_0^2 - (b/2m)^2), omega_0 = sqrt(k/m)."),
                   claim("c_cases", "The system is underdamped for b < sqrt(4mk), critically damped for "
                                    "b = sqrt(4mk) (fastest return without oscillating) and overdamped for "
                                    "b > sqrt(4mk).")],
                  [drawing("d_damper", "damper", "A block held by a spring and a damper."),
                   drawing("d_decay", "graph", "Underdamped motion inside its shrinking envelope.",
                           curves=cu["damped"], xlabel="$t$", ylabel="$x$", yticks=[[1, "$A_0$"]]),
                   drawing("d_cases", "graph", "Released from rest: underdamped, critically damped and overdamped.",
                           curves=cu["cases"], xlabel="$t$", ylabel="$x$")])
