"""17.5 Normal Modes of a Standing Sound Wave (OpenStax 17.5). Our own words and drawings. Book values come
from assets/up1/data/ch17.json; every number on a slide is computed below. The book's speaker example rounds the
path lengths before subtracting and prints 439.74 Hz; unrounded, the answer is 447 Hz."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "17.05"
TITLE = "Normal Modes of a Standing Sound Wave"


def speakers() -> dict:
    """The book's example: a listener `out` from a pair of speakers, y1 below one and y2 above the other.
    r = sqrt(out^2 + y^2); the lowest destructive frequency has dr = lambda / 2, so f = v / (2 dr).
    The next destructive frequency has dr = 3 lambda / 2, so f = 3 v / (2 dr)."""
    sp = data(17)["speakers"]
    r1, r2 = math.hypot(sp["d_out"], sp["y1"]), math.hypot(sp["d_out"], sp["y2"])
    dr = r2 - r1
    lam = 2 * dr
    f = sp["v"] / lam
    return {"out": sf(sp["d_out"], 3), "y1": sf(sp["y1"], 3), "y2": sf(sp["y2"], 3), "v": sf(sp["v"], 3),
            "r1": sf(r1, 5), "r2": sf(r2, 5), "r1r": sf(r1, 3), "r2r": sf(r2, 3), "dr": sf(dr, 4), "lam": sf(lam, 3), "f": sf(f, 3),
            "book": f"{sp['book_f']:.2f}", "f3": sf(3 * f, 3), "raw": (sp["d_out"], sp["y1"], sp["y2"])}


def spec() -> dict:
    sp = speakers()
    out, y1, y2 = sp["raw"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("blow across a bottle: it sings one note. The air inside has its own "
              "frequencies, like a guitar string.", "does a fuller bottle sound higher or lower? (Higher: shorter "
              "air column.)", "air columns have modes."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("interference of sound, then standing waves in tubes.", "can two sounds add up to silence? (Yes, at "
               "some points.)", "path difference; tube modes."),
              [T("Explain when sound waves interfere constructively or destructively."),
               T("Describe the modes of a tube closed at one end."),
               T("Describe the modes of a tube open at both ends.")]),

        slide("k01", "concepts", "Interference of sound", 3,
              ("the difference in path from the speakers decides whether crests meet crests.", "if one path is half "
               "a wavelength longer, do crests meet crests or troughs? (Troughs: quiet.)", "Δr decides."),
              [T("Same source, different paths $r_1$ and $r_2$: $\\Delta r = |r_2 - r_1|$.", "c_path"),
               T("Constructive (loud): $\\Delta r = n\\lambda$, $n = 0, 1, 2, \\dots$", "c_path"),
               T("Destructive (quiet): $\\Delta r = n\\lambda/2$, $n = 1, 3, 5, \\dots$", "c_path")]),
        slide("k02", "concepts", "A tube closed at one end", 3,
              ("air cannot move at the closed end (a displacement node); it moves freely at the open end (an antinode).",
               "how much of a wave fits in the shortest mode? (A quarter.)", "node at the closed end."),
              [EQ("\\lambda_n = \\frac{4L}{n},\\qquad f_n = \\frac{nv}{4L}"),
               T("$n = 1, 3, 5, \\dots$: odd harmonics only.", "c_closed"),
               T("Lowest note: $f_1 = v/(4L)$.", "c_closed")], diagram="d_closed"),
        slide("k03", "concepts", "A tube open at both ends", 3,
              ("both ends are antinodes, like a string with both ends free.", "is the lowest note of an open tube "
               "higher or lower than a closed tube of the same length? (Higher.)", "antinodes at both ends."),
              [EQ("\\lambda_n = \\frac{2L}{n},\\qquad f_n = \\frac{nv}{2L}"),
               T("$n = 1, 2, 3, \\dots$: all harmonics.", "c_open"),
               T("Same formula as a string fixed at both ends.", "c_open")], diagram="d_open"),

        slide("e1a", "example", "Example: a quiet spot", 2,
              ("the book's example: a pair of speakers driven by the same signal.", "is the listener nearer one "
               "speaker? (Yes: nearer S₁.)", "find Δr first."),
              [T(f"A listener is {sp['out']} m in front of a pair of speakers driven in phase, {sp['y1']} m below $S_1$ and "
                 f"{sp['y2']} m above $S_2$."),
               T(f"Sound travels at {sp['v']} m/s."),
               T("Find the lowest frequency that is quiet at the listener.")], diagram="d_spk"),
        slide("e1b", "example", "Example: the paths", 2,
              ("Pythagoras for each path; keep the extra digits until the end.", f"why not round to {sp['r1r']} and {sp['r2r']}? "
               "(Δr is small, so rounding errors matter.)", "r = √(out² + y²)."),
              [EQ(f"r_1 = \\sqrt{{{sp['out']}^2 + {sp['y1']}^2}} = {sp['r1']}\\;\\mathrm{{m}}"),
               EQ(f"r_2 = \\sqrt{{{sp['out']}^2 + {sp['y2']}^2}} = {sp['r2']}\\;\\mathrm{{m}}"),
               EQ(f"\\Delta r = {sp['r2']} - {sp['r1']} = {sp['dr']}\\;\\mathrm{{m}}")]),
        slide("e1c", "example", "Example: the frequency", 3,
              (f"the book rounds the paths first and prints {sp['book']} Hz; without rounding it is {sp['f']} Hz.",
               "why the lowest frequency for n = 1? (Longest λ.)", "Δr = λ/2 ⇒ f = v/(2Δr)."),
              [T("Lowest quiet frequency: $\\Delta r = \\lambda/2$.", "c_path"),
               EQ(f"\\lambda = 2\\Delta r = 2({sp['dr']}) = {sp['lam']}\\;\\mathrm{{m}}"),
               EQ(f"f = \\frac{{v}}{{\\lambda}} = \\frac{{{sp['v']}}}{{{sp['lam']}}} = {sp['f']}\\;\\mathrm{{Hz}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: the next quiet note", 2,
              ("same listener, same speakers.", "which n comes next for destructive interference? (n = 3.)",
               "Δr = 3λ/2."),
              [T("Find the next higher frequency that is quiet at the listener.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the quiet frequencies are odd multiples of the lowest one.", "and the next after that? (n = 5.)",
               "f = 3v/(2Δr)."),
              [EQ("\\Delta r = \\frac{3\\lambda}{2} \\;\\Rightarrow\\; f = \\frac{3v}{2\\Delta r}"),
               EQ(f"f = \\frac{{3({sp['v']})}}{{2({sp['dr']})}} = {sp['f3']}\\;\\mathrm{{Hz}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: musical instruments as tubes and strings.", "closed tube: which harmonics? (Odd only.)",
               "Δr rule; tube modes."),
              [T("Loud: $\\Delta r = n\\lambda$. Quiet: $\\Delta r = n\\lambda/2$, $n$ odd."),
               T("Closed at one end: $f_n = nv/(4L)$, $n$ odd."),
               T("Open at both ends: $f_n = nv/(2L)$, all $n$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              (f"text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example is the book's; "
               f"we give {sp['f']} Hz where the book's rounding gives {sp['book']} Hz.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the mechanism behind sound-wave interference.",
                   "Describe resonance modes in a tube closed at one end.",
                   "Describe resonance modes in a tube open at both ends."],
                  slides,
                  [claim("c_path", "Sound waves from the same source interfere constructively when the path "
                                   "difference is n lambda and destructively when it is n lambda / 2 with n odd."),
                   claim("c_closed", "A tube closed at one end has a node at the closed end and an antinode at the "
                                     "open end: lambda_n = 4L/n and f_n = n v / (4L) with n odd."),
                   claim("c_open", "A tube open at both ends has antinodes at both ends: lambda_n = 2L/n and "
                                   "f_n = n v / (2L) for n = 1, 2, 3, ...")],
                  [drawing("d_closed", "modes", "The first three modes of a tube closed at the left end.",
                           kind="closed", labels=["$n = 1$: $\\lambda_1 = 4L$", "$n = 3$: $\\lambda_3 = 4L/3$",
                                                  "$n = 5$: $\\lambda_5 = 4L/5$"]),
                   drawing("d_open", "modes", "The first three modes of a tube open at both ends.",
                           kind="open", labels=["$n = 1$: $\\lambda_1 = 2L$", "$n = 2$: $\\lambda_2 = L$",
                                                "$n = 3$: $\\lambda_3 = 2L/3$"]),
                   drawing("d_spk", "two_speakers", "A listener in front of a pair of speakers; the paths differ.",
                           out=out, y1=y1, y2=y2, dims=[f"{sp['out']} m", f"{sp['y1']} m", f"{sp['y2']} m"])])
