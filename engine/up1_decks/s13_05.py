"""13.05 Satellite Orbits and Energy (OpenStax 13.4). Our own words and drawings. Constants come from the book
(assets/up1/data/ch13.json); every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "13.05"
TITLE = "Satellite Orbits and Energy"


def iss() -> dict:
    """The book's Example 13.5.1: speed and period of the station, 400 km up."""
    d = data(13)
    gm, re, h = d["G"] * d["earth"]["mass_kg"], d["earth"]["radius_m"], d["iss_altitude_m"]
    r = re + h
    v = math.sqrt(gm / r)
    t = 2 * math.pi * r / v
    assert abs(t - 2 * math.pi * math.sqrt(r ** 3 / gm)) < 1e-6
    return {"h_km": f"{h / 1000:.0f}", "r": sci(r, 3), "v": sci(v, 3), "T": sci(t, 3), "min": f"{t / 60:.0f}"}


def earth_from_moon() -> dict:
    """The book's Example 13.5.2: Earth's mass from the Moon's orbit."""
    d = data(13)
    r, days = d["moon"]["orbit_m"], d["moon"]["period_days"]
    t = days * 86400
    m = 4 * math.pi ** 2 * r ** 3 / (d["G"] * t ** 2)
    return {"r": sci(r, 3), "days": f"{days:.1f}", "T": sci(t, 3), "M": sci(m, 3)}


def to_orbit() -> dict:
    """The book's Example 13.5.4: the energy to put a 9000 kg craft into the station's orbit (Earth's spin
    ignored)."""
    d = data(13)
    gm, re, m = d["G"] * d["earth"]["mass_kg"], d["earth"]["radius_m"], 9000.0
    r = re + d["iss_altitude_m"]
    e_orb = -gm * m / (2 * r)
    e_surf = -gm * m / re
    de = e_orb - e_surf
    k_orb = gm * m / (2 * r)
    du = gm * m * (1 / re - 1 / r)
    assert abs(de - (du + k_orb)) < 1e-3 * de  # lift it (dU) and give it orbital speed (K)
    return {"m": f"{m:.0f}", "h_km": f"{d['iss_altitude_m'] / 1000:.0f}", "r": sci(r, 3), "Eo": sci(e_orb, 3), "Es": sci(e_surf, 3), "dE": sci(de, 3), "dU": sci(du, 3),
            "K": sci(k_orb, 3), "share": f"{100 * du / de:.0f}"}


def geo() -> dict:
    """Your turn: the radius of an orbit that takes exactly one day (a geosynchronous orbit)."""
    d = data(13)
    gm, t = d["G"] * d["earth"]["mass_kg"], float(d["earth"]["day_s"])
    r = (gm * t ** 2 / (4 * math.pi ** 2)) ** (1 / 3)
    assert abs(2 * math.pi * math.sqrt(r ** 3 / gm) - t) < 1e-6
    return {"T": f"{t:.0f}", "r": sci(r, 3), "alt": sci(r - d["earth"]["radius_m"], 3),
            "radii": f"{r / d['earth']['radius_m']:.1f}"}


