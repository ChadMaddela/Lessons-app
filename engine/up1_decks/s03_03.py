"""3.03 Instantaneous Velocity and Speed (OpenStax 3.3). Our own words and drawings. Book values come from
assets/up1/data/ch03.json; every number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g, minus as u

ID = "3.03"
TITLE = "Instantaneous Velocity and Speed"


def steps() -> dict:
    """The book's Example 3.2 (values from its solution text): x = 0, 0.5, 0.5, 0 m at t = 0, 0.5, 1.0, 2.0 s.
    Each straight piece has a constant velocity equal to its slope."""
    d = data(3)["graph_v"]
    t, x = d["t_s"], d["x_m"]
    v = [(x2 - x1) / (t2 - t1) for x1, x2, t1, t2 in zip(x, x[1:], t, t[1:])]
    vt, vv = [], []
    for t1, t2, vi in zip(t, t[1:], v):
        vt += [t1, t2]
        vv += [vi, vi]
    rows = [f"{g(t1)} s to {g(t2)} s: $v = {sf(vi, 2) if vi else '0'}$ m/s" for t1, t2, vi in zip(t, t[1:], v)]
    return {"rows": rows,
            "x_curve": [["", t, x, "red"]], "x_pts": [[a, b, ""] for a, b in zip(t, x)],
            "v_curve": [["", vt, vv, "blue"]],
            "xt": [[a, g(a)] for a in t[1:]], "yx": [[0.5, "0.5"]],
            "yv": [[vi, u(sf(vi, 2))] for vi in sorted(set(v)) if vi]}


def cubic() -> dict:
    """The book's Example 3.3: x(t) = 3.0 t + 0.5 t^3 m. v = 3.0 + 1.5 t^2."""
    c = data(3)["cubic"]
    a, b = c["A"], c["B"]
    x = lambda t: a * t + b * t ** 3  # noqa: E731
    v = lambda t: a + 3 * b * t ** 2  # noqa: E731
    x1, x2 = x(c["t1"]), x(c["t2"])
    vavg = (x2 - x1) / (c["t2"] - c["t1"])
    t0 = c["t"]
    ts = [i * 0.05 for i in range(0, 61)]
    tan = [t0 - 0.7, t0 + 0.7]
    return {"x": f"{sf(a, 2)}t + {sf(b, 1)}t^3", "v": f"{sf(a, 2)} + {sf(3 * b, 2)}t^2", "t": sf(t0, 2),
            "vt": sf(v(t0), 2), "t1": sf(c["t1"], 2), "t2": sf(c["t2"], 2), "x1": sf(x1, 2), "x2": sf(x2, 3),
            "vavg": sf(vavg, 2), "dn": g(3 * b),
            "curve": [["", ts, [x(t) for t in ts], "red"]],
            "tangent": [[tan[0], x(t0) + v(t0) * (tan[0] - t0), tan[1], x(t0) + v(t0) * (tan[1] - t0)]],
            "pt": [[t0, x(t0), "slope = $v$", "blue", "right"]],
            "xt": [[1, "1"], [2, "2"], [3, "3"]], "yt": [[10, "10"], [20, "20"]]}


def turnback() -> dict:
    """The book's Example 3.4: x(t) = 3.0 t - 3 t^2 m, so v = 3.0 - 6.0 t."""
    q = data(3)["quad"]
    a, b = q["A"], q["B"]
    v = lambda t: a + 2 * b * t  # noqa: E731
    rows = []
    for t in q["times"]:
        vi = v(t)
        vs = "0" if vi == 0 else sf(vi, 3 if abs(vi) < 2 else 2)
        rows.append((g(t), vs, "0" if vi == 0 else sf(abs(vi), 3 if abs(vi) < 2 else 2)))
    return {"x": f"{sf(a, 2)}t - {g(abs(b))}t^2", "v": f"{sf(a, 2)} - {sf(2 * abs(b), 2)}t", "rows": rows}


def turn() -> dict:
    """The book's Exercise 3.2: x(t) = -3 t^2 m, so v = -6 t; at t = 1.0 s."""
    k, t = -3, 1.0
    v = 2 * k * t
    return {"k": g(k), "dk": g(2 * k), "t": sf(t, 2), "v": g(v), "s": g(abs(v))}


