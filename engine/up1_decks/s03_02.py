"""3.02 Position, Displacement, and Average Velocity (OpenStax 3.2). Our own words and drawings. Book values come
from assets/up1/data/ch03.json; every number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g, minus as u

ID = "3.02"
TITLE = "Position, Displacement, and Average Velocity"


def jill() -> dict:
    """The book's Example 3.1: positions at t = 0, 9, 18, 33, 58 min, east positive."""
    j = data(3)["jill"]
    t, x = j["t_min"], j["x_km"]
    dx = [b - a for a, b in zip(x, x[1:])]
    total = sum(dx)
    assert abs(total - (x[-1] - x[0])) < 1e-12
    dist = sum(abs(v) for v in dx)
    v_km_min = total / (t[-1] - t[0])
    v_m_s = total * 1000 / ((t[-1] - t[0]) * 60)
    legs = [[a, b, u(f"{g(d)} km"), "blue"] for a, b, d in zip(x, x[1:], dx)]
    return {"dx": dx, "dx_txt": ", ".join(u(g(v)) for v in dx), "dx_sum": " + ".join(f"({g(v)})" for v in dx),
            "total": g(total), "mag": g(abs(total)), "dist": g(dist),
            "dt": ", ".join(g(b - a) for a, b in zip(t[:-2], t[1:-1])) + f" and {g(t[-1] - t[-2])}", "T": g(t[-1] - t[0]),
            "v": sf(v_km_min, 2), "v_ms": sf(v_m_s, 2), "times": t, "x": x, "legs": legs,
            "ticks": [[v, u(g(v))] for v in sorted(set(x))],
            "curve": [["", t, x, "red"]], "pts": [[a, b, ""] for a, b in zip(t, x)],
            "xt": [[v, g(v)] for v in t[1:]], "yt": [[v, u(g(v))] for v in sorted(set(x)) if v != 0]}


def cyclist() -> dict:
    """The book's Exercise 3.1: 3 km west, then 2 km east."""
    legs = data(3)["cyclist_km"]
    total = sum(legs)
    return {"w": g(abs(legs[0])), "e": g(legs[1]), "total": g(total), "dist": g(sum(abs(v) for v in legs)),
            "mag": g(abs(total))}


