"""16.3 Plane Electromagnetic Waves (University Physics Vol. 2, 16.3). Our own words; the B-field example is the book's,
the FM-antenna exercise is ours (the book notes a dipole antenna is about half a wavelength long), with values in
assets/up2/data/ch16.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "16.03"
TITLE = "Plane Electromagnetic Waves"


def speed() -> dict:
    """c from the two constants, as the book computes it."""
    k = data(16)["const"]
    mu = 4 * math.pi * k["k_mu"]
    return {"eps": sci(k["eps0"], 3), "mu": f"4\\pi\\times 10^{{{round(math.log10(k['k_mu']))}}}",
            "c": sci(1 / math.sqrt(k["eps0"] * mu), 3)}


def field() -> dict:
    k, p = data(16)["const"], data(16)["plane"]
    return {"E": p["E"], "c": sci(k["c"], 3), "B": sci(p["E"] / k["c"], 3)}


def fm() -> dict:
    k, o = data(16)["const"], data(16)["own"]["fm"]
    lam = k["c"] / o["f"]
    return {"f": sf(o["f"] / 1e6, 3), "fs": sci(o["f"], 3), "c": sci(k["c"], 3), "lam": sf(lam, 3),
            "half": sf(lam / 2, 3)}


def spec() -> dict:
    v, b, m = speed(), field(), fm()
    slides = [
        slide("s01", "intro", TITLE, 2,
              ("far from its source, an electromagnetic wave is a pair of fields swinging together as they travel.",
               "which way do the fields point compared with the travel? (Across it.)", "two fields, one wave."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("directions, speed and size of the fields.", "how fast is light? (Ask the class.)",
               "which way, how fast, how big."),
              [T("Describe the directions of E, B and the travel in a plane wave."),
               T("Find the speed of light from $\\varepsilon_0$ and $\\mu_0$."),
               T("Relate the sizes of E and B, and describe how antennas send and receive waves.")]),

        slide("k01", "concepts", "A plane wave", 3,
              ("point to the picture: E swings up and down, B swings across, and the wave moves along the axis.",
               "do E and B peak at the same place? (Yes: they are in phase.)", "all three at right angles."),
              [T("It travels along x at c; E, B and x are at right angles.", "dirs"),
               EQ("E_y = E_0\\cos(kx - \\omega t)"),
               EQ("B_z = B_0\\cos(kx - \\omega t)"),
               T("$k = 2\\pi/\\lambda$, $\\omega = 2\\pi f$ ($\\lambda$: wavelength; $f$: frequency). E and B peak together.",
                 "dirs")],
              diagram="d_wave"),
        slide("k02", "concepts", "The speed of light", 2,
              ("Maxwell's equations give a wave equation, and its speed comes out of two constants measured with "
               "capacitors and coils.", "does the speed depend on the frequency? (No.)", "two constants give c."),
              [EQ("c = \\frac{1}{\\sqrt{\\varepsilon_0\\mu_0}}"),
               EQ(f"c = \\frac{{1}}{{\\sqrt{{({v['eps']})({v['mu']})}}}} = {v['c']}\\;\\mathrm{{m/s}}"),
               EQ("c = f\\lambda"),
               T("$\\mu_0$: permeability of free space. Every frequency travels at this speed in vacuum.", "speed")]),
        slide("k03", "concepts", "Sizes of E and B", 2,
              ("the two amplitudes are locked together by c.", "is B big or small in units of tesla? (Very small.)",
               "E is c times B."),
              [EQ("\\frac{E}{B} = \\frac{E_0}{B_0} = c"),
               T("Because c is huge, a strong electric field comes with a tiny magnetic field.", "ratio")]),
        slide("k04", "concepts", "Sending and receiving", 2,
              ("charges sloshing up and down a rod make the wave; the wave pushes charges in another rod.",
               "why are antennas different lengths? (They suit different wavelengths.)", "shake charges, shake charges."),
              [T("A transmitting antenna: charges driven up and down a rod send out the wave.", "antenna"),
               T("A receiving antenna works best when it is about half a wavelength long.", "antenna")]),

        slide("e1a", "example", "Example 1: B in a wave", 1,
              ("the book's example.", "which is bigger in number, E or B? (E, by a factor c.)", "divide by c."),
              [T(f"An electromagnetic wave has a maximum electric field of {b['E']} V/m."),
               T("Find the maximum magnetic field.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("this is less than a tenth of the Earth's field, even though the electric field is strong.",
               "would a compass notice it? (No.)", "E over c."),
              [EQ(f"B_0 = \\frac{{E_0}}{{c}} = \\frac{{{b['E']}}}{{{b['c']}}} = {b['B']}\\;\\mathrm{{T}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: an FM antenna", 2,
              ("our own exercise.", "what do you need first? (The wavelength.)", "c over f, then halve it."),
              [T(f"An FM station broadcasts at {m['f']} MHz."),
               T("Find the wavelength, and a good length for a receiving antenna (half a wavelength).")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("about the height of a person, so a short wire works.", "would a higher-frequency station need a "
               "longer or shorter antenna? (Shorter.)", "wavelength, then half."),
              [EQ(f"\\lambda = \\frac{{c}}{{f}} = \\frac{{{m['c']}}}{{{m['fs']}}} = {m['lam']}\\;\\mathrm{{m}}, "
                  f"\\qquad \\frac{{\\lambda}}{{2}} = {m['half']}\\;\\mathrm{{m}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the energy a wave carries.", "how are E and B related? (E is c times B.)",
               "right angles, speed c, E = cB."),
              [T("E, B and the travel are mutually perpendicular; E and B are in phase."),
               T("$c = 1/\\sqrt{\\varepsilon_0\\mu_0}$ for every frequency; $c = f\\lambda$."),
               T("$E_0 = cB_0$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 is the book's, the exercise is ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe how Maxwell's equations predict the relative directions of the electric fields and "
                   "magnetic fields, and the direction of propagation of plane electromagnetic waves.",
                   "Explain how Maxwell's equations predict that the speed of propagation of electromagnetic waves in "
                   "free space is exactly the speed of light.",
                   "Calculate the relative magnitude of the electric and magnetic fields in an electromagnetic plane "
                   "wave.",
                   "Describe how electromagnetic waves are produced and detected."],
                  slides,
                  [claim("dirs", "In a plane wave E, B and the direction of travel are mutually perpendicular, and E "
                                 "and B oscillate in phase as cos(kx - omega t)."),
                   claim("speed", "Electromagnetic waves travel in vacuum at c = 1/sqrt(epsilon_0 mu_0), whatever the "
                                  "frequency."),
                   claim("ratio", "The field amplitudes satisfy E0/B0 = c."),
                   claim("antenna", "Oscillating charges in an antenna send waves; a receiving dipole antenna is "
                                    "typically about half a wavelength long.")],
                  [drawing("d_wave", "e_wave", "A plane wave moving along x: E (red) swings up and down, B (blue) "
                                               "swings at right angles to it, in step.",
                           labels=["$E$", "$B$", "$x$", "$y$", "$z$"])])