def spec() -> dict:
    s, c, q, y = steps(), cubic(), turnback(), turn()
    sp = data(3)["speeds_m_s"]
    ex = (4, 2)
    slides = [
        slide("s01", "intro", TITLE, 2, ("a speedometer shows your speed right now, not your average for the trip.",
              "what does a car's speedometer show? (Speed at this instant.)", "average vs right now."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("velocity at an instant, and how speed differs from velocity.",
               "can speed be negative? (No.)", "instant, not average."),
              [T("Tell average velocity from instantaneous velocity."),
               T("Tell velocity from speed."),
               T("Find the velocity at an instant from a formula for $x(t)$."),
               T("Find the speed from the velocity.")]),

        slide("k01", "concepts", "Instantaneous velocity", 4,
              ("shrink the time interval: the average velocity becomes the velocity at that instant.",
               "on a graph of x against t, what is velocity? (The slope.)", "slope of the position graph."),
              [T("Make the time interval smaller and smaller around one instant.", "c_inst"),
               EQ("v(t) = \\frac{dx}{dt}"),
               T("It is the slope of the $x$–$t$ graph at that instant.", "c_inst"),
               T("Where $v = 0$, the graph usually has a peak or a dip.", "c_inst")], diagram="d_tangent"),
        slide("k02", "concepts", "Finding the slope from a formula", 3,
              ("one rule is enough for now: bring the power down, lower it by one.",
               f"what is the slope of $t^2$? ($2t$.)", "power down, power minus one."),
              [T("$d/dt$ means: the slope of, as time changes.", "c_power"),
               EQ("\\frac{d}{dt}\\left(At^n\\right) = Ant^{n-1}"),
               T("Do it term by term; a constant term gives 0.", "c_power"),
               T(f"Example: $x = {ex[0]}t^{ex[1]}$ gives $v = {ex[0] * ex[1]}t$.", "c_power")]),
        slide("k03", "concepts", "Velocity and speed", 3,
              ("speed has no direction; velocity does.",
               "a car moving west, east positive: is its velocity negative? (Yes; its speed is not.)", "speed = size of velocity."),
              [T("Instantaneous speed = $|v(t)|$, never negative.", "c_speed"),
               T("Average speed = total distance ÷ elapsed time.", "c_speed"),
               T("Some speeds (m/s):", "c_speed"),
               *[T(f"{name}: {val:,}" if val >= 1000 else f"{name}: {g(val)}", level=1) for name, val in sp]]),

        slide("e1a", "example", "Example 1: velocity from a graph", 2,
              ("the book's Example 3.2; each piece is a straight line.",
               "where is the object not moving? (The flat piece.)", "slope of each piece."),
              [T("An object's position follows the graph."),
               T("Find its velocity on each straight piece and draw $v$ against $t$.")], diagram="d_steps_x"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("slope = rise ÷ run on each piece; a flat piece has slope 0.",
               "why is the last value negative? (It moves back toward 0.)", "one slope per piece."),
              [*[T(r) for r in s["rows"]],
               T("The velocity graph is a set of flat steps.")], diagram="d_steps_v"),

        slide("e2a", "example", "Example 2: instant vs average", 2,
              ("the book's Example 3.3.", "will the two answers be the same? (No, but close.)", "slope vs chord."),
              [EQ(f"x(t) = {c['x']}\\;\\mathrm{{m}}"),
               T(f"(a) Find the velocity at $t = {c['t']}$ s."),
               T(f"(b) Find the average velocity from {c['t1']} s to {c['t2']} s.")]),
        slide("e2b", "example", "Example 2: solution", 4,
              ("(a) uses the slope rule; (b) uses two positions.",
               "why is the average bigger? (The motion speeds up.)", "slope at a point vs over an interval."),
              [EQ(f"v(t) = {c['v']}\\;\\mathrm{{m/s}}"),
               EQ(f"(a)\\;v({c['t']}) = {c['vt']}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"x({c['t1']}) = {c['x1']}\\;\\mathrm{{m}}, \\quad x({c['t2']}) = {c['x2']}\\;\\mathrm{{m}}"),
               EQ(f"(b)\\;\\bar{{v}} = \\frac{{{c['x2']} - {c['x1']}}}{{{c['t2']} - {c['t1']}}} = {c['vavg']}"
                  "\\;\\mathrm{m/s}", answer=True)]),

        slide("e3a", "example", "Example 3: velocity and speed", 2,
              ("the book's Example 3.4: the particle goes out, stops and comes back.",
               "when does it stop? (When v = 0.)", "find v, then its size."),
              [EQ(f"x(t) = {q['x']}\\;\\mathrm{{m}}"),
               T("Find the velocity and the speed at "
                 + ", ".join(f"{r[0]} s" for r in q["rows"][:-1]) + f" and {q['rows'][-1][0]} s.")]),
        slide("e3b", "example", "Example 3: solution", 3,
              ("the velocity changes sign; the speed does not.",
               "what is the speed when v is negative? (Drop the sign.)", "speed = |v|."),
              [EQ(f"v(t) = {q['v']}\\;\\mathrm{{m/s}}"),
               *[EQ(f"v({t}) = {vs}\\;\\mathrm{{m/s}}, \\quad \\mathrm{{speed}} = {sp_}\\;\\mathrm{{m/s}}",
                    answer=True) for t, vs, sp_ in q["rows"]]]),

        slide("y01", "example", "Your turn: velocity from x(t)", 2,
              ("use the slope rule.", "can this velocity ever be positive for t > 0? (Think about the sign.)",
               "power down, power minus one."),
              [EQ(f"x(t) = {y['k']}t^2\\;\\mathrm{{m}}"),
               T("(a) Find $v(t)$. (b) Is the velocity ever positive?"),
               T(f"(c) Find the velocity and speed at $t = {y['t']}$ s.")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("the velocity is negative for every t > 0.", "speed? (Same number, no sign.)", "sign vs size."),
              [EQ(f"(a)\\;v(t) = {y['dk']}t\\;\\mathrm{{m/s}}", answer=True),
               T("(b) No: for $t > 0$ it is always negative."),
               EQ(f"(c)\\;v = {y['v']}\\;\\mathrm{{m/s}}, \\quad \\mathrm{{speed}} = {y['s']}\\;\\mathrm{{m/s}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 3.4: acceleration.", "what is velocity on an x–t graph? (The slope.)",
               "slope, and its size."),
              [T("Instantaneous velocity = slope of $x(t)$ = $dx/dt$."),
               T("Speed = size of the velocity; never negative."),
               T("Average speed = distance ÷ time.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 3.2 to 3.4, the speeds are from its Table 3.1, and the exercise is its Exercise 3.2.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the difference between average velocity and instantaneous velocity.",
                   "Describe the difference between velocity and speed.",
                   "Calculate the instantaneous velocity given the mathematical equation for the velocity.",
                   "Calculate the speed given the instantaneous velocity."],
                  slides,
                  [claim("c_inst", "Instantaneous velocity is the limit of average velocity as the time interval goes "
                                   "to zero, the slope of x(t); zeros of v mark maxima and minima of x."),
                   claim("c_power", "The derivative of A t^n is A n t^(n-1)."),
                   claim("c_speed", "Instantaneous speed is the magnitude of instantaneous velocity; average speed is "
                                    "total distance divided by elapsed time.")],
                  [drawing("d_tangent", "graph", "The slope of the tangent to x(t) is the velocity at that instant.",
                           curves=c["curve"], dashed=c["tangent"], points=c["pt"], xlabel="$t$", ylabel="$x$"),
                   drawing("d_steps_x", "graph", "Position against time, in three straight pieces.",
                           curves=s["x_curve"], points=s["x_pts"], xlabel="$t$ (s)", ylabel="$x$ (m)",
                           xticks=s["xt"], yticks=s["yx"]),
                   drawing("d_steps_v", "graph", "Velocity against time: one flat step per piece.",
                           curves=s["v_curve"], xlabel="$t$ (s)", ylabel="$v$ (m/s)", xticks=s["xt"],
                           yticks=s["yv"])])
