"""10.2 Rotational Variables (OpenStax 10.2). Our own words and drawings. Book values come from
assets/up1/data/ch10.json; every number on a slide is computed below."""

from __future__ import annotations

import math

import sympy as sp

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "10.02"
TITLE = "Rotational Variables"


def flywheel() -> dict:
    """The book's Example 1: theta(t) = (45.0 rad/s) t. omega = d theta/dt; turn in 30 s; v_t = r omega at 0.10 m."""
    f = data(10)["flywheel"]
    turn = f["omega"] * f["t"]
    return {"w": sf(f["omega"], 3), "t": sf(f["t"], 3), "turn": g(round(turn)), "rev": sf(turn / (2 * math.pi), 3),
            "r": sf(f["r"], 2), "r_cm": g(f["r"] * 100), "v": sf(f["r"] * f["omega"], 2)}


def bike() -> dict:
    """The book's Example 2: rest to 250 rpm in 5.00 s; then a brake gives -87.3 rad/s^2; time to stop."""
    b = data(10)["bike"]
    w = b["rpm"] * 2 * math.pi / 60
    return {"rpm": g(b["rpm"]), "t": sf(b["t"], 3), "w": sf(w, 3), "a": sf(w / b["t"], 3),
            "brake": sf(b["alpha_brake"], 3), "stop": sf(-w / b["alpha_brake"], 3)}


def turbine() -> dict:
    """The book's Example 3: omega(t) = (t - 30)^2 / 100 rad/s, stopping at 30 s. Average and instantaneous alpha
    (the derivative is taken with SymPy)."""
    tb = data(10)["turbine"]
    t = sp.symbols("t")
    w = (t - sp.Float(tb["c"])) ** 2 / sp.Float(tb["d"])
    a = sp.diff(w, t)
    w0 = float(w.subs(t, 0))
    a_t = {s: float(a.subs(t, s)) for s in tb["times"]}
    slope = float(sp.diff(a, t))
    return {"c": g(tb["c"]), "d": g(tb["d"]), "stop": g(tb["t_stop"]), "w0": sf(w0, 2),
            "abar": sf(-w0 / tb["t_stop"], 2), "den": g(1 / slope), "times": [g(s) for s in tb["times"]],
            "a": [sf(a_t[s], 2) if a_t[s] else "0" for s in tb["times"]]}


def turbofan() -> dict:
    """The book's exercise: rest to 40.0 rev/s in 20 s at constant alpha."""
    f = data(10)["turbofan"]
    w = f["rev_s"] * 2 * math.pi
    return {"rev": sf(f["rev_s"], 3), "t": g(f["t"]), "w": sf(w, 3), "a": sf(w / f["t"], 3)}


