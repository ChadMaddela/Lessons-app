"""3.05 Motion with Constant Acceleration, part 1 (OpenStax 3.5). Our own words and drawings. Book values come from
assets/up1/data/ch03.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "3.05"
TITLE = "Motion with Constant Acceleration (Part 1)"


def average_line() -> dict:
    """The book's Figure 3.5.1(a) values: v rises steadily from 40 km/h at 1 h to 80 km/h at 2 h."""
    t, v = [1, 2], [40, 80]
    avg = (v[0] + v[1]) / 2
    return {"avg": g(avg), "v0": g(v[0]), "v": g(v[1]), "curve": [["", t, v, "red"]],
            "dashed": [[t[0], avg, t[1], avg]], "pts": [[t[0], v[0], ""], [t[1], v[1], ""]],
            "xt": [[a, g(a)] for a in t], "yt": [[b, g(b)] for b in (v[0], avg, v[1])]}


def plane() -> dict:
    """The book's Example 3.7: v0 = 70.0 m/s, a = -1.50 m/s^2, t = 40.0 s."""
    p = data(3)["plane"]
    v = p["v0"] + p["a"] * p["t"]
    return {"v0": sf(p["v0"], 3), "a": sf(p["a"], 3), "aw": sf(abs(p["a"]), 3), "t": sf(p["t"], 3), "v": sf(v, 3)}


def dragster() -> dict:
    """The book's Examples 3.8 and 3.9: from rest, a = 26.0 m/s^2, t = 5.56 s; then v from x without t."""
    d = data(3)["dragster"]
    x = 0.5 * d["a"] * d["t"] ** 2
    xr = float(sf(x, 3))
    v2 = 2 * d["a"] * xr
    v = math.sqrt(v2)
    assert abs(v - d["a"] * d["t"]) / v < 0.01
    return {"a": sf(d["a"], 3), "t": sf(d["t"], 3), "x": sf(x, 3), "v2": sci(v2, 3), "v": sf(v, 3)}


def turn() -> dict:
    """Your turn (own): a cyclist at 2.0 m/s speeds up at 0.50 m/s^2 for 6.0 s. Find v and the distance."""
    v0, a, t = 2.0, 0.50, 6.0
    v = v0 + a * t
    x = v0 * t + 0.5 * a * t ** 2
    assert abs(x - (v0 + v) / 2 * t) < 1e-9
    return {"v0": sf(v0, 2), "a": sf(a, 2), "t": sf(t, 2), "v": sf(v, 2), "x": sf(x, 3)}


