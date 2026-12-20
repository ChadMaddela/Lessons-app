"""3.07 Free Fall (OpenStax 3.6). Our own words and drawings. Book values come from assets/up1/data/ch03.json;
every number on a slide is computed below. Up is positive, so a = -g."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "3.07"
TITLE = "Free Fall"
G = data(3)["g"]


def ball() -> dict:
    """The book's Example 3.14: thrown down at 4.9 m/s from a 98 m building. -98 = v0 t - g t^2 / 2."""
    b = data(3)["ball"]
    v0, y = b["v0"], -b["drop"]
    A, B, C = -G / 2, v0, -y
    disc = math.sqrt(B * B - 4 * A * C)
    t = max((-B + disc) / (2 * A), (-B - disc) / (2 * A))
    v = v0 - G * t
    k = -A
    assert abs(B / -k - 1) < 1e-9 and abs(C / -k - (-20)) < 1e-9  # divides to t^2 + t - 20 = 0
    return {"v0": sf(v0, 2), "vd": sf(abs(v0), 2), "h": g(b["drop"]), "y": g(y), "g": g(G), "half": sf(G / 2, 2),
            "red": f"t^2 + t - {g(C / k)} = 0", "t": sf(t, 2), "v": sf(v, 3)}


def baseball() -> dict:
    """The book's Example 3.15: hit straight up and caught 5.0 s later at the same height."""
    T_ = data(3)["baseball_t"]
    v0 = G * T_ / 2
    top_t = v0 / G
    top = v0 ** 2 / (2 * G)
    ts = [i * T_ / 100 for i in range(101)]
    return {"T": sf(T_, 2), "v0": sf(v0, 3), "tt": sf(top_t, 2), "top": sf(top, 3), "g": g(G), "vc": sf(-v0, 3),
            "curve": [["", ts, [v0 * t - G * t * t / 2 for t in ts], "red"]],
            "pts": [[top_t, top, "top: $v = 0$", "blue", "center"], [T_, 0, ""]],
            "xt": [[top_t, sf(top_t, 2)], [T_, sf(T_, 2)]], "yt": [[top, sf(top, 3)]],
            "dashed": [[top_t, 0, top_t, top]]}


def booster() -> dict:
    """The book's Example 3.16: booster released at 5.0 km altitude moving 200.0 m/s up; v at 6.0 km altitude."""
    b = data(3)["booster"]
    top = b["v0"] ** 2 / (2 * G)
    v = math.sqrt(b["v0"] ** 2 - 2 * G * b["y_check"])
    return {"v0": sf(b["v0"], 4), "alt": sf(b["alt_km"], 2), "top": sf(top, 5), "topk": sf(b["alt_km"] + top / 1000, 2),
            "y": g(b["y_check"]), "alt2": sf(b["alt_km"] + b["y_check"] / 1000, 2), "v": sf(v, 4),
            "g": g(G)}


def ice() -> dict:
    """The book's Exercise 3.7: a chunk of ice falls 30.0 m from rest. Time, and (our addition) the impact speed."""
    h = data(3)["ice_drop"]
    t = math.sqrt(2 * h / G)
    return {"h": sf(h, 3), "t": sf(t, 3), "v": sf(G * t, 3), "g": g(G)}


