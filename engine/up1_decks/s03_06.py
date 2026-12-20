"""3.06 Motion with Constant Acceleration, part 2 (OpenStax 3.5 continued). Our own words and drawings. Book values
come from assets/up1/data/ch03.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g, minus as u

ID = "3.06"
TITLE = "Motion with Constant Acceleration (Part 2)"


def car() -> dict:
    """The book's Example 3.10: 30.0 m/s to rest at -7.00 (dry) or -5.00 m/s^2 (wet), after a 0.500 s reaction."""
    c = data(3)["car"]
    stop = lambda a: (0 - c["v0"] ** 2) / (2 * a)  # noqa: E731
    dry, wet = stop(c["a_dry"]), stop(c["a_wet"])
    react = c["v0"] * c["t_react"]
    return {"v0": sf(c["v0"], 3), "ad": sf(c["a_dry"], 3), "aw": sf(c["a_wet"], 3), "tr": sf(c["t_react"], 3),
            "add": sf(abs(c["a_dry"]), 3), "aww": sf(abs(c["a_wet"]), 3),
            "dry": sf(dry, 3), "wet": sf(wet, 3), "react": sf(react, 3), "tdry": sf(dry + react, 3),
            "twet": sf(wet + react, 3)}


def ramp() -> dict:
    """The book's Example 3.11: x = 200 m from v0 = 10.0 m/s at a = 2.00 m/s^2. Solve (a/2) t^2 + v0 t - x = 0."""
    r = data(3)["ramp"]
    A, B, C = r["a"] / 2, r["v0"], -r["x"]
    disc = math.sqrt(B * B - 4 * A * C)
    roots = sorted([(-B + disc) / (2 * A), (-B - disc) / (2 * A)], reverse=True)
    return {"v0": sf(r["v0"], 3), "a": sf(r["a"], 3), "x": g(r["x"]), "A": "" if A == 1 else g(A), "B": g(B), "C": g(C),
            "t": sf(roots[0], 3), "bad": sf(roots[1], 3)}


def chase() -> dict:
    """The book's Example 3.13: gazelle at 10 m/s; cheetah from rest at 4 m/s^2, both from x = 0 at t = 0.
    Meet when v t = a t^2 / 2."""
    c = data(3)["cheetah"]
    v, a = c["v_gazelle"], c["a"]
    t = 2 * v / a
    x = v * t
    assert abs(x - 0.5 * a * t * t) < 1e-9
    ts = [i * 0.05 for i in range(0, int((t + 1) / 0.05) + 1)]
    return {"v": g(v), "a": g(a), "half": g(a / 2), "t": g(t), "x": g(x),
            "curves": [["gazelle", ts, [v * s for s in ts], "blue", int(len(ts) * 0.3), "right"],
                       ["cheetah", ts, [0.5 * a * s * s for s in ts], "red", len(ts) - 1]],
            "pts": [[t, x, "they meet", "ink", "right"]], "xt": [[t, g(t)]], "yt": [[x, g(x)]],
            "dashed": [[t, 0, t, x], [0, x, t, x]]}


def turn() -> dict:
    """The book's Exercises 3.5 and 3.6: a rocket at 20 m/s^2 reaching 400 m/s; a runner from rest catching a bicycle
    at 10 m/s in 30 s (same start)."""
    r, b = data(3)["rocket_turn"], data(3)["bike_turn"]
    t = r["v"] / r["a"]
    a = 2 * b["v"] * b["t"] / b["t"] ** 2
    return {"ra": g(r["a"]), "rv": g(r["v"]), "rt": g(t), "bv": g(b["v"]), "bt": g(b["t"]), "bx": g(b["v"] * b["t"]),
            "ba": sf(a, 2)}


