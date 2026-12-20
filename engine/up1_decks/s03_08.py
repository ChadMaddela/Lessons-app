"""3.08 Finding Velocity and Displacement from Acceleration (OpenStax 3.6). Our own words and drawings. Book values
come from assets/up1/data/ch03.json; every number on a slide is computed below."""

from __future__ import annotations

import math
from fractions import Fraction as F

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "3.08"
TITLE = "Finding Velocity and Displacement from Acceleration"


def frac(q: F) -> str:
    """LaTeX for a positive fraction coefficient: 1/8 -> \\frac{1}{8}, 5 -> 5."""
    return str(q.numerator) if q.denominator == 1 else f"\\frac{{{q.numerator}}}{{{q.denominator}}}"


def boat() -> dict:
    """The book's Example 3.17: v0 = 5.0 m/s, a(t) = -(1/4) t m/s^2, x(0) = 0.
    v = v0 - (k/2) t^2, x = v0 t - (k/6) t^3."""
    b = data(3)["boat"]
    v0, k = b["v0"], F(b["k"]).limit_denominator(100)
    kv, kx = k / 2, k / 6
    t_stop = math.sqrt(v0 / float(kv))
    x_stop = v0 * t_stop - float(kx) * t_stop ** 3
    ts = [i * t_stop / 60 for i in range(0, 67)]
    return {"v0": sf(v0, 2), "k": frac(k), "kv": frac(kv), "kx": frac(kx), "tt": sf(t_stop, 2),
            "t2": g(v0 / float(kv)), "x": sf(x_stop, 3),
            "vcurve": [["", ts[:61], [v0 - float(kv) * t * t for t in ts[:61]], "blue"]],
            "xcurve": [["", ts, [v0 * t - float(kx) * t ** 3 for t in ts], "red"]],
            "vpt": [[t_stop, 0, ""]],
            "xpt": [[t_stop, x_stop, "furthest", "ink", "center"]],
            "xt": [[t_stop, sf(t_stop, 2)]], "yv": [[v0, sf(v0, 2)]], "yx": [[x_stop, sf(x_stop, 3)]]}


def turn() -> dict:
    """The book's Exercise 3.8: from rest at x = 0, a(t) = 5 - 10 t m/s^2. v = 5t - 5t^2, x = 5/2 t^2 - 5/3 t^3."""
    a = data(3)["accel_turn"]
    a0, b = F(a["a0"]), F(a["b"])
    v1, v2 = a0, b / 2
    x1, x2 = a0 / 2, b / 6
    t0 = v1 / v2
    return {"a0": g(a["a0"]), "b": g(a["b"]), "v1": frac(v1), "v2": frac(v2), "x1": frac(x1), "x2": frac(x2),
            "t": frac(t0)}