def spec() -> dict:
    i, m, o, g = iss(), earth_from_moon(), to_orbit(), geo()
    root2 = sf(math.sqrt(2), 3)
    slides = [
        slide("s01", "intro", TITLE, 2, ("satellites, the Moon and the planets all follow the same rule.",
              "why doesn’t the Moon fall down? (It does: it keeps missing.)", "orbits from Newton’s laws."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("one force balance gives speed, period and energy.",
               "how long does the space station take to go round once? (We will find out.)",
               "speed, period, energy of an orbit."),
              [T("Explain why a satellite stays in orbit."), T("Find the speed and period of a circular orbit."),
               T("Find the energy of an orbit.")]),

        slide("k01", "concepts", "Falling around the Earth", 3,
              ("throw something sideways fast enough and the ground curves away as fast as it falls.",
               "is a satellite in free fall? (Yes, all the time.)",
               "an orbit is a fall that never reaches the ground."),
              [T("A satellite is always falling toward Earth.", "c_fall"),
               T("It moves sideways so fast that the surface curves away beneath it.", "c_fall"),
               T("Gravity supplies exactly the force needed to turn it round the circle.", "c_fall")],
              diagram="d_orbit"),
        slide("k02", "concepts", "Orbital speed", 4,
              ("set gravity equal to mass times centripetal acceleration; m cancels.",
               "does a heavier satellite need a different speed? (No.)",
               "higher orbits are slower."),
              [T("Gravity provides the centripetal force:", "c_v"),
               EQ("\\frac{G M m}{r^2} = \\frac{m v^2}{r}"),
               EQ("v = \\sqrt{\\frac{G M}{r}}"),
               T("The satellite’s own mass cancels.", level=1)], diagram="d_orbit"),
        slide("k03", "concepts", "Orbital period", 3,
              ("period is one trip round: distance 2πr divided by speed.",
               "higher orbit: longer or shorter period? (Longer.)",
               "farther out, slower and longer."),
              [T("Time for one orbit:", "c_T"), EQ("T = \\frac{2\\pi r}{v} = 2\\pi\\sqrt{\\frac{r^3}{G M}}"),
               T("Swap in the Sun’s mass for planets.")]),
        slide("k04", "concepts", "Energy in orbit", 4,
              ("K is half the size of U, so the total is negative: the satellite is bound.",
               "is E positive or negative in orbit? (Negative.)",
               "in orbit, E = −K."),
              [T("For a circular orbit:", "c_E"),
               EQ("K = \\frac{G M m}{2 r}, \\quad U = -\\frac{G M m}{r}"),
               EQ("E = K + U = -\\frac{G M m}{2 r}"),
               T(f"Escape speed is $\\sqrt{{2}} \\approx {root2}$ times the orbital speed.", "c_root2")]),

        slide("e1a", "example", "Example 1: the space station", 4,
              (f"the book’s Example 13.5.1. The station is {i['h_km']} km up.",
               "faster or slower than a bullet? (Much faster.)",
               "add the height to Earth’s radius first."),
              [T(f"Orbit radius $r = R_E + h = {i['r']}$ m."),
               EQ(f"v = \\sqrt{{\\frac{{G M_E}}{{r}}}} = {i['v']}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"T = \\frac{{2\\pi r}}{{v}} = {i['T']}\\;\\mathrm{{s}}", answer=True),
               T(f"About {i['min']} minutes per trip round the Earth.")]),
        slide("e2a", "example", "Example 2: weighing Earth with the Moon", 4,
              ("the book’s Example 13.5.2. A second way to find Earth’s mass, from the sky.",
               "does it agree with the value from g? (Very nearly.)",
               "turn the period formula round to find M."),
              [T(f"The Moon goes round in {m['days']} days ($T = {m['T']}$ s) at $r = {m['r']}$ m."),
               EQ("M_E = \\frac{4\\pi^2 r^3}{G T^2}"),
               EQ(f"M_E = {m['M']}\\;\\mathrm{{kg}}", answer=True)]),
        slide("e3a", "example", "Example 3: energy to reach orbit", 1,
              ("the book’s Example 13.5.4.", "guess first: is most of the energy for height or for speed?",
               "start energy on the ground, end energy in orbit."),
              [T(f"A {o['m']} kg craft goes from the ground into an orbit {o['h_km']} km up "
                 f"($r = {o['r']}$ m)."),
               T("How much energy does this take? Ignore Earth’s spin.")]),
        slide("e3b", "example", "Example 3: solution", 3,
              ("Earth’s spin is ignored.", "which costs more: going up, or going fast? (Going fast.)",
               "E in orbit minus E on the ground."),
              [EQ(f"E_{{orbit}} = -\\frac{{G M_E m}}{{2 r}} = {o['Eo']}\\;\\mathrm{{J}}"),
               EQ(f"E_{{ground}} = -\\frac{{G M_E m}}{{R_E}} = {o['Es']}\\;\\mathrm{{J}}"),
               EQ(f"\\Delta E = {o['dE']}\\;\\mathrm{{J}}", answer=True),
               T(f"Lifting it is only about {o['share']}% of this; the rest is speed.")]),

        slide("y01", "example", "Your turn: a one-day orbit", 3,
              ("a satellite that goes round once a day stays over the same spot: TV and weather satellites.",
               "higher or lower than the space station? (Much higher.)",
               "solve the period formula for r."),
              [T(f"Find the radius of an orbit with $T = {g['T']}$ s (one day)."), T("How high is it above the "
                                                                                     "ground?")]),
        slide("y02", "example", "Your turn: answer", 3,
              ("cube root at the end: check the calculator order.",
               f"how many Earth radii is that? (About {g['radii']}.)",
               "one-day orbits are far out."),
              [EQ(f"r = \\left(\\frac{{G M_E T^2}}{{4\\pi^2}}\\right)^{{1/3}} = {g['r']}\\;\\mathrm{{m}}",
                  answer=True),
               T(f"Height above the ground: ${g['alt']}$ m, about {g['radii']} Earth radii from the centre.")]),

        slide("z01", "close", "Summary", 2,
              ("next, section 13.6: orbits that are not circles.",
               "what happens to speed in a higher orbit? (It drops.)",
               "gravity turns the satellite round the circle."),
              [T("$v = \\sqrt{GM/r}$; $T = 2\\pi\\sqrt{r^3/GM}$."), T("$E = -GMm/(2r)$: negative, so bound."),
               T("Higher orbit: slower and longer."), T("Satellites are always falling.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); examples are the book’s "
               "Examples 13.5.1, 13.5.2 and 13.5.4.", "where can you read more? (The section page listed here.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain why a satellite stays in orbit.", "Find the speed and period of a circular orbit.",
                   "Find the energy of an orbit."],
                  slides,
                  [claim("c_fall", "A satellite in orbit is in free fall; gravity provides the centripetal force."),
                   claim("c_v", "v_orbit = sqrt(GM/r), independent of the satellite's mass."),
                   claim("c_T", "T = 2 pi sqrt(r^3 / GM)."),
                   claim("c_E", "In a circular orbit K = GMm/2r, U = -GMm/r and E = -GMm/2r."),
                   claim("c_root2", "Escape speed is sqrt(2) times the circular orbital speed at the same radius.")],
                  [drawing("d_orbit", "circular_orbit", "A satellite m on a circular orbit of radius r about M: "
                                                        "gravity F toward the centre, velocity v along the "
                                                        "circle.")])
