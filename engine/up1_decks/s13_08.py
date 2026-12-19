"""13.08 Einstein's Theory of Gravity (OpenStax 13.7). Our own words and drawings. Constants come from the book
(assets/up1/data/ch13.json); every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "13.08"
TITLE = "Einstein's Theory of Gravity"


def r_s(mass: float) -> float:
    d = data(13)
    return 2 * d["G"] * mass / d["c"] ** 2


def sun_earth() -> dict:
    """The book's Example 13.8.1: Schwarzschild radii of the Sun and Earth, and the density Earth would need."""
    d = data(13)
    ms, me = d["sun"]["mass_kg"], d["earth"]["mass_kg_13_8"]
    rs_s, rs_e = r_s(ms), r_s(me)
    assert abs(math.sqrt(2 * d["G"] * ms / rs_s) - d["c"]) < 1e-3  # escape speed at R_S is c
    rho = me / (4 / 3 * math.pi * rs_e ** 3)
    nuc = d["nucleus_density_kg_m3"]
    return {"Ms": sci(ms, 3), "Me": sci(me, 3), "c": sci(d["c"], 2), "rsS": sci(rs_s, 3),
            "rsS_km": sf(rs_s / 1000, 3), "rsE": sci(rs_e, 3), "rsE_cm": sf(100 * rs_e, 3), "rho": sci(rho, 3),
            "nuc": sci(nuc, 2), "times": sci(rho / nuc, 1)}


def galactic() -> dict:
    """Your turn: the Schwarzschild radius of the black hole at the centre of the Milky Way (about 4 million Sun
    masses), compared with Earth's distance from the Sun."""
    d = data(13)
    n = d["milky_way_black_hole_solar_masses"]
    rs = r_s(n * d["sun"]["mass_kg"])
    return {"n": sci(n, 2), "rs": sci(rs, 2), "au": sf(rs / d["au_m"], 2)}