def spec() -> dict:
    m, p, d, y = average_line(), plane(), dragster(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("when the acceleration stays the same, four short equations describe the "
              "whole motion.", "name something that speeds up steadily. (A dropped ball, a car on a ramp.)",
              "constant a, four equations."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the skill is choosing the right equation.", "how many unknowns can one equation give? (One.)",
               "list knowns, pick the equation."),
              [T("Use the constant-acceleration equations."),
               T("Choose the equation that fits the knowns and the unknown.")]),

        slide("k01", "concepts", "Symbols", 2,
              ("we start the clock at 0, so the time interval is just t.",
               "what does the 0 in v₀ mean? (At the start.)", "0 = start; no 0 = end."),
              [T("Start the clock at $t = 0$.", "c_sym"),
               T("$x_0$, $v_0$: position and velocity at the start.", "c_sym"),
               T("$x$, $v$: position and velocity at time $t$.", "c_sym"),
               T("$a$ is the same at every instant.", "c_sym")]),
        slide("k02", "concepts", "Velocity and average velocity", 4,
              ("constant a means v grows by the same amount each second; the average is halfway.",
               f"from {m['v0']} to {m['v']} km/h steadily, what is the average? ({m['avg']} km/h.)",
               "straight line, midpoint."),
              [EQ("v = v_0 + at"),
               EQ("\\bar{v} = \\frac{v_0 + v}{2}"),
               T("The halfway rule works only when $a$ is constant.", "c_avg"),
               EQ("x = x_0 + \\bar{v}\\,t")], diagram="d_avg"),
        slide("k03", "concepts", "Position and the no-time equation", 4,
              ("put the first two together to get the other two.",
               "which equation has no t in it? (The v² one.)", "two more tools."),
              [EQ("x = x_0 + v_0 t + \\frac{1}{2}at^2"),
               EQ("v^2 = v_0^2 + 2a(x - x_0)"),
               T("Use the second when the time is not given or not asked.", "c_eqs")]),
        slide("k04", "concepts", "Which equation?", 3,
              ("each equation leaves out one quantity; pick the one that leaves out what you neither know nor want.",
               "no time given or asked: which equation? (v².)", "pick by the missing quantity."),
              [T("List what you know and what you want.", "c_choose"),
               T("$v = v_0 + at$ has no $x$.", "c_choose", level=1),
               T("$x = x_0 + v_0t + \\frac{1}{2}at^2$ has no $v$.", "c_choose", level=1),
               T("$v^2 = v_0^2 + 2a(x - x_0)$ has no $t$.", "c_choose", level=1),
               T("$x = x_0 + \\bar{v}t$ has no $a$.", "c_choose", level=1)]),

        slide("e1a", "example", "Example 1: a plane landing", 2,
              ("the book's Example 3.7.", "knowns: v₀, a, t; unknown: v. Which equation? (v = v₀ + at.)",
               "list, then choose."),
              [T(f"A plane lands at {p['v0']} m/s and slows at {p['aw']} m/s² for {p['t']} s."),
               T("Find its final velocity.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("a is negative because the plane slows while moving forward.",
               "does the answer make sense? (Still moving, slower.)", "v = v₀ + at."),
              [EQ(f"v = {p['v0']} + ({p['a']})({p['t']}) = {p['v']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("e2a", "example", "Example 2: a dragster", 2,
              ("the book's Example 3.8.", "knowns: v₀ = 0, a, t; unknown: x. Which equation?",
               "no v needed."),
              [T(f"A dragster starts from rest and accelerates at {d['a']} m/s² for {d['t']} s."),
               T("How far does it go?")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("v₀ = 0 removes the middle term.", "about how long is a drag strip? (About 400 m.)",
               "½at²."),
              [EQ(f"x = \\frac{{1}}{{2}}({d['a']})({d['t']})^2 = {d['x']}\\;\\mathrm{{m}}", answer=True)]),

        slide("e3a", "example", "Example 3: the dragster's final speed", 2,
              ("the book's Example 3.9: use the distance, not the time.", "which equation has no t? (v².)",
               "no time needed."),
              [T(f"The same dragster covers {d['x']} m from rest at {d['a']} m/s²."),
               T("Find its final velocity without using the time.")]),
        slide("e3b", "example", "Example 3: solution", 3,
              ("take the positive root: the dragster moves forward.", "check with v = at. (Same, to 3 figures.)",
               "v², then square root."),
              [EQ(f"v^2 = 0 + 2({d['a']})({d['x']}) = {d['v2']}\\;\\mathrm{{m^2}}/\\mathrm{{s^2}}"),
               EQ(f"v = {d['v']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("y01", "example", "Your turn: a cyclist speeds up", 2,
              ("two unknowns, two equations.", "which equation first? (v = v₀ + at.)", "list, choose, solve."),
              [T(f"A cyclist at {y['v0']} m/s speeds up at {y['a']} m/s² for {y['t']} s."),
               T("Find the final velocity and the distance covered.")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("check the distance with the average velocity times the time.", "do both methods agree? (Yes.)",
               "two equations."),
              [EQ(f"v = {y['v0']} + ({y['a']})({y['t']}) = {y['v']}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"x = ({y['v0']})({y['t']}) + \\frac{{1}}{{2}}({y['a']})({y['t']})^2 = {y['x']}\\;\\mathrm{{m}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 3.6: harder problems and chases.", "which equation has no t? (v².)",
               "pick by the missing quantity."),
              [T("$v = v_0 + at$"), T("$x = x_0 + v_0t + \\frac{1}{2}at^2$"),
               T("$v^2 = v_0^2 + 2a(x - x_0)$"), T("Average velocity is halfway only if $a$ is constant.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 3.7 to 3.9; the cyclist is our own.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Identify which equations of motion are to be used to solve for unknowns.",
                   "Use appropriate equations of motion to solve a two-body pursuit problem."],
                  slides,
                  [claim("c_sym", "With t0 = 0, x0 and v0 are initial values and x and v are values at time t."),
                   claim("c_avg", "For constant acceleration the average velocity is (v0 + v)/2."),
                   claim("c_eqs", "v^2 = v0^2 + 2a(x - x0) relates velocity and position without time."),
                   claim("c_choose", "Each kinematic equation omits one variable; choose by the knowns and the "
                                     "unknown.")],
                  [drawing("d_avg", "graph", "Constant acceleration: v is a straight line and the average is halfway.",
                           curves=m["curve"], dashed=m["dashed"], points=m["pts"], xlabel="$t$ (h)",
                           ylabel="$v$ (km/h)", xticks=m["xt"], yticks=m["yt"])])
