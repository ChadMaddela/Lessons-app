"""16.7 Standing Waves and Resonance (OpenStax 16.7). Our own words and drawings. Book values come from
assets/up1/data/ch16.json (the heavier hanging mass under "own" is ours); every number on a slide is computed
below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "16.07"
TITLE = "Standing Waves and Resonance"


def standing() -> dict:
    """The book's example: L = 2.00 m, mu = 0.006 kg/m, a 2.00 kg hanging mass (F_T = mg).
    v = sqrt(mg / mu), lambda_n = 2L / n, f_n = n v / (2L) (the book: 57.15 m/s; 14.29, 28.58, 42.87 Hz).
    Your turn: twice the hanging mass multiplies every f_n by sqrt 2."""
    s = data(16)["standing"]
    G = data(16)["g"]
    kf = data(16)["own"]["mass_factor"]
    F = s["m"] * G
    v = math.sqrt(F / s["mu"])
    lam = [2 * s["L"] / n for n in (1, 2, 3)]
    f = [n * v / (2 * s["L"]) for n in (1, 2, 3)]
    v2 = math.sqrt(kf * F / s["mu"])
    return {"L": sf(s["L"], 3), "mu": g(s["mu"]), "m": sf(s["m"], 3), "g": g(G), "F": sf(F, 3), "v": sf(v, 3),
            "lam": [sf(x, 3) for x in lam], "f": [sf(x, 3) for x in f], "kf": g(kf), "m2": sf(kf * s["m"], 3),
            "v2": sf(v2, 3), "f2": sf(v2 / (2 * s["L"]), 3), "r": sf(math.sqrt(kf), 3)}


def spec() -> dict:
    s = standing()
    lam, f = s["lam"], s["f"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("pluck a guitar string: it vibrates in loops that stay in place.",
              "do the loops of a plucked string move along it? (No.)", "a wave and its reflection make a pattern "
              "that stands still."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("only some frequencies fit on a string of fixed length.", "why does a guitar string give one note? "
               "(Its length picks the frequencies.)", "fit whole loops."),
              [T("Describe standing waves and how they are made."),
               T("Describe the modes of a standing wave on a string."),
               T("Give examples of standing waves beyond strings.")]),

        slide("k01", "concepts", "A standing wave", 3,
              ("send a wave along a string; it reflects; the two overlap. The book slips a sign in this expansion; "
               "its result is right.", "at a node, does the string ever move? "
               "(No.)", "y = 2A sin kx cos ωt."),
              [T("Add $y_1 = A\\sin(kx - \\omega t)$ and $y_2 = A\\sin(kx + \\omega t)$:", "c_standing"),
               EQ("y(x, t) = \\left[2A\\sin kx\\right]\\cos\\omega t"),
               T("Each point just moves up and down; the shape does not travel.", "c_standing"),
               T("Nodes never move; antinodes swing the most.", "c_standing")]),
        slide("k02", "concepts", "Nodes and antinodes", 2,
              ("nodes are where sin kx = 0; antinodes where it is ±1.", "how far apart are two nodes? (Half a "
               "wavelength.)", "node to node = λ/2."),
              [T("Nodes at $x = 0, \\lambda/2, \\lambda, \\ldots$", "c_nodes"),
               T("Antinodes halfway between: $x = \\lambda/4, 3\\lambda/4, \\ldots$", "c_nodes"),
               T("Node to node: half a wavelength.", "c_nodes")]),
        slide("k03", "concepts", "Modes of a string fixed at both ends", 3,
              ("both ends are nodes, so a whole number of half-wavelengths must fit.", "is the second mode's "
               "frequency twice the first? (Yes.)", "λₙ = 2L/n; fₙ = nf₁."),
              [EQ("\\lambda_n = \\frac{2L}{n}, \\qquad f_n = \\frac{nv}{2L} = nf_1"),
               T("Here $n = 1, 2, 3, \\ldots$ counts the loops.", "c_modes"),
               T("$n = 1$: the fundamental. Higher $n$: the harmonics.", "c_modes"),
               T("Driving at one of these frequencies is resonance.", "c_modes")], diagram="d_modes"),

        slide("e1a", "example", "Example: a string on a pulley", 2,
              ("the book's example: the hanging weight sets the tension. The book writes g in m/s; it means m/s².", "what is F_T here? (mg.)",
               "v first, then λₙ and fₙ."),
              [T(f"A string {s['L']} m long between a vibrator and a pulley has μ = {s['mu']} kg/m."),
               T(f"It holds a {s['m']} kg hanging mass. Use $g$ = {s['g']} m/s²."),
               T("Find the wave speed, and λ and $f$ of the first three modes.")], diagram="d_setup3"),
        slide("e1b", "example", "Example: the wave speed", 2,
              ("the tension is the weight of the hanging mass.", "a heavier mass: faster or slower wave? (Faster.)",
               "F_T = mg; v = √(F_T/μ)."),
              [EQ(f"F_T = mg = ({s['m']})({s['g']}) = {s['F']}\\;\\mathrm{{N}}"),
               EQ(f"v = \\sqrt{{\\frac{{F_T}}{{\\mu}}}} = \\sqrt{{\\frac{{{s['F']}}}{{{s['mu']}}}}} = {s['v']}\\;"
                  f"\\mathrm{{m/s}}", answer=True)], diagram="d_setup"),
        slide("e1c", "example", "Example: the first three modes", 4,
              ("each mode adds one more loop.", "what pattern do the frequencies follow? (f, 2f, 3f.)",
               "λₙ = 2L/n; fₙ = v/λₙ."),
              [EQ(f"\\lambda_1 = {lam[0]}\\;\\mathrm{{m}}, \\quad \\lambda_2 = {lam[1]}\\;\\mathrm{{m}}, \\quad "
                  f"\\lambda_3 = {lam[2]}\\;\\mathrm{{m}}", answer=True),
               EQ(f"f_1 = \\frac{{v}}{{2L}} = \\frac{{{s['v']}}}{{2({s['L']})}} = {f[0]}\\;\\mathrm{{Hz}}", answer=True),
               EQ(f"f_2 = {f[1]}\\;\\mathrm{{Hz}}, \\quad f_3 = {f[2]}\\;\\mathrm{{Hz}}", answer=True)]),

        slide("k04", "concepts", "Other standing waves", 2,
              ("any medium with boundaries has its own modes: drums, rods, air in a pipe.", "what plays the part of "
               "a fixed end in a pipe? (A closed end.)", "boundaries pick the modes."),
              [T("Drum skins, rods and air in pipes also have modes.", "c_other"),
               T("The same formulas hold with antinodes at both ends.", "c_other"),
               T("Sound in pipes comes next chapter.", "c_other")]),

        slide("y01", "example", "Your turn: a heavier mass", 2,
              ("our own follow-up to the example.", "does f₁ double? (No.)", "f ∝ √F_T."),
              [T(f"The hanging mass is changed to {s['m2']} kg; nothing else changes."),
               T("Find the new wave speed and the new fundamental frequency.")]),
        slide("y02", "example", "Your turn: answer", 2,
              (f"{s['kf']} times the tension gives √{s['kf']} = {s['r']} times the speed and every frequency.",
               "how would you double f₁? (Four times the mass.)", "f₁ = v/(2L)."),
              [EQ(f"v = \\sqrt{{\\frac{{({s['m2']})({s['g']})}}{{{s['mu']}}}}} = {s['v2']}\\;\\mathrm{{m/s}}",
                  answer=True),
               EQ(f"f_1 = \\frac{{{s['v2']}}}{{2({s['L']})}} = {s['f2']}\\;\\mathrm{{Hz}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("this ends waves; next chapter: sound.", "with antinodes at both ends, do the formulas change? (No.)",
               "fₙ = nv/(2L)."),
              [T("A wave and its reflection make a standing wave."),
               T("Nodes λ/2 apart; antinodes halfway between."),
               T("Fixed ends: $\\lambda_n = 2L/n$, $f_n = nv/(2L)$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example is the book's string "
               "on a pulley; the heavier mass is our follow-up.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe standing waves and explain how they are produced.",
                   "Describe the modes of a standing wave on a string.",
                   "Provide examples of standing waves beyond the waves on a string."],
                  slides,
                  [claim("c_standing", "Two identical waves moving in opposite directions superpose to "
                                       "y = 2A sin(kx) cos(omega t), a standing wave that does not propagate."),
                   claim("c_nodes", "Nodes are at x = n lambda/2 and antinodes at x = lambda/4, 3 lambda/4, ...; "
                                    "adjacent nodes are half a wavelength apart."),
                   claim("c_modes", "On a string fixed at both ends, lambda_n = 2L/n and f_n = n v/(2L) = n f_1; "
                                    "n = 1 is the fundamental, and driving at f_n produces resonance."),
                   claim("c_other", "Standing waves also form in membranes, rods and air columns; the same formulas "
                                    "hold for any symmetric boundary conditions (nodes or antinodes at both ends).")],
                  [drawing("d_modes", "modes", "The first three modes of a string fixed at both ends.",
                           labels=["$n = 1$: $\\lambda_1 = 2L$", "$n = 2$: $\\lambda_2 = L$",
                                   "$n = 3$: $\\lambda_3 = 2L/3$"]),
                   drawing("d_setup", "string_pulley", "A string between a vibrator and a pulley, with a hanging "
                           "mass.", length="$L$"),
                   drawing("d_setup3", "string_pulley", "The string vibrating in its third mode.", mode=3)])
