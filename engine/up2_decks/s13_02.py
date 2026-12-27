"""13.2 Faraday's Law (University Physics Vol. 2, 13.2). Our own words; the square-coil example and the heating
exercise are the book's, the flux example is ours, with values in assets/up2/data/ch13.json, and every number on a
slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "13.02"
TITLE = "Faraday's Law"


def flux() -> dict:
    """Our example: flux through a flat loop tilted in a uniform field."""
    o = data(13)["own"]
    phi = o["flux_B"] * o["flux_A"] * math.cos(math.radians(o["flux_deg"]))
    return {"B": sf(o["flux_B"], 2), "A": sf(o["flux_A"], 2), "deg": sf(o["flux_deg"], 2), "phi": sci(phi, 2)}


def square() -> dict:
    """The book's example: a square coil in a field that shrinks steadily."""
    p = data(13)["square"]
    emf = p["N"] * p["l"] ** 2 * p["dBdt"]
    return {"l": sf(p["l"], 2), "N": p["N"], "R": sf(p["R"], 2), "dB": sf(p["dBdt"], 2), "emf": sf(emf, 2),
            "I": sf(emf / p["R"], 2)}


def heat() -> dict:
    """The book's exercise: the rate of change of B that gives a stated heating power in a coil."""
    p = data(13)["heat"]
    emf = math.sqrt(p["P"] * p["R"])
    area = math.pi * p["r"] ** 2
    return {"r": sf(p["r"] * 100, 2), "rs": sf(p["r"], 2), "N": p["N"], "R": sf(p["R"], 2), "P": sf(p["P"] * 1e3, 2),
            "Ps": sci(p["P"], 2), "emf": sf(emf, 3), "A": sci(area, 3), "dB": sf(emf / (p["N"] * area), 2)}


def spec() -> dict:
    fx, sq, ht = flux(), square(), heat()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a changing magnetic field makes a voltage: this is how power stations work.",
              "how does a generator make electricity? (By changing the magnetic field through coils.)",
              "change the field, get a voltage."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("two ideas: flux, then its rate of change.", "can a steady magnet make a current in a still loop? "
               "(No.)", "flux and its change."),
              [T("Find the magnetic flux through a surface."),
               T("Use Faraday's law to find the emf made by a changing flux.")]),

        slide("k01", "concepts", "Magnetic flux", 3,
              ("flux counts how much field passes through a loop.", "when is the flux zero? (When B lies along the "
               "surface.)", "field times area, tilted."),
              [EQ("\\Phi_m = BA\\cos\\theta"),
               T("θ: angle between $\\vec{B}$ and the normal $\\hat{n}$ to the surface.", "flux"),
               T("Unit: weber, 1 Wb = 1 T·m².", "flux")], diagram="d_flux"),
        slide("k02", "concepts", "Faraday's law", 3,
              ("a changing flux makes an emf; more turns, more emf.", "name three ways to change the flux. (Change B, "
               "A or the angle.)", "faster change, bigger emf."),
              [EQ("\\varepsilon = -N\\,\\frac{d\\Phi_m}{dt}"),
               T("ε: emf, the voltage that drives current round the loop (V). $N$: number of turns.", "law"),
               T("The flux can change through $B$, $A$ or θ.", "law"),
               T("The minus sign gives the direction (Lenz's law, next section).", "law")]),

        slide("e1a", "example", "Example 1: flux through a loop", 1,
              ("our own example.", "will the flux be more or less than B times A? (Less.)", "tilted loop."),
              [T(f"A flat loop of area {fx['A']} m² sits in a {fx['B']} T field. Its normal is at {fx['deg']}° to "
                 "the field."),
               T("Find the flux through it.")]),
        slide("e1b", "example", "Example 1: solution", 1,
              ("cos of the angle between B and the normal.", "what angle would give the most flux? (Zero.)",
               "B A cos theta."),
              [EQ(f"\\Phi_m = BA\\cos\\theta = ({fx['B']})({fx['A']})\\cos {fx['deg']}^{{\\circ}} = {fx['phi']}"
                  "\\;\\mathrm{Wb}", answer=True)]),
        slide("e2a", "example", "Example 2: a square coil", 1,
              ("the book's example.", "is the flux changing? (Yes: B shrinks.)", "changing B."),
              [T(f"A square coil of side {sq['l']} m has {sq['N']} turns and resistance {sq['R']} Ω."),
               T(f"$B$ is perpendicular to the coil and decreases at {sq['dB']} T/s. Find the emf and the current.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("flux is B times l squared; only B changes.", "what if B stopped changing? (No emf.)",
               "turns times area times rate."),
              [EQ(f"|\\varepsilon| = N l^2 \\left|\\frac{{dB}}{{dt}}\\right| = ({sq['N']})({sq['l']})^2({sq['dB']}) = "
                  f"{sq['emf']}\\;\\mathrm{{V}}", answer=True),
               EQ(f"I = \\frac{{|\\varepsilon|}}{{R}} = \\frac{{{sq['emf']}}}{{{sq['R']}}} = {sq['I']}\\;\\mathrm{{A}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: a warm coil", 2,
              ("the book's exercise.", "what do you find first? (The emf, from the power.)", "power gives emf."),
              [T(f"A circular coil of radius {ht['r']} cm has {ht['N']} turns and resistance {ht['R']} Ω."),
               T(f"$B$ is perpendicular to it. How fast must $B$ change to heat the coil at {ht['P']} mW?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("P equals emf squared over R; then Faraday's law.", "double the rate: what happens to the power? "
               "(Four times.)", "emf, then the rate."),
              [EQ(f"\\varepsilon = \\sqrt{{PR}} = \\sqrt{{({ht['Ps']})({ht['R']})}} = {ht['emf']}\\;\\mathrm{{V}}"),
               EQ(f"\\frac{{dB}}{{dt}} = \\frac{{\\varepsilon}}{{N\\pi r^2}} = \\frac{{{ht['emf']}}}{{({ht['N']})"
                  f"({ht['A']})}} = {ht['dB']}\\;\\mathrm{{T/s}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: Lenz's law, the direction of the induced current.", "what makes an emf? (Changing flux.)",
               "change the flux, get an emf."),
              [T("$\\Phi_m = BA\\cos\\theta$, in webers."),
               T("$\\varepsilon = -N\\,d\\Phi_m/dt$: only a changing flux makes an emf.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 2 and the exercise are the book's; "
               "example 1 is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Determine the magnetic flux through a surface, knowing the strength of the magnetic field, the "
                   "surface area, and the angle between the normal to the surface and the magnetic field.",
                   "Use Faraday's law to determine the magnitude of induced emf in a closed loop due to changing "
                   "magnetic flux through the loop."],
                  slides,
                  [claim("flux", "The magnetic flux through a flat surface in a uniform field is B A cos theta, theta "
                                 "measured from the normal; its unit is the weber (T m^2)."),
                   claim("law", "Faraday's law: the emf in a coil of N turns is -N times the rate of change of the "
                                "magnetic flux; the flux can change through B, A or the angle.")],
                  [drawing("d_flux", "e_flux", "A flat loop of area A in a field to the right; its normal makes the "
                                               "angle theta with B.", angle=fx_angle(),
                           field="$\\vec{B}$", normal="$\\hat{n}$", theta="$\\theta$", area="$A$")])


def fx_angle() -> float:
    return float(data(13)["own"]["flux_deg"])
