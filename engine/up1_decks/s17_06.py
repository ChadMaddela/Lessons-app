"""17.6 Sources of Musical Sound (OpenStax 17.6). Our own words and drawings. Book values come from
assets/up1/data/ch17.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "17.06"
TITLE = "Sources of Musical Sound"


def closed_pipe() -> dict:
    """The book's example: a pipe closed at one end with fundamental f1 = 128 Hz in air at 22.0 C.
    v = 331 sqrt(T / 273); L = v / (4 f1). The m-th overtone of a closed pipe is harmonic n = 2m + 1."""
    a, p = data(17)["air"], data(17)["pipe"]
    v = a["v0"] * math.sqrt(p["T_K"] / a["T0"])
    n = 2 * p["overtone"] + 1
    return {"f1": g(p["f1"]), "TC": sf(p["T_C"], 3), "TK": g(p["T_K"]), "v0": g(a["v0"]), "T0": g(a["T0"]),
            "v": sf(v, 3), "L": sf(v / (4 * p["f1"]), 3), "m": g(p["overtone"]), "n": g(n),
            "fn": g(n * p["f1"]), "fk": sf(n * p["f1"] / 1000, 3)}


def flute() -> dict:
    """Our exercise: a flute as a tube open at both ends, length L; f_n = n v / (2L) for n = 1, 2."""
    o = data(17)["own"]
    L, v = o["flute_L"], o["flute_v"]
    f1 = v / (2 * L)
    return {"L": sf(L, 2), "v": g(v), "f1": sf(f1, 3), "f2": sf(2 * f1, 3)}


def spec() -> dict:
    cp, fl = closed_pipe(), flute()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a guitar, a flute and a voice can play the same note and still sound "
              "different.", "what makes a violin sound like a violin? (Its mix of overtones.)",
              "every instrument is a string or an air column."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("how instruments make notes, and why they sound different.", "a longer pipe: higher or lower note? "
               "(Lower.)", "length sets the note."),
              [T("Describe how instruments make sound with strings and air columns."),
               T("Find the notes of pipes closed at one end and open at both ends."),
               T("Explain what makes the same note sound different.")]),

        slide("k01", "concepts", "Fundamental and overtones", 3,
              ("an instrument sounds its lowest mode and some higher ones at the same time.", "is the first overtone "
               "the same as the first harmonic? (No: it is the next mode up.)", "fundamental + overtones."),
              [T("Fundamental: the lowest mode, which sets the note we hear.", "c_over"),
               T("Overtones: the higher modes sounding with it.", "c_over"),
               T("Timbre: the mix of overtones that makes each instrument sound different.", "c_over")]),
        slide("k02", "concepts", "Pipes: closed and open", 3,
              ("closed pipe: odd harmonics only, so its overtones are the 3rd, 5th, ... harmonics.",
               "the second overtone of a closed pipe is which harmonic? (n = 5.)", "closed: n odd; open: all n."),
              [T("Closed at one end:", "c_pipes"),
               EQ("f_n = n\\,\\frac{v}{4L},\\quad n = 1, 3, 5, \\dots"),
               T("Open at both ends:", "c_pipes"),
               EQ("f_n = n\\,\\frac{v}{2L},\\quad n = 1, 2, 3, \\dots")], diagram="d_closed"),
        slide("k03", "concepts", "Strings and air", 2,
              ("a string or a reed does the vibrating; a body or a pipe makes it loud.", "why does a guitar have a "
               "hollow body? (To move more air.)", "vibrate, then resonate."),
              [T("Strings: $f_n = nv/(2L)$ with $v = \\sqrt{F_T/\\mu}$.", "c_strings"),
               T("Wind instruments: the player's lips or a reed drive the air column.", "c_strings"),
               T("Changing $L$ (frets, holes, slides) changes the note.", "c_strings")]),

        slide("e1a", "example", "Example: a closed pipe", 2,
              ("the book's example.", "what do we need before L? (The speed of sound at that temperature.)",
               "v first, then L from f₁."),
              [T(f"A pipe closed at one end has a fundamental of {cp['f1']} Hz."),
               T(f"The air is at {cp['TC']} °C."),
               T("(a) Find the length of the pipe."),
               T(f"(b) Find the frequency of overtone number {cp['m']}.")]),
        slide("e1b", "example", "Example: the length", 3,
              (f"{cp['TC']} °C is {cp['TK']} K.", "is the pipe longer or shorter than a metre? (Shorter.)",
               "f₁ = v/(4L) ⇒ L = v/(4f₁)."),
              [EQ(f"v = {cp['v0']}\\sqrt{{\\frac{{{cp['TK']}}}{{{cp['T0']}}}}} = {cp['v']}\\;\\mathrm{{m/s}}"),
               EQ(f"L = \\frac{{v}}{{4f_1}} = \\frac{{{cp['v']}}}{{4({cp['f1']})}} = {cp['L']}\\;\\mathrm{{m}}",
                  answer=True)]),
        slide("e1c", "example", "Example: the overtone", 3,
              ("count only the odd harmonics: overtone 1 is n = 3, overtone 2 is n = 5, and so on.",
               f"why is overtone {cp['m']} not harmonic {cp['m']}? (Even harmonics are missing.)",
               "overtone m ⇒ n = 2m + 1."),
              [T(f"Overtone number $m$ is harmonic $n = 2m + 1 = {cp['n']}$.", "c_pipes"),
               EQ(f"f_{{{cp['n']}}} = {cp['n']}f_1 = {cp['n']}({cp['f1']}) = {cp['fn']}\\;\\mathrm{{Hz}} \\approx "
                  f"{cp['fk']}\\;\\mathrm{{kHz}}", answer=True)]),

        slide("y01", "example", "Your turn: a flute", 2,
              ("our own exercise. A flute acts like a tube open at both ends.", "which formula, 4L or 2L? (2L: open "
               "at both ends.)", "f₁ = v/(2L)."),
              [T(f"A flute is a tube {fl['L']} m long, open at both ends."),
               T(f"Sound travels at {fl['v']} m/s. Find its fundamental and its first overtone.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("open tube: the first overtone is the second harmonic.", "and if the player closes holes to make the "
               "tube longer? (Lower notes.)", "f₂ = 2f₁."),
              [EQ(f"f_1 = \\frac{{v}}{{2L}} = \\frac{{{fl['v']}}}{{2({fl['L']})}} = {fl['f1']}\\;\\mathrm{{Hz}}",
                  answer=True),
               EQ(f"f_2 = 2f_1 = {fl['f2']}\\;\\mathrm{{Hz}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: beats, when two close notes play together.", "a closed pipe's first overtone is which "
               "harmonic? (n = 3.)", "length and ends set the notes."),
              [T("The fundamental sets the note; overtones set the timbre."),
               T("Closed pipe: $f_n = nv/(4L)$, $n$ odd."),
               T("Open pipe and string: $f_n = nv/(2L)$, all $n$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example is the book's; "
               "the exercise is ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the resonant modes of a tube open at both ends and a tube closed at one end.",
                   "Find the frequencies of the normal modes of pipes and strings.",
                   "Explain the role of overtones in the timbre of an instrument."],
                  slides,
                  [claim("c_over", "Instruments sound a fundamental together with overtones; the mix of overtones "
                                   "(timbre) distinguishes instruments playing the same note."),
                   claim("c_pipes", "A tube closed at one end has only odd harmonics f_n = n v / (4L); a tube open "
                                    "at both ends has all harmonics f_n = n v / (2L)."),
                   claim("c_strings", "Strings vibrate in modes f_n = n v / (2L) with v = sqrt(F_T / mu); wind "
                                      "instruments set up standing waves in air columns.")],
                  [drawing("d_closed", "modes", "The first three modes of a pipe closed at the left end.",
                           kind="closed", labels=["$f_1$", "$f_3 = 3f_1$", "$f_5 = 5f_1$"])])
