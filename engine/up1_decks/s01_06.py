"""1.06 Estimates and Fermi Calculations (OpenStax 1.5). Our own words. Book values come from
assets/up1/data/ch01.json; every number on a slide is computed below (estimates kept to one significant figure)."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, lesson, p10, sci, slide

ID = "1.06"
TITLE = "Estimates and Fermi Calculations"


def one(v: float) -> float:
    """v rounded to one significant figure, as the book rounds each step of an estimate."""
    return float(f"{v:.0e}")


def oceans() -> dict:
    """The book's Example 1.6.1: Earth a sphere of diameter 1e7 m, oceans cover it, depth between 1 km and 10 km
    (geometric mean), water 1e3 kg/m^3. We keep full precision and round only the shown values; the book rounds each
    step and gets 9e20 kg. Both are of order 1e21 kg."""
    o = data(1)["oceans"]
    d, rho = o["earth_diameter_m"], o["water_density"]
    area = math.pi * d ** 2
    depth = math.sqrt(o["depth_low_m"] * o["depth_high_m"])
    vol = one(area) * one(depth)  # round each step, as the book does, so the slide multiplies out
    mass = rho * vol
    exact = rho * area * depth
    assert p10(mass) == p10(exact) == p10(o["measured_kg"])
    return {"d": p10(d), "lo": p10(o["depth_low_m"]), "hi": p10(o["depth_high_m"]), "rho": p10(rho),
            "A": sci(area, 1), "D": sci(depth, 1), "V": sci(vol, 1), "M": sci(mass, 1), "order": p10(mass),
            "exact": sci(exact, 1), "real": sci(o["measured_kg"], 2)}


def moose() -> dict:
    lo, hi = data(1)["moose_kg"]
    g = math.sqrt(lo * hi)
    return {"lo": p10(lo), "hi": p10(hi), "g": sci(g, 1)}


def atmosphere() -> dict:
    """Your turn, the book's Exercise 1.6.1: atmosphere mass 1e19 kg, density taken as 1 kg/m^3, spread over Earth's
    surface area (pi d^2 with d = 1e7 m)."""
    a, o = data(1)["atmosphere"], data(1)["oceans"]
    vol = a["mass_kg"] / a["density"]
    area = math.pi * o["earth_diameter_m"] ** 2
    h = vol / area
    return {"M": p10(a["mass_kg"]), "rho": a["density"], "V": p10(vol), "A": sci(area, 1), "h": sci(h, 1),
            "km": f"{one(h) / 1000:.0f}"}


def spec() -> dict:
    o, mo, at = oceans(), moose(), atmosphere()
    slides = [
        slide("s01", "intro", TITLE, 2, ("how many litres of water does your city use in a day? Nobody told you, "
              "but you can get close.", "how would you start? (Break it into pieces.)",
              "a good estimate beats a wild guess."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("estimating is a skill engineers use every day.", "when is a rough answer enough? (Planning, checks.)",
               "reason your way to a number."),
              [T("Estimate the values of physical quantities.")]),

        slide("k01", "concepts", "What an estimate is", 3,
              ("an estimate uses what you know plus reasoning; a guess uses nothing.",
               "how tall is your classroom? (About 3 m: think of a door.)", "reason, do not guess."),
              [T("An estimate is a rough value built from experience and physics.", "c_est"),
               T("One significant figure is enough.", "c_est"),
               T("The goal is the right power of ten.", "c_est")]),
        slide("k02", "concepts", "Build big from small", 3,
              ("break a hard quantity into easy pieces you can picture.",
               "how long is a hallway? (Count steps of about 1 m.)", "pieces you know."),
              [T("Get big lengths from small ones you know.", "c_tools"),
               T("Get areas and volumes from lengths with simple shapes: box, sphere.", "c_tools"),
               T("Get masses from volume times density: $M = \\rho V$.", "c_tools")]),
        slide("k03", "concepts", "Densities worth remembering", 2,
              ("three numbers cover most everyday materials.",
               "is a rock denser than water? (Yes, a few times.)", "remember three powers of ten."),
              [T("Air: about 1 kg/m³.", "c_rho"), T("Water: about $10^{3}$ kg/m³.", "c_rho"),
               T("Densest everyday solids: about $10^{4}$ kg/m³.", "c_rho")]),
        slide("k04", "concepts", "If stuck, bound it", 3,
              ("pick a value you know is too low and one too high, then take the geometric mean.",
               f"a moose: more than ${mo['lo']}$ kg, less than ${mo['hi']}$ kg. Estimate? (${mo['g']}$ kg.)",
               "middle on a log scale."),
              [T("Find a lower bound $L$ and an upper bound $U$.", "c_bound"),
               EQ("\\text{estimate} = \\sqrt{L\\,U}"),
               T(f"Moose: $\\sqrt{{{mo['lo']} \\times {mo['hi']}}} \\approx {mo['g']}$ kg.", "c_bound")]),
        slide("k05", "concepts", "Check it makes sense", 2,
              ("compare your answer with something you know.", "would a person of ten tonnes make sense? (No: check again.)",
               "does it look right?"),
              [T("Compare with known values.", "c_check"),
               T("Check units, arithmetic and logic.", "c_check")]),

        slide("e1a", "example", "Example 1: mass of the oceans", 1,
              ("the book's Example 1.6.1.", "what pieces do we need? (Area, depth, density.)",
               "mass = density × area × depth."),
              [T(f"Earth is about ${o['d']}$ m across; treat it as a sphere covered by ocean."),
               T(f"Ocean depth: more than ${o['lo']}$ m, less than ${o['hi']}$ m. Water: ${o['rho']}$ kg/m³."),
               T("Estimate the mass of Earth's oceans.")]),
        slide("e1b", "example", "Example 1: solution", 4,
              (f"surface area of a sphere is $\\pi d^2$ (the same as $4\\pi r^2$); depth is the geometric mean. Rounding "
               f"each step to one figure, as the book does; without rounding you get ${o['exact']}$ kg. Same order.",
               "why is one figure enough? (The inputs are rough.)", "pieces, then multiply."),
              [EQ(f"A = \\pi d^2 \\approx {o['A']}\\;\\mathrm{{m^2}}, \\quad D \\approx {o['D']}\\;\\mathrm{{m}}"),
               EQ(f"V = AD \\approx {o['V']}\\;\\mathrm{{m^3}}"),
               EQ(f"M = \\rho V \\approx {o['M']}\\;\\mathrm{{kg}} \\;\\sim\\; {o['order']}\\;\\mathrm{{kg}}", answer=True),
               T(f"A measured value is ${o['real']}$ kg: same order of magnitude.")]),

        slide("y01", "example", "Your turn: height of the air", 3,
              ("the book's Exercise 1.6.1.", "is the air really the same density all the way up? (No.)",
               "volume ÷ area = height."),
              [T(f"The atmosphere has mass about ${at['M']}$ kg. Take its density as {at['rho']} kg/m³."),
               T(f"Earth's surface area is about ${o['A']}$ m². Estimate the height of the atmosphere."),
               T("Is your answer too low or too high?")]),
        slide("y02", "example", "Your turn: answer", 2,
              (f"about {at['km']} km. Real air thins out with height, so it reaches higher: an underestimate.",
               "where is most of the air? (Near the ground.)", "volume ÷ area."),
              [EQ(f"V = \\frac{{M}}{{\\rho}} = {at['V']}\\;\\mathrm{{m^3}}"),
               EQ(f"h = \\frac{{V}}{{A}} \\approx {at['h']}\\;\\mathrm{{m}}", answer=True),
               T("An underestimate: the air gets thinner with height, so it spreads higher.")]),

        slide("z01", "close", "Summary", 2,
              ("next, section 1.7: significant figures.", "what is the geometric mean of 1 and 100? (10.)",
               "reason to the right power of ten."),
              [T("Estimates use knowledge and reasoning, not guessing."),
               T("Build big from small; $M = \\rho V$."),
               T("Bound it: $\\sqrt{LU}$."), T("One significant figure; then sanity-check.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); Example 1 is the book's Example 1.6.1.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE, ["Estimate the values of physical quantities."], slides,
                  [claim("c_est", "Estimation uses experience and sound physical reasoning to get a rough value; "
                                  "one significant figure is fine."),
                   claim("c_tools", "Strategies: get big lengths from smaller ones, areas and volumes from lengths, "
                                    "and masses from volumes and densities."),
                   claim("c_rho", "Typical densities: air about 1 kg/m3, water about 10^3 kg/m3, dense solids "
                                  "about 10^4 kg/m3."),
                   claim("c_bound", "When stuck, bound the value and use the geometric mean of the bounds."),
                   claim("c_check", "Check an estimate against known quantities, and check units, arithmetic and "
                                    "logic.")],
                  [])
