"""17.2 Sound Waves (OpenStax 17.2). Our own words and drawings. The section has no worked example; the example
and exercise use our own values from assets/up1/data/ch17.json ("own"); every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "17.02"
TITLE = "Sound Waves"
N = 160


def tone() -> dict:
    """Our example: a tone of frequency f in air at speed v. lambda = v / f, k = 2 pi / lambda, omega = 2 pi f."""
    o = data(17)["own"]
    f, v = o["wave_f"], o["wave_v"]
    lam = v / f
    return {"f": g(f), "v": g(v), "lam": sf(lam, 3), "k": sf(2 * math.pi / lam, 3), "w": sf(2 * math.pi * f, 3)}


def reverse() -> dict:
    """Our exercise: read k and omega from a wave; f = omega / 2 pi, lambda = 2 pi / k, v = omega / k."""
    o = data(17)["own"]
    k, w = o["wave_k"], o["wave_w"]
    return {"k": g(k), "w": g(w), "f": sf(w / (2 * math.pi), 3), "lam": sf(2 * math.pi / k, 3), "v": sf(w / k, 3)}


def phase_curves() -> list:
    """Displacement s = cos(kx) and pressure change sin(kx) over two wavelengths (drawing units)."""
    xs = [2.0 * i / N for i in range(N + 1)]
    return [["$s$", xs, [math.cos(2 * math.pi * x) for x in xs], "grey", round(1.0 / 2.0 * N), "left"],
            ["$\\Delta P$", xs, [math.sin(2 * math.pi * x) for x in xs], "red", round(1.25 / 2.0 * N), "left"]]


def spec() -> dict:
    tn, rv = tone(), reverse()
    lo, hi = data(17)["wavelengths"]["f_lo"], data(17)["wavelengths"]["f_hi"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("clap your hands: the air next to them is pushed, and that push travels to "
              "every ear in the room.", "does sound travel through empty space? (No: it needs a medium.)",
              "sound is a pressure wave."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("three ideas: what sound is, how we write it, what we hear.", "is sound transverse or longitudinal? "
               "(Longitudinal.)", "sound = air pushed back and forth."),
              [T("Explain what sound is and how it travels."),
               T("Write sound as a displacement wave and as a pressure wave."),
               T("Describe the range of frequencies we hear.")]),

        slide("k01", "concepts", "What sound is", 3,
              ("a speaker cone moves out and in; it squeezes the air, then lets it spread.", "do the air molecules "
               "travel from the speaker to your ear? (No: each one only jiggles.)", "squeeze, spread, repeat."),
              [T("A vibrating object pushes the air back and forth.", "c_sound"),
               T("Compressions (air bunched) and rarefactions (air spread) move away.", "c_sound"),
               T("Each layer of air moves back and forth along the wave's direction: longitudinal.", "c_sound")], diagram="d_tube"),
        slide("k02", "concepts", "Sound as a displacement wave", 3,
              ("s is how far a layer of air has moved from its rest position.", "what is the largest value of s? "
               "(s_max.)", "same form as a wave on a string."),
              [EQ("s(x,t) = s_{\\max}\\cos(kx - \\omega t + \\phi)"),
               T("$s$: how far a layer of air moves from rest.", "c_eqs"),
               T("$k = 2\\pi/\\lambda$, $\\omega = 2\\pi f$, as for any wave.", "c_eqs")]),
        slide("k03", "concepts", "Sound as a pressure wave", 3,
              ("where the layers on both sides move toward a point, the pressure there rises.", "where s is largest, "
               "is the pressure change largest? (No: it is zero there.)", "pressure and displacement are a quarter "
               "wave apart."),
              [EQ("\\Delta P(x,t) = \\Delta P_{\\max}\\sin(kx - \\omega t + \\phi)"),
               T("Cosine and sine: a quarter wavelength apart.", "c_phase"),
               T("$\\Delta P$ is largest where $s = 0$.", "c_phase")], diagram="d_phase"),
        slide("k04", "concepts", "What we hear", 2,
              ("the ear is a pressure sensor; the brain hears frequency as pitch.", "a dog whistle: too high or too low "
               "for us? (Too high.)", "pitch = frequency."),
              [T(f"Human hearing: about {g(lo)} Hz to {g(hi // 1000)} kHz.", "c_hear"),
               T(f"Below {g(lo)} Hz: infrasound. Above {g(hi // 1000)} kHz: ultrasound.", "c_hear"),
               T("Higher frequency: higher pitch. Larger pressure swing: louder.", "c_hear")]),

        slide("e1a", "example", "Example: a tone in air", 2,
              ("our own example, to practise the wave words on sound.", "which comes first: λ or k? (λ, then k = "
               "2π/λ.)", "v = fλ, then k and ω."),
              [T(f"A {tn['f']} Hz tone moves through air at {tn['v']} m/s."),
               T("Find its wavelength, wave number $k$ and angular frequency ω.")]),
        slide("e1b", "example", "Example: solution", 3,
              ("same steps as for a string wave.", f"is a {tn['lam']} m wavelength big or small? (About arm's "
               "length.)", "λ = v/f; k = 2π/λ; ω = 2πf."),
              [EQ(f"\\lambda = \\frac{{v}}{{f}} = \\frac{{{tn['v']}}}{{{tn['f']}}} = {tn['lam']}\\;\\mathrm{{m}}",
                  answer=True),
               EQ(f"k = \\frac{{2\\pi}}{{\\lambda}} = \\frac{{2\\pi}}{{{tn['lam']}}} = {tn['k']}\\;\\mathrm{{rad/m}}",
                  answer=True),
               EQ(f"\\omega = 2\\pi f = 2\\pi({tn['f']}) = {tn['w']}\\;\\mathrm{{rad/s}}", answer=True)]),

        slide("y01", "example", "Your turn: read the wave", 2,
              ("now go backward: from k and ω to f, λ and v.", "which gives f: k or ω? (ω.)", "f = ω/2π."),
              [T(f"A sound wave has $k$ = {rv['k']} rad/m and ω = {rv['w']} rad/s."),
               T("Find its frequency, wavelength and speed.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the speed comes out close to the speed of sound in room air.", "could it be a wave on a string? "
               "(It could be any wave; the speed hints at air.)", "v = ω/k."),
              [EQ(f"f = \\frac{{\\omega}}{{2\\pi}} = \\frac{{{rv['w']}}}{{2\\pi}} = {rv['f']}\\;\\mathrm{{Hz}}",
                  answer=True),
               EQ(f"\\lambda = \\frac{{2\\pi}}{{k}} = \\frac{{2\\pi}}{{{rv['k']}}} = {rv['lam']}\\;\\mathrm{{m}}",
                  answer=True),
               EQ(f"v = \\frac{{\\omega}}{{k}} = \\frac{{{rv['w']}}}{{{rv['k']}}} = {rv['v']}\\;\\mathrm{{m/s}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: how fast sound travels in air, water and steel.", "where is the pressure change largest? "
               "(Where the displacement is zero.)", "sound = longitudinal pressure wave."),
              [T("Sound: compressions and rarefactions in a medium."),
               T("$s = s_{\\max}\\cos(kx - \\omega t)$; $\\Delta P = \\Delta P_{\\max}\\sin(kx - \\omega t)$."),
               T(f"We hear about {g(lo)} Hz to {g(hi // 1000)} kHz.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the section has no worked "
               "example, so the example and the exercise are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the difference between sound and hearing.",
                   "Describe sound as a wave.",
                   "List the equations used to model sound waves.",
                   "Describe compression and rarefaction as they relate to sound."],
                  slides,
                  [claim("c_sound", "Sound is a disturbance of matter (a pressure wave) transmitted from its source "
                                    "outward; it is a longitudinal wave of compressions and rarefactions."),
                   claim("c_eqs", "A sound wave can be modelled as a displacement wave s(x,t) = s_max cos(kx - "
                                  "omega t + phi) with k = 2 pi / lambda and omega = 2 pi f."),
                   claim("c_phase", "The pressure wave Delta P = Delta P_max sin(kx - omega t + phi) is out of phase "
                                    "with the displacement wave: the pressure change is largest where the "
                                    "displacement is zero."),
                   claim("c_hear", f"Humans hear roughly {g(lo)} Hz to {g(hi // 1000)} kHz; below is infrasound, above is ultrasound; "
                                   "pitch is the perception of frequency and loudness of intensity.")],
                  [drawing("d_tube", "sound_tube", "A speaker sends compressions and rarefactions down a tube; "
                                                   "below, the pressure change along the tube."),
                   drawing("d_phase", "graph", "Displacement (grey) and pressure change (red) along the wave.",
                           curves=phase_curves(), xlabel="$x$", ylabel="", yticks=[])])