def spec() -> dict:
    b, y = boat(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("so far a was constant. Now a can change with time, and we work backwards "
              "from a to v to x.", "if you know how fast speed changes, can you find the speed? (Yes, if you know "
              "where it started.)", "undo the slope."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("integration undoes differentiation.", "what undoes taking a slope? (Adding up: integrating.)",
               "a → v → x."),
              [T("Find $v(t)$ from $a(t)$ by integrating."),
               T("Find $x(t)$ from $v(t)$ by integrating."),
               T("Get back the constant-acceleration equations.")]),

        slide("k01", "concepts", "Working backwards", 4,
              ("v is the slope of x and a is the slope of v; integrating goes the other way.",
               "what fixes the constant? (The starting value.)", "integrate, then use the start."),
              [EQ("v(t) = \\int a(t)\\,dt + C_1"),
               EQ("x(t) = \\int v(t)\\,dt + C_2"),
               T("The constants come from the starting values $v_0$ and $x_0$.", "c_int")]),
        slide("k02", "concepts", "The power rule, backwards", 3,
              ("raise the power by one and divide by the new power.", "what is the integral of t? (t²/2.)",
               "power up, divide."),
              [EQ("\\int At^n\\,dt = \\frac{A\\,t^{n+1}}{n+1} + C"),
               T("Check by taking the slope: you get back $At^n$.", "c_power")]),
        slide("k03", "concepts", "Constant acceleration, again", 3,
              ("integrate a constant a twice and the old equations appear.", "where does v₀ come from? (The first "
               "constant.)", "same results, new route."),
              [EQ("v(t) = v_0 + at"),
               EQ("x(t) = x_0 + v_0t + \\frac{1}{2}at^2"),
               T("The two constants are just $v_0$ and $x_0$.", "c_const")]),

        slide("e1a", "example", "Example 1: a motorboat slows", 2,
              ("the book's Example 3.17.", "is the acceleration constant? (No: it grows with time.)",
               "integrate twice."),
              [T(f"A boat moving at {b['v0']} m/s starts to slow at $t = 0$ with"),
               EQ(f"a(t) = -{b['k']}t\\;\\mathrm{{m/s^2}}"),
               T("Find $v(t)$, when it stops, $x(t)$, and how far it goes before stopping.")]),
        slide("e1b", "example", "Example 1: velocity", 3,
              ("integrate a, then use v(0) = 5.0 m/s.", "is the velocity graph a straight line? (No: a changes.)",
               "integrate, then the start value."),
              [EQ(f"v(t) = -{b['kv']}t^2 + C_1, \\quad v(0) = {b['v0']} \\;\\Rightarrow\\; C_1 = {b['v0']}"),
               EQ(f"v(t) = {b['v0']} - {b['kv']}t^2\\;\\mathrm{{m/s}}"),
               EQ(f"v = 0 \\;\\Rightarrow\\; t^2 = {b['t2']} \\;\\Rightarrow\\; t = {b['tt']}\\;\\mathrm{{s}}",
                  answer=True)], diagram="d_boat_v"),
        slide("e1c", "example", "Example 1: position", 3,
              ("integrate v, with x(0) = 0; then put in the stopping time.",
               "what if a(t) kept acting after it stops? (The boat would reverse; we stop there.)",
               "integrate again."),
              [EQ(f"x(t) = {b['v0']}t - {b['kx']}t^3 + C_2, \\quad x(0) = 0 \\;\\Rightarrow\\; C_2 = 0"),
               EQ(f"x(t) = {b['v0']}t - {b['kx']}t^3\\;\\mathrm{{m}}"),
               EQ(f"x({b['tt']}) = {b['x']}\\;\\mathrm{{m}}", answer=True)], diagram="d_boat_x"),

        slide("y01", "example", "Your turn: from a to v to x", 3,
              ("the book's Exercise 3.8; start from rest at x = 0.", "both constants are 0 here. Why? (Starts from "
               "rest at 0.)", "integrate twice."),
              [T("A particle starts from rest at $x = 0$ with"),
               EQ(f"a(t) = {y['a0']} - {y['b']}t\\;\\mathrm{{m/s^2}}"),
               T("Find $v(t)$, $x(t)$, and when the velocity is zero again.")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("factor v(t) to find its zeros.", "why two zeros? (At the start and when it stops.)",
               "integrate, factor."),
              [EQ(f"v(t) = {y['v1']}t - {y['v2']}t^2\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"x(t) = {y['x1']}t^2 - {y['x2']}t^3\\;\\mathrm{{m}}", answer=True),
               EQ(f"v = 0 \\;\\mathrm{{at}}\\; t = {y['t']}\\;\\mathrm{{s}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, chapter 4: motion in two and three dimensions.",
               "what fixes the integration constants? (The starting values.)", "integrate, then the start."),
              [T("$v(t) = \\int a\\,dt + C_1$; $x(t) = \\int v\\,dt + C_2$."),
               T("The constants come from $v_0$ and $x_0$."),
               T("Constant $a$ gives back the familiar equations.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example is the book's "
               "Example 3.17 and the exercise is its Exercise 3.8.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Derive the kinematic equations for constant acceleration using integral calculus.",
                   "Use the integral formulation of the kinematic equations in analyzing motion.",
                   "Find the functional form of velocity versus time given the acceleration function.",
                   "Find the functional form of position versus time given the velocity function."],
                  slides,
                  [claim("c_int", "Velocity is the integral of acceleration and position the integral of velocity, "
                                  "each with a constant fixed by initial conditions."),
                   claim("c_power", "The integral of A t^n is A t^(n+1)/(n+1) plus a constant."),
                   claim("c_const", "For constant acceleration the constants of integration are v0 and x0.")],
                  [drawing("d_boat_v", "graph", "The boat's velocity falls along a curve to zero.",
                           curves=b["vcurve"], points=b["vpt"], xlabel="$t$ (s)", ylabel="$v$ (m/s)",
                           xticks=b["xt"], yticks=b["yv"]),
                   drawing("d_boat_x", "graph", "The boat's position rises to its furthest point when v = 0.",
                           curves=b["xcurve"], points=b["xpt"], xlabel="$t$ (s)", ylabel="$x$ (m)",
                           xticks=b["xt"], yticks=b["yx"])])
