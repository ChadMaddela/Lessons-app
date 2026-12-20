"""5.07 Common Forces (OpenStax 5.6). Our own words and drawings. Book values come from
assets/up1/data/ch05.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "5.07"
TITLE = "Common Forces"


def skier() -> dict:
    """The book's Example 5.12: 60.0 kg skier on a 25 deg slope; (a) no friction, (b) friction 45.0 N."""
    s = data(5)["skier"]
    th = math.radians(s["deg"])
    a1 = s["g"] * math.sin(th)
    a2 = (s["m"] * s["g"] * math.sin(th) - s["f"]) / s["m"]
    return {"m": sf(s["m"], 3), "deg": g(s["deg"]), "f": sf(s["f"], 3), "g": sf(s["g"], 3), "a1": sf(a1, 3),
            "wx": sf(s["m"] * s["g"] * math.sin(th), 4), "a2": sf(a2, 3)}


def hanging() -> dict:
    """The book's Figure 5.7.4: a 5.00 kg mass hanging still on a rope: T = mg."""
    h = data(5)["hanging"]
    return {"m": sf(h["m"], 3), "g": sf(h["g"], 3), "T": sf(h["m"] * h["g"], 3)}


def tightrope() -> dict:
    """The book's Example 5.13: 70.0 kg walker, the wire dips 5.0 deg each side. 2T sin(th) = mg.
    The book uses sin 5.0 deg = 0.0872 and gets 3930 N; unrounded gives 3940 N."""
    t = data(5)["tightrope"]
    w = t["m"] * t["g"]
    s = math.sin(math.radians(t["deg"]))
    T_ = w / (2 * s)
    return {"m": sf(t["m"], 3), "deg": sf(t["deg"], 2), "w": sf(w, 3), "s": sf(s, 4), "T": sf(T_, 3), "bs": g(t["book_sin"]),
            "book": sf(w / (2 * t["book_sin"]), 3), "ratio": sf(T_ / w, 1)}


def safe() -> dict:
    """The book's Exercise 5.8: 1150 N along a frictionless 17 deg ramp pushes a 250 kg safe up; then friction 120 N."""
    s = data(5)["safe"]
    wx = s["m"] * s["g"] * math.sin(math.radians(s["deg"]))
    return {"F": f"{s['F']:,}", "Fp": g(s["F"]), "deg": g(s["deg"]), "m": g(s["m"]), "f": g(s["f"]),
            "wx": sf(wx, 4), "a1": sf((s["F"] - wx) / s["m"], 3), "a2": sf((s["F"] - wx - s["f"]) / s["m"], 3)}