def spec() -> dict:
    s, y = sun_earth(), galactic()
    slides = [
        slide("s01", "intro", TITLE, 2, ("Newton’s law works superbly, but Einstein found a deeper picture.",
              "can gravity bend light? (Yes: we will see how.)", "gravity as curved space and time."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("no heavy maths today: ideas, and one formula for black holes.",
               "what is a black hole? (Let students guess.)",
               "equivalence, curved space-time, black holes."),
              [T("State the principle of equivalence."), T("Describe gravity as curved space-time."),
               T("Find the size of a black hole.")]),

        slide("k01", "concepts", "The principle of equivalence", 4,
              ("in a closed room you cannot tell whether you are on Earth or in a rocket speeding up at g.",
               "what would a dropped ball do in the rocket? (Fall to the floor just as on Earth.)",
               "gravity and acceleration feel the same."),
              [T("No experiment inside a closed room can tell gravity from acceleration.", "c_equiv"),
               T("A rocket speeding up at $g$ feels just like a room at rest on Earth.", "c_equiv")],
              diagram="d_equiv"),
        slide("k02", "concepts", "Gravity as curved space-time", 4,
              ("mass bends space and time around it; bodies follow the straightest paths through it.",
               "if a stretched sheet sags under a heavy ball, what does a rolling marble do? (It curves "
               "toward the ball.)", "mass tells space how to bend; space tells mass how to move."),
              [T("Mass curves space and time around it.", "c_curve"),
               T("Moving bodies, and light, follow the curves: that is what we feel as gravity.", "c_curve"),
               T("For weak gravity this gives Newton’s law almost exactly.", "c_newton")]),
        slide("k03", "concepts", "Black holes", 4,
              ("if a mass is squeezed small enough, its escape speed reaches the speed of light.",
               "can light escape from inside R_S? (No.)",
               "squeeze enough mass small enough and nothing escapes."),
              [T("Set the escape speed equal to the speed of light $c$:", "c_rs"),
               EQ("R_S = \\frac{2 G M}{c^2}"),
               T("Inside this Schwarzschild radius, nothing gets out, not even light.", "c_rs")]),
        slide("k04", "concepts", "Evidence for black holes", 3,
              ("we see black holes by what they do to things nearby.",
               "how can we see something that gives off no light? (By its pull on its neighbours.)",
               "fast stars round an unseen mass."),
              [T("Stars near the centre of our galaxy orbit an unseen mass very fast.", "c_center"),
               T(f"Their orbits show about ${y['n']}$ Sun masses packed into a tiny region.", "c_center"),
               T("Gas falling in heats up and glows before it crosses $R_S$.", "c_disk")]),
        slide("k05", "concepts", "Dark matter", 2,
              ("stars far out in galaxies move too fast for the mass we can see.",
               "what could hold them in? (Unseen mass: dark matter.)",
               "more mass than we can see."),
              [T("Stars at the edges of galaxies orbit faster than visible mass explains.", "c_dark"),
               T("Unseen “dark matter” is thought to supply the extra pull.", "c_dark")]),

        slide("e1a", "example", "Example 1: if the Sun were a black hole", 4,
              ("the book’s Example 13.8.1, first part.", "a black hole of the Sun’s mass: as big as a city, "
               f"a country, or a planet? (A city: radius about {s['rsS_km']} km.)", "R_S = 2GM/c²."),
              [T(f"$M_S = {s['Ms']}$ kg, $M_E = {s['Me']}$ kg, $c = {s['c']}$ m/s."),
               EQ(f"R_S(\\text{{Sun}}) = \\frac{{2 G M_S}}{{c^2}} = {s['rsS']}\\;\\mathrm{{m}}", answer=True),
               EQ(f"R_S(\\text{{Earth}}) = {s['rsE']}\\;\\mathrm{{m}}", answer=True),
               T(f"About {s['rsS_km']} km for the Sun and {s['rsE_cm']} cm for Earth.")]),
        slide("e1b", "example", "Example 1: how dense?", 4,
              ("the book’s Example 13.8.1, second part. Squash all of Earth into that tiny ball.",
               "is anything we know that dense? (No: not even atomic nuclei.)",
               "density = mass ÷ volume of the tiny sphere."),
              [EQ(f"\\rho = \\frac{{M_E}}{{\\tfrac{{4}}{{3}}\\pi R_S^3}} = {s['rho']}\\;\\mathrm{{kg/m^3}}",
                  answer=True),
               T(f"A nucleus is about ${s['nuc']}$ kg/m³: Earth would need about ${s['times']}$ times that.")]),

        slide("y01", "example", "Your turn: our galaxy’s black hole", 3,
              ("same formula, much bigger mass.", "bigger or smaller than Earth’s orbit? (Guess first.)",
               "R_S grows in step with the mass."),
              [T(f"The black hole at the Milky Way’s centre has about ${y['n']}$ Sun masses."),
               T("Find its Schwarzschild radius and compare it with 1 AU.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("enormous mass, yet it would fit well inside Earth’s orbit round the Sun.",
               "double the mass: what happens to R_S? (It doubles.)",
               "huge mass, still a small size."),
              [EQ(f"R_S = \\frac{{2 G M}}{{c^2}} = {y['rs']}\\;\\mathrm{{m}}", answer=True),
               T(f"About {y['au']} AU: much smaller than Earth’s orbit.")]),

        slide("z01", "close", "Summary", 2,
              ("this ends chapter 13. Next chapter: fluids.",
               "what does mass do to space-time? (Curves it.)",
               "gravity is curved space-time."),
              [T("Gravity and acceleration feel the same."), T("Mass curves space-time; bodies follow the curves."),
               T("$R_S = 2GM/c^2$: nothing escapes from inside."),
               T("Black holes and dark matter show up by their pull.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); Example 1 is the book’s "
               "Example 13.8.1.", "where can you read more? (The section page listed here.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["State the principle of equivalence.", "Describe gravity as curved space-time.",
                   "Find the Schwarzschild radius of a mass."],
                  slides,
                  [claim("c_equiv", "No local experiment can tell a uniform gravitational field from an equal "
                                    "acceleration."),
                   claim("c_curve", "In general relativity mass curves space-time, and bodies and light follow "
                                    "that curvature."),
                   claim("c_newton", "For weak fields general relativity reduces to Newton's law."),
                   claim("c_rs", "The Schwarzschild radius R_S = 2GM/c^2; nothing escapes from inside it."),
                   claim("c_center", "Stars orbiting the Milky Way's centre reveal about "
                                     f"{data(13)['milky_way_black_hole_solar_masses']:.1e} solar masses in a small "
                                     "region."),
                   claim("c_disk", "Matter falling toward a black hole heats up and radiates."),
                   claim("c_dark", "Galaxy rotation speeds imply unseen dark matter.")],
                  [drawing("d_equiv", "equivalence", "A closed room in a rocket accelerating at g in space and a "
                                                     "room at rest on Earth: a dropped ball falls the same way in "
                                                     "both.")])
