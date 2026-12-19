"""13.06 Kepler's Laws of Planetary Motion (OpenStax 13.5). Our own words and drawings. Constants come from the book
(assets/up1/data/ch13.json); every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "13.06"
TITLE = "Kepler's Laws of Planetary Motion"
YEAR_S = 365 * 86400  # the book's year in Example 13.6.1


def halley() -> dict:
    """The book's Example 13.6.1: Halley's comet, period 75.3 years, nearest approach 0.586 AU. Semi-major axis and
    farthest distance."""
    d = data(13)
    gm, au = d["G"] * d["sun"]["mass_kg_rounded"], d["au_m"]
    t_yr, rp_au = 75.3, 0.586
    t = t_yr * YEAR_S
    a = (gm * t ** 2 / (4 * math.pi ** 2)) ** (1 / 3)
    a_au = a / au
    assert abs(a_au / t_yr ** (2 / 3) - 1) < 0.01  # T^2 = a^3 in years and AU gives the same answer
    ra_au = 2 * a_au - rp_au
    return {"T": f"{t_yr:.1f}", "Ts": sci(t, 3), "rp": f"{rp_au:.3f}", "a": sci(a, 3), "a_au": sf(a_au, 3),
            "ra": sf(ra_au, 3)}


def transfer() -> dict:
    """A transfer orbit from Earth's orbit to Mars's orbit: half an ellipse touching both. How long is the trip?"""
    d = data(13)
    gm, r1, r2 = d["G"] * d["sun"]["mass_kg"], d["sun"]["earth_orbit_m"], d["mars_orbit_m"]
    a = (r1 + r2) / 2
    t_half = math.pi * math.sqrt(a ** 3 / gm)
    return {"r1": sci(r1, 3), "r2": sci(r2, 3), "a": sci(a, 3), "t": sci(t_half, 3),
            "days": f"{t_half / 86400:.0f}"}


def planets() -> dict:
    """Your turn (the book's exercise after Example 13.6.1): periods of Saturn (9.5 AU) and Uranus (19 AU)."""
    sat, ura = 9.5, 19.0
    return {"sat": sf(sat, 2), "ura": sf(ura, 2), "Tsat": sf(sat ** 1.5, 2), "Tura": sf(ura ** 1.5, 2)}


def spec() -> dict:
    h, tr, p = halley(), transfer(), planets()
    slides = [
        slide("s01", "intro", TITLE, 2, ("Kepler found three rules from careful sky measurements, before Newton.",
              "do planets move in circles? (Almost, but not exactly.)", "three rules for every orbit."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("Newton later showed all three rules follow from his law of gravity.",
               "which planet takes longest to go round the Sun? (The farthest.)",
               "shape, speed and period of an orbit."),
              [T("Describe an orbit as an ellipse."), T("Explain why planets speed up near the Sun."),
               T("Find a period from the size of an orbit.")]),

        slide("k01", "concepts", "First law: ellipses", 4,
              ("an ellipse is a stretched circle with two special points, the foci.",
               "where is the Sun: at the centre? (No: at one focus.)",
               "orbits are ellipses with the Sun off-centre."),
              [T("Each planet moves on an ellipse with the Sun at one focus.", "c_k1"),
               T("$a$, the semi-major axis, is half the longest width.", "c_a"),
               T("From the nearest point $r_p$ and the farthest $r_a$:", "c_a"),
               EQ("a = \\frac{r_p + r_a}{2}")], diagram="d_ellipse"),
        slide("k02", "concepts", "Closed and open paths", 3,
              ("bound bodies (E < 0) go round on ellipses; faster ones fly past and never return.",
               "is a circle an ellipse? (Yes: the special case with both foci together.)",
               "bound: ellipse. Free: open curve."),
              [T("A bound body ($E < 0$) moves on an ellipse; a circle is a special case.", "c_conic"),
               T("With $E \\geq 0$ the path is open: a parabola or hyperbola.", "c_conic"),
               T("It passes the Sun once and never comes back.")]),
        slide("k03", "concepts", "Second law: equal areas", 4,
              ("the line from the Sun sweeps equal areas in equal times, because angular momentum is conserved.",
               "is a planet fastest near or far from the Sun? (Near.)",
               "close in: fast. Far out: slow."),
              [T("The line from the Sun to the planet sweeps equal areas in equal times.", "c_k2"),
               T("So the planet moves fastest when it is closest.", "c_k2"),
               T("Reason: angular momentum stays the same:", "c_L"),
               EQ("L = r\\,m\\,v_{\\perp}")],
              diagram="d_areas"),
        slide("k04", "concepts", "Third law: periods", 4,
              ("T² over a³ is the same number for every planet of the Sun.",
               f"an orbit four times as wide: how much longer? ({4 ** 1.5:.0f} times.)",
               "bigger orbit, much longer year."),
              [T("The period depends only on the semi-major axis:", "c_k3"),
               EQ("T^2 = \\frac{4\\pi^2}{G M}\\,a^3"),
               T("For the Sun, in years and AU: $T^2 = a^3$.", "c_au"),
               T(f"1 AU = Earth–Sun distance = ${sci(data(13)['au_m'], 3)}$ m.", "c_au")]),
        slide("k05", "concepts", "Changing orbits", 3,
              ("to go from Earth to Mars, a craft is given just enough speed to ride half an ellipse.",
               "why not aim straight at Mars? (It takes far more fuel.)",
               "one push to start, one push to arrive."),
              [T("A transfer orbit is half an ellipse that touches both circular orbits.", "c_hoh"),
               T("Its semi-major axis:", "c_hoh"),
               EQ("a = \\frac{r_1 + r_2}{2}"),
               T("Two short burns: one to leave, one to arrive.")], diagram="d_hoh"),

        slide("e1a", "example", "Example 1: Halley’s comet", 3,
              ("the book’s Example 13.6.1. 1 AU is Earth’s distance from the Sun.",
               "is its far point much farther than its near point? (Yes, many times farther.)",
               "period gives a; a and the near point give the far point."),
              [T(f"Halley’s comet returns every {h['T']} years."),
               T(f"Its nearest distance to the Sun is {h['rp']} AU."),
               T("Find its semi-major axis and its farthest distance.")]),
        slide("e1b", "example", "Example 1: solution", 4,
              ("the AU shortcut gives the same answer with no powers of ten.",
               "why 2a minus r_p? (The near and far distances add up to the whole width, 2a.)",
               "T gives a; then subtract."),
              [EQ(f"a = \\left(\\frac{{G M_S T^2}}{{4\\pi^2}}\\right)^{{1/3}} = {h['a']}\\;\\mathrm{{m}}",
                  answer=True),
               T(f"That is {h['a_au']} AU. Check: $a = T^{{2/3}}$ in years and AU."),
               EQ(f"r_a = 2a - r_p = {h['ra']}\\;\\mathrm{{AU}}", answer=True)]),
        slide("e2a", "example", "Example 2: a trip to Mars", 4,
              ("the trip is half of the transfer orbit’s period.",
               "why only half? (It leaves at one end and arrives at the other.)",
               "find a, then half of T."),
              [T(f"Earth’s orbit: ${tr['r1']}$ m. Mars’s orbit: ${tr['r2']}$ m."),
               EQ(f"a = \\frac{{r_1 + r_2}}{{2}} = {tr['a']}\\;\\mathrm{{m}}"),
               EQ(f"t = \\frac{{T}}{{2}} = \\pi\\sqrt{{\\frac{{a^3}}{{G M_S}}}} = {tr['t']}\\;\\mathrm{{s}}",
                  answer=True),
               T(f"About {tr['days']} days.")]),

        slide("y01", "example", "Your turn: Saturn and Uranus", 3,
              ("the book’s exercise after Example 13.6.1. Use T² = a³ in years and AU.",
               "which takes longer? (Uranus: it is farther out.)",
               "T = a to the power 3/2."),
              [T(f"Saturn is about {p['sat']} AU from the Sun; Uranus about {p['ura']} AU."),
               T("Find each period in years.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("these match the real values closely.",
               f"Uranus is twice as far as Saturn. Is its year twice as long? (No: {2 ** 1.5:.2f} times.)",
               "a^(3/2) grows faster than a."),
              [EQ(f"T_{{Saturn}} = {p['sat']}^{{3/2}} = {p['Tsat']}\\;\\text{{years}}", answer=True),
               EQ(f"T_{{Uranus}} = {p['ura']}^{{3/2}} = {p['Tura']}\\;\\text{{years}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 13.7: tides.",
               "which law says planets speed up near the Sun? (The second.)",
               "ellipses, equal areas, T² ∝ a³."),
              [T("1: ellipses with the Sun at a focus."), T("2: equal areas in equal times."),
               T("3: $T^2 = 4\\pi^2 a^3 / (GM)$."), T("Transfer orbits: half an ellipse.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); Example 1 and the practice "
               "are the book’s.", "where can you read more? (The section page listed here.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe an orbit as an ellipse.", "Explain why planets move fastest near the Sun.",
                   "Find a period from the size of an orbit."],
                  slides,
                  [claim("c_k1", "Each planet moves on an ellipse with the Sun at one focus."),
                   claim("c_a", "The semi-major axis is half the major axis; a = (r_p + r_a)/2."),
                   claim("c_conic", "Bound orbits are ellipses (circles included); unbound paths are parabolas or "
                                    "hyperbolas."),
                   claim("c_k2", "A planet sweeps equal areas in equal times, moving fastest when closest."),
                   claim("c_L", "Kepler's second law follows from conservation of angular momentum."),
                   claim("c_k3", "T^2 = 4 pi^2 a^3 / (GM)."),
                   claim("c_au", "For orbits round the Sun, T^2 = a^3 with T in years and a in AU."),
                   claim("c_hoh", "A Hohmann transfer is half an ellipse touching both orbits, a = (r1 + r2)/2.")],
                  [drawing("d_ellipse", "ellipse_orbit", "An elliptical orbit with the Sun at one focus: near "
                                                         "distance r_p, far distance r_a, semi-major axis a."),
                   drawing("d_areas", "ellipse_orbit", "Two equal areas swept in equal times: a wide one near "
                                                       "the Sun and a narrow one far away.", areas=True),
                   drawing("d_hoh", "hohmann", "A transfer orbit from Earth's orbit to Mars's orbit: half an "
                                               "ellipse touching both circles.")])
