"""13.3 Lenz's Law (University Physics Vol. 2, 13.3). Our own words; the decaying-field coil and the solenoid-and-coil
example are the book's (we keep the flux unrounded; the book rounds it first), the magnet reasoning is ours, with
values in assets/up2/data/ch13.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "13.03"
TITLE = "Lenz's Law"


def decay() -> dict:
    """The book's example: a coil in a field B0 e^(-alpha t) out of the page."""
    p = data(13)["decay"]
    phi0 = p["B0"] * math.pi * p["r"] ** 2
    emfs = [p["alpha"] * phi0 * math.exp(-p["alpha"] * t) for t in p["t"]]
    return {"r": sf(p["r"], 2), "B0": sf(p["B0"], 2), "a": sf(p["alpha"], 2), "R": sf(p["R"], 2),
            "t": [sf(t, 2) if t else "0" for t in p["t"]], "phi0": sf(phi0, 3), "e0": sf(p["alpha"] * phi0, 3),
            "emf": [sf(e, 2) for e in emfs], "I": [sci(e / p["R"], 2) if e / p["R"] < 0.01 else sf(e / p["R"], 2)
                                                 for e in emfs]}


def sol_coil() -> dict:
    """The book's example: a small coil inside a solenoid whose current grows."""
    p, k = data(13)["sol_coil"], data(13)["const"]["k_mu"]
    emf = p["N"] * 4 * math.pi * k * p["n"] * math.pi * p["d"] ** 2 / 4 * p["dIdt"]
    return {"n": p["n"], "dI": sf(p["dIdt"], 2), "N": p["N"], "d": sf(p["d"] * 100, 2), "ds": sf(p["d"], 2),
            "emf": sci(emf, 2), "mu": f"4\\pi\\times 10^{{{round(math.log10(k))}}}"}


