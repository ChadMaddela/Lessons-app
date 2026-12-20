"""5.05 Mass and Weight (OpenStax 5.4). Our own words and drawings. Book values come from
assets/up1/data/ch05.json; every number on a slide is computed below. Up is positive."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "5.05"
TITLE = "Mass and Weight"
G = data(5)["g"]


def moon() -> dict:
    """The book's text: a 5.0 kg object on Earth (g = 9.8) and on the Moon (g = 1.67 m/s^2)."""
    m, gm = data(5)["moon_mass"], data(5)["moon_g"]
    return {"m": sf(m, 2), "g": g(G), "gm": sf(gm, 3), "we": sf(m * G, 2), "wm": sf(m * gm, 2)}


def stone() -> dict:
    """The book's Example 5.9: a 180 N stone lifted with a = 1.5 m/s^2 up. F - w = ma, m = w/g.
    The book rounds m to 18 kg first and gets 207 N; unrounded gives 208 N; both are 210 N to two figures.
    Exercise: F = 230.0 N, find a."""
    s = data(5)["stone"]
    m = s["w"] / G
    F = s["w"] + m * s["a"]
    a2 = (s["F2"] - s["w"]) / m
    return {"w": g(s["w"]), "a": sf(s["a"], 2), "m": sf(m, 3), "ma": sf(m * s["a"], 3), "F": sf(F, 3),
            "F2s": sf(F, 2), "bm": sf(m, 2), "bF": sf(s["w"] + float(sf(m, 2)) * s["a"], 3), "F2": sf(s["F2"], 4), "net2": g(s["F2"] - s["w"]), "a2": sf(a2, 2), "g": g(G),
            "fbd": [["$\\vec{F}$", 90, 0.9, "blue"], ["$\\vec{w}$", -90, 0.75, "red"]]}


def spec() -> dict:
    mo, st = moon(), stone()
    slides = [
        slide("s01", "intro", TITLE, 2, ("in daily talk mass and weight mean the same; in physics they do not.",
              "would you weigh the same on the Moon? (No, less.)", "mass is stuff, weight is pull."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("weight is a force: w = mg.", "what is the unit of weight? (The newton.)", "w = mg."),
              [T("Tell mass from weight."), T("Explain why falling objects share the same acceleration."),
               T("Find weight from mass, and mass from weight.")]),

        slide("k01", "concepts", "Mass is not weight", 3,
              ("mass is the amount of matter; weight is gravity's pull on it.", "does your mass change on the Moon? "
               "(No.)", "stuff versus pull."),
              [T("Mass: the amount of matter; it is the same everywhere.", "c_mass"),
               T("Weight: the pull of gravity on the object; it is a force.", "c_weight"),
               T("Weight points down, toward the centre of the Earth.", "c_weight")]),
        slide("k02", "concepts", "Weight from the second law", 3,
              ("in free fall the only force is weight, so the acceleration is g.", "a heavy and a light ball dropped "
               "together, no air: which lands first? (Same time.)", "w = mg."),
              [EQ("\\vec{w} = m\\vec{g}, \\quad w = mg"),
               T(f"Near the Earth's surface $g = {g(G)}$ m/s².", "c_weight"),
               T("Without air, all objects fall with the same acceleration.", "c_fall")]),
        slide("k03", "concepts", "Free fall and 'weightless'", 2,
              ("astronauts are not weightless; they are falling with their ship.", "is there gravity on the space "
               "station? (Yes, almost as much as here.)", "falling, not weightless."),
              [T("Free fall: gravity is the only force acting.", "c_fall"),
               T("'Weightless' astronauts are in free fall, not free of gravity.", "c_fall"),
               T("On Earth air resistance always acts, so real falls are never pure free fall.", "c_fall"),
               T("Weight changes with place because $g$ does.", "c_weight")]),

        slide("e1a", "example", "Example 1: Earth and Moon", 2,
              ("the book's numbers from the text.", "which one changes, mass or weight? (Weight.)", "w = mg twice."),
              [T(f"An object has a mass of {mo['m']} kg."),
               T(f"On the Moon, $g = {mo['gm']}$ m/s²."),
               T("Find its weight on the Earth and on the Moon.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("same mass, different g.", "about what fraction of Earth weight? (About one sixth.)", "w = mg."),
              [EQ(f"w_E = ({mo['m']})({mo['g']}) = {mo['we']}\\;\\mathrm{{N}}", answer=True),
               EQ(f"w_M = ({mo['m']})({mo['gm']}) = {mo['wm']}\\;\\mathrm{{N}}", answer=True),
               T(f"The mass is still {mo['m']} kg.")]),

        slide("e2a", "example", "Example 2: lifting a stone", 2,
              ("the book's Example 5.9.", "is the lifting force more or less than the weight? (More: it accelerates "
               "up.)", "net force = ma."),
              [T(f"A farmer lifts a stone that weighs {st['w']} N."),
               T(f"It speeds up upward at {st['a']} m/s²."),
               T("What force does the farmer apply?")], diagram="d_stone"),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"the book rounds m to {st['bm']} kg first and gets {st['bF']} N; both round to {st['F2s']} N.",
               "what force would hold it still? (The weight.)", "find m, then F − w = ma."),
              [EQ(f"m = \\frac{{w}}{{g}} = \\frac{{{st['w']}}}{{{st['g']}}} = {st['m']}\\;\\mathrm{{kg}}"),
               EQ(f"F - w = ma \\;\\Rightarrow\\; F = {st['w']} + {st['ma']}"),
               EQ(f"F = {st['F']}\\;\\mathrm{{N}} \\approx {st['F2s']}\\;\\mathrm{{N}}", answer=True)],
              diagram="d_stone"),

        slide("y01", "example", "Your turn: a harder lift", 2,
              ("the book's exercise after Example 5.9.", "is the stone's mass the same? (Yes.)", "net force = ma."),
              [T(f"The farmer now lifts the same stone with {st['F2']} N."),
               T("Find its acceleration.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("subtract the weight, divide by the mass.", "which way? (Up.)", "a = (F − w)/m."),
              [EQ(f"a = \\frac{{{st['F2']} - {st['w']}}}{{{st['m']}}} = {st['a2']}\\;\\mathrm{{m/s^2}}", answer=True),
               T("Upward.")]),

        slide("z01", "close", "Summary", 2,
              ("next: Newton's third law.", f"what is your weight if your mass is 50 kg? (About {g(50 * G)} N.)", "w = mg."),
              [T("Mass is the amount of matter; weight is a force."), T("$w = mg$, pointing down."),
               T("In free fall every object has acceleration $g$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the Moon values are from the "
               "text, the stone is the book's Example 5.9 and its exercise.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the difference between mass and weight.",
                   "Explain why falling objects on Earth are never truly in free fall.",
                   "Describe the concept of weightlessness."],
                  slides,
                  [claim("c_mass", "Mass is the amount of matter in an object and does not change with location."),
                   claim("c_weight", "Weight is the gravitational force on an object, w = m g, directed down; it "
                                     "changes with g."),
                   claim("c_fall", "With gravity the only force (free fall), all objects have acceleration g; "
                                   "'weightless' astronauts are in free fall.")],
                  [drawing("d_stone", "fbd", "Free-body diagram of the stone: the lift up and the weight down.",
                           forces=st["fbd"], accel=[90, "$\\vec{a}$"])])