def spec() -> dict:
    c, r, k, y = car(), ramp(), chase(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("same four equations, harder questions: stopping distances, times and "
              "chases.", "why do you need more room to stop on a wet road? (Less grip, smaller a.)",
              "same tools, more steps."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("stages, quadratics and two objects.", "what changes in a chase? (Two sets of equations.)",
               "one stage at a time."),
              [T("Solve problems with two stages of motion."),
               T("Solve for time with a quadratic equation."),
               T("Solve a chase between two objects.")]),

        slide("k01", "concepts", "Rearranging and solving", 3,
              ("rearrange first, then substitute numbers.", "a quadratic gives two times: which one is real? "
               "(The positive one, usually.)", "solve for the unknown, then plug in."),
              [EQ("a = \\frac{v - v_0}{t}, \\qquad a = \\frac{v^2 - v_0^2}{2(x - x_0)}"),
               T("Solving $x = x_0 + v_0t + \\frac{1}{2}at^2$ for $t$ gives a quadratic.", "c_quad"),
               EQ("At^2 + Bt + C = 0 \\;\\Rightarrow\\; t = \\frac{-B \\pm \\sqrt{B^2 - 4AC}}{2A}"),
               T("Keep the root that makes sense; a negative time is before the start.", "c_quad")]),
        slide("k02", "concepts", "Chases: two objects", 3,
              ("write x(t) for each object, then set them equal.", "what is the same for both at the catch? "
               "(Position and time.)", "same place, same time."),
              [T("Write the position of each object as a function of time.", "c_chase"),
               T("At the catch, both are at the same place at the same time.", "c_chase"),
               T("Set the two positions equal and solve for $t$.", "c_chase")], diagram="d_chase_q"),

        slide("e1a", "example", "Example 1: how far does a car go?", 2,
              ("the book's Example 3.10.", "what does the car do during the reaction time? (Keeps its speed.)",
               "two stages."),
              [T(f"A car at {c['v0']} m/s brakes to a stop (direction of motion positive)."),
               T(f"Braking: {c['add']} m/s² on dry concrete, {c['aww']} m/s² on wet."),
               T(f"The driver reacts after {c['tr']} s."),
               T("Find the braking distances, then the totals from when the driver sees the red light.")]),
        slide("e1b", "example", "Example 1: solution", 4,
              ("braking: v² equation with v = 0; reaction: constant speed.",
               "how much farther on a wet road? (Compare.)", "stage by stage."),
              [EQ(f"x_{{\\mathrm{{dry}}}} = \\frac{{0 - {c['v0']}^2}}{{2({c['ad']})}} = {c['dry']}\\;\\mathrm{{m}}"),
               EQ(f"x_{{\\mathrm{{wet}}}} = \\frac{{0 - {c['v0']}^2}}{{2({c['aw']})}} = {c['wet']}\\;\\mathrm{{m}}"),
               EQ(f"x_{{\\mathrm{{react}}}} = ({c['v0']})({c['tr']}) = {c['react']}\\;\\mathrm{{m}}"),
               EQ(f"\\mathrm{{dry}}: {c['tdry']}\\;\\mathrm{{m}}, \\quad \\mathrm{{wet}}: {c['twet']}\\;\\mathrm{{m}}",
                  answer=True)]),

        slide("e2a", "example", "Example 2: a freeway on-ramp", 2,
              ("the book's Example 3.11.", "knowns: v₀, a, x; unknown: t. Which equation? (The x one.)",
               "time from a quadratic."),
              [T(f"A car enters a ramp at {r['v0']} m/s and accelerates at {r['a']} m/s²."),
               T(f"How long does it take to cover {r['x']} m?")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("write it as At² + Bt + C = 0, then use the formula.", "why throw away the negative root? "
               "(It is before the start.)", "quadratic, keep the positive root."),
              [EQ(f"{r['x']} = {r['v0']}t + \\frac{{1}}{{2}}({r['a']})t^2"),
               EQ(f"{r['A']}t^2 + {r['B']}t {r['C']} = 0"),
               EQ(f"t = {r['t']}\\;\\mathrm{{s}}", answer=True),
               T(f"The other root, {u(r['bad'])} s, is before the start, so it is rejected.")]),

        slide("e3a", "example", "Example 3: a cheetah and a gazelle", 2,
              ("the book's Example 3.13.", "who is ahead at first? (The gazelle.)", "two x(t) equations."),
              [T(f"A gazelle runs past at a steady {k['v']} m/s."),
               T(f"At that instant a cheetah starts from rest at {k['a']} m/s²."),
               T("When does the cheetah catch it, and how far have they run?")], diagram="d_chase_q"),
        slide("e3b", "example", "Example 3: solution", 3,
              ("set the positions equal; t = 0 is the start, the other root is the catch.",
               "check: are both at the same x? (Yes.)", "equal positions."),
              [EQ(f"x_{{\\mathrm{{gazelle}}}} = {k['v']}t, \\quad x_{{\\mathrm{{cheetah}}}} = \\frac{{1}}{{2}}({k['a']})t^2"),
               EQ(f"{k['v']}t = {k['half']}t^2 \\;\\Rightarrow\\; t = 0 \\;\\mathrm{{or}}\\; t = {k['t']}\\;\\mathrm{{s}}"),
               EQ(f"x = {k['x']}\\;\\mathrm{{m}}", answer=True)],
              diagram="d_chase"),

        slide("y01", "example", "Your turn: two short ones", 3,
              ("the book's Exercises 3.5 and 3.6.", "in (b), how far has the bicycle gone? (Use its speed.)",
               "pick the equation."),
              [T(f"(a) A rocket accelerates at {y['ra']} m/s². How long to reach {y['rv']} m/s from rest?"),
               T(f"(b) A bicycle passes at a steady {y['bv']} m/s. A runner starts from rest at the same spot and "
                 f"catches it {y['bt']} s later. Find the runner's acceleration.")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("in (b) both cover the same distance in the same time.", "is the runner faster at the catch? (Yes.)",
               "same place, same time."),
              [EQ(f"(a)\\;t = \\frac{{{y['rv']}}}{{{y['ra']}}} = {y['rt']}\\;\\mathrm{{s}}", answer=True),
               EQ(f"(b)\\;x_{{\\mathrm{{bike}}}} = ({y['bv']})({y['bt']}) = {y['bx']}\\;\\mathrm{{m}}"),
               EQ(f"{y['bx']} = \\frac{{1}}{{2}}a({y['bt']})^2 \\;\\Rightarrow\\; a = {y['ba']}"
                  "\\;\\mathrm{m/s^2}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 3.7: free fall.", "at the catch, what is equal? (Position and time.)",
               "stages, roots, chases."),
              [T("Split a problem into stages; the end of one is the start of the next."),
               T("A quadratic gives two times; keep the one that makes sense."),
               T("Chase: set the two positions equal.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 3.10, 3.11 and 3.13, and the exercises are its Exercises 3.5 and 3.6.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Solve multi-stage constant-acceleration problems.",
                   "Use appropriate equations of motion to solve a two-body pursuit problem."],
                  slides,
                  [claim("c_quad", "Solving the position equation for time gives a quadratic; unphysical roots are "
                                   "discarded."),
                   claim("c_chase", "In a two-body pursuit problem the objects are at the same position at the same "
                                    "time when one catches the other.")],
                  [drawing("d_chase_q", "graph", "Position against time: a straight line and a curve.",
                           curves=k["curves"], xlabel="$t$ (s)", ylabel="$x$ (m)"),
                   drawing("d_chase", "graph", "Position against time: the gazelle's straight line and the cheetah's "
                           "curve meet.", curves=k["curves"], points=k["pts"], dashed=k["dashed"],
                           xlabel="$t$ (s)", ylabel="$x$ (m)", xticks=k["xt"], yticks=k["yt"])])
