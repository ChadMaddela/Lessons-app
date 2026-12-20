"""4.03 Acceleration Vector (OpenStax 4.2). Our own words and drawings. Book values come from
assets/up1/data/ch04.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks import vec
from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g, minus as u

ID = "4.03"
TITLE = "Acceleration Vector"


def accel() -> dict:
    """The book's Example 4.4: v(t) = 5.0 t i + t^2 j - 2.0 t^3 k m/s, so a(t) = 5.0 i + 2.0 t j - 6.0 t^2 k."""
    t = data(4)["acc_fn_t"]
    a = (5.0, 2.0 * t, -6.0 * t * t)
    return {"t": sf(t, 2), "a": vec.vtex(a, dp=1, unit="m/s^2"), "m": sf(vec.mag(a), 3)}


def particle() -> dict:
    """The book's Example 4.5: r(t) = (10 t - t^2) i + 5 t j + 5 t k m. x peaks when 10 - 2t = 0."""
    p = data(4)["particle_x"]
    b, c = p["b"], p["c"]
    t_top = -b / (2 * c)
    x_top = b * t_top + c * t_top ** 2
    t_back = -b / c
    ts = [i * t_back / 60 for i in range(61)]
    return {"b": g(b), "vy": g(p["vy"]), "vz": g(p["vz"]), "d2c": g(2 * abs(c)), "tt": g(t_top), "xt": g(x_top),
            "tb": g(t_back), "a": g(2 * c),
            "curve": [["", ts, [b * t + c * t * t for t in ts], "red"]],
            "pts": [[t_top, x_top, "turns back", "ink", "center"], [t_back, 0, "", "ink"]],
            "xticks": [[t_top, g(t_top)], [t_back, g(t_back)]], "yticks": [[x_top, g(x_top)]],
            "dashed": [[t_top, 0, t_top, x_top]]}


def skier() -> dict:
    """The book's Example 4.6: 2.1 m/s^2 down a 15 deg slope; r0 = (75.0, -50.0) m, v0 = (4.1, -1.1) m/s; t = 10.0 s.
    Like the book, the acceleration components are rounded to two figures before use."""
    s = data(4)["skier"]
    ax = float(sf(s["a"] * math.cos(math.radians(s["deg"])), 2))
    ay = float(sf(-s["a"] * math.sin(math.radians(s["deg"])), 2))
    (x0, y0), (vx0, vy0), t = s["r0"], s["v0"], s["t"]
    x = lambda t: x0 + vx0 * t + 0.5 * ax * t * t  # noqa: E731
    y = lambda t: y0 + vy0 * t + 0.5 * ay * t * t  # noqa: E731
    vx, vy = vx0 + ax * t, vy0 + ay * t
    ts = [i * t / 40 for i in range(41)]
    return {"a": g(s["a"]), "deg": g(s["deg"]), "ax": sf(ax, 2), "ay": sf(ay, 2), "hx": sf(ax / 2, 2),
            "hy": sf(ay / 2, 2), "r0": vec.vtex((x0, y0), dp=1, unit="m"), "v0": vec.vtex((vx0, vy0), dp=1, unit="m/s"),
            "x0": sf(x0, 3), "y0": sf(y0, 3), "vx0": sf(vx0, 2), "vy0": sf(vy0, 2), "t": sf(t, 3),
            "x": sf(x(t), 4), "y": sf(y(t), 3), "vx": sf(vx, 3), "vy": sf(vy, 2), "v": sf(math.hypot(vx, vy), 2),
            "curve": [["", [x(q) for q in ts], [y(q) for q in ts], "blue"]],
            "pts": [[x0, y0, "$t = 0$", "ink", "left"], [x(t), y(t), f"$t = {sf(t, 3)}$ s", "ink", "left"]],
            "xticks": [[x0, g(x0)], [x(t), sf(x(t), 4)]], "yticks": [[y0, u(g(y0))], [y(t), u(sf(y(t), 3))]]}


def turn() -> dict:
    """Your turn (own): constant a = (2.0 i - 1.0 j) m/s^2, v0 = (3.0 i + 4.0 j) m/s; v at t = 2.0 s and its size."""
    a, v0, t = (2.0, -1.0), (3.0, 4.0), 2.0
    v = vec.add(v0, vec.mul(t, a))
    return {"a": vec.vtex(a, dp=1, unit="m/s^2"), "v0": vec.vtex(v0, dp=1, unit="m/s"), "t": sf(t, 2),
            "v": vec.vtex(v, dp=1, unit="m/s"), "s": sf(vec.mag(v), 2)}


