"""16.3 Mathematics of Waves (OpenStax 16.3). Our own words and drawings. Book values come from
assets/up1/data/ch16.json; every number on a slide is computed below. The book's crest condition and cosine
form have sign slips (see the data note); the slides use y = A sin(kx - wt + phi) for a wave moving to +x."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "16.03"
TITLE = "Mathematics of Waves"
N = 160


def wavefn() -> dict:
    """The book's example: y = (0.2 m) sin(6.28 x - 1.57 t). lambda = 2 pi / k, T = 2 pi / omega, v = omega / k;
    our follow-up: the string's largest transverse speed A omega and acceleration A omega^2."""
    w = data(16)["wavefn"]
    A, k, om, t2 = w["A"], w["k"], w["w"], w["t2"]
    lam, T_, v = 2 * math.pi / k, 2 * math.pi / om, om / k
    xs = [2.0 * i / N for i in range(N + 1)]
    curves = [["$t = 0$", xs, [A * math.sin(k * x) for x in xs], "grey",
               round((math.pi / 2 / k + lam) / xs[-1] * N), "right"],
              [f"$t$ = {g(t2)} s", xs, [A * math.sin(k * x - om * t2) for x in xs], "red",
               round(((math.pi / 2 + om * t2) / k + lam) / xs[-1] * N), "left"]]
    return {"A": g(A), "k": sf(k, 3), "w": sf(om, 3), "lam": sf(lam, 3), "T": sf(T_, 3), "v": sf(v, 3),
            "vy": sf(A * om, 3), "ay": sf(A * om ** 2, 3), "t2": g(t2), "dx": sf(v * t2, 2), "curves": curves,
            "xt": [[v, g(v)] for v in (0.5, 1.0, 1.5)], "yt": [[A, g(A)], [-A, "−" + g(A)]]}


def check() -> dict:
    """The book's exercise: y = (0.50 m) cos(0.20 pi x - 4.00 pi t + pi/10). It has the form f(x - vt), so it
    solves the wave equation, with v = omega / k (the book prints no answer)."""
    c = data(16)["check_wave"]
    k, om = c["k_pi"] * math.pi, c["w_pi"] * math.pi
    return {"A": sf(c["A"], 2), "pd": g(c["phi_div"]), "kp": sf(c["k_pi"], 2), "wp": sf(c["w_pi"], 3), "lam": sf(2 * math.pi / k, 3),
            "T": sf(2 * math.pi / om, 3), "v": sf(om / k, 3)}