def spec() -> dict:
    b, s, r, y = ball(), baseball(), booster(), ice()
    slides = [
        slide("s01", "intro", TITLE, 2, ("without air, a feather and a hammer fall together.",
              "drop a book and a sheet of paper: which lands first? (The book, because of air.)",
              "gravity alone."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("free fall is constant acceleration with a = −g.", "is a ball thrown up in free fall? (Yes.)",
               "same equations, y and g."),
              [T("Use the motion equations with $y$ and $g$."),
               T("Describe how position, velocity and acceleration change in free fall."),
               T("Solve for position and velocity during a free fall.")]),

        slide("k01", "concepts", "What free fall is", 3,
              ("only gravity acts; we ignore air.", "is a ball at the top of its path accelerating? (Yes, 9.8 down.)",
               "gravity only."),
              [T("Free fall: moving up or down under gravity alone, with no air resistance.", "c_ff"),
               T(f"Near Earth's surface the acceleration is $g = {g(G)}$ m/s², straight down, for every object.", "c_g"),
               T("It is the same going up, at the top and coming down.", "c_g")]),
        slide("k02", "concepts", "The free-fall equations", 3,
              ("take up as positive, so a = −g; then use the same equations with y.",
               "if down were positive, what would a be? (+g.)", "a = −g, x becomes y."),
              [T("Up positive, so $a = -g$:", "c_eq"),
               EQ("v = v_0 - gt"),
               EQ("y = y_0 + v_0t - \\frac{1}{2}gt^2"),
               EQ("v^2 = v_0^2 - 2g(y - y_0)")]),
        slide("k03", "concepts", "A strategy", 2,
              ("the same four steps every time.", "what do you decide first? (Which way is positive.)",
               "sign, sketch, list, choose."),
              [T("1. Choose up or down as positive.", "c_strat"),
               T("2. Sketch the motion and mark the origin.", "c_strat"),
               T("3. List the knowns and the unknown.", "c_strat"),
               T("4. Choose the equation that fits.", "c_strat")]),

        slide("e1a", "example", "Example 1: a ball thrown down", 2,
              ("the book's Example 3.14; origin at the top of the building.",
               "is v₀ positive or negative? (Negative: it is thrown down.)", "signs first."),
              [T(f"A ball is thrown down at {b['vd']} m/s from the top of a {b['h']} m building."),
               T("Up is positive and the origin is at the top."),
               T("Find the time to reach the ground and the velocity there.")]),
        slide("e1b", "example", "Example 1: solution", 4,
              ("the ground is at y = −98 m; the quadratic simplifies when divided by 4.9.",
               "why reject the negative root? (Before the throw.)", "quadratic, then v = v₀ − gt."),
              [EQ(f"{b['y']} = ({b['v0']})t - {b['half']}t^2"),
               EQ(f"{b['red']} \\;\\Rightarrow\\; t = {b['t']}\\;\\mathrm{{s}}", answer=True),
               EQ(f"v = {b['v0']} - ({b['g']})({b['t']}) = {b['v']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("e2a", "example", "Example 2: a baseball straight up", 2,
              ("the book's Example 3.15.", "how long does the way up take? (Half the total, by symmetry.)",
               "up and down mirror each other."),
              [T(f"A ball is hit straight up and caught {s['T']} s later at the same height."),
               T("Find its starting velocity, its highest point, its acceleration at the top and its velocity when "
                 "caught.")], diagram="d_up_q"),
        slide("e2b", "example", "Example 2: solution", 4,
              ("at the top v = 0 but a is still g down.", "speed when caught? (Same as at the start.)",
               "symmetry."),
              [EQ(f"0 = v_0 - ({s['g']})({s['tt']})"),
               EQ(f"v_0 = {s['v0']}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"y_{{\\mathrm{{max}}}} = \\frac{{v_0^2}}{{2g}} = {s['top']}\\;\\mathrm{{m}}", answer=True),
               T(f"At the top: $v = 0$, $a = {s['g']}$ m/s² down."),
               T(f"Caught with $v = {s['vc']}$ m/s.")], diagram="d_up"),

        slide("e3a", "example", "Example 3: a rocket booster", 2,
              ("the book's Example 3.16; origin at the release point.",
               "after release, what acts on the booster? (Only gravity.)", "free fall from a moving start."),
              [T(f"At {r['alt']} km altitude a rocket releases its booster, which is moving up at {r['v0']} m/s."),
               T("Find the booster's highest point."),
               T(f"Find its velocity when it is at {r['alt2']} km altitude.")]),
        slide("e3b", "example", "Example 3: solution", 4,
              ("both signs are real: going up, and later coming down.", "why two answers? (It passes that height "
               "twice.)", "v² equation, two roots."),
              [EQ(f"y_{{\\mathrm{{max}}}} = \\frac{{{r['v0']}^2}}{{2({r['g']})}} = {r['top']}\\;\\mathrm{{m}}", answer=True),
               T(f"That is about {r['topk']} km altitude."),
               EQ(f"v = \\pm\\sqrt{{{r['v0']}^2 - 2({r['g']})({r['y']})}} = \\pm {r['v']}\\;\\mathrm{{m/s}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: falling ice", 2,
              ("the book's Exercise 3.7, plus the impact speed.", "which equation for t? (The y one, v₀ = 0.)",
               "dropped from rest."),
              [T(f"A chunk of ice falls {y['h']} m from rest into the water. Take down as positive."),
               T("How long does it fall, and how fast is it going at the water?")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("down positive here makes the numbers positive.", "does it matter which way is positive? "
               "(No, if you are consistent.)", "½gt²."),
              [EQ(f"t = \\sqrt{{\\frac{{2({y['h']})}}{{{y['g']}}}}} = {y['t']}\\;\\mathrm{{s}}", answer=True),
               EQ(f"v = gt = {y['v']}\\;\\mathrm{{m/s}}\\;\\mathrm{{(down)}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 3.8: when the acceleration is not constant.", "what is a at the top? (g, down.)",
               "a = −g everywhere."),
              [T(f"Free fall: $a = {g(G)}$ m/s² down, the whole time."),
               T("Up positive: $v = v_0 - gt$, $y = y_0 + v_0t - \\frac{1}{2}gt^2$."),
               T("At the top $v = 0$; the trip down mirrors the trip up.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 3.14 to 3.16, and the ice is its Exercise 3.7.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Use the kinematic equations with the variables y and g to analyze free-fall motion.",
                   "Describe how the values of the position, velocity, and acceleration change during a free fall.",
                   "Solve for the position, velocity, and acceleration as functions of time when an object is in a "
                   "free fall."],
                  slides,
                  [claim("c_ff", "Free fall is motion under gravity alone, with no air resistance, upward or downward."),
                   claim("c_g", "Near Earth's surface the free-fall acceleration is 9.8 m/s^2 downward for all objects "
                                "at every point of the motion."),
                   claim("c_eq", "With up positive, a = -g in the kinematic equations."),
                   claim("c_strat", "Choose the sign of g, sketch, list knowns and unknowns, then pick an equation.")],
                  [drawing("d_up_q", "graph", "Height against time for a ball thrown straight up.",
                           curves=s["curve"], xlabel="$t$ (s)", ylabel="$y$ (m)", xticks=[[float(s["T"]), s["T"]]]),
                   drawing("d_up", "graph", "Height against time for a ball thrown straight up: a symmetric arch.",
                           curves=s["curve"], points=s["pts"], dashed=s["dashed"], xlabel="$t$ (s)",
                           ylabel="$y$ (m)", xticks=s["xt"], yticks=s["yt"])])
