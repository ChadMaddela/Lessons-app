"""16.5 Energy and Power of a Wave (OpenStax 16.5). Our own words and drawings. Book values come from
assets/up1/data/ch16.json; every number on a slide is computed below. The book's example prints
omega = 376.80 s^-1 for 2 pi (60 Hz) and P = 201.5 W; the slides use the correct omega."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "16.05"
TITLE = "Energy and Power of a Wave"


def vibrator() -> dict:
    """The book's example: a 2.00 m, 70.00 g string at 90.0 N driven at 60 Hz with amplitude 4.00 cm.
    mu = m / L, v = sqrt(F_T / mu), omega = 2 pi f, P = mu A^2 omega^2 v / 2. Your turn (the book's question,
    with our numbers): four times the linear density at the same tension, A and f; P scales as sqrt(mu)."""
    vb = data(16)["vibrator"]
    mu = vb["m_g"] / 1000 / vb["L"]
    v = math.sqrt(vb["FT"] / mu)
    w = 2 * math.pi * vb["f"]
    A = vb["A_cm"] / 100
    P = 0.5 * mu * A ** 2 * w ** 2 * v
    kf = data(16)["own"]["mu_factor"]
    mu4 = kf * mu
    v4 = math.sqrt(vb["FT"] / mu4)
    P4 = 0.5 * mu4 * A ** 2 * w ** 2 * v4
    assert abs(P4 / P - math.sqrt(kf)) < 1e-12
    return {"L": sf(vb["L"], 3), "mg": sf(vb["m_g"], 4), "m": sf(vb["m_g"] / 1000, 4), "F": sf(vb["FT"], 3),
            "f": g(vb["f"]), "Acm": sf(vb["A_cm"], 3), "A": sf(A, 3), "mu": sf(mu, 3), "v": sf(v, 4),
            "w": sf(w, 4), "P": sf(P, 3), "bw": sf(vb["book_w"], 5), "bP": sf(vb["book_P"], 4),
            "mu4": sf(mu4, 3), "v4": sf(v4, 4), "P4": sf(P4, 3), "k4": g(kf), "k2": g(round(P4 / P, 6))}


def spec() -> dict:
    vb = vibrator()
    slides = [
        slide("s01", "intro", TITLE, 2, ("ocean waves can move rocks; an earthquake wave can knock down a building.",
              "where does a wave's energy come from? (Whatever shakes the source.)", "waves carry energy."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("we follow the energy along a string.", "a bigger wave: more or less energy? (More.)",
               "energy ∝ A²."),
              [T("Explain how energy travels with a pulse or wave."),
               T("Show how the energy of a wave depends on its amplitude.")]),

        slide("k01", "concepts", "Energy in a moving string", 3,
              ("each little piece of string moves (kinetic) and is stretched (potential).", "where on the string is "
               "a piece moving fastest? (Where y = 0.)", "every piece is a tiny oscillator."),
              [T("Each piece of string, mass $\\mu\\,dx$, does SHM up and down.", "c_energy"),
               T("Over one wavelength, kinetic and potential energy are equal:", "c_energy"),
               EQ("K_\\lambda = U_\\lambda = \\tfrac{1}{4}\\mu A^2\\omega^2\\lambda"),
               EQ("E_\\lambda = \\tfrac{1}{2}\\mu A^2\\omega^2\\lambda")]),
        slide("k02", "concepts", "Power carried by the wave", 3,
              ("one wavelength's energy passes a point every period.", "double the amplitude: what happens to P? "
               "(Four times.)", "P = ½μA²ω²v."),
              [EQ("P_{\\mathrm{ave}} = \\frac{E_\\lambda}{T} = \\tfrac{1}{2}\\mu A^2\\omega^2 v"),
               T("Power grows with $A^2$ and with $\\omega^2$.", "c_power"),
               T("A faster wave (higher $v$) also carries more power.", "c_power")]),

        slide("e1a", "example", "Example: a string vibrator", 2,
              ("the book's example; change g to kg and cm to m first.", "what do we need before P? (μ, v and ω.)",
               "μ, v, ω, then P."),
              [T(f"A string {vb['L']} m long with mass {vb['mg']} g is under a tension of {vb['F']} N."),
               T(f"A vibrator drives it at {vb['f']} Hz with an amplitude of {vb['Acm']} cm."),
               T("Find the average power carried by the wave.")], diagram="d_vib"),
        slide("e1b", "example", "Example: solution", 4,
              (f"the book prints ω = {vb['bw']} s⁻¹ and P = {vb['bP']} W; 2π times {vb['f']} Hz is {vb['w']} rad/s.",
               "which quantity has the biggest effect on P? (ω and A: they are squared.)", "P = ½μA²ω²v."),
              [EQ(f"\\mu = \\frac{{{vb['m']}}}{{{vb['L']}}} = {vb['mu']}\\;\\mathrm{{kg/m}}, \\quad "
                  f"v = \\sqrt{{\\frac{{{vb['F']}}}{{{vb['mu']}}}}} = {vb['v']}\\;\\mathrm{{m/s}}"),
               EQ(f"\\omega = 2\\pi f = 2\\pi({vb['f']}) = {vb['w']}\\;\\mathrm{{rad/s}}"),
               EQ(f"P = \\tfrac{{1}}{{2}}({vb['mu']})({vb['A']})^2({vb['w']})^2({vb['v']}) = {vb['P']}\\;\\mathrm{{W}}",
                  answer=True)]),

        slide("k03", "concepts", "Intensity", 3,
              ("intensity is power per area; a wave spreading out shares its power over a growing area.",
               "move twice as far from a small source: how much intensity? (A quarter.)", "I = P/(4πr²)."),
              [EQ("I = \\frac{P}{S}\\quad(\\mathrm{W/m^2})"),
               T("$S$: the area the power crosses (m²).", "c_int"),
               T("A small source sends power out evenly over a sphere:", "c_int"),
               EQ("I = \\frac{P}{4\\pi r^2}"),
               T("So intensity falls as $1/r^2$, amplitude as $1/r$.", "c_int")], diagram="d_sphere"),

        slide("y01", "example", "Your turn: a heavier string", 2,
              ("the book asks whether P is proportional to μ; it prints no answer. We add numbers.", "at fixed "
               "tension, what happens to v when μ grows? (v drops.)", "P = ½μA²ω²v with v = √(F_T/μ)."),
              [T(f"The vibrator string is replaced by one with {vb['k4']} times the linear density."),
               T("Same tension, frequency and amplitude."),
               T("(a) Is the power proportional to μ? (b) Find the new power.")]),
        slide("y02", "example", "Your turn: answer", 3,
              ("μ goes up, v goes down: they partly cancel.", "what would make P proportional to μ? (Keeping v "
               "fixed.)", "P ∝ √μ at fixed tension."),
              [EQ("P = \\tfrac{1}{2}\\mu A^2\\omega^2\\sqrt{\\frac{F_T}{\\mu}} = \\tfrac{1}{2}A^2\\omega^2\\sqrt{\\mu F_T}"),
               T(f"(a) No: $P \\propto \\sqrt{{\\mu}}$. {vb['k4']} times μ gives {vb['k2']} times $P$."),
               EQ(f"v = \\sqrt{{\\frac{{{vb['F']}}}{{{vb['mu4']}}}}} = {vb['v4']}\\;\\mathrm{{m/s}}"),
               EQ(f"P = {vb['k2']}({vb['P']}) = {vb['P4']}\\;\\mathrm{{W}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: what happens when two waves meet.", "which two quantities enter P squared? (A and ω.)",
               "P = ½μA²ω²v."),
              [T("Energy per wavelength: $E_\\lambda = \\tfrac{1}{2}\\mu A^2\\omega^2\\lambda$."),
               T("Power: $P = \\tfrac{1}{2}\\mu A^2\\omega^2 v$."),
               T("Intensity $I = P/S$; from a small source $P/(4\\pi r^2)$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example is the book's string "
               "vibrator, with ω corrected; the heavier string is the book's question with our numbers.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how energy travels with a pulse or wave.",
                   "Describe, using a mathematical expression, how the energy in a wave depends on the amplitude of "
                   "the wave."],
                  slides,
                  [claim("c_energy", "Each element of a string carrying a sinusoidal wave oscillates in SHM; over one "
                                     "wavelength the kinetic and potential energies are each mu A^2 omega^2 lambda / 4, "
                                     "so E_lambda = mu A^2 omega^2 lambda / 2."),
                   claim("c_power", "The time-averaged power of a sinusoidal wave on a string is "
                                    "P = mu A^2 omega^2 v / 2, proportional to the square of the amplitude and of "
                                    "the angular frequency."),
                   claim("c_int", "Intensity is power per unit area, I = P/A; for a spherical wave from a point source "
                                  "I = P/(4 pi r^2).")],
                  [drawing("d_vib", "string_pulley", "A string driven by a vibrator and held taut by a hanging mass.",
                           mass="", length="$L$"),
                   drawing("d_sphere", "point_source", "A small source: the same power passes through each sphere.",
                           i1="", i2="", source="")])
