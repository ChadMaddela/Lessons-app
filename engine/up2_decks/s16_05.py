"""16.5 Momentum and Radiation Pressure (University Physics Vol. 2, 16.5). Our own words; the Halley's comet example
and the LightSail example (here the exercise) are the book's, with values in assets/up2/data/ch16.json, and every
number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, lesson, sci, sf, slide

ID = "16.05"
TITLE = "Momentum and Radiation Pressure"


def comet() -> dict:
    k, p = data(16)["const"], data(16)["halley"]
    i = float(f"{p['Psun'] / (4 * math.pi * p['r'] ** 2):.2g}")
    pr = float(f"{2 * i / k['c']:.2g}")
    return {"r": sci(p["r"], 2), "Ps": sci(p["Psun"], 2), "m": p["m"], "A": sci(p["A"], 2), "Ms": sci(p["Msun"], 2),
            "G": sci(k["G"], 3), "c": sci(k["c"], 3), "I": sci(i, 2), "p": sci(pr, 2), "F": sci(pr * p["A"], 2),
            "Fg": sf(k["G"] * p["Msun"] * p["m"] / p["r"] ** 2, 2),
            "ratio": sci(float(sf(k["G"] * p["Msun"] * p["m"] / p["r"] ** 2, 2)) / (pr * p["A"]), 2)}


def sail() -> dict:
    k, p = data(16)["const"], data(16)["sail"]
    f = 2 * p["I"] * p["A"] / k["c"]
    return {"I": p["I"], "A": p["A"], "m": sf(p["m"], 2), "c": sci(k["c"], 3), "F": sci(f, 3),
            "a": sci(float(f"{f:.3g}") / p["m"], 2)}


def spec() -> dict:
    h, s = comet(), sail()
    slides = [
        slide("s01", "intro", TITLE, 2,
              ("light carries momentum as well as energy, so it pushes on whatever it hits.",
               "why does a comet's dust tail point away from the Sun? (Sunlight pushes the dust.)", "light pushes."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the push is tiny, but in space nothing else gets in the way.", "can you feel sunlight push you? "
               "(No: far too small.)", "pressure from light."),
              [T("Relate the radiation pressure of a wave to its intensity."),
               T("Explain how this small pressure can still have visible effects in space.")]),

        slide("k01", "concepts", "Radiation pressure", 3,
              ("a wave that is absorbed gives up its momentum; one that bounces back gives twice as much.",
               "which is pushed harder, a black sheet or a mirror? (The mirror.)", "absorb: one; reflect: two."),
              [EQ("p = \\frac{I}{c}\\;\\text{(absorbed)}, \\qquad p = \\frac{2I}{c}\\;\\text{(reflected)}"),
               EQ("F = pA"),
               T("A wave carrying energy $U$ also carries momentum $U/c$; that is the push.", "pressure"),
               T("$p$: radiation pressure (N/m²), not momentum; $I$: intensity; $A$: area facing the light.",
                 "pressure")]),
        slide("k02", "concepts", "Small but real", 2,
              ("dividing by c makes the pressure tiny, yet in space it acts all the time with no friction.",
               "what else could use this push? (A solar sail.)", "tiny push, long time."),
              [T("Sunlight pushes dust from a comet into a dust tail that points away from the Sun.", "effects"),
               T("A solar sail: a large, light mirror that sunlight slowly speeds up.", "effects")]),

        slide("e1a", "example", "Example 1: Halley's comet", 1,
              ("the book's example.", "the Sun's power spreads over what shape? (A sphere.)",
               "intensity, pressure, force."),
              [T(f"At its closest, the comet is ${h['r']}$ m from the Sun, whose power output is ${h['Ps']}$ W."),
               T("(a) Find the radiation pressure on the comet, if it reflects all the light."),
               T(f"(b) A {h['m']} kg chunk with cross-section ${h['A']}$ m² breaks off. Compare the light's force on "
                 "it with the Sun's gravity.")]),
        slide("e1b", "example", "Example 1: solution (a)", 2,
              ("intensity first, then twice I over c for a mirror.", "would a dark comet feel more or less? (Less: "
               "half as much.)", "two I over c."),
              [EQ(f"I = \\frac{{P}}{{4\\pi r^2}} = \\frac{{{h['Ps']}}}{{4\\pi({h['r']})^2}} = {h['I']}\\;"
                  f"\\mathrm{{W/m^2}}", answer=True),
               EQ(f"p = \\frac{{2I}}{{c}} = \\frac{{2({h['I']})}}{{{h['c']}}} = {h['p']}\\;\\mathrm{{N/m^2}}",
                  answer=True)]),
        slide("e1c", "example", "Example 1: solution (b)", 3,
              ("gravity wins by far, so light alone cannot pull a heavy chunk away; only fine dust is pushed.",
               "which force falls faster with distance? (Neither: both go as one over r squared.)",
               "gravity wins for big chunks."),
              [EQ(f"F = pA = ({h['p']})({h['A']}) = {h['F']}\\;\\mathrm{{N}}", answer=True),
               EQ(f"F_g = \\frac{{GMm}}{{r^2}} = \\frac{{({h['G']})({h['Ms']})({h['m']})}}{{({h['r']})^2}} = "
                  f"{h['Fg']}\\;\\mathrm{{N}}", answer=True),
               T(f"$G$: gravitational constant; $M$: the Sun's mass; $m$: the chunk's mass. Gravity is about "
                 f"${h['ratio']}$ times larger.")]),

        slide("y01", "example", "Your turn: a light sail", 2,
              ("the book's example, as an exercise.", "absorbed or reflected? (Reflected: it is a mirror.)",
               "force, then acceleration."),
              [T(f"Sunlight near Earth has intensity {s['I']} W/m². A sail of area {s['A']} m² reflects it, and "
                 f"the craft's mass is {s['m']} kg."),
               T("Find the force on the sail and the craft's acceleration.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("tiny, but kept up for months it adds up to a real speed.", "what happens farther from the Sun? "
               "(The push, and so the acceleration, get smaller.)", "two I A over c, then F over m."),
              [EQ(f"F = \\frac{{2IA}}{{c}} = \\frac{{2({s['I']})({s['A']})}}{{{s['c']}}} = {s['F']}\\;\\mathrm{{N}}",
                  answer=True),
               EQ(f"a = \\frac{{F}}{{m}} = \\frac{{{s['F']}}}{{{s['m']}}} = {s['a']}\\;\\mathrm{{m/s^2}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the whole range of electromagnetic waves.", "why is the pressure so small? (We divide by c.)",
               "light pushes, gently."),
              [T("$p = I/c$ when absorbed, $2I/c$ when reflected; $F = pA$."),
               T("Tiny, but it shapes comet tails and can drive solar sails.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the example and exercise are the book's.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the relationship of the radiation pressure and the energy density of an electromagnetic "
                   "wave.",
                   "Explain how the radiation pressure of light, while small, can produce observable astronomical "
                   "effects."],
                  slides,
                  [claim("pressure", "Radiation pressure is I/c on a perfect absorber and 2I/c on a perfect "
                                     "reflector; the force is pA."),
                   claim("effects", "Radiation pressure pushes comet dust into tails and can propel solar sails.")],
                  [])
