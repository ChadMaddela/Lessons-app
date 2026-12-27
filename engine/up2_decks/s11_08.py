"""11.8 Applications of Magnetic Forces and Fields (University Physics Vol. 2, 11.8). Our own words; the alpha-particle
cyclotron and the proton exercise are the book's, the carbon mass-spectrometer example is ours, with values in
assets/up2/data/ch11.json, and every number on a slide is computed below. The book gives m = 6.64 x 10^-27 kg but
computes T with 6.65 x 10^-27 kg (7.3 x 10^-8 s); with the given mass T is 7.2 x 10^-8 s."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "11.08"
TITLE = "Applications of Magnetic Forces and Fields"


def spectro() -> dict:
    """Our example: singly charged carbon-12 and carbon-14 ions at one speed in one field."""
    o, k = data(11)["own"], data(11)["const"]
    a1, a2 = o["spec_A"]
    r1, r2 = (a * k["u"] * o["spec_v"] / (k["e"] * o["spec_B"]) for a in (a1, a2))
    return {"A1": str(a1), "A2": str(a2), "v": sci(o["spec_v"], 2), "B": sf(o["spec_B"], 2), "u": sci(k["u"], 5),
            "e": sci(k["e"], 4), "m1": sci(a1 * k["u"], 4), "r1": sf(r1 * 100, 3), "r2": sf(r2 * 100, 3),
            "d": sf(2 * (r2 - r1) * 1000, 2)}


def cyclotron() -> dict:
    """The book's cyclotron for alpha particles: period and largest kinetic energy."""
    p, k = data(11)["cyclotron"], data(11)["const"]
    t = 2 * math.pi * p["m"] / (p["q"] * p["B"])
    kmax = (p["q"] * p["B"] * p["R"]) ** 2 / (2 * p["m"])
    return {"m": sci(p["m"], 3), "q": sci(p["q"], 2), "R": sf(p["R"], 2), "B": sf(p["B"], 2), "T": sci(t, 2),
            "K": sci(kmax, 2), "MeV": sf(kmax / k["eV"] / 1e6, 2), "eV": sci(k["eV"], 4)}


def turn() -> dict:
    """The book's exercise: the radius a cyclotron needs for protons of a given energy."""
    p, k = data(11)["proton_cyc"], data(11)["const"]
    kin = p["K_MeV"] * 1e6 * k["eV"]
    return {"K": sf(p["K_MeV"], 2), "B": sf(p["B"], 2), "Kj": sci(kin, 3), "mp": sci(k["mp"], 3), "e": sci(k["e"], 4),
            "R": sf(math.sqrt(2 * k["mp"] * kin) / (k["e"] * p["B"]), 2)}


