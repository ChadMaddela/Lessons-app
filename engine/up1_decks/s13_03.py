"""13.03 Gravitation Near Earth's Surface (OpenStax 13.2). Our own words and drawings. Constants come from the book
(assets/up1/data/ch13.json); every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "13.03"
TITLE = "Gravitation Near Earth's Surface"


def earth_mass() -> dict:
    """The book's Example 13.3.1 (first part): Earth's mass from g and Earth's radius."""
    d = data(13)
    g, r = d["g"], d["earth"]["radius_m"]
    m = g * r ** 2 / d["G"]
    assert abs(d["G"] * m / r ** 2 - g) < 1e-9
    return {"g": f"{g:.2f}", "R": sci(r, 3), "G": sci(d["G"], 3), "M": sci(m, 3), "R2": sci(r ** 2, 3)}


def iss() -> dict:
    """The book's Example 13.3.2: g at the space station, 400 km up."""
    d = data(13)
    m, re, h = d["earth"]["mass_kg"], d["earth"]["radius_m"], d["iss_altitude_m"]
    r = re + h
    g_h = d["G"] * m / r ** 2
    return {"M": sci(m, 3), "h_km": f"{h / 1000:.0f}", "r": sci(r, 3), "g": sf(g_h, 3),
            "pct": sf(100 * g_h / d["g"], 2)}


def spin() -> dict:
    """Apparent weight at the equator: the spin takes away R_E omega^2 from g."""
    d = data(13)
    w = 2 * math.pi / d["earth"]["day_s"]
    cut = d["earth"]["radius_m"] * w ** 2
    return {"w": sci(w, 3), "cut": sf(cut, 3), "pct": sf(100 * cut / d["g"], 2)}


def zero_weight() -> dict:
    """The book's Example 13.3.3: how fast would Earth have to spin for zero apparent weight at the equator?"""
    d = data(13)
    g, r = d["g"], d["earth"]["radius_m"]
    v = math.sqrt(g * r)
    t = 2 * math.pi * r / v
    assert abs(v ** 2 / r - g) < 1e-9  # all of g is used to turn the body round the circle
    return {"g": f"{g:.2f}", "R": sci(r, 3), "v": sci(v, 3), "T": sci(t, 3), "min": f"{t / 60:.0f}"}


def moon_g() -> dict:
    """Your turn: g on the Moon from its mass and radius."""
    d = data(13)
    m, r = d["moon"]["mass_kg"], d["moon"]["radius_m"]
    g = d["G"] * m / r ** 2
    return {"M": sci(m, 3), "R": sci(r, 2), "g": sf(g, 2), "times": f"{d['g'] / g:.0f}"}


