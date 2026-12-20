"""1.04 Unit Conversion (OpenStax 1.3). Our own words. Book values come from assets/up1/data/ch01.json; every
number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, lesson, sci, sf, slide

ID = "1.04"
TITLE = "Unit Conversion"


def drive() -> dict:
    """The book's Example 1.4.1: 10 mi in 20 min, as an average speed in m/s (1 mi = 1609 m)."""
    dt = data(1)
    mi, mins, m_per_mi = dt["drive"]["miles"], dt["drive"]["minutes"], dt["mile_m"]
    v1 = mi / mins
    v = v1 * m_per_mi / 60
    assert abs(v - mi * m_per_mi / (mins * 60)) < 1e-9
    return {"mi": mi, "min": mins, "mpm": m_per_mi, "v1": f"{v1:.2f}", "v": sf(v, 2), "v3": sf(v, 3)}


def iron() -> dict:
    """The book's Example 1.4.2: 7.86 g/cm^3 in kg/m^3."""
    rho = data(1)["iron_g_cm3"]
    out = rho * 1e-3 / (1e-2) ** 3
    assert abs(out - rho * 1000) < 1e-9
    return {"rho": f"{rho:.2f}", "out": sci(out, 3)}


def light() -> dict:
    """Your turn, the book's Exercise 1.4.1: about 9 Pm in a year of about 3e7 s."""
    ly = data(1)["light_year"]
    pm = ly["distance_m"] / 1e15
    c = ly["distance_m"] / ly["year_s"]
    return {"pm": f"{pm:.0f}", "d": sci(ly["distance_m"], 1), "t": sci(ly["year_s"], 1), "c": sci(c, 1)}


def kmh() -> dict:
    """Your turn, part 2 (own): 90.0 km/h in m/s."""
    v = 90.0
    out = v * 1000 / 3600
    return {"v": f"{v:.1f}", "out": sf(out, 3)}