def spec() -> dict:
    sp, cy, ty = spectro(), cyclotron(), turn()
    slides = [
        slide("s01", "intro", "Applications of Magnetic\nForces and Fields", 2, ("the circle radius r = mv/(qB) lets us weigh atoms and build particle "
              "accelerators.", "how could you sort atoms by mass? (Bend them in a field.)", "bending sorts and "
              "speeds up."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("both machines use the circular motion of the last sections.", "which formula do both use? (r = mv "
               "over qB.)", "two machines."),
              [T("Explain how a mass spectrometer separates ions."),
               T("Explain how a cyclotron speeds up charged particles.")]),

        slide("k01", "concepts", "Mass spectrometer", 3,
              ("a velocity selector picks one speed, then a field bends the ions; heavier ions make wider circles.",
               "which lands farther out, heavy or light? (Heavy.)", "same speed, radius by mass."),
              [T("Ions of one speed ($v = E/B$) enter a field $B_0$.", "spectro"),
               EQ("r = \\frac{mv}{qB_0}"),
               T("Heavier ions travel larger semicircles and land farther away ($m_2 > m_1$).", "spectro")],
              diagram="d_spectro"),
        slide("k02", "concepts", "Cyclotron", 3,
              ("each half-turn takes the same time, so a fixed-frequency voltage across the gap pushes the particle "
               "every crossing.", "why does the path spiral out? (Faster means a bigger radius.)", "kick at the gap, "
               "spiral out."),
              [T("Two D-shaped electrodes (dees) in a field; an alternating voltage of fixed frequency across the "
                 "gap speeds a positive ion at each crossing.", "cyclotron"),
               EQ("T = \\frac{2\\pi m}{qB} \\ \\text{(the same at any speed)}"),
               EQ("K_{\\mathrm{max}} = \\frac{q^2B^2R^2}{2m}")], diagram="d_cyc"),

        slide("e1a", "example", "Example 1: carbon isotopes", 1,
              ("our own example.", "which isotope makes the bigger circle? (The heavier one.)", "r for each."),
              [T(f"Singly charged carbon-{sp['A1']} and carbon-{sp['A2']} ions enter a field $B_0$ = {sp['B']} T at "
                 f"${sp['v']}$\u00a0m/s."),
               T(f"Find each radius and how far apart they land ($u$ = ${sp['u']}$ kg).")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("mass in kilograms is the mass number times u.", "why twice the difference? (They land a diameter "
               "away.)", "r each, then two times the gap."),
              [EQ(f"r_{{{sp['A1']}}} = \\frac{{mv}}{{qB_0}} = \\frac{{({sp['m1']})({sp['v']})}}{{({sp['e']})({sp['B']})}} = {sp['r1']}"
                  "\\;\\mathrm{cm}", answer=True),
               EQ(f"r_{{{sp['A2']}}} = {sp['r2']}\\;\\mathrm{{cm}}, \\qquad d = 2(r_{{{sp['A2']}}} - r_{{{sp['A1']}}}) = "
                  f"{sp['d']}\\;\\mathrm{{mm}}", answer=True)]),
        slide("e2a", "example", "Example 2: alpha cyclotron", 1,
              ("the book's example.", "does the period depend on R? (No.)", "T, then K max."),
              [T(f"Alpha particles ($m$ = ${cy['m']}$ kg, $q$ = ${cy['q']}$ C) in a cyclotron of radius {cy['R']} m "
                 f"with $B$ = {cy['B']} T."),
               T("Find the period and the largest kinetic energy.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("joules into mega-electron-volts at the end.", "what limits the energy? (The size of the dees.)",
               "T, then K max."),
              [EQ(f"T = \\frac{{2\\pi m}}{{qB}} = \\frac{{2\\pi({cy['m']})}}{{({cy['q']})({cy['B']})}} = {cy['T']}"
                  "\\;\\mathrm{s}", answer=True),
               EQ(f"K_{{\\mathrm{{max}}}} = \\frac{{q^2B^2R^2}}{{2m}} = \\frac{{({cy['q']})^2({cy['B']})^2({cy['R']})^2}}"
                  f"{{2({cy['m']})}} = {cy['K']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"1\\;\\mathrm{{eV}} = {cy['eV']}\\;\\mathrm{{J}} \\;\\Rightarrow\\; K_{{\\mathrm{{max}}}} = "
                  f"{cy['MeV']}\\;\\mathrm{{MeV}}", answer=True)]),

        slide("y01", "example", "Your turn: a proton cyclotron", 2,
              ("the book's exercise.", "which formula do you rearrange? (K max.)", "solve for R."),
              [T(f"Protons are to leave a cyclotron with {ty['K']} MeV in a {ty['B']} T field."),
               T(f"What radius is needed ($m_p$ = ${ty['mp']}$ kg, $e$ = ${ty['e']}$ C)?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("mega-electron-volts into joules first.", "a stronger field: bigger or smaller machine? (Smaller.)",
               "R from K max."),
              [EQ(f"K = {ty['K']}\\;\\mathrm{{MeV}} = {ty['Kj']}\\;\\mathrm{{J}}"),
               EQ(f"R = \\frac{{\\sqrt{{2m_pK}}}}{{eB}} = \\frac{{\\sqrt{{2({ty['mp']})({ty['Kj']})}}}}{{({ty['e']})({ty['B']})}} = {ty['R']}\\;\\mathrm{{m}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("end of chapter 11; next: the magnetic field made by currents.", "what sorts ions by mass? (The "
               "radius r = mv over qB.)", "r = mv/(qB) at work."),
              [T("Mass spectrometer: one speed, radius in proportion to mass."),
               T("Cyclotron: period independent of speed; $K_{\\mathrm{max}} = q^2B^2R^2/(2m)$.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 2 and the exercise are the book's; "
               "example 1 is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how a mass spectrometer works to separate charges.",
                   "Explain how a cyclotron works."],
                  slides,
                  [claim("spectro", "In a mass spectrometer ions of one speed enter a magnetic field and move in "
                                    "semicircles of radius mv/(qB), so heavier ions land farther away."),
                   claim("cyclotron", "In a cyclotron particles circle inside two dees in a magnetic field; the period "
                                      "2 pi m/(qB) does not depend on speed, so an alternating voltage across the gap "
                                      "speeds them every crossing up to K = q^2 B^2 R^2/(2m).")],
                  [drawing("d_spectro", "m_field", "Two ions of the same speed in a field into the page; the heavier "
                                                   "one makes the larger semicircle.", mode="spectro",
                           labels=["$\\vec{B}_0$ into page", "$v$", "$m_1$", "$m_2$"]),
                   drawing("d_cyc", "m_field", "A cyclotron: two dees, the gap between them and the spiral path of a positive ion.",
                           mode="cyclotron", labels=["$\\vec{B}$ out of page", "dee"])])