def spec() -> dict:
    sk, h, tr, y = skier(), hanging(), tightrope(), safe()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a few forces show up in almost every problem.", "name a force acting on "
              "you now. (Weight, the chair pushing up.)", "the usual suspects."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("learn each force's direction and its formula.", "which way does a normal force point? "
               "(Straight out of the surface.)", "know the usual forces."),
              [T("Find normal forces, on flat ground and on slopes."), T("Find tension in ropes."),
               T("Use Hooke's law for springs."), T("Tell real forces from fictitious ones.")]),

        slide("k01", "concepts", "Normal force", 3,
              ("a surface pushes back, at right angles to itself.", "on a slope, is N bigger or smaller than the "
               "weight? (Smaller.)", "the push of a surface."),
              [T("A surface pushes on a load at right angles to itself.", "c_normal"),
               T("Flat ground, no other up-down forces: $N = mg$.", "c_normal"),
               T("On a slope: $N = mg\\cos\\theta$.", "c_normal"),
               T("Along the slope: $w_x = mg\\sin\\theta$.", "c_normal")], diagram="d_slope"),
        slide("k02", "concepts", "Tension", 3,
              ("a rope can only pull, along its own length.", f"a {h['m']} kg mass hangs still: the tension? "
               f"({h['T']} N.)", "ropes pull along themselves."),
              [T("A rope, cable or chain pulls along its length; it cannot push.", "c_tension"),
               T("Over a smooth pulley the tension keeps its size; only its direction turns.", "c_tension"),
               T(f"For a {h['m']} kg mass hanging still:"),
               EQ(f"T = mg = ({h['m']})({h['g']}) = {h['T']}\\;\\mathrm{{N}}"),
 ]),
        slide("k03", "concepts", "Springs: Hooke's law", 3,
              ("a spring pulls back toward its relaxed length.", "stretch a spring twice as far: the force? "
               "(Twice as big.)", "stretch more, pull more."),
              [EQ("F = -kx"),
               T("$x$ is measured from the relaxed length.", "c_spring"),
               T("$k$ is the stiffness, in N/m.", "c_spring"),
               T("The minus sign: the force opposes the stretch.", "c_spring")], diagram="d_spring"),
        slide("k04", "concepts", "Real and fictitious forces", 2,
              ("a real force has a source and a reaction pair.", "you lurch forward when a bus brakes: is a force "
               "pushing you? (No: the bus slows, you don't.)", "real forces have a source."),
              [T("A real force has a source and a third-law partner.", "c_fict"),
               T("Fictitious forces appear only in accelerating frames.", "c_fict"),
               T("The Earth's spin gives a small one: the Coriolis effect, seen in storms.", "c_fict")]),

        slide("e1a", "example", "Example 1: a skier on a slope", 2,
              ("the book's Example 5.12.", "which axes make this easy? (Along and across the slope.)",
               "tilt the axes."),
              [T(f"A {sk['m']} kg skier slides down a {sk['deg']}° slope."),
               T("(a) Find the acceleration with no friction."),
               T(f"(b) Find it with a friction force of {sk['f']} N.")], diagram="d_ski"),
        slide("e1b", "example", "Example 1: solution", 4,
              ("across the slope N and mg cos θ cancel; only the along-slope part pushes.", "does the mass matter in "
               "(a)? (No, it cancels.)", "along the slope only."),
              [T("(a) No friction: $a = g\\sin\\theta$."),
               EQ(f"a = ({sk['g']})\\sin {sk['deg']}^\\circ = {sk['a1']}\\;\\mathrm{{m/s^2}}",
                  answer=True),
               T("(b) With friction:"),
               EQ(f"a =\\frac{{mg\\sin\\theta - f}}{{m}} = \\frac{{{sk['wx']} - {sk['f']}}}{{{sk['m']}}}"),
               EQ(f"a = {sk['a2']}\\;\\mathrm{{m/s^2}}", answer=True),
               T("Both are down the slope.")], diagram="d_ski"),

        slide("e2a", "example", "Example 2: a tightrope", 2,
              ("the book's Example 5.13.", "will the tension be more or less than the weight? (Much more.)",
               "vertical parts hold the weight."),
              [T(f"A {tr['m']} kg walker stands in the middle of a wire."),
               T(f"Each half dips {tr['deg']}° below the horizontal."),
               T("Find the tension in the wire.")], diagram="d_rope"),
        slide("e2b", "example", "Example 2: solution", 4,
              (f"the book rounds sin {tr['deg']}° to {tr['bs']} and gets {tr['book']} N.", "why so big? (Only a small upward "
               "part of each pull holds the weight.)", "small angle, huge tension."),
              [T("Sideways parts cancel, so both halves have the same $T$."),
               EQ("2T\\sin\\theta = mg"),
               EQ(f"T = \\frac{{{tr['w']}}}{{2({tr['s']})}} = {tr['T']}\\;\\mathrm{{N}}", answer=True),
               T(f"About {tr['ratio']} times the walker's weight.")], diagram="d_rope"),

        slide("y01", "example", "Your turn: a safe up a ramp", 2,
              ("the book's Exercise 5.8.", "which part of the weight resists? (mg sin θ.)", "along the ramp."),
              [T(f"A {y['F']} N force along a {y['deg']}° ramp pushes a {y['m']} kg safe up it."),
               T("(a) Find the acceleration with no friction."),
               T(f"(b) Find it with {y['f']} N of friction.")]),
        slide("y02", "example", "Your turn: answers", 3,
              ("net force along the ramp, over the mass.", "what if the push were less than mg sin θ? (It would "
               "slide back.)", "along the ramp."),
              [EQ(f"mg\\sin\\theta = {y['wx']}\\;\\mathrm{{N}}"),
               EQ(f"(a)\\;\\; a = \\frac{{{y['Fp']} - {y['wx']}}}{{{y['m']}}} = {y['a1']}\\;\\mathrm{{m/s^2}}",
                  answer=True),
               EQ(f"(b)\\;\\; a = \\frac{{{y['Fp']} - {y['wx']} - {y['f']}}}{{{y['m']}}} = {y['a2']}\\;"
                  "\\mathrm{m/s^2}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: drawing free-body diagrams.", "what does a rope never do? (Push.)", "know each force."),
              [T("Normal force: at right angles to the surface."), T("Tension: along the rope, pulling only."),
               T("Spring: $F = -kx$."), T("Real forces have a source; fictitious ones do not.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the skier and tightrope are the "
               "book's Examples 5.12 and 5.13, the safe is its Exercise 5.8.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define normal and tension forces.",
                   "Distinguish between real and fictitious forces.",
                   "Apply Newton's laws of motion to solve problems involving a variety of forces."],
                  slides,
                  [claim("c_normal", "The normal force is perpendicular to the surface; N = m g on level ground and "
                                     "m g cos(theta) on an incline."),
                   claim("c_tension", "Tension pulls along a flexible connector, which cannot push; a frictionless "
                                      "pulley changes only its direction."),
                   claim("c_spring", "A spring's restoring force is F = -k x, with x measured from the relaxed "
                                     "position."),
                   claim("c_fict", "Real forces have a physical origin and a reaction; fictitious forces appear only in "
                                   "noninertial frames, such as the Coriolis effect.")],
                  [drawing("d_slope", "incline", "A block on a slope: weight and normal force.",
                           theta=30, angle_text="$\\theta$",
                           forces=[["$\\vec{w}$", "weight", 1.0, "red"], ["$\\vec{N}$", "normal", 0.85, "blue"]]),
                   drawing("d_spring", "spring_block", "A stretched spring pulls the block back toward x = 0.",
                           stretch=0.8),
                   drawing("d_ski", "incline", "The skier on the slope: weight, normal force and friction.",
                           theta=float(data(5)["skier"]["deg"]),
                           forces=[["$\\vec{w}$", "weight", 1.0, "red"], ["$\\vec{N}$", "normal", 0.9, "blue"],
                                   ["$\\vec{f}$", "up", 0.5, "grey"]]),
                   drawing("d_rope", "tightrope", "The walker's weight hangs from the middle; each half pulls along "
                           "itself (angle exaggerated).", theta=float(data(5)["tightrope"]["deg"]))])
