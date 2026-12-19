"""13.02 Newton's Law of Universal Gravitation (OpenStax 13.1). Our own words and drawings. Constants come from the
book (assets/up1/data/ch13.json); every number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "13.02"
TITLE = "Newton's Law of Universal Gravitation"


def force(m1: float, m2: float, r: float) -> float:
    return data(13)["G"] * m1 * m2 / r ** 2


def basics() -> dict:
    g = data(13)["G"]
    one = force(1.0, 1.0, 1.0)
    assert one == g
    return {"G": sci(g, 3), "one": sci(one, 2)}


def soyuz() -> dict:
    """The book's Example 13.2.1: two 9000 kg spacecraft at rest, 10.0 m apart centre to centre."""
    m, r = 9000.0, 10.0
    f = force(m, m, r)
    a = f / m
    assert abs(a - data(13)["G"] * m / r ** 2) < 1e-20  # the other mass cancels: a = G m / r^2
    return {"m": f"{m:.0f}", "r": sf(r, 3), "F": sci(f, 2), "a": sci(a, 2), "m2": sci(m * m, 2), "G": sci(data(13)["G"], 3)}


def galaxies() -> dict:
    """The book's Example 13.2.2: Milky Way and Andromeda, each 800 billion Sun masses, 2.5 million ly apart."""
    d = data(13)
    m = d["galaxy_solar_masses"] * d["sun"]["mass_kg_rounded"]
    r = d["galaxy_separation_ly"] * d["light_year_m"]
    f = force(m, m, r)
    a = f / m
    assert abs(a / (d["G"] * m / r ** 2) - 1) < 1e-12
    return {"M": sci(m, 2), "r": sci(r, 3), "F": sci(f, 2), "a": sci(a, 2), "ly": sci(d["light_year_m"], 2),
            "Msun": sci(d["sun"]["mass_kg_rounded"], 2), "n": sci(d["galaxy_solar_masses"], 2),
            "sep": sci(d["galaxy_separation_ly"], 2)}


def earth_moon() -> dict:
    """Your turn: the pull between Earth and the Moon, then at twice the distance."""
    d = data(13)
    me, mm, r = d["earth"]["mass_kg"], d["moon"]["mass_kg"], d["moon"]["orbit_m"]
    f = force(me, mm, r)
    f2 = force(me, mm, 2 * r)
    assert abs(f2 / f - 0.25) < 1e-12
    return {"ME": sci(me, 3), "Mm": sci(mm, 3), "r": sci(r, 3), "F": sci(f, 3), "F2": sci(f2, 3)}


