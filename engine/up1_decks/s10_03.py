"""10.3 Rotation with Constant Angular Acceleration (OpenStax 10.3). Our own words and drawings. Book values come
from assets/up1/data/ch10.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "10.03"
TITLE = "Rotation with Constant Angular Acceleration"


def reel() -> dict:
    """The book's Examples 1 and 2: a fishing reel from rest at 110 rad/s^2 for 2.00 s (omega, turns); then it
    stops at -300 rad/s^2 (time). The reel's 4.50 cm radius is not needed here (it is used in 10.4)."""
    r = data(10)["reel"]
    w = r["alpha"] * r["t"]
    th = 0.5 * r["alpha"] * r["t"] ** 2
    return {"a": g(r["alpha"]), "t": sf(r["t"], 3), "w": sf(w, 3), "th": sf(th, 3), "rev": sf(th / (2 * math.pi), 3),
            "rpm": g(round(w * 60 / (2 * math.pi), -2)), "stop": g(r["alpha_stop"]),
            "ts": sf(-w / r["alpha_stop"], 3)}


def propeller() -> dict:
    """The book's Example 3: omega falls linearly from 30.0 rad/s to 0 in 5.0 s. alpha = slope; turn = area of the
    triangle; checked with theta = omega0 t + alpha t^2 / 2."""
    p = data(10)["propeller"]
    a = -p["w0"] / p["t"]
    one, two = p["w0"] * p["t"], 0.5 * a * p["t"] ** 2
    return {"w0": sf(p["w0"], 3), "t": sf(p["t"], 2), "a": sf(a, 2), "area": sf(0.5 * p["w0"] * p["t"], 2),
            "one": sf(one, 3), "two": sf(two, 3), "sum": sf(one + two, 2), "raw": p}


def centrifuge() -> dict:
    """The book's exercise: a centrifuge at 7000 rpm comes to rest in 10 s. alpha = -omega0 / t; turn = mean omega
    times t (the book prints no answer)."""
    c = data(10)["centrifuge_dna"]
    w0 = c["rpm"] * 2 * math.pi / 60
    th = 0.5 * w0 * c["t"]
    return {"rpm": g(c["rpm"]), "t": g(c["t"]), "w0": sf(w0, 3), "a": sf(-w0 / c["t"], 3), "th": sf(th, 3),
            "rev": sf(th / (2 * math.pi), 3)}


