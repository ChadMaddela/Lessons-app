"""16.4 Energy Carried by Electromagnetic Waves (University Physics Vol. 2, 16.4). Our own words; the laser and
light-bulb examples and the radio-range example (here the exercise) are the book's, with values in
assets/up2/data/ch16.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, lesson, sci, sf, slide

ID = "16.04"
TITLE = "Energy Carried by Electromagnetic Waves"


def _ce() -> tuple[float, str, str]:
    k = data(16)["const"]
    return k["c"] * k["eps0"], sci(k["c"], 3), sci(k["eps0"], 3)


def laser() -> dict:
    p = data(16)["laser"]
    ce, c, e = _ce()
    e0 = math.sqrt(2 * p["I"] / ce)
    return {"I": sci(p["I"], 2), "c": c, "eps": e, "E0": sf(e0, 2), "B0": sci(float(sf(e0, 2)) / data(16)["const"]["c"], 2)}


def bulb() -> dict:
    p = data(16)["bulb"]
    ce, c, e = _ce()
    i = p["P"] / (4 * math.pi * p["r"] ** 2)
    i3 = float(f"{i:.3g}")
    e0 = math.sqrt(2 * i3 / ce)
    return {"P": sf(p["P"], 3), "r": sf(p["r"], 2), "I": sci(i, 3), "c": c, "eps": e, "E0": sf(e0, 3),
            "B0": sci(float(sf(e0, 3)) / data(16)["const"]["c"], 3)}


def radio() -> dict:
    p = data(16)["radio"]
    return {"P1": sf(p["P1"] / 1000, 2), "P2": sf(p["P2"] / 1000, 2), "r1": p["r1"],
            "r2": sf(math.sqrt(p["P2"] / p["P1"]) * p["r1"], 3)}


def spec() -> dict:
    a, b, r = laser(), bulb(), radio()
    slides = [
        slide("s01", "intro", "Energy Carried by\nElectromagnetic Waves", 2,
              ("sunlight warms your skin: the wave brings energy across empty space.", "where does a solar panel's "
               "energy come from? (The light wave.)", "waves carry energy."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("energy stored in the fields, and how fast it flows.", "what makes light brighter? (Bigger fields.)",
               "store, then flow."),
              [T("Find the energy density of a wave from its field amplitudes."),
               T("Find the intensity (power per area) of a wave, and how it falls with distance.")]),

        slide("k01", "concepts", "Energy in the fields", 2,
              ("both fields store energy, and in a wave they share it equally.", "which field stores more? "
               "(Neither: equal shares.)", "energy lives in E and B."),
              [EQ("u = \\tfrac{1}{2}\\varepsilon_0E^2 + \\frac{B^2}{2\\mu_0} = \\varepsilon_0E^2 = \\frac{B^2}{\\mu_0}"),
               T("$u$: energy per unit volume (J/m³). The electric and magnetic parts are equal.", "density"),
               EQ("u_{\\mathrm{ave}} = \\tfrac{1}{2}\\varepsilon_0E_0^2"),
               T("Averaged over a cycle, with $E_0$ the amplitude.", "density")]),
        slide("k02", "concepts", "Energy flow and intensity", 3,
              ("the energy moves at c, so the power through each square metre is u times c. Averaged over a cycle "
               "that gives the intensity.", "what are the units of intensity? (Watts per square metre.)",
               "brightness grows with the field squared."),
              [EQ("\\vec{S} = \\frac{1}{\\mu_0}\\vec{E}\\times\\vec{B}, \\qquad S = uc = \\frac{EB}{\\mu_0}"),
               EQ("I = S_{\\mathrm{ave}} = \\tfrac{1}{2}c\\varepsilon_0E_0^2 = \\frac{cB_0^2}{2\\mu_0}"),
               T("$S$: power per area at an instant (the Poynting vector points along the travel). $I$: its average, "
                 "the intensity (W/m²); here $I$ is intensity, not current.", "flow")]),
        slide("k03", "concepts", "Spreading out", 2,
              ("a small source sends its power over ever-larger spheres.", "twice as far: how much dimmer? "
               "(A quarter as bright.)", "inverse square."),
              [EQ("I = \\frac{P}{4\\pi r^2}"),
               T("For a source that sends power $P$ equally in all directions, at distance $r$.", "spread")]),

        slide("e1a", "example", "Example 1: a laser beam", 1,
              ("the book's example.", "which formula links I and E? (I = half c epsilon-zero E squared.)",
               "solve for E, then B."),
              [T(f"A laser beam of plane waves has intensity ${a['I']}$ W/m²."),
               T("Find the amplitudes of its electric and magnetic fields.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("a weak beam still has a measurable electric field, but a tiny magnetic one.", "how would E change "
               "if the intensity were four times as big? (It doubles.)", "square root, then divide by c."),
              [EQ(f"E_0 = \\sqrt{{\\frac{{2I}}{{c\\varepsilon_0}}}} = \\sqrt{{\\frac{{2({a['I']})}}{{({a['c']})"
                  f"({a['eps']})}}}} = {a['E0']}\\;\\mathrm{{V/m}}", answer=True),
               EQ(f"B_0 = \\frac{{E_0}}{{c}} = \\frac{{{a['E0']}}}{{{a['c']}}} = {a['B0']}\\;\\mathrm{{T}}",
                  answer=True)]),

        slide("e2a", "example", "Example 2: a light bulb", 1,
              ("the book's example.", "how does the light spread? (Equally in all directions.)",
               "intensity first."),
              [T(f"A bulb gives out {b['P']} W of visible light, equally in all directions."),
               T(f"Find $E_0$ and $B_0$ of the light {b['r']} m away.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("first spread the power over a sphere, then use the intensity formula as before.",
               "would the fields be bigger or smaller closer in? (Bigger.)", "sphere, then fields."),
              [EQ(f"I = \\frac{{P}}{{4\\pi r^2}} = \\frac{{{b['P']}}}{{4\\pi({b['r']}^2)}} = {b['I']}\\;"
                  f"\\mathrm{{W/m^2}}", answer=True),
               EQ(f"E_0 = \\sqrt{{\\frac{{2I}}{{c\\varepsilon_0}}}} = \\sqrt{{\\frac{{2({b['I']})}}{{({b['c']})({b['eps']})}}}} = {b['E0']}\\;\\mathrm{{V/m}}",
                  answer=True),
               EQ(f"B_0 = \\frac{{E_0}}{{c}} = \\frac{{{b['E0']}}}{{{b['c']}}} = {b['B0']}\\;\\mathrm{{T}}", answer=True)]),

        slide("y01", "example", "Your turn: radio range", 2,
              ("the book's example, as an exercise.", "if the satellite needs the same intensity, what must stay "
               "the same? (P over r squared.)", "inverse square, backwards."),
              [T(f"A {r['P1']} kW transmitter just reaches a receiver {r['r1']} km away."),
               T(f"Its power is raised to {r['P2']} kW. How far away can the receiver now be, for the same "
                 "intensity?")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("more power reaches only a little farther.", "how much power to double the range? (Four times.)",
               "square root of the power ratio."),
              [EQ(f"r_2 = r_1\\sqrt{{\\frac{{P_2}}{{P_1}}}} = ({r['r1']})\\sqrt{{\\frac{{{r['P2']}}}{{{r['P1']}}}}} = "
                  f"{r['r2']}\\;\\mathrm{{km}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the push of light.", "intensity grows with which power of E? (The square.)",
               "field squared, spread over a sphere."),
              [T("$u = \\varepsilon_0E^2 = B^2/\\mu_0$."),
               T("$I = \\tfrac{1}{2}c\\varepsilon_0E_0^2$; from a point source $I = P/(4\\pi r^2)$.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the examples and exercise are the book's.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Express the time-averaged energy density of electromagnetic waves in terms of their electric and "
                   "magnetic field amplitudes.",
                   "Calculate the Poynting vector and the energy intensity of electromagnetic waves."],
                  slides,
                  [claim("density", "The energy density of an electromagnetic wave is u = epsilon_0 E^2 = B^2/mu_0, "
                                    "shared equally by the two fields."),
                   claim("flow", "The Poynting vector S = E x B/mu_0 gives the energy flux; its average, the "
                                 "intensity, is I = c epsilon_0 E0^2/2 = c B0^2/(2 mu_0)."),
                   claim("spread", "Power spread evenly over a sphere gives I = P/(4 pi r^2).")],
                  [])
