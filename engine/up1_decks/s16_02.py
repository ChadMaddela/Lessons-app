"""16.2 Traveling Waves (OpenStax 16.2). Our own words and drawings. Book values come from
assets/up1/data/ch16.json (the water-wave question under "own" is ours); every number on a slide is computed
below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "16.02"
TITLE = "Traveling Waves"
N = 160


def string_wall() -> dict:
    """The book's example: a 30.00 m string, driven at 2.00 Hz, the first crest reaches the wall in 6.00 s.
    v = L / t, T = 1 / f, lambda = v T. The 20.00 cm displacement is not needed."""
    s = data(16)["string_wall"]
    v = s["L"] / s["t"]
    T_ = 1 / s["f"]
    return {"L": sf(s["L"], 4), "f": sf(s["f"], 3), "t": sf(s["t"], 3), "cm": sf(s["disp_cm"], 4),
            "v": sf(v, 3), "T": sf(T_, 3), "lam": sf(v * T_, 3)}


def snapshot() -> dict:
    """The book's example: crests at 2, 10, 18 cm at t = 0 and at 0, 8, 16 cm at t = 3.00 s, amplitude 6.00 cm,
    moving to +x by less than a wavelength. lambda = crest spacing; the crest at 2 cm has moved to 8 cm."""
    s = data(16)["snapshot"]
    c0, c3 = s["crests0_cm"], s["crests3_cm"]
    lam = c0[1] - c0[0]
    shift = c3[1] - c0[0]
    v = shift / s["t"]
    T_ = lam / v
    xs = [24 * i / N for i in range(N + 1)]
    A = s["A_cm"]
    curves = [["$t = 0$", xs, [A * math.cos(2 * math.pi * (x - c0[0]) / lam) for x in xs], "grey",
               round(c0[2] / xs[-1] * N), "left"],
              ["$t$ = " + sf(s["t"], 3) + " s", xs, [A * math.cos(2 * math.pi * (x - c3[1]) / lam) for x in xs],
               "red", round(c3[2] / xs[-1] * N), "right"]]
    return {"lam": sf(lam, 3), "A": sf(A, 3), "c0": sf(c0[0], 3), "c3": sf(c3[1], 3), "shift": sf(shift, 3),
            "t": sf(s["t"], 3), "v": sf(v, 3), "T": sf(T_, 3), "f": sf(1 / T_, 3), "curves": curves,
            "xt": [[c, sf(c, 3)] for c in (c0[0], c3[1])], "yt": [[A, sf(A, 3)], [-A, "−" + sf(A, 3)]]}


def water() -> dict:
    """Our own: water-wave crests 1.2 m apart pass a post every 0.40 s. v = lambda / T."""
    o = data(16)["own"]
    return {"lam": sf(o["pulse_d"], 2), "T": sf(o["pulse_t"], 2), "f": sf(1 / o["pulse_t"], 2),
            "v": sf(o["pulse_d"] / o["pulse_t"], 2)}


def spec() -> dict:
    sw, sn, wa = string_wall(), snapshot(), water()
    slides = [
        slide("s01", "intro", TITLE, 2, ("drop a stone in a pond: rings spread out, but the water itself stays "
              "where it is.", "does a floating leaf travel with the ripples? (No: it bobs up and down.)",
              "a wave carries energy, not matter."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("new words today: wavelength, amplitude, period, frequency, wave speed.", "which of these words did we "
               "meet in oscillations? (Amplitude, period, frequency.)", "words first, then v = λf."),
              [T("Describe the basic features of wave motion."),
               T("Define wavelength, amplitude, period, frequency and wave speed."),
               T("Tell longitudinal and transverse waves apart, with examples."),
               T("List the different types of waves.")]),

        slide("k01", "concepts", "What is a wave?", 3,
              ("a wave is a disturbance that moves; the medium only moves back and forth.", "can sound cross empty "
               "space? (No: it needs a medium.)", "energy moves; the medium stays."),
              [T("A wave carries energy from place to place, not matter.", "c_wave"),
               T("Mechanical waves (sound, water, a string) need a medium.", "c_kinds"),
               T("Electromagnetic waves (light, radio) can cross a vacuum.", "c_kinds"),
               T("Matter waves describe particles such as electrons.", "c_kinds")]),
        slide("k02", "concepts", "Transverse and longitudinal", 3,
              ("watch one point of the medium: does it move across or along the wave's direction?", "a stadium wave: "
               "which kind? (Transverse: people stand up and sit down.)", "across = transverse; along = longitudinal."),
              [T("Transverse: the medium moves at right angles to the wave.", "c_types"),
               T("Example: a wave on a guitar string.", "c_types"),
               T("Longitudinal: the medium moves along the wave's direction.", "c_types"),
               T("Example: sound in air (squeezes and stretches).", "c_types")], diagram="d_types"),
        slide("k03", "concepts", "Describing a wave", 3,
              ("freeze the wave in a photo to see λ and A; watch one point to see T.", "where is one wavelength? "
               "(Crest to the next crest.)", "λ in space, T in time."),
              [T("Wavelength λ: the distance from one crest to the next.", "c_words"),
               T("Amplitude $A$: the largest displacement from rest.", "c_words"),
               T("Period $T$: the time for one full cycle; $f = 1/T$.", "c_words")], diagram="d_snap"),
        slide("k04", "concepts", "Wave speed", 3,
              ("in one period, a crest moves forward by one wavelength.", "if f goes up and v stays, what happens to "
               "λ? (It gets shorter.)", "v = λf."),
              [EQ("v = \\frac{\\lambda}{T} = \\lambda f"),
               T("The medium sets $v$; the source sets $f$.", "c_speed"),
               T("So a higher frequency means a shorter wavelength.", "c_speed")]),

        slide("e1a", "example", "Example 1: a wave on a string", 2,
              (f"the book's example; the {sw['cm']} cm displacement is not needed.", "which number gives the speed? "
               "(Length and time.)", "v first, then T, then λ."),
              [T(f"One end of a {sw['L']} m string is tied to a wall; the other end is shaken at {sw['f']} Hz."),
               T(f"The first crest reaches the wall {sw['t']} s later."),
               T("Find the wave speed, the period and the wavelength.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("each step uses one formula.", "check: λf = v? (Yes.)", "v = d/t, T = 1/f, λ = vT."),
              [EQ(f"v = \\frac{{{sw['L']}\\;\\mathrm{{m}}}}{{{sw['t']}\\;\\mathrm{{s}}}} = {sw['v']}\\;\\mathrm{{m/s}}",
                  answer=True),
               EQ(f"T = \\frac{{1}}{{f}} = \\frac{{1}}{{{sw['f']}}} = {sw['T']}\\;\\mathrm{{s}}", answer=True),
               EQ(f"\\lambda = vT = ({sw['v']})({sw['T']}) = {sw['lam']}\\;\\mathrm{{m}}", answer=True)]),

        slide("e2a", "example", "Example 2: reading a snapshot", 2,
              ("the book's example: two photos of the same wave, taken some seconds apart.", "how do you read λ from "
               "the graph? (Distance between crests.)", "λ and A from one curve; v from the shift."),
              [T(f"The graph shows a wave at $t$ = 0 (grey) and at $t$ = {sn['t']} s (red), in cm."),
               T("It moves to $+x$, less than one wavelength in that time."),
               T("Find λ, $A$, the wave speed, the period and the frequency.")], diagram="d_two"),
        slide("e2b", "example", "Example 2: solution", 4,
              (f"the crest at {sn['c0']} cm has moved to {sn['c3']} cm.", "what is the period's unit here? "
               "(Seconds: cm divided by cm/s.)", "shift / time = v; T = λ/v."),
              [T(f"λ = {sn['lam']} cm (crest to crest); $A$ = {sn['A']} cm."),
               EQ(f"v = \\frac{{{sn['c3']} - {sn['c0']}}}{{{sn['t']}}} = {sn['v']}\\;\\mathrm{{cm/s}}", answer=True),
               EQ(f"T = \\frac{{\\lambda}}{{v}} = \\frac{{{sn['lam']}}}{{{sn['v']}}} = {sn['T']}\\;\\mathrm{{s}}",
                  answer=True),
               EQ(f"f = \\frac{{1}}{{T}} = {sn['f']}\\;\\mathrm{{Hz}}", answer=True)], diagram="d_two"),

        slide("y01", "example", "Your turn: water waves", 2,
              ("our own numbers.", "what is the time between crests called? (The period.)", "v = λ/T."),
              [T(f"Water-wave crests {wa['lam']} m apart pass a post every {wa['T']} s."),
               T("Find their frequency and speed.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the post sees one crest per period.", "a plucked guitar string: is the sound's λ in air the same as "
               "on the string? (No: same f, different speed.)", "f = 1/T; v = λf."),
              [EQ(f"f = \\frac{{1}}{{{wa['T']}}} = {wa['f']}\\;\\mathrm{{Hz}}", answer=True),
               EQ(f"v = \\lambda f = ({wa['lam']})({wa['f']}) = {wa['v']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the equation of a wave.", "for a transverse wave at steady speed, is the medium's speed steady? "
               "(No: it speeds up and slows down.)", "v = λf."),
              [T("A wave carries energy, not matter."),
               T("Transverse: across; longitudinal: along."),
               T("λ, $A$, $T$, $f$; and $v = \\lambda f$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "string and snapshot; the water waves are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the basic characteristics of wave motion.",
                   "Define the terms wavelength, amplitude, period, frequency, and wave speed.",
                   "Explain the difference between longitudinal and transverse waves, and give examples of each type.",
                   "List the different types of waves."],
                  slides,
                  [claim("c_wave", "A wave is a disturbance that propagates and transfers energy without carrying "
                                   "the medium along."),
                   claim("c_kinds", "Mechanical waves need a medium; electromagnetic waves can travel through a "
                                    "vacuum; matter waves describe particles such as electrons."),
                   claim("c_types", "In a transverse wave the medium moves perpendicular to the direction of "
                                    "propagation; in a longitudinal wave it moves parallel to it."),
                   claim("c_words", "Wavelength is the distance between adjacent crests, amplitude the largest "
                                    "displacement from equilibrium, and the period the time for one oscillation."),
                   claim("c_speed", "The wave speed is v = lambda / T = lambda f; for a given medium v is fixed, "
                                    "so higher frequency means shorter wavelength.")],
                  [drawing("d_types", "wave_types", "A transverse wave on a rope and a longitudinal wave in air."),
                   drawing("d_snap", "graph", "A snapshot of a wave: crests one wavelength apart.",
                           curves=[["", sn["curves"][1][1], sn["curves"][1][2], "red"]], xlabel="$x$",
                           ylabel="$y$", texts=[[float(sn["c3"]) + float(sn["lam"]) / 2, float(sn["A"]), "$\\lambda$", "grey"]],
                           yticks=[[float(sn["A"]), "$A$"]],
                           dashed=[[float(sn["c3"]), float(sn["A"]), float(sn["c3"]), 0],
                                   [float(sn["c3"]) + float(sn["lam"]), float(sn["A"]),
                                    float(sn["c3"]) + float(sn["lam"]), 0]]),
                   drawing("d_two", "graph", "The same wave at two times; the red curve is later.",
                           curves=sn["curves"], xlabel="$x$ (cm)", ylabel="$y$ (cm)", xticks=sn["xt"],
                           yticks=sn["yt"])])