def spec() -> dict:
    j, y = jill(), cyclist()
    slides = [
        slide("s01", "intro", TITLE, 2, ("to describe motion we first need: where is it, and how far did it move?",
              "if you walk to the store and back, how far have you moved? (Depends what we mean.)",
              "position, change in position, rate."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("three new words today: displacement, distance, average velocity.",
               "which of these can be negative? (Displacement and velocity.)", "words first, then numbers."),
              [T("Define position, displacement and distance traveled."),
               T("Find the total displacement from a list of positions."),
               T("Find the total distance traveled."),
               T("Calculate the average velocity.")]),

        slide("k01", "concepts", "Position", 3,
              ("position needs a reference point (the origin) and a positive direction.",
               "where is 0 in this room? (We choose it.)", "a number on a line you chose."),
              [T("Position $x$: where an object is, measured from a chosen origin.", "c_pos"),
               T("Pick a positive direction; the other way is negative.", "c_pos"),
               T("The choice is yours, but keep it for the whole problem.", "c_pos")], diagram="d_line"),
        slide("k02", "concepts", "Displacement", 4,
              ("displacement is final position minus starting position: it has a sign.",
               "you go 5 m east then 5 m west: displacement? (Zero.)", "end minus start."),
              [EQ("\\Delta x = x_f - x_0"),
               T("Displacement can be positive or negative: its sign is its direction.", "c_disp"),
               T("Total displacement is the sum of all the displacements.", "c_disp"),
               EQ("\\Delta x_{\\mathrm{total}} = \\sum \\Delta x_i")]),
        slide("k03", "concepts", "Distance traveled", 3,
              ("distance adds up the length of every leg, ignoring direction.",
               "can distance be smaller than the displacement's size? (No.)", "odometer reading."),
              [T("Distance traveled: add the sizes of every leg.", "c_dist"),
               EQ("d = \\sum |\\Delta x_i|"),
               T("Distance is a scalar and never negative.", "c_dist"),
               T("It is at least as large as the size of the displacement.", "c_dist")]),
        slide("k04", "concepts", "Average velocity", 3,
              ("average velocity = displacement ÷ time; it carries the sign of the displacement.",
               "a round trip in 1 hour: average velocity? (Zero.)", "net change ÷ time."),
              [EQ("\\bar{v} = \\frac{\\Delta x}{\\Delta t} = \\frac{x_2 - x_1}{t_2 - t_1}"),
               T("Unit: m/s. It can be negative.", "c_vavg"),
               T("It says nothing about what happened between the two times.", "c_vavg")]),

        slide("e1a", "example", "Example 1: delivering flyers", 2,
              ("the book's Example 3.1; east is positive and home is 0.",
               "what is her last position? (Read it from the arrows.)", "follow the arrows."),
              [T("Jill walks from home, east positive. Her four legs:"),
               T(f"Displacements (km): {j['dx_txt']}.", level=1),
               T(f"The legs take {j['dt']} min ({j['T']} min in all).", level=1),
               T("Find her total displacement, its size, her average velocity and her distance traveled.")],
              diagram="d_jill"),
        slide("e1b", "example", "Example 1: solution", 4,
              (f"in m/s the average velocity is {j['v_ms']} m/s: slow, because she ended close to home.",
               "why is distance bigger than displacement? (She turned back.)", "sum with signs, then without."),
              [EQ(f"\\Delta x_{{\\mathrm{{total}}}} = {j['dx_sum']} = {j['total']}\\;\\mathrm{{km}}", answer=True),
               T(f"Size of displacement: {j['mag']} km (west of home)."),
               EQ(f"\\bar{{v}} = \\frac{{{j['total']}\\;\\mathrm{{km}}}}{{{j['T']}\\;\\mathrm{{min}}}} = {j['v']}"
                  "\\;\\mathrm{km/min}", answer=True),
               T(f"That is about {u(j['v_ms'])} m/s."),
               T(f"Distance traveled: {j['dist']} km.")]),
        slide("e1c", "example", "Example 1: the position graph", 2,
              ("each straight piece is one leg; up means moving east.",
               "where is she furthest east? (At 33 min.)", "a picture of the whole trip."),
              [T("Plot position against time and join the points."),
               T("Rising lines: moving east. Falling lines: moving west."),
               T("Her last point is below zero: she ends west of home.")], diagram="d_jill_graph"),

        slide("y01", "example", "Your turn: a cyclist", 2,
              ("east positive.", "will the distance or the displacement be bigger? (Distance.)", "signs first."),
              [T(f"A cyclist rides {y['w']} km west, then {y['e']} km east."),
               T("Find (a) the displacement, (b) the distance traveled, (c) the size of the displacement.")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("west is negative.", "which answer can never be negative? (Distance and size.)", "with and without signs."),
              [EQ(f"(a)\\;\\Delta x = {y['total']}\\;\\mathrm{{km}}", answer=True),
               EQ(f"(b)\\;\\mathrm{{distance}} = {y['dist']}\\;\\mathrm{{km}}", answer=True),
               EQ(f"(c)\\;|\\Delta x| = {y['mag']}\\;\\mathrm{{km}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 3.3: velocity at one instant.", "what is the average velocity of a round trip? (Zero.)",
               "end minus start, over time."),
              [T("Displacement: end minus start; it has a sign."),
               T("Distance: sum of the sizes of every leg."),
               T("Average velocity: displacement ÷ elapsed time.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); Example 1 is the book's "
               "Example 3.1 and the cyclist is its Exercise 3.1.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define position, displacement, and distance traveled.",
                   "Calculate the total displacement given the position as a function of time.",
                   "Determine the total distance traveled.",
                   "Calculate the average velocity given the displacement and elapsed time."],
                  slides,
                  [claim("c_pos", "Position is measured from a chosen origin along a chosen positive direction."),
                   claim("c_disp", "Displacement is the change in position; total displacement is the sum of the "
                                   "individual displacements and can be negative."),
                   claim("c_dist", "Distance traveled is the sum of the magnitudes of the individual displacements."),
                   claim("c_vavg", "Average velocity is displacement divided by elapsed time.")],
                  [drawing("d_line", "number_line", "A position axis with the origin at 0; east is positive.",
                           ticks=[[-2, "\u22122"], [-1, "\u22121"], [0, "0"], [1, "1"], [2, "2"]],
                           marks=[[0, "origin"]], unit="x (m)"),
                   drawing("d_jill", "number_line", "Jill's four legs, drawn in order from the bottom.",
                           ticks=j["ticks"], legs=j["legs"], marks=[[0, "home"]], unit="x (km)"),
                   drawing("d_jill_graph", "graph", "Jill's position against time.", curves=j["curve"],
                           points=j["pts"], xlabel="$t$ (min)", ylabel="$x$ (km)", xticks=j["xt"], yticks=j["yt"])])