def spec() -> dict:
    re, pr, ce = reel(), propeller(), centrifuge()
    p = pr["raw"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("same equations as straight-line motion, with new letters.",
              "a fan switched on speeds up steadily: how could we find how many turns it makes? (Like distance "
              "with constant acceleration.)", "x → θ, v → ω, a → α."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("four equations, pick the one with your unknown.", "what stays constant in this section? (α.)",
               "constant α only."),
              [T("Write the rotation equations for constant α."), T("Pick the right equation for the unknown."),
               T("Read α and Δθ from an ω–t graph.")]),

        slide("k01", "concepts", "Average angular velocity", 3,
              ("with constant α, the average is halfway between start and end.", "start at 0, end at 10 rad/s: "
               "average? (5 rad/s.)", "average × time = angle."),
              [EQ("\\bar{\\omega} = \\frac{\\omega_0 + \\omega_f}{2}"),
               EQ("\\theta_f = \\theta_0 + \\bar{\\omega}\\,t"),
               T("Only when α is constant.", "c_avg")]),
        slide("k02", "concepts", "Velocity and angle with time", 3,
              ("the same as v = v₀ + at and x = x₀ + v₀t + ½at².", "which one gives the angle? (The second.)",
               "copy the straight-line equations."),
              [EQ("\\omega_f = \\omega_0 + \\alpha t"),
               EQ("\\theta_f = \\theta_0 + \\omega_0 t + \\tfrac{1}{2}\\alpha t^2"),
               T("Units: rad, rad/s, rad/s², s.", "c_eqs")]),
        slide("k03", "concepts", "Without the time", 3,
              ("use it when t is not given and not asked.", "which equation has no t? (This one.)",
               "pick the equation without the quantity you lack."),
              [EQ("\\omega_f^2 = \\omega_0^2 + 2\\alpha\\,\\Delta\\theta"),
               T("Same α and ω signs: speeding up. Opposite: slowing.", "c_eqs"),
               T("List knowns and unknowns, then choose.", "c_eqs")]),
        slide("k04", "concepts", "Reading an ω–t graph", 2,
              ("slope and area, as with v–t graphs.", "a flat line: what is α? (Zero.)",
               "slope = α; area = Δθ."),
              [T("Slope of ω against $t$: α.", "c_graph"),
               T("Area under ω against $t$: Δθ.", "c_graph")], diagram="d_area"),

        slide("e1a", "example", "Example 1: a fishing reel", 2,
              ("the book's reel; a fish pulls the line and spins it up from rest.", "which two equations? (ω = αt "
               "and θ = ½αt².)", "start from rest."),
              [T(f"A reel starts at rest and speeds up at ${re['a']}\\;\\mathrm{{rad/s}}^2$ for {re['t']} s."),
               T("(a) Find its final angular velocity."),
               T("(b) How many turns does it make?")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"{re['w']} rad/s is about {re['rpm']} rpm.", "why divide by 2π? (Radians to turns.)",
               "ω = αt, θ = ½αt²."),
              [EQ(f"\\omega_f = \\alpha t = ({re['a']})({re['t']}) = {re['w']}\\;\\mathrm{{rad/s}}", answer=True),
               EQ(f"\\theta = \\tfrac{{1}}{{2}}\\alpha t^2 = \\tfrac{{1}}{{2}}({re['a']})({re['t']})^2 = {re['th']}"
                  "\\;\\mathrm{rad}"),
               EQ(f"\\frac{{{re['th']}}}{{2\\pi}} = {re['rev']}\\;\\mathrm{{turns}}", answer=True)]),

        slide("e2a", "example", "Example 2: the reel stops", 2,
              ("the book's follow-up: the reel is braked.", "is α positive or negative now? (Negative.)",
               "ω_f = ω₀ + αt."),
              [T(f"The reel of Example 1, spinning at {re['w']} rad/s, slows at ${re['stop']}\\;\\mathrm{{rad/s}}^2$."),
               T("How long does it take to stop?")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("solve ω_f = ω₀ + αt for t with ω_f = 0.", "a gentler brake would take longer or shorter? (Longer.)",
               "t = (0 − ω₀)/α."),
              [EQ(f"t = \\frac{{\\omega_f - \\omega_0}}{{\\alpha}} = \\frac{{0 - {re['w']}}}{{{re['stop']}}} = "
                  f"{re['ts']}\\;\\mathrm{{s}}", answer=True)]),

        slide("e3a", "example", "Example 3: a propeller slowing", 2,
              ("the book's propeller graph: a straight line down to zero.", "is α constant? (Yes: straight line.)",
               "slope, then area."),
              [T(f"A propeller's ω falls steadily from {pr['w0']} rad/s to 0 in {pr['t']} s."),
               T("(a) Find α. (b) Find the angle it turns."),
               T("Check both with the equations.")], diagram="d_prop"),
        slide("e3b", "example", "Example 3: solution", 3,
              ("the graph and the equation must agree.", "what shape is the area? (A triangle.)",
               "slope = α, area = Δθ."),
              [EQ(f"\\alpha = \\frac{{0 - {pr['w0']}}}{{{pr['t']}}} = {pr['a']}\\;\\mathrm{{rad/s}}^2", answer=True),
               EQ(f"\\Delta\\theta = \\tfrac{{1}}{{2}}({pr['w0']})({pr['t']}) = {pr['area']}\\;\\mathrm{{rad}}",
                  answer=True),
               T("Check:"),
               EQ(f"\\omega_0 t + \\tfrac{{1}}{{2}}\\alpha t^2 = {pr['one']} + ({pr['two']}) = {pr['sum']}"
                  "\\;\\mathrm{rad}")], diagram="d_prop"),

        slide("y01", "example", "Your turn: a lab centrifuge", 2,
              ("the book's exercise; it gives no answer, so we work it out.", "which equation for the angle without "
               "α? (Average ω × t.)", "rpm to rad/s first."),
              [T(f"A centrifuge spinning at {ce['rpm']} rpm comes to rest in {ce['t']} s."),
               T("(a) Find its angular acceleration."), T("(b) Find the angle it turns while stopping.")]),
        slide("y02", "example", "Your turn: answer", 3,
              (f"that is about {ce['rev']} turns.", "why negative? (It slows down.)", "average ω × t."),
              [EQ(f"\\omega_0 = ({ce['rpm']})\\frac{{2\\pi}}{{60}} = {ce['w0']}\\;\\mathrm{{rad/s}}"),
               EQ(f"\\alpha = \\frac{{0 - {ce['w0']}}}{{{ce['t']}}} = {ce['a']}\\;\\mathrm{{rad/s}}^2", answer=True),
               EQ(f"\\Delta\\theta = \\frac{{{ce['w0']} + 0}}{{2}}({ce['t']}) = {ce['th']}\\;\\mathrm{{rad}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: linking rotation to the motion of each point.", "which equation has no time? (ω² = ω₀² + "
               "2αΔθ.)", "straight-line equations, new letters."),
              [T("$\\omega_f = \\omega_0 + \\alpha t$; $\\theta_f = \\theta_0 + \\omega_0 t + \\tfrac{1}{2}\\alpha t^2$."),
               T("$\\omega_f^2 = \\omega_0^2 + 2\\alpha\\Delta\\theta$; $\\bar{\\omega} = (\\omega_0 + \\omega_f)/2$."),
               T("ω–t graph: slope α, area Δθ.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "fishing reel and propeller; the exercise is the book's centrifuge.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Derive the kinematic equations for rotational motion with constant angular acceleration.",
                   "Select from the kinematic equations for rotational motion with constant angular acceleration "
                   "the appropriate equations to solve for unknowns in the analysis of systems undergoing fixed-axis "
                   "rotation.",
                   "Use solutions found with the kinematic equations to verify the graphical analysis of fixed-axis "
                   "rotation with constant angular acceleration."],
                  slides,
                  [claim("c_avg", "With constant angular acceleration the average angular velocity is (omega0 + "
                                  "omega_f)/2 and theta_f = theta_0 + omega_bar t."),
                   claim("c_eqs", "Constant alpha: omega_f = omega_0 + alpha t; theta_f = theta_0 + omega_0 t + "
                                  "alpha t^2/2; omega_f^2 = omega_0^2 + 2 alpha Delta theta."),
                   claim("c_graph", "On an omega-t graph the slope is alpha and the area under the curve is the "
                                    "angular displacement.")],
                  [drawing("d_area", "graph", "Constant α: ω grows in a straight line; the area under it is Δθ.",
                           curves=[["", [0, 4], [1, 3], "red"]], dashed=[[4, 0, 4, 3]],
                           xticks=[[4, "$t$"]], yticks=[[1, "$\\omega_0$"], [3, "$\\omega_f$"]],
                           ylabel="$\\omega$"),
                   drawing("d_prop", "graph", "The propeller's ω falls steadily to zero.",
                           curves=[["", [0, p["t"]], [p["w0"], 0], "red"]],
                           xticks=[[p["t"], pr["t"]]], yticks=[[p["w0"], pr["w0"]]],
                           xlabel="$t$ (s)", ylabel="$\\omega$ (rad/s)")])