def spec() -> dict:
    wf, ck = wavefn(), check()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a photo of a wave shows a shape; a video shows that shape sliding along.",
              "what two things does the height of a rope depend on? (Where you look and when.)",
              "y depends on x and t."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one formula describes the whole wave.", "what is the difference between the wave's speed and the "
               "rope's speed? (We will see.)", "y(x, t)."),
              [T("Write the equation of a wave moving at constant speed."),
               T("Find the velocity and acceleration of the medium."),
               T("Show how the medium's velocity differs from the wave speed.")]),

        slide("k01", "concepts", "A shape that slides", 3,
              ("a pulse keeps its shape and moves Δx = vΔt.", "after twice the time, how far has it moved? "
               "(Twice as far.)", "replace x by x − vt."),
              [T("A pulse moves without changing shape: $\\Delta x = v\\,\\Delta t$.", "c_pulse"),
               T("If $y = f(x)$ at $t = 0$, then later:", "c_pulse"),
               EQ("y(x, t) = f(x - vt)"),
               T("$x - vt$: moving to $+x$; $x + vt$: moving to $-x$.", "c_pulse")]),
        slide("k02", "concepts", "A sine wave", 3,
              ("k counts radians per metre; ω counts radians per second. The book's cosine form slips a sign: minus "
               "ωt means moving to +x.", "which sign means moving to +x? "
               "(Minus.)", "y = A sin(kx − ωt + φ)."),
              [EQ("y(x, t) = A\\sin(kx - \\omega t + \\phi)"),
               EQ("k = \\frac{2\\pi}{\\lambda}, \\qquad \\omega = \\frac{2\\pi}{T}"),
               T("$k$: wave number (rad/m). $\\phi$: phase shift.", "c_sine"),
               T("With $+\\omega t$ the wave moves to $-x$.", "c_sine")], diagram="d_snap"),
        slide("k03", "concepts", "Speed from k and ω", 2,
              ("divide: ω/k = (2π/T)/(2π/λ) = λ/T.", "what are the units of ω/k? (m/s.)", "v = ω/k."),
              [EQ("v = \\frac{\\lambda}{T} = \\frac{\\omega}{k}"),
               T("Read $k$ and ω from the equation; divide.", "c_sine")]),

        slide("e1a", "example", "Example 1: a wave on a string", 2,
              ("the book's example.", "which number is the amplitude? (The one in front.)", "match to "
               "A sin(kx − ωt)."),
              [T(f"$y(x, t) = ({wf['A']}\\;\\mathrm{{m}})\\sin({wf['k']}\\,x - {wf['w']}\\,t)$, $x$ in m, $t$ in s."),
               T("Find the amplitude, wavelength, period and speed."),
               T("Which way does it move?")]),
        slide("e1b", "example", "Example 1: solution", 4,
              (f"in {wf['t2']} s the crests move {wf['dx']} m to the right, as the graph shows.", "is "
               "λ/T the same as ω/k here? (Yes.)", "λ = 2π/k, T = 2π/ω, v = ω/k."),
              [T(f"$A$ = {wf['A']} m; minus sign: it moves to $+x$."),
               EQ(f"\\lambda = \\frac{{2\\pi}}{{{wf['k']}}} = {wf['lam']}\\;\\mathrm{{m}}", answer=True),
               EQ(f"T = \\frac{{2\\pi}}{{{wf['w']}}} = {wf['T']}\\;\\mathrm{{s}}", answer=True),
               EQ(f"v = \\frac{{\\omega}}{{k}} = \\frac{{{wf['w']}}}{{{wf['k']}}} = {wf['v']}\\;\\mathrm{{m/s}}",
                  answer=True)], diagram="d_snap"),

        slide("k04", "concepts", "How the string moves", 3,
              ("each bit of string does SHM up and down; take ∂/∂t with x fixed.", "is the string's top speed the "
               "same as the wave speed? (No.)", "medium speed ≠ wave speed."),
              [EQ("v_y = \\frac{\\partial y}{\\partial t} = -A\\omega\\cos(kx - \\omega t + \\phi)"),
               EQ("a_y = \\frac{\\partial^2 y}{\\partial t^2} = -A\\omega^2\\sin(kx - \\omega t + \\phi)"),
               T("$\\partial y/\\partial t$: rate of change in time, with $x$ held fixed.", "c_medium"),
               T("Largest: $A\\omega$ and $A\\omega^2$. The wave speed is ω/$k$.", "c_medium")]),
        slide("e1c", "example", "Example 1: the string itself", 3,
              ("our follow-up to the book's example.", "which is faster here, the wave or the string? (The string, "
               "a little.)", "Aω, Aω²."),
              [EQ(f"v_{{y,\\mathrm{{max}}}} = A\\omega = ({wf['A']})({wf['w']}) = {wf['vy']}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"a_{{y,\\mathrm{{max}}}} = A\\omega^2 = ({wf['A']})({wf['w']})^2 = {wf['ay']}\\;\\mathrm{{m/s}}^2",
                  answer=True),
               T(f"The wave itself moves at {wf['v']} m/s, along $x$.")]),

        slide("k05", "concepts", "The wave equation", 3,
              ("any shape f(x − vt) or f(x + vt) solves it.", "could a cosine work as well as a sine? (Yes: it is a "
               "sine shifted.)", "∂²y/∂x² = (1/v²) ∂²y/∂t²."),
              [EQ("\\frac{\\partial^2 y}{\\partial x^2} = \\frac{1}{v^2}\\,\\frac{\\partial^2 y}{\\partial t^2}"),
               T("Every wave $y = f(x \\mp vt)$ solves it.", "c_eq"),
               T("Waves add: the sum of two solutions is a solution.", "c_eq")]),

        slide("y01", "example", "Your turn: is this a wave?", 2,
              ("the book's exercise; it prints no answer.", "what form must y have? (A function of x − vt.)",
               "find k, ω; check the form."),
              [T(f"$y(x, t) = ({ck['A']}\\;\\mathrm{{m}})\\cos({ck['kp']}\\pi\\,x - {ck['wp']}\\pi\\,t + \\pi/{ck['pd']})$"),
               T("(a) Does it solve the wave equation?"),
               T("(b) Find its wavelength, period and speed.")]),
        slide("y02", "example", "Your turn: answer", 3,
              ("factor out k: kx − ωt = k(x − vt).", "which way does it move? (+x.)", "v = ω/k."),
              [T("(a) Yes: it has the form $f(x - vt)$."),
               EQ(f"\\lambda = \\frac{{2\\pi}}{{{ck['kp']}\\pi}} = {ck['lam']}\\;\\mathrm{{m}}, \\quad "
                  f"T = \\frac{{2\\pi}}{{{ck['wp']}\\pi}} = {ck['T']}\\;\\mathrm{{s}}", answer=True),
               EQ(f"v = \\frac{{\\omega}}{{k}} = \\frac{{{ck['wp']}\\pi}}{{{ck['kp']}\\pi}} = {ck['v']}\\;"
                  f"\\mathrm{{m/s}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: what sets the speed of a wave on a string.", "which sign moves a wave to −x? (+ωt.)",
               "y = A sin(kx − ωt + φ)."),
              [T("$y = A\\sin(kx - \\omega t + \\phi)$; $k = 2\\pi/\\lambda$, $\\omega = 2\\pi/T$."),
               T("$v = \\omega/k$; the medium moves at up to $A\\omega$."),
               T("Waves solve $\\partial^2 y/\\partial x^2 = (1/v^2)\\,\\partial^2 y/\\partial t^2$.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example and the exercise are "
               "the book's; the string's speed and acceleration are our follow-up.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Model a wave, moving with a constant wave velocity, with a mathematical expression.",
                   "Calculate the velocity and acceleration of the medium.",
                   "Show how the velocity of the medium differs from the wave velocity (propagation velocity)."],
                  slides,
                  [claim("c_pulse", "A pulse moving at constant speed keeps its shape: y(x, t) = f(x - vt) for "
                                    "motion in +x, f(x + vt) for -x."),
                   claim("c_sine", "A sinusoidal wave is y = A sin(kx - omega t + phi), with k = 2 pi / lambda, "
                                   "omega = 2 pi / T and speed v = omega / k."),
                   claim("c_medium", "The medium's transverse velocity is -A omega cos(kx - omega t + phi) and its "
                                     "acceleration -A omega^2 sin(kx - omega t + phi); these differ from the wave "
                                     "speed."),
                   claim("c_eq", "Waves satisfy the linear wave equation d2y/dx2 = (1/v^2) d2y/dt2, and the sum of "
                                 "solutions is a solution.")],
                  [drawing("d_snap", "graph", "The example's wave at two times; it has moved to the right.",
                           curves=wf["curves"], xlabel="$x$ (m)", ylabel="$y$ (m)", xticks=wf["xt"],
                           yticks=wf["yt"])])
