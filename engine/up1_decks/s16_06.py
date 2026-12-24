"""16.6 Interference of Waves (OpenStax 16.6). Our own words and drawings. The section has no worked example;
ours use the amplitude of the book's phase figure (assets/up1/data/ch16.json) and our own phase angles. The book's
caption gives a 15 m resultant at phi = 3 pi/2, where its own formula gives 14.1 m. Every number is computed
below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "16.06"
TITLE = "Interference of Waves"
N = 160


def phase() -> dict:
    """A_R = 2 A |cos(phi / 2)| for two waves of amplitude A differing in phase by phi: our phi = 60 degrees, and
    the book's figure case phi = 3 pi / 2 (it prints 15 m). Your turn: the phase that gives A_R = A,
    phi = 2 arccos(1/2)."""
    A = data(16)["phase_fig"]["A"]
    book = data(16)["phase_fig"]["book_AR"]
    deg = data(16)["own"]["interfere_phi_deg"]
    ph = math.radians(deg)
    ar = 2 * A * math.cos(ph / 2)
    ar32 = abs(2 * A * math.cos(3 * math.pi / 4))
    same = math.degrees(2 * math.acos(0.5))
    xs = [4 * math.pi * i / N for i in range(N + 1)]
    curves = [["$y_1$", xs, [A * math.sin(x + ph) for x in xs], "grey", round((2 * math.pi + math.pi / 2 - ph) / xs[-1] * N), "right"],
              ["$y_2$", xs, [A * math.sin(x) for x in xs], "blue", 47, "left"],
              ["$y_1 + y_2$", xs, [A * (math.sin(x + ph) + math.sin(x)) for x in xs], "red", 105, "left"]]
    return {"A": g(A), "deg": g(deg), "half": g(deg / 2), "cos": sf(math.cos(ph / 2), 3), "ar": sf(ar, 3),
            "ar32": sf(ar32, 3), "cos32": sf(math.cos(3 * math.pi / 4), 3), "book": g(book), "same": sf(same, 3),
            "curves": curves, "yt": [[A, g(A)], [-A, "−" + g(A)]]}


def spec() -> dict:
    p = phase()
    slides = [
        slide("s01", "intro", TITLE, 2, ("two ripples in a pond cross and keep going, as if the other were not there.",
              "what happens where two crests meet? (A higher crest.)", "waves pass through each other and add."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("first: what happens at the end of a string; then: two waves at once.", "what does a wave do at a "
               "wall? (Bounces back.)", "reflect, then add."),
              [T("Explain how waves reflect and pass on at a boundary."),
               T("Define interference and superposition."),
               T("Find the sum of two equal waves that differ only in phase.")]),

        slide("k01", "concepts", "Reflection at a fixed end", 3,
              ("the wall pulls the string the other way, so the pulse comes back upside down.", "at a free end, does "
               "it flip? (No.)", "fixed end: flipped; free end: upright."),
              [T("At a fixed end the pulse comes back upside down.", "c_reflect"),
               T("At a free end (a ring on a rod) it comes back upright.", "c_reflect"),
               T("Either way it keeps its speed and size.", "c_reflect")], diagram="d_fixed"),
        slide("k02", "concepts", "Into a different string", 3,
              ("at a joint between two strings, part of the pulse goes on and part comes back.", "into a heavier "
               "string, is the reflected pulse flipped? (Yes, like a wall.)", "part goes on, part comes back."),
              [T("At a joint, part of the wave passes on, part reflects.", "c_joint"),
               T("Into a heavier (slower) string: the reflection is flipped.", "c_joint"),
               T("Into a lighter (faster) string: the reflection is upright.", "c_joint"),
               T("The frequency stays the same on both sides.", "c_joint")]),
        slide("k03", "concepts", "Superposition", 3,
              ("where waves overlap, the displacements simply add.", "a crest meets an equal trough: what is the sum? "
               "(Zero, for that moment.)", "add the displacements."),
              [EQ("y_R(x, t) = y_1(x, t) + y_2(x, t)"),
               T("Constructive: crests line up and the sum is bigger.", "c_super"),
               T("Destructive: a crest meets a trough and they cancel.", "c_super"),
               T("After they pass, each wave goes on unchanged.", "c_super")], diagram="d_sum"),
        slide("k04", "concepts", "Two waves out of phase", 3,
              ("same A, k, ω; one is shifted by φ. The sum is a wave with a new amplitude.", "what φ gives complete "
               "cancelling? (π.)", "A_R = 2A cos(φ/2)."),
              [EQ("y_1 = A\\sin(kx - \\omega t + \\phi), \\quad y_2 = A\\sin(kx - \\omega t)"),
               EQ("y_R = \\left[2A\\cos\\frac{\\phi}{2}\\right]\\sin\\left(kx - \\omega t + \\frac{\\phi}{2}\\right)"),
               T("Amplitude of the sum: $A_R = 2A|\\cos(\\phi/2)|$.", "c_phase"),
               T("$\\phi = 0$: amplitude $2A$. $\\phi = \\pi$: zero.", "c_phase")]),

        slide("e1a", "example", "Example: adding two waves", 2,
              ("our example, using the amplitude in the book's figure.", "will the sum be bigger than A? (Yes: φ is "
               "small.)", "A_R = 2A|cos(φ/2)|."),
              [T(f"Two waves of amplitude {p['A']} m differ in phase by φ."),
               T(f"(a) Find the amplitude of their sum for φ = {p['deg']}°."),
               T("(b) And for φ = 3π/2.")], diagram="d_sum"),
        slide("e1b", "example", "Example: solution", 3,
              (f"the book's figure caption gives {p['book']} m for (b); its own formula gives {p['ar32']} m.",
               "why the absolute value? (An amplitude is never negative.)", "A_R = 2A|cos(φ/2)|."),
              [EQ(f"A_R = 2({p['A']})\\cos({p['half']}^\\circ) = 2({p['A']})({p['cos']}) = {p['ar']}\\;\\mathrm{{m}}",
                  answer=True),
               EQ(f"A_R = 2({p['A']})\\left|\\cos\\frac{{3\\pi}}{{4}}\\right| = 2({p['A']})({p['cos32'].lstrip('-')}) = "
                  f"{p['ar32']}\\;\\mathrm{{m}}", answer=True)]),

        slide("y01", "example", "Your turn: no gain, no loss", 2,
              ("our own question.", "between 0 and π, where does A_R pass A? (Somewhere in between.)",
               "solve cos(φ/2) = ½."),
              [T("Two equal waves, amplitude $A$ each, differ in phase by φ."),
               T("For what φ (between 0 and 180°) is their sum's amplitude also $A$?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("one equation, one unknown.", "is it more or less than 90°? (More.)", "cos(φ/2) = ½."),
              [EQ("2A\\cos\\frac{\\phi}{2} = A \\;\\Rightarrow\\; \\cos\\frac{\\phi}{2} = \\frac{1}{2}"),
               EQ(f"\\phi = 2\\cos^{{-1}}\\frac{{1}}{{2}} = {p['same']}^\\circ", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: standing waves, made by a wave and its reflection.", "what decides constructive or destructive? "
               "(The phase difference.)", "add displacements."),
              [T("Fixed end: reflection flipped; free end: upright."),
               T("Superposition: $y_R = y_1 + y_2$."),
               T("Equal waves out of phase: $A_R = 2A\\,|\\cos(\\phi/2)|$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the section has no worked "
               "example; ours use the amplitude of the book's figure, with its 3π/2 caption corrected.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how mechanical waves are reflected and transmitted at the boundaries of a medium.",
                   "Define the terms interference and superposition.",
                   "Find the resultant wave of two identical sinusoidal waves that differ only by a phase shift."],
                  slides,
                  [claim("c_reflect", "A pulse reflected from a fixed end is inverted; from a free end it is "
                                      "upright."),
                   claim("c_joint", "At a boundary between two strings, part of a wave is transmitted and part "
                                    "reflected; the reflection is inverted when the wave goes into the heavier "
                                    "(slower) string; the frequency is unchanged."),
                   claim("c_super", "When waves overlap, the resultant displacement is the sum of the individual "
                                    "displacements (superposition); this gives constructive and destructive "
                                    "interference."),
                   claim("c_phase", "Two identical sinusoidal waves differing in phase by phi add to "
                                    "y_R = 2A cos(phi/2) sin(kx - omega t + phi/2).")],
                  [drawing("d_fixed", "pulse_reflect", "A pulse reflected at a fixed end comes back upside down."),
                   drawing("d_sum", "graph", "Two equal waves out of phase and their sum.", curves=p["curves"],
                           xlabel="$x$", ylabel="$y$", yticks=p["yt"])])
