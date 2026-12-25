"""17.4 Sound Intensity (OpenStax 17.4). Our own words and drawings. Book values come from
assets/up1/data/ch17.json; every number on a slide is computed below. The book prints the level as
beta = log10(I / I0) without the factor 10; its own example uses 10 log10, as do we."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "17.04"
TITLE = "Sound Intensity"
WM2 = "\\;\\mathrm{W/m^2}"


def pressure_level() -> dict:
    """The book's example: a pressure amplitude of 0.656 Pa in air (rho 1.29 kg/m^3, v 331 m/s).
    I = dp^2 / (2 rho v); beta = 10 log10(I / I0). Then: doubling I adds 10 log10 2 dB."""
    lv = data(17)["level"]
    I = lv["dp"] ** 2 / (2 * lv["rho"] * lv["v"])
    beta = 10 * math.log10(I / lv["I0"])
    return {"dp": g(lv["dp"]), "rho": g(lv["rho"]), "v": g(lv["v"]), "I": sci(I, 3), "I0": sci(lv["I0"], 1),
            "ratio_I": sci(I / lv["I0"], 3), "beta": sf(beta, 3), "r": sf(lv["ratio"], 3),
            "rr": g(lv["ratio"]), "db": sf(10 * math.log10(lv["ratio"]), 3)}


def siren() -> dict:
    """Our exercise: a source of power P sending sound evenly in all directions; at distance d,
    I = P / (4 pi d^2) and beta = 10 log10(I / I0)."""
    o, lv = data(17)["own"], data(17)["level"]
    P, d_ = o["siren_P"], o["siren_d"]
    I = P / (4 * math.pi * d_ ** 2)
    return {"P": sf(P, 2), "d": sf(d_, 3), "I": sci(I, 3), "beta": sf(10 * math.log10(I / lv["I0"]), 3),
            "I0": sci(lv["I0"], 1)}


def spec() -> dict:
    pl, sr = pressure_level(), siren()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a whisper and a jet engine: the same kind of wave, carrying very "
              "different power.", "does sound get quieter as you walk away? Why? (Its power spreads out.)",
              "loudness = power per area."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("intensity, how it falls with distance, and the decibel scale.", "why do we need a special scale for "
               "loudness? (The range is huge.)", "I and β."),
              [T("Define the intensity of a sound."),
               T("Find how intensity falls with distance from a source."),
               T("Find the sound level in decibels.")]),

        slide("k01", "concepts", "Intensity", 3,
              ("intensity is the power falling on each square metre.", "a bigger window, same sound outside: more "
               "power through it, or more intensity? (More power; same intensity.)", "I = P/S."),
              [EQ("I = \\frac{P}{S}\\quad(\\mathrm{W/m^2})"),
               T("$P$: power of the sound (W); $S$: area it crosses (m²).", "c_int"),
               T("From the pressure swing (ρ: density, $v$: speed of sound):", "c_int"),
               EQ("I = \\frac{(\\Delta P_{\\max})^2}{2\\rho v}")]),
        slide("k02", "concepts", "Spreading from a point", 3,
              ("the same power crosses every sphere around the source, but bigger spheres have more area.",
               "you walk twice as far away; what happens to I? (It drops to a quarter.)", "I ∝ 1/r²."),
              [EQ("I = \\frac{P}{4\\pi r^2}"),
               T("Same power on a bigger sphere: less per square metre.", "c_sphere"),
               EQ("I_2 = I_1\\left(\\frac{r_1}{r_2}\\right)^2")], diagram="d_sphere"),
        slide("k03", "concepts", "Sound level in decibels", 3,
              ("the ear hears ratios, not differences: so we use a logarithm.", "what is β at the threshold of "
               "hearing, I = I₀? (Zero: log of 1.)", "β compares I with the faintest sound."),
              [EQ("\\beta = 10\\log_{10}\\frac{I}{I_0}\\quad(\\mathrm{dB})"),
               T(f"$I_0 = {pl['I0']}$ W/m²: the faintest sound we hear.", "c_db"),
               T("Each ×10 in intensity adds 10 dB.", "c_db")]),

        slide("e1a", "example", "Example 1: from pressure to decibels", 2,
              ("the book's example.", "which do we find first: I or β? (I: β needs it.)", "I from Δp, then β."),
              [T(f"A sound in air has a pressure amplitude of {pl['dp']} Pa."),
               T(f"Air: ρ = {pl['rho']} kg/m³, $v$ = {pl['v']} m/s."),
               T("Find its intensity and its sound level.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"about {pl['beta']} dB: a loud sound.", "how many times more intense than the faintest "
               "sound? (The ratio in the log.)", "I = Δp²/(2ρv); β = 10 log(I/I₀)."),
              [EQ(f"I = \\frac{{({pl['dp']})^2}}{{2({pl['rho']})({pl['v']})}} = {pl['I']}{WM2}", answer=True),
               EQ(f"\\beta = 10\\log_{{10}}\\frac{{{pl['I']}}}{{{pl['I0']}}}"),
               EQ(f"\\beta = 10\\log_{{10}}({pl['ratio_I']}) = {pl['beta']}\\;\\mathrm{{dB}}", answer=True)]),
        slide("e2a", "example", "Example 2: double the intensity", 2,
              ("the book's follow-up.", "does doubling I double β? (No.)", "a ratio becomes a difference."),
              [T(f"One sound has {pl['rr']} times the intensity of another."),
               T("How many decibels louder is it?")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("subtracting logs is the log of the ratio; I₀ cancels.", "and ten times the intensity? (10 dB more.)",
               "Δβ = 10 log(I₂/I₁)."),
              [EQ("\\beta_2 - \\beta_1 = 10\\log_{10}\\frac{I_2}{I_1}"),
               EQ(f"\\beta_2 - \\beta_1 = 10\\log_{{10}}({pl['r']}) = {pl['db']}\\;\\mathrm{{dB}}", answer=True)]),

        slide("y01", "example", "Your turn: a siren", 2,
              ("our own exercise. Treat the siren as a point that sends sound evenly in all directions.", "which "
               "area do we use? (A sphere of radius d.)", "I = P/(4πr²), then β."),
              [T(f"A siren gives out {sr['P']} W of sound evenly in all directions."),
               T(f"Find the intensity and the sound level {sr['d']} m away.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("a small power, but very loud up close.", "and at twice the distance? (A quarter of I; "
               f"{sf(10 * math.log10(2 ** 2), 3)} dB less.)", "sphere area, then the log."),
              [EQ(f"I = \\frac{{{sr['P']}}}{{4\\pi({sr['d']})^2}} = {sr['I']}{WM2}", answer=True),
               EQ(f"\\beta = 10\\log_{{10}}\\frac{{{sr['I']}}}{{{sr['I0']}}} = {sr['beta']}\\;\\mathrm{{dB}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: standing sound waves in tubes.", "what does +10 dB mean? (Ten times the intensity.)",
               "I = P/S; β = 10 log(I/I₀)."),
              [T("$I = P/S$; from a point, $I = P/(4\\pi r^2)$."),
               T("$I = (\\Delta P_{\\max})^2/(2\\rho v)$."),
               T("$\\beta = 10\\log_{10}(I/I_0)$ dB.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's; "
               "the exercise is ours. The book prints the dB formula without the factor 10 once; its example uses "
               "it, and so do we.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define the term intensity.",
                   "Explain the concept of sound intensity level.",
                   "Describe how the human ear translates sound."],
                  slides,
                  [claim("c_int", "Intensity is power per unit area, I = P/S; for sound, I = (Delta P_max)^2 / "
                                  "(2 rho v)."),
                   claim("c_sphere", "Sound spreading evenly from a point source has I = P / (4 pi r^2), so "
                                     "I2 = I1 (r1/r2)^2."),
                   claim("c_db", "The sound intensity level is beta = 10 log10(I / I0) in decibels, with I0 the "
                                 "threshold of hearing.")],
                  [drawing("d_sphere", "point_source", "The same power crosses both spheres; the bigger one has "
                                                       "more area, so less intensity.", source="")])