def spec() -> dict:
    fw, bk, tb, tf = flywheel(), bike(), turbine(), turbofan()
    a, ts = tb["a"], tb["times"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("a spinning wheel: every point turns through the same angle.",
              "on a merry-go-round, who moves faster, the rider at the edge or near the centre? (The edge.)",
              "same angle, different distances."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("three rotational variables: angle, angular velocity, angular acceleration.",
               "what do you think ω stands for? (How fast the angle changes.)", "θ, ω, α."),
              [T("Describe angle, angular velocity and angular acceleration."),
               T("Relate angular velocity to tangential speed."),
               T("Find ω and α from a formula, and their averages.")]),

        slide("k01", "concepts", "Angular position", 3,
              ("measure the angle in radians: arc length over radius.", "how many radians in one full turn? (2π.)",
               "θ = s/r."),
              [EQ("\\theta = \\frac{s}{r}"),
               T("$s$: arc length; $r$: radius. Unit: radian (rad).", "c_theta"),
               T("One turn: $2\\pi$ rad = 360°.", "c_theta")], diagram="d_arc"),
        slide("k02", "concepts", "Angular velocity", 3,
              ("how fast the angle changes; counterclockwise is positive.", "two riders, one twice as far out: who "
               "has the larger v? (The far one, twice as fast.)", "ω = dθ/dt; v = rω."),
              [EQ("\\omega = \\frac{d\\theta}{dt}\\quad (\\mathrm{rad/s})"),
               T("Counterclockwise: +. Clockwise: −.", "c_omega"),
               T("$\\vec{\\omega}$ lies on the axis: curl your right-hand fingers with the turning; "
                 "your thumb points along $\\vec{\\omega}$.", "c_omega"),
               T("A point at radius $r$ moves at $v_t = r\\omega$.", "c_omega")], diagram="d_two"),
        slide("k03", "concepts", "Angular acceleration", 3,
              ("how fast ω changes.", "ω is +, α is −: speeding up or slowing down? (Slowing down.)",
               "α = dω/dt; a_t = rα."),
              [EQ("\\alpha = \\frac{d\\omega}{dt} = \\frac{d^2\\theta}{dt^2}\\quad (\\mathrm{rad/s}^2)"),
               T("Same sign as ω: speeding up. Opposite: slowing down.", "c_alpha"),
               EQ("a_t = r\\,\\alpha")]),
        slide("k04", "concepts", "Turns and radians", 2,
              ("books and machines give rev/s or rpm; formulas need rad/s.", "how many rad/s is 60 rpm? (2π.)",
               "one turn = 2π rad."),
              [T("1 rev = $2\\pi$ rad.", "c_theta"),
               EQ("\\omega\\;(\\mathrm{rad/s}) = (\\mathrm{rev/s})\\times 2\\pi = (\\mathrm{rpm})\\times\\frac{2\\pi}{60}"),
               T("Averages: $\\bar{\\omega} = \\Delta\\theta/\\Delta t$, $\\bar{\\alpha} = \\Delta\\omega/\\Delta t$.",
                 "c_alpha")]),

        slide("e1a", "example", "Example 1: a flywheel", 2,
              ("the book's flywheel; θ grows steadily.", "is ω changing? (No: θ grows at a steady rate.)",
               "read ω from the formula."),
              [T(f"A flywheel turns counterclockwise with $\\theta = ({fw['w']}\\;\\mathrm{{rad/s}})\\,t$."),
               T("(a) Find ω. (b) Which way does $\\vec{\\omega}$ point?"),
               T(f"(c) Angle turned in {fw['t']} s? (d) Speed of a point {fw['r_cm']} cm from the axis?")],
              diagram="d_fly"),
        slide("e1b", "example", "Example 1: solution", 4,
              (f"{fw['turn']} rad is about {fw['rev']} turns.", "which way is ω for clockwise? (Into the page.)",
               "ω from the slope; v = rω."),
              [EQ(f"(a)\\;\\; \\omega = \\frac{{d\\theta}}{{dt}} = {fw['w']}\\;\\mathrm{{rad/s}}", answer=True),
               T("(b) Counterclockwise: $\\vec{\\omega}$ points out of the page."),
               EQ(f"(c)\\;\\; \\Delta\\theta = ({fw['w']})({fw['t']}) = {fw['turn']}\\;\\mathrm{{rad}}", answer=True),
               EQ(f"(d)\\;\\; v_t = r\\omega = ({fw['r']})({fw['w']}) = {fw['v']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("e2a", "example", "Example 2: a bicycle wheel", 2,
              ("the book's wheel, spun up by hand, then braked.", "what must we do to rpm first? (Change to rad/s.)",
               "average α = Δω / Δt."),
              [T(f"A wheel goes from rest to {bk['rpm']} rpm in {bk['t']} s."),
               T("(a) Find its average angular acceleration."),
               T(f"(b) A brake then gives $\\alpha = {bk['brake']}\\;\\mathrm{{rad/s}}^2$. How long to stop?")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("change rpm to rad/s first.", "why is the brake time so short? (α is large.)",
               "Δt = Δω / α."),
              [EQ(f"\\omega = ({bk['rpm']})\\frac{{2\\pi}}{{60}} = {bk['w']}\\;\\mathrm{{rad/s}}"),
               EQ(f"(a)\\;\\; \\bar{{\\alpha}} = \\frac{{{bk['w']}}}{{{bk['t']}}} = {bk['a']}\\;\\mathrm{{rad/s}}^2", answer=True),
               EQ(f"(b)\\;\\; \\Delta t = \\frac{{0 - {bk['w']}}}{{{bk['brake']}}} = {bk['stop']}\\;\\mathrm{{s}}", answer=True)]),

        slide("e3a", "example", "Example 3: a wind turbine stopping", 2,
              ("the book's turbine; ω is a formula in t.", "at what time is ω zero? (At the stop time.)",
               "average from the ends; instantaneous from the slope."),
              [T(f"A turbine slows and stops at {tb['stop']} s, with"),
               EQ(f"\\omega(t) = \\frac{{(t - {tb['c']})^2}}{{{tb['d']}}}\\;\\mathrm{{rad/s}}"),
               T(f"Find the average α, and α at $t$ = {', '.join(ts)} s.")]),
        slide("e3b", "example", "Example 3: solution", 4,
              ("α is negative while it turns: it is slowing down; at the stop it is zero.",
               "is α constant here? (No: it shrinks to zero.)", "average from ends, α from dω/dt."),
              [EQ(f"\\omega(0) = {tb['w0']}\\;\\mathrm{{rad/s}},\\quad \\bar{{\\alpha}} = \\frac{{0 - {tb['w0']}}}"
                  f"{{{tb['stop']}}} = {tb['abar']}\\;\\mathrm{{rad/s}}^2", answer=True),
               EQ(f"\\alpha = \\frac{{d\\omega}}{{dt}} = \\frac{{2(t - {tb['c']})}}{{{tb['d']}}} = "
                  f"\\frac{{t - {tb['c']}}}{{{tb['den']}}}\\;\\mathrm{{rad/s}}^2"),
               EQ(f"\\alpha({ts[0]}) = {a[0]},\\; \\alpha({ts[1]}) = {a[1]},\\; \\alpha({ts[2]}) = {a[2]}"
                  f"\\;\\mathrm{{rad/s}}^2", answer=True)]),

        slide("y01", "example", "Your turn: a jet engine fan", 2,
              ("the book's exercise.", "what is constant here? (α.)", "change rev/s to rad/s first."),
              [T(f"Fan blades start from rest and reach {tf['rev']} rev/s in {tf['t']} s, at a steady rate."),
               T("(a) Average angular acceleration? (b) α during those seconds?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("steady rate means α is constant, so it equals the average.", "how many rad/s is 1 rev/s? (2π.)",
               "Δω / Δt."),
              [EQ(f"\\omega = ({tf['rev']})(2\\pi) = {tf['w']}\\;\\mathrm{{rad/s}}"),
               EQ(f"\\bar{{\\alpha}} = \\alpha = \\frac{{{tf['w']}}}{{{tf['t']}}} = {tf['a']}\\;\\mathrm{{rad/s}}^2",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("these three are the rotational x, v and a.", "what links ω and v? (v = rω.)", "θ, ω, α."),
              [T("$\\theta = s/r$ in radians; 1 rev = $2\\pi$ rad."),
               T("$\\omega = d\\theta/dt$, $v_t = r\\omega$."), T("$\\alpha = d\\omega/dt$, $a_t = r\\alpha$.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "flywheel, bicycle wheel and wind turbine; the exercise is the book's turbofan.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the physical meaning of rotational variables as applied to fixed-axis rotation.",
                   "Explain how angular velocity is related to tangential speed.",
                   "Calculate the instantaneous angular velocity given the angular position function.",
                   "Find the angular velocity and angular acceleration in a rotating system.",
                   "Calculate the average angular acceleration when the angular velocity is changing.",
                   "Calculate the instantaneous angular acceleration given the angular velocity function."],
                  slides,
                  [claim("c_theta", "Angular position theta = s/r is measured in radians; one revolution is 2 pi rad "
                                    "= 360 degrees."),
                   claim("c_omega", "Angular velocity omega = d theta/dt (rad/s), counterclockwise positive; a point "
                                    "at radius r moves at v_t = r omega."),
                   claim("c_alpha", "Angular acceleration alpha = d omega/dt; when alpha and omega have the same sign "
                                    "the rotation speeds up, otherwise it slows down; a_t = r alpha.")],
                  [drawing("d_arc", "arc_angle", "The radius r turns through angle θ; the point travels the arc s."),
                   drawing("d_two", "spinner", "Two points on a turning disk: the outer one moves faster.",
                           points=[[0.45, 40, "$r_1$"], [0.9, 40, "$r_2$"]], omega=["$\\omega$", 1], radius=""),
                   drawing("d_fly", "spinner", "The flywheel turns counterclockwise.", omega=["$\\omega$", 1],
                           radius="$r$")])