def spec() -> dict:
    e, s, w, z, m = earth_mass(), iss(), spin(), zero_weight(), moon_g()
    slides = [
        slide("s01", "intro", TITLE, 2, ("last time: Newton’s law for any two masses. Today: you and the Earth.",
              "what is your weight, in newtons? (Your mass times 9.8.)", "where the number 9.80 comes from."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("g is not a law of nature; it comes from Earth’s mass and size.",
               "is g the same everywhere on Earth? (Almost, not quite.)",
               "g from G, then g at other heights and places."),
              [T("Connect $g$ to $G$ and Earth’s mass."), T("Find $g$ above the surface."),
               T("Explain why you weigh a bit less at the equator.")]),

        slide("k01", "concepts", "Weight is gravity from Earth", 4,
              ("set mg equal to Newton’s force with Earth; the small mass m cancels.",
               "does g depend on your own mass? (No: m cancels.)",
               "g is Earth’s pull on each kilogram."),
              [T("Your weight is Earth’s gravitational pull on you:", "c_g"),
               EQ("m g = G\\,\\frac{m M_E}{r^2}"),
               EQ("g = G\\,\\frac{M_E}{r^2}"),
               T("$r$ is measured from Earth’s centre.", level=1)], diagram="d_alt"),
        slide("k02", "concepts", "The gravitational field", 3,
              ("a field gives the pull per kilogram at every point around a mass.",
               "which way does g point at the South Pole? (Toward Earth’s centre, so “up” for us here.)",
               "every point in space has its own g arrow."),
              [T("Around any mass there is a field: at each point, $g$ is the force per kilogram.", "c_field"),
               T("It points toward the centre of the mass.", "c_field"),
               T("Unit: N/kg, the same as m/s².")], diagram="d_field"),
        slide("k03", "concepts", "Earth’s spin and your weight", 4,
              ("at the equator part of gravity is used to carry you round the circle each day.",
               "where would a scale read the most, pole or equator? (The pole.)",
               "spinning makes you a little lighter at the equator."),
              [T("A scale reads your apparent weight. At the equator:", "c_spin"),
               EQ("F_s = m\\,(g - R_E\\,\\omega^2)"),
               T(f"$\\omega = 2\\pi/(1\\ \\text{{day}}) = {w['w']}$ rad/s, so $R_E\\,\\omega^2 = {w['cut']}$ m/s²."),
               T(f"That is only {w['pct']}% of $g$.", level=1)]),
        slide("k04", "concepts", "Inside the Earth", 2,
              ("only the mass closer to the centre than you pulls you overall.",
               "what is g at Earth’s centre? (Zero: you are pulled equally from all sides.)",
               "dig down and g gets smaller, reaching zero at the centre."),
              [T("Below the surface only the mass nearer the centre counts.", "c_inside"),
               T("For a uniform planet, $g$ falls steadily to zero at the centre.", "c_inside"),
               T("Earth is denser in its core, so real values differ.")]),

        slide("e1a", "example", "Example 1: weighing the Earth", 4,
              ("the book’s Example 13.3.1. Once G was known, Earth could be “weighed”.",
               "what do we need to know? (g, Earth’s radius and G.)",
               "turn g = GM/R² round to find M."),
              [T(f"At the surface $g = {e['g']}$ m/s² and $R_E = {e['R']}$ m."),
               T("Find Earth’s mass."),
               EQ(f"M_E = \\frac{{g\\,R_E^2}}{{G}} = \\frac{{({e['g']})({e['R2']})}}{{{e['G']}}}"),
               EQ(f"M_E = {e['M']}\\;\\mathrm{{kg}}", answer=True)]),
        slide("e2a", "example", "Example 2: g at the space station", 3,
              (f"the book’s Example 13.3.2. The station is {s['h_km']} km up.",
               "is the station weightless because g is zero there? (No: g is still large.)",
               "add the height to Earth’s radius before squaring."),
              [T(f"The station orbits {s['h_km']} km above the surface. Earth: ${s['M']}$ kg."),
               T("Find $g$ there.")], diagram="d_alt"),
        slide("e2b", "example", "Example 2: solution", 3,
              ("astronauts float because they and the station fall together, not because gravity is gone.",
               "so why do astronauts float? (Both they and the station are falling.)",
               "most of Earth’s pull is still there in orbit."),
              [EQ(f"r = R_E + h = {s['r']}\\;\\mathrm{{m}}"),
               EQ(f"g = G\\,\\frac{{M_E}}{{r^2}} = {s['g']}\\;\\mathrm{{m/s^2}}", answer=True),
               T(f"About {s['pct']}% of its value on the ground.")]),
        slide("e3a", "example", "Example 3: zero apparent weight", 4,
              ("the book’s Example 13.3.3: how fast must Earth spin for us to float at the equator?",
               "would we fly off if it spun faster still? (Yes.)",
               "all of g goes into turning us round the circle."),
              [T("How fast must Earth spin for us to float at the equator?"),
               T("$v$ = speed of a point on the equator. Weight is zero when $v^2 / R_E = g$:"),
               EQ(f"v = \\sqrt{{g R_E}} = {z['v']}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"T = \\frac{{2\\pi R_E}}{{v}} = {z['T']}\\;\\mathrm{{s}}", answer=True),
               T(f"A day of about {z['min']} minutes instead of 24 hours.")]),

        slide("y01", "example", "Your turn: g on the Moon", 3,
              ("same formula, different planet.", "would you be heavier or lighter there? (Lighter.)",
               "g = GM/R² with the Moon’s numbers."),
              [T(f"The Moon’s mass is ${m['M']}$ kg and its radius ${m['R']}$ m."),
               T("Find $g$ at its surface.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("this is why astronauts bounce when they walk on the Moon.",
               "would your mass change on the Moon? (No: only your weight.)",
               "smaller mass, smaller pull."),
              [EQ(f"g_M = G\\,\\frac{{M_M}}{{R_M^2}} = {m['g']}\\;\\mathrm{{m/s^2}}", answer=True),
               T(f"About 1/{m['times']} of Earth’s $g$.")]),

        slide("z01", "close", "Summary", 2,
              ("next, section 13.4: energy for trips far from Earth.",
               "what two numbers fix g on a planet? (Its mass and radius.)",
               "g = GM/r², measured from the centre."),
              [T("$g = G M / r^2$; $r$ from the centre."), T("Higher up, $g$ is smaller."),
               T("The spin lowers apparent weight a little at the equator."),
               T("Inside a planet, $g$ falls toward zero at the centre.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); examples are the book’s "
               "Examples 13.3.1 to 13.3.3.", "where can you read more? (The section page listed here.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Connect g to G and Earth's mass.", "Find g above Earth's surface.",
                   "Explain how Earth's spin changes apparent weight."],
                  slides,
                  [claim("c_g", "Weight mg equals the gravitational force G m M_E / r^2, so g = G M_E / r^2."),
                   claim("c_field", "The gravitational field g points toward the centre of the mass."),
                   claim("c_spin", "At the equator the apparent weight is m(g - R_E omega^2)."),
                   claim("c_inside", "Inside a uniform sphere only the mass within radius r attracts; g falls "
                                     "linearly to zero at the centre.")],
                  [drawing("d_alt", "earth_altitude", "Earth of radius R_E and an object a height h above the "
                                                      "surface; g points to Earth's centre, r = R_E + h."),
                   drawing("d_field", "field_lines", "The gravitational field around a mass M: arrows point "
                                                     "toward its centre.")])