def spec() -> dict:
    a, p, s, y = accel(), particle(), skier(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("acceleration is now a vector: it can change speed, direction, or both.",
              "a car turning at steady speed: is it accelerating? (Yes, its direction changes.)",
              "change of velocity, as a vector."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one slope per component, again.", "what does constant acceleration mean in 2D? (Each component "
               "constant.)", "chapter 3 on each axis."),
              [T("Find the acceleration vector from the velocity."),
               T("Use the constant-acceleration equations along each axis."),
               T("Write the acceleration with unit vectors.")]),

        slide("k01", "concepts", "The acceleration vector", 3,
              ("take the slope of each velocity component.", "can a be sideways to v? (Yes: then only the "
               "direction changes.)", "slope of each v part."),
              [EQ("\\vec{a} = \\frac{d\\vec{v}}{dt} = \\frac{dv_x}{dt}\\hat{i} + \\frac{dv_y}{dt}\\hat{j} + "
                  "\\frac{dv_z}{dt}\\hat{k}"),
               T("It need not point along the velocity.", "c_acc"),
               T("A change in direction alone is an acceleration.", "c_acc")]),
        slide("k02", "concepts", "Constant acceleration, one axis at a time", 4,
              ("each axis has its own set of chapter 3 equations; t is shared.", "which quantity links the x and "
               "y equations? (t.)", "two sets, one clock."),
              [EQ("v_x = v_{0x} + a_xt, \\quad x = x_0 + v_{0x}t + \\frac{1}{2}a_xt^2"),
               EQ("v_y = v_{0y} + a_yt, \\quad y = y_0 + v_{0y}t + \\frac{1}{2}a_yt^2"),
               T("Solve each axis on its own; time is common to both.", "c_axes")]),

        slide("e1a", "example", "Example 1: acceleration from v(t)", 2,
              ("the book's Example 4.4.", "which rule? (Power rule on each part.)", "slope of each part."),
              [EQ("\\vec{v}(t) = 5.0t\\,\\hat{i} + t^2\\,\\hat{j} - 2.0t^3\\,\\hat{k}\\;\\mathrm{m/s}"),
               T(f"Find $\\vec{{a}}(t)$, then $\\vec{{a}}$ and its size at $t = {a['t']}$ s.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("differentiate each part, then put in t.", "which part dominates? (The k part.)",
               "each component."),
              [EQ("\\vec{a}(t) = 5.0\\,\\hat{i} + 2.0t\\,\\hat{j} - 6.0t^2\\,\\hat{k}\\;\\mathrm{m/s^2}"),
               EQ(f"\\vec{{a}}({a['t']}) = {a['a']}", answer=True),
               EQ(f"|\\vec{{a}}| = {a['m']}\\;\\mathrm{{m/s^2}}", answer=True)]),

        slide("e2a", "example", "Example 2: a particle turns back", 2,
              ("the book's Example 4.5.", "which component has an acceleration? (Only x.)",
               "differentiate twice."),
              [EQ(f"\\vec{{r}}(t) = ({p['b']}t - t^2)\\,\\hat{{i}} + {p['vy']}t\\,\\hat{{j}} + {p['vz']}t\\,\\hat{{k}}"
                  "\\;\\mathrm{m}"),
               T("Find $\\vec{v}(t)$ and $\\vec{a}(t)$, and describe the motion.")]),
        slide("e2b", "example", "Example 2: solution", 4,
              ("x rises, stops, and comes back; y and z grow steadily.", "where is the particle when v_x = 0? "
               f"(x = {p['xt']} m.)", "only x accelerates."),
              [EQ(f"\\vec{{v}}(t) = ({p['b']} - {p['d2c']}t)\\,\\hat{{i}} + {p['vy']}\\,\\hat{{j}} + "
                  f"{p['vz']}\\,\\hat{{k}}\\;\\mathrm{{m/s}}"),
               EQ(f"\\vec{{a}} = {p['a']}\\,\\hat{{i}}\\;\\mathrm{{m/s^2}}", answer=True),
               T(f"$x$ is largest, {p['xt']} m, at $t = {p['tt']}$ s; it is back at $x = 0$ at {p['tb']} s.")],
              diagram="d_x"),

        slide("e3a", "example", "Example 3: a skier", 2,
              ("the book's Example 4.6; origin at the lodge, y up.", "which way does a point? (Down the slope.)",
               "split a, then one axis at a time."),
              [T(f"A skier accelerates at {s['a']} m/s² down a {s['deg']}° slope."),
               EQ(f"\\vec{{r}}_0 = {s['r0']}"), EQ(f"\\vec{{v}}_0 = {s['v0']}"),
               T(f"Find the position and velocity at $t = {s['t']}$ s.")]),
        slide("e3b", "example", "Example 3: solution", 4,
              ("like the book, round the components of a to two figures first.", f"about how fast is that? "
               f"({s['v']} m/s, roughly highway speed.)", "two sets of equations."),
              [EQ(f"a_x = {s['a']}\\cos {s['deg']}^\\circ = {s['ax']}\\;\\mathrm{{m/s^2}}"),
               EQ(f"a_y = -{s['a']}\\sin {s['deg']}^\\circ = {s['ay']}\\;\\mathrm{{m/s^2}}"),
               EQ(f"x = {s['x0']} + {s['vx0']}t + {s['hx']}t^2 \\;\\Rightarrow\\; x = {s['x']}\\;\\mathrm{{m}}",
                  answer=True),
               EQ(f"y = {s['y0']} {s['vy0']}t {s['hy']}t^2 \\;\\Rightarrow\\; y = {s['y']}\\;\\mathrm{{m}}",
                  answer=True),
               EQ(f"v_x = {s['vx0']} + {s['ax']}({s['t']}), \\quad v_y = {s['vy0']} {s['ay']}({s['t']})"),
               EQ(f"\\vec{{v}} = ({s['vx']}\\,\\hat{{i}} {s['vy']}\\,\\hat{{j}})\\;\\mathrm{{m/s}}", answer=True)]),
        slide("e3c", "example", "Example 3: the path", 1,
              ("the path is a straight line: the start velocity and the acceleration both point down the slope.",
               "would it curve if the start velocity pointed another way? (Yes.)", "picture of the answer."),
              [T("The skier's path from $t = 0$ to the end."),
               T("Both coordinates follow their own equation; the clock is shared.")], diagram="d_ski"),

        slide("y01", "example", "Your turn: constant acceleration", 2,
              ("one axis at a time.", "which equation? (v = v₀ + at, per axis.)", "per component."),
              [EQ(f"\\vec{{a}} = {y['a']}"), EQ(f"\\vec{{v}}_0 = {y['v0']}"),
               T(f"Find $\\vec{{v}}$ at $t = {y['t']}$ s and its size.")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("each component changes by its own a times t.", "did the speed go up? (Yes.)", "per component."),
              [EQ(f"\\vec{{v}} = {y['v']}", answer=True), EQ(f"v = {y['s']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 4.4: projectile motion.", "what links the axes? (Time.)", "slope of each part."),
              [T("$\\vec{a} = d\\vec{v}/dt$, one component at a time."),
               T("Constant $\\vec{a}$: chapter 3 equations on each axis."),
               T("The axes share only the time.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 4.4 to 4.6; the your-turn problem is our own.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Calculate the acceleration vector given the velocity function in unit vector notation.",
                   "Describe the motion of a particle with a constant acceleration in three dimensions.",
                   "Use the one-dimensional motion equations along perpendicular axes to solve a problem in two or "
                   "three dimensions with a constant acceleration.",
                   "Express the acceleration in unit vector notation."],
                  slides,
                  [claim("c_acc", "The acceleration vector is dv/dt; it need not be parallel to the velocity."),
                   claim("c_axes", "With constant acceleration, the one-dimensional equations apply along each "
                                   "perpendicular axis, sharing the time.")],
                  [drawing("d_x", "graph", "x against t: it rises, turns back, and returns to zero.",
                           curves=p["curve"], points=p["pts"], dashed=p["dashed"], xlabel="$t$ (s)",
                           ylabel="$x$ (m)", xticks=p["xticks"], yticks=p["yticks"]),
                   drawing("d_ski", "graph", "The skier's path in the xy plane over the 10 s.",
                           curves=s["curve"], points=s["pts"], xlabel="$x$ (m)", ylabel="$y$ (m)",
                           xticks=s["xticks"], yticks=s["yticks"])])