def spec() -> dict:
    b, s, g, y = basics(), soyuz(), galaxies(), earth_moon()
    slides = [
        slide("s01", "intro", TITLE, 2, ("the force that holds us on the ground also holds the Moon in orbit.",
              "why does an apple fall but the Moon does not seem to?", "one rule for falling apples and moving "
              "planets."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("one law, two examples, one for you.", "who has heard of Isaac Newton?",
               "find the pull between any two masses."),
              [T("State Newton’s law of gravitation."), T("Work out the pull between two masses."),
               T("See why gravity is tiny for small things and huge for planets.")]),

        slide("k01", "concepts", "Every mass pulls every other mass", 3,
              ("Newton saw that the force pulling an apple down also keeps the Moon in its orbit.",
               "does your pen pull on you? (Yes, but far too weakly to notice.)",
               "gravity is universal: it acts between all masses."),
              [T("Gravity is an attraction between any two masses.", "c_univ"),
               T("The same law explains falling objects on Earth and the motion of the Moon and planets.",
                 "c_univ"),
               T("It always pulls; it never pushes.")]),
        slide("k02", "concepts", "Newton’s law of gravitation", 4,
              ("each mass feels the same size of force, pointing toward the other: Newton’s third law.",
               "if one mass doubles, what happens to F? (It doubles.)",
               "more mass, more pull; more distance, much less pull."),
              [T("The pull between two masses:", "c_law"),
               EQ("F = G\\,\\frac{m_1 m_2}{r^2}"),
               T("$r$ is measured centre to centre.", level=1),
               T("Both feel the same size of force, toward each other.", "c_third")], diagram="d_two"),
        slide("k03", "concepts", "The constant G", 3,
              ("Cavendish measured G with a torsion balance: lead balls and a thin twisting wire.",
               "why is G so hard to measure? (The forces between lab masses are tiny.)",
               "G is a very small number, so gravity between everyday things is weak."),
              [T(f"$G = {b['G']}$ N·m²/kg², the same everywhere.", "c_G"),
               T("Cavendish first measured it with a twisting wire and lead balls.", "c_cav"),
               T(f"Two 1.0 kg masses 1.0 m apart: $F = {b['one']}$ N.")]),
        slide("k04", "concepts", "The inverse-square law", 3,
              ("r is squared, so distance matters a lot.",
               "if r triples, what happens to F? (It becomes one ninth.)",
               "double the distance, one quarter of the pull."),
              [T("Double the distance: the force drops to 1/4.", "c_inv"),
               T("Triple the distance: the force drops to 1/9.", "c_inv"),
               T("A uniform sphere pulls as if all its mass sat at its centre.", "c_sphere")]),

        slide("e1a", "example", "Example 1: two spacecraft", 3,
              ("the book’s Example 13.2.1. Two craft parked side by side in space.",
               "will they pull together quickly? (Guess before we compute.)",
               "find F, then a = F/m."),
              [T(f"Two spacecraft, each {s['m']} kg, rest {s['r']} m apart, centre to centre."),
               T("Find the pull between them and the acceleration of each.")]),
        slide("e1b", "example", "Example 1: solution", 4,
              ("tiny force, tiny acceleration: a small push from a thruster would matter far more.",
               "does a heavier craft accelerate more or less? (Less: a = F/m.)",
               "gravity between small things is very weak."),
              [EQ(f"F = G\\,\\frac{{m^2}}{{r^2}} = \\frac{{({s['G']})({s['m2']})}}{{({s['r']})^2}}"),
               EQ(f"F = {s['F']}\\;\\mathrm{{N}}", answer=True),
               EQ(f"a = \\frac{{F}}{{m}} = {s['a']}\\;\\mathrm{{m/s^2}}", answer=True)]),
        slide("e2a", "example", "Example 2: two galaxies", 3,
              ("the book’s Example 13.2.2: our galaxy and Andromeda.",
               "a light-year is a distance, not a time. How far? (The distance light travels in a year.)",
               "huge masses, huge distances: convert to SI first."),
              [T(f"The Milky Way and Andromeda each hold about ${g['n']}$ Sun masses "
                 f"(Sun: ${g['Msun']}$ kg)."),
               T(f"They are ${g['sep']}$ light-years apart; 1 ly = ${g['ly']}$ m."),
               T("Find the pull between them and the Milky Way’s acceleration.")]),
        slide("e2b", "example", "Example 2: solution", 4,
              ("each mass and the distance are huge, so the force is huge, but the acceleration is tiny.",
               "will they ever meet? (Yes, in billions of years.)",
               "huge force, but divided by a huge mass."),
              [EQ(f"M = {g['M']}\\;\\mathrm{{kg}}, \\quad r = {g['r']}\\;\\mathrm{{m}}"),
               EQ(f"F = G\\,\\frac{{M^2}}{{r^2}} = {g['F']}\\;\\mathrm{{N}}", answer=True),
               EQ(f"a = \\frac{{F}}{{M}} = {g['a']}\\;\\mathrm{{m/s^2}}", answer=True)]),

        slide("y01", "example", "Your turn: Earth and Moon", 3,
              ("give three minutes. Use the book’s values.",
               "which feels the bigger force, Earth or the Moon? (Neither: the forces are equal.)",
               "plug into F = G m₁m₂/r²."),
              [T(f"Earth: ${y['ME']}$ kg. Moon: ${y['Mm']}$ kg."),
               T(f"Centre-to-centre distance: ${y['r']}$ m."),
               T("Find the pull. What would it be at twice the distance?")]),
        slide("y02", "example", "Your turn: answer", 3,
              ("check the exponent: add the exponents on top, subtract twice the one on the bottom.",
               "why one quarter, not one half? (r is squared.)",
               "double the distance, quarter the force."),
              [EQ(f"F = G\\,\\frac{{M_E\\,M_m}}{{r^2}} = {y['F']}\\;\\mathrm{{N}}", answer=True),
               EQ(f"F_{{2r}} = \\frac{{F}}{{4}} = {y['F2']}\\;\\mathrm{{N}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 13.3: gravity near Earth’s surface and where g comes from.",
               "what are the two things that make the pull stronger? (More mass, less distance.)",
               "F = G m₁m₂/r², always attractive."),
              [T("$F = G m_1 m_2 / r^2$, with $r$ centre to centre."),
               T(f"$G = {b['G']}$ N·m²/kg²: tiny."),
               T("Equal and opposite forces on the two masses."),
               T("Double the distance, one quarter of the force.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); examples are the book’s "
               "Examples 13.2.1 and 13.2.2.", "where can you read more? (The section page listed here.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["State Newton's law of gravitation.", "Work out the pull between two masses.",
                   "Explain why gravity is weak between small objects."],
                  slides,
                  [claim("c_univ", "Gravity acts between all masses; one law covers falling objects and orbits."),
                   claim("c_law", "F = G m1 m2 / r^2, with r between the centres of mass."),
                   claim("c_third", "The two forces are equal in size and opposite in direction."),
                   claim("c_G", f"G = {data(13)['G']:.2e} N m^2/kg^2."),
                   claim("c_cav", "Cavendish measured G with a torsion balance."),
                   claim("c_inv", "The force falls as the inverse square of the distance."),
                   claim("c_sphere", "A uniform sphere attracts as if its mass were at its centre.")],
                  [drawing("d_two", "two_masses", "Two masses pull on each other with equal and opposite forces "
                                                  "along the line joining their centres, a distance r apart.")])