def spec() -> dict:
    dr, fe, li, km = drive(), iron(), light(), kmh()
    lb = data(1)["pound_N"]
    d80 = 80
    slides = [
        slide("s01", "intro", TITLE, 2, ("a road sign says 60 mi/h; your speedometer reads km/h.",
              "how do you compare them? (Convert.)", "same amount, different units."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one skill today, used in every chapter after.", "have you ever converted money? (Same idea.)",
               "multiply by 1 in a clever form."),
              [T("Use conversion factors to write a quantity in different units.")]),

        slide("k01", "concepts", "A conversion factor equals 1", 4,
              ("1 km and 1000 m are the same length, so their ratio is exactly 1.",
               "does multiplying by 1 change a length? (No, only how it is written.)", "ratio of equal amounts."),
              [T("A conversion factor is a ratio of two equal amounts.", "c_factor"),
               EQ("\\frac{1\\;\\mathrm{km}}{1000\\;\\mathrm{m}} = 1"),
               T("Multiplying by it changes the units, not the amount.", "c_factor")]),
        slide("k02", "concepts", "Let the units cancel", 4,
              ("write the unit you want to get rid of on the bottom.",
               f"{d80} m: which way up do we write the factor to get km? (km on top.)", "units cancel like numbers."),
              [EQ(f"{d80}\\;\\mathrm{{m}} \\times \\frac{{1\\;\\mathrm{{km}}}}{{1000\\;\\mathrm{{m}}}} = "
                  f"{d80 / 1000:.3f}\\;\\mathrm{{km}}"),
               T("Units cancel just like numbers in a fraction.", "c_factor"),
               T("Chain several factors when you need more than one step.", "c_factor")]),
        slide("k03", "concepts", "Squares and cubes", 3,
              ("for areas and volumes the factor must be squared or cubed too.",
               "how many cm³ are in 1 m³? ($10^{6}$.)", "cube the factor for volume."),
              [T("For an area, square the length factor; for a volume, cube it.", "c_power"),
               EQ("1\\;\\mathrm{m^3} = (100\\;\\mathrm{cm})^3 = 10^{6}\\;\\mathrm{cm^3}"),
               T("Forgetting this is the most common mistake.", "c_power")]),
        slide("k04", "concepts", "Why it matters", 2,
              ("in 1999 a Mars probe was lost: one team used pound units, the other newton units.",
               f"one pound of force is {lb} N: is that a small error? (No: a factor of over 4.)",
               "always carry units."),
              [T("A spacecraft was lost because one team used pounds and another newtons.", "c_mars"),
               T(f"1 lb of force = {lb} N, so the thruster data were off by that factor.", "c_mars"),
               T("Write the units at every step.")]),

        slide("e1a", "example", "Example 1: average speed", 1,
              ("the book's Example 1.4.1.", "guess: walking, cycling or driving speed? (Driving.)",
               "speed = distance ÷ time, then convert."),
              [T(f"A drive of {dr['mi']} mi takes {dr['min']} min. Find the average speed in m/s."),
               T(f"Use 1 mi = {dr['mpm']} m and 1 min = 60 s.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"first speed in mi/min: {dr['v1']} mi/min. Then two factors change mi to m and min to s. "
               f"Unrounded: {dr['v3']} m/s.", "why only two significant figures? (10 mi and 20 min.)",
               "one factor per unit."),
              [EQ(f"v = \\frac{{{dr['mi']}\\;\\mathrm{{mi}}}}{{{dr['min']}\\;\\mathrm{{min}}}} \\times "
                  f"\\frac{{{dr['mpm']}\\;\\mathrm{{m}}}}{{1\\;\\mathrm{{mi}}}} \\times "
                  "\\frac{1\\;\\mathrm{min}}{60\\;\\mathrm{s}}"),
               EQ(f"v = {dr['v']}\\;\\mathrm{{m/s}}", answer=True)]),
        slide("e2a", "example", "Example 2: density of iron", 1,
              ("the book's Example 1.4.2.", "bigger or smaller number in kg/m³? (Bigger.)",
               "two units to change: g and cm³."),
              [T(f"Iron has density {fe['rho']} g/cm³. Write it in kg/m³.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the cm factor is cubed because the unit is cm³.", "what did cubing do? (Gave $10^{6}$.)",
               "cube the length factor."),
              [EQ(f"\\rho = {fe['rho']}\\;\\frac{{\\mathrm{{g}}}}{{\\mathrm{{cm^3}}}} \\times "
                  "\\frac{1\\;\\mathrm{kg}}{10^{3}\\;\\mathrm{g}} \\times "
                  "\\left(\\frac{100\\;\\mathrm{cm}}{1\\;\\mathrm{m}}\\right)^3"),
               EQ(f"\\rho = {fe['out']}\\;\\mathrm{{kg/m^3}}", answer=True)]),

        slide("y01", "example", "Your turn: two conversions", 3,
              ("part (a) is the book's Exercise 1.4.1; part (b) is everyday.", "what does P stand for? "
               "(Peta, $10^{15}$.)", "factor, cancel, compute."),
              [T(f"(a) Light travels about {li['pm']} Pm in a year, about ${li['t']}$ s. Find its speed in m/s."),
               T(f"(b) Write {km['v']} km/h in m/s.")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("(a) is the speed of light, to one figure.", "handy rule for (b)? (Divide km/h by 3.6.)",
               "units first, numbers after."),
              [T(f"(a) {li['pm']} Pm $= {li['d']}$ m."),
               EQ(f"c = \\frac{{{li['d']}\\;\\mathrm{{m}}}}{{{li['t']}\\;\\mathrm{{s}}}} = {li['c']}\\;\\mathrm{{m/s}}",
                  answer=True),
               EQ(f"v = \\frac{{{km['v']} \\times 1000\\;\\mathrm{{m}}}}{{3600\\;\\mathrm{{s}}}} = "
                  f"{km['out']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 1.5: checking equations with dimensions.", "what does a conversion factor equal? (1.)",
               "multiply by 1, cancel units."),
              [T("A conversion factor is a ratio equal to 1."),
               T("Put the unwanted unit on the bottom so it cancels."),
               T("Square or cube the factor for areas and volumes."),
               T("Carry units at every step.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); Examples 1-2 are the book's Examples 1.4.1 "
               "and 1.4.2.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE, ["Use conversion factors to express the value of a quantity in different units."],
                  slides,
                  [claim("c_factor", "A conversion factor is a ratio expressing how many of one unit equal another; "
                                     "multiplying by it changes units, not the quantity."),
                   claim("c_power", "Area and volume conversions use the square or cube of the length factor."),
                   claim("c_mars", "The Mars Climate Orbiter was lost because pound-seconds were used where "
                                   "newton-seconds were expected.")],
                  [])
