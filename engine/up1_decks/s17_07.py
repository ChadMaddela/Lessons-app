"""17.7 Beats (OpenStax 17.7). Our own words and drawings. Book values come from assets/up1/data/ch17.json;
every number on a slide is computed below. The book's fork example has a beat frequency far too fast to hear as
beats (one hears a tone); we keep it, say so, and add a tuning example of our own."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, slide
from engine.up1_decks.common import gnum as g

ID = "17.07"
TITLE = "Beats"
N = 400


def forks() -> dict:
    """The book's example: forks of f1 and f2 sounding together; f_beat = |f2 - f1|."""
    fk = data(17)["forks"]
    return {"f1": g(fk["f1"]), "f2": g(fk["f2"]), "fb": g(abs(fk["f2"] - fk["f1"]))}


def tuning() -> dict:
    """Our example: notes f1 and f2 together give f_beat = |f2 - f1| and a heard pitch (f1 + f2) / 2.
    Exercise: a string beats at f_beat against an f1 fork, so it is f1 - f_beat or f1 + f_beat."""
    o = data(17)["own"]
    f1, f2 = o["tune_f1"], o["tune_f2"]
    fb = abs(f2 - f1)
    return {"f1": g(f1), "f2": g(f2), "fb": g(fb), "avg": g((f1 + f2) / 2), "lo": g(f1 - fb), "hi": g(f1 + fb)}


def beat_curves() -> list:
    """Two close tones (drawing units: f1 = 5, f2 = 6 cycles per unit time over 2 units) and their sum,
    with the envelope +-2 cos(pi (f2 - f1) t) dashed in grey."""
    ts = [2.0 * i / N for i in range(N + 1)]
    f1, f2 = 5.0, 6.0
    s = [math.cos(2 * math.pi * f1 * t) + math.cos(2 * math.pi * f2 * t) for t in ts]
    env = [2 * math.cos(math.pi * (f2 - f1) * t) for t in ts]
    return [["", ts, s, "red"], ["", ts, env, "grey"], ["", ts, [-e for e in env], "grey"]]


def spec() -> dict:
    fk, tn = forks(), tuning()
    slides = [
        slide("s01", "intro", TITLE, 2, ("two guitar strings almost in tune: the sound swells and fades, wah-wah-wah.",
              "as the strings get closer in tune, do the swells come faster or slower? (Slower.)",
              "close notes make beats."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one idea and one formula.", "how would you tune a guitar by ear? (Make the beats stop.)",
               "f_beat = |f₂ − f₁|."),
              [T("Explain how beats come from two sounds of close frequency."),
               T("Find the beat frequency.")]),

        slide("k01", "concepts", "Two close notes", 3,
              ("the two waves drift in and out of step: in step they add (loud); out of step they cancel (soft).",
               "at a loud moment, are the crests lined up? (Yes.)", "in step: loud; out of step: soft."),
              [T("Two sounds of nearly the same frequency add.", "c_beats"),
               T("In step: loud. Half a cycle apart: soft.", "c_beats"),
               T("The loudness rises and falls: beats.", "c_beats")], diagram="d_beats"),
        slide("k02", "concepts", "The beat frequency", 3,
              ("you hear one pitch, the average, getting louder and softer at the difference.", "two notes the same: "
               "how many beats? (None.)", "difference = beats; average = pitch."),
              [EQ("f_{\\mathrm{beat}} = |f_2 - f_1|"),
               T("The pitch you hear is the average:", "c_beats"),
               EQ("f_{\\mathrm{ave}} = \\frac{f_1 + f_2}{2}"),
               T("The ear hears slow beats; very fast ones sound like a new tone.", "c_hear")]),

        slide("e1a", "example", "Example 1: tuning forks", 2,
              ("the book's example.", "is the difference small or large? (Large.)", "subtract."),
              [T(f"Forks of {fk['f1']} Hz and {fk['f2']} Hz are struck together."),
               T("Find the beat frequency.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("the formula gives the number, but this is far too fast to hear as beats: the ear hears a steady "
               "mix of tones instead.", "what makes beats easy to hear? (A small difference.)", "|f₂ − f₁|."),
              [EQ(f"f_{{\\mathrm{{beat}}}} = |{fk['f2']} - {fk['f1']}| = {fk['fb']}\\;\\mathrm{{Hz}}", answer=True),
               T("Too fast to hear as beats: beats are useful only for close notes.", "c_hear")]),
        slide("e2a", "example", "Example 2: two close notes", 2,
              ("our own example, the kind a musician meets.", "will these beats be easy to hear? (Yes: a small "
               "difference.)", "difference and average."),
              [T(f"A {tn['f1']} Hz fork and a {tn['f2']} Hz string sound together."),
               T("Find the beat frequency and the pitch you hear.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              (f"{tn['fb']} swells every second, at a pitch of {tn['avg']} Hz.", "what should the player do to "
               "stop the beats? (Bring the string to the fork's frequency.)", "beats = difference."),
              [EQ(f"f_{{\\mathrm{{beat}}}} = |{tn['f2']} - {tn['f1']}| = {tn['fb']}\\;\\mathrm{{Hz}}", answer=True),
               EQ(f"f_{{\\mathrm{{ave}}}} = \\frac{{{tn['f1']} + {tn['f2']}}}{{2}} = {tn['avg']}\\;\\mathrm{{Hz}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: sharp or flat?", 2,
              ("our own exercise: the beat tells the size of the gap, not its sign.", "can you tell from the beats "
               "alone? (No.)", "two answers."),
              [T(f"A string sounded with a {tn['f1']} Hz fork gives {tn['fb']} beats per second."),
               T("(a) What can the string's frequency be?"),
               T("(b) Tightening the string slightly makes the beats slower. Which was it?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("tightening raises the frequency; slower beats mean it is getting closer to the fork.", "if the beats "
               "had got faster? (Then it was above the fork.)", "tighter = higher."),
              [EQ(f"f = {tn['f1']} \\pm {tn['fb']}\\;\\mathrm{{Hz}}"),
               T(f"(a) {tn['lo']} Hz or {tn['hi']} Hz."),
               T(f"(b) Raising $f$ brought it closer: it was {tn['lo']} Hz (flat).")]),

        slide("z01", "close", "Summary", 2,
              ("next: the Doppler effect, when the source or the listener moves.", "what do beats measure? (The "
               "difference in frequency.)", "f_beat = |f₂ − f₁|."),
              [T("Close notes drift in and out of step: beats."),
               T("$f_{\\mathrm{beat}} = |f_2 - f_1|$; the pitch heard is the average."),
               T("Tuning: make the beats slow down and stop.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); example 1 is the book's; "
               "example 2 and the exercise are ours. The book calls the peak 'double intensity'; twice the "
               "amplitude is four times the intensity.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Determine the beat frequency produced by two sound waves that differ in frequency.",
                   "Describe how beats are produced by musical instruments."],
                  slides,
                  [claim("c_beats", "Two sound waves of nearly equal frequency superpose to give a sound whose "
                                    "loudness rises and falls at the beat frequency f_beat = |f2 - f1|, at the "
                                    "average frequency (f1 + f2)/2."),
                   claim("c_hear", "Beats are heard when the frequencies are close; musicians use them to tune.")],
                  [drawing("d_beats", "graph", "Two close tones added: the loudness swells and fades (beats).",
                           curves=beat_curves(), xlabel="$t$", ylabel="", yticks=[])])