def spec() -> dict:
    dc, sc = decay(), sol_coil()
    t, e, i = dc["t"], dc["emf"], dc["I"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("nature resists change: an induced current always fights the change that "
              "made it.", "why does a magnet fall slowly through a copper tube? (Induced currents push back.)",
              "induced currents oppose change."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("direction first, then size.", "does the induced current help or fight the change? (Fight.)",
               "direction and size."),
              [T("Find the direction of an induced current with Lenz's law."),
               T("Combine Faraday's and Lenz's laws for coils and solenoids.")]),

        slide("k01", "concepts", "Lenz's law", 3,
              ("the induced current makes its own field that opposes the change in flux.", "if the flux grows, which "
               "way does the induced field point? (Against the original field.)", "oppose the change."),
              [T("The induced current flows so that its own magnetic field opposes the change in flux.", "lenz"),
               T("Flux growing: the induced field points against the original field B.", "lenz"),
               T("Flux shrinking: the induced field points along B.", "lenz")], diagram="d_lenz"),
        slide("k02", "concepts", "Using it", 2,
              ("three steps every time.", "what does the right hand tell you in step three? (The current's "
               "direction.)", "change, oppose, right hand."),
              [T("1. Which way does the field B point through the loop, and is the flux growing or shrinking?",
                 "lenz"),
               T("2. Choose the induced field that opposes that change.", "lenz"),
               T("3. Right hand: thumb along the induced field; fingers give the current.", "lenz")]),

        slide("e1a", "example", "Example 1: a magnet and a loop", 1,
              ("our own reasoning example; use the picture.", "is the flux through the loop growing? (Yes.)",
               "follow the three steps."),
              [T("A bar magnet moves toward a loop, N pole first (as in the picture)."),
               T("Which way does the induced current flow, seen from the magnet? And when the magnet moves away?")],
              diagram="d_lenzq"),
        slide("e1b", "example", "Example 1: solution", 2,
              ("approaching: the loop acts like a magnet facing N back at the magnet, so it repels.", "which case "
               "attracts the magnet? (Moving away.)", "oppose the motion."),
              [T("Approaching: the magnet's field through the loop (pointing away from the magnet) grows, so the "
                 "induced field points back at the magnet: counter-clockwise, seen from the magnet.", "lenz"),
               T("Moving away (picture): that field shrinks, so the induced field points along it: clockwise.",
                 "lenz")], diagram="d_lenza"),
        slide("e2a", "example", "Example 2: a fading field", 1,
              ("the book's example.", "is the flux growing or shrinking? (Shrinking.)", "fading B."),
              [T(f"A coil of radius {dc['r']} m and resistance {dc['R']} Ω lies in a field out of the page that "
                 "fades with time:"),
               EQ(f"B = B_0 e^{{-\\alpha t}}, \\qquad B_0 = {dc['B0']}\\;\\mathrm{{T}}, \\quad \\alpha = {dc['a']}"
                  "\\;\\mathrm{s^{-1}}"),
               T(f"Find the emf and current at {t[0]}, {t[1]} and {t[2]} s, and the current's direction.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("differentiate the exponential: the emf fades the same way.", "why counter-clockwise? (The induced "
               "field must point out of the page, to oppose the loss.)", "emf follows the field."),
              [EQ(f"\\Phi_m = B\\pi r^2 = {dc['phi0']}\\,e^{{-{dc['a']}t}}\\;\\mathrm{{Wb}}, \\qquad "
                  f"|\\varepsilon| = {dc['e0']}\\,e^{{-{dc['a']}t}}\\;\\mathrm{{V}}"),
               EQ(f"\\varepsilon = {e[0]},\\ {e[1]},\\ {e[2]}\\;\\mathrm{{V}}", answer=True),
               EQ(f"I = \\frac{{\\varepsilon}}{{R}} = {i[0]},\\ {i[1]},\\ {i[2]}\\;\\mathrm{{A}}", answer=True),
               T("Counter-clockwise at all times.", "lenz")]),

        slide("y01", "example", "Your turn: a coil in a solenoid", 2,
              ("the book's example.", "what field is inside the solenoid? (mu0 n I.)", "solenoid field changes."),
              [T(f"A long solenoid has {sc['n']} turns/m; its current grows at {sc['dI']} A/s."),
               T(f"A small coil of {sc['N']} turns and diameter {sc['d']} cm sits inside, with its axis along the "
                 "solenoid's. Find the emf in the coil.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the flux through the small coil is the solenoid field times the coil's area.", "would a bigger "
               "solenoid change the answer? (No: only n matters.)", "mu0 n times rate times area."),
              [EQ(f"|\\varepsilon| = N\\mu_0 n\\,\\frac{{\\pi d^2}}{{4}}\\,\\frac{{dI}}{{dt}} = ({sc['N']})({sc['mu']})"
                  f"({sc['n']})\\frac{{\\pi({sc['ds']})^2}}{{4}}({sc['dI']}) = {sc['emf']}\\;\\mathrm{{V}}",
                  answer=True),
               T(f"$\\mu_0 = {sc['mu']}$ T·m/A.")]),

        slide("z01", "close", "Summary", 2,
              ("next: emf from a conductor moving through a field.", "what does the induced current oppose? (The "
               "change in flux.)", "oppose the change."),
              [T("Lenz: the induced current opposes the change in flux."),
               T("Size from Faraday's law; direction from Lenz and the right hand.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 2 and the your-turn example are the book's "
               "(the book rounds the flux before differentiating); example 1 is ours.", "where can you read more? "
               "(The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Use Lenz's law to determine the direction of induced emf whenever a magnetic flux changes.",
                   "Use Faraday's law with Lenz's law to determine the induced emf in a coil and in a solenoid."],
                  slides,
                  [claim("lenz", "Lenz's law: the induced current flows so that its magnetic field opposes the change "
                                 "in flux that produced it.")],
                  [drawing("d_lenz", "m_induct", "A bar magnet moving N pole first toward a loop; the induced current "
                                                 "makes a field pointing back at the magnet.", mode="lenz",
                           labels=["$\\vec{v}$", "$I$", "$\\vec{B}_{\\mathrm{ind}}$", "$\\vec{B}$"]),
                   drawing("d_lenzq", "m_induct", "A bar magnet moving N pole first toward a loop; its field passes "
                                                  "through the loop.", mode="lenz",
                           labels=["$\\vec{v}$", "", "", "$\\vec{B}$"]),
                   drawing("d_lenza", "m_induct", "The magnet moving away: the induced current reverses and its field "
                                                  "points along the magnet's field.", mode="lenz", away=True,
                           labels=["$\\vec{v}$", "$I$", "$\\vec{B}_{\\mathrm{ind}}$", "$\\vec{B}$"])])
