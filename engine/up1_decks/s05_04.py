"""5.04 Newton's Second Law (OpenStax 5.3). Our own words and drawings. Book values come from
assets/up1/data/ch05.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks import vec
from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "5.04"
TITLE = "Newton's Second Law"


def mower() -> dict:
    """The book's Example 5.2: 51 N net force on a 24 kg mower."""
    m = data(5)["mower"]
    return {"F": g(m["F"]), "m": g(m["m"]), "a": sf(m["F"] / m["m"], 2)}


def sled() -> dict:
    """The book's Example 5.4: four rockets, m = 2100 kg, a = 49 m/s^2, friction 650 N. 4T - f = ma."""
    s = data(5)["sled"]
    total = s["m"] * s["a"] + s["f"]
    return {"m": g(s["m"]), "a": g(s["a"]), "f": g(s["f"]), "n": g(s["n"]), "ma": sci(s["m"] * s["a"], 3),
            "total": sci(total, 2), "each": sci(total / s["n"], 2)}


def four() -> dict:
    """The book's Example 5.7: 4.0 kg particle; F1 = 10.0 N at 30 deg, F2 = 40.0 N down, F3 = 5.0 N left,
    F4 = 2.0 N up. The book prints |a| = 8.4 from rounded parts; unrounded parts give 8.30 m/s^2."""
    f = data(5)["four_forces"]
    th = math.radians(f["F1_deg"])
    fx = f["F1"] * math.cos(th) - f["F3_left"]
    fy = f["F1"] * math.sin(th) + f["F4_up"] - f["F2_down"]
    ax, ay = fx / f["m"], fy / f["m"]
    ang = math.degrees(math.atan2(ay, ax)) % 360
    big = max(f["F1"], f["F2_down"], f["F3_left"], f["F4_up"])
    L = lambda v: 0.3 + 0.7 * v / big  # noqa: E731  (arrow length grows with the force; schematic)
    return {"m": sf(f["m"], 2), "F1": sf(f["F1"], 3), "deg": g(f["F1_deg"]), "F2": sf(f["F2_down"], 3),
            "F3": sf(f["F3_left"], 2), "F4": sf(f["F4_up"], 2), "fx": sf(fx, 3), "fy": sf(fy, 3),
            "ax": sf(ax, 3), "ay": sf(ay, 3), "mag": sf(math.hypot(ax, ay), 3), "ang": sf(ang, 3), "below": sf(360 - ang, 3),
            "book": sf(f["book_mag"], 2),
            "fbd": [["$\\vec{F}_1$", f["F1_deg"], L(f["F1"]), "blue"], ["$\\vec{F}_2$", -90, L(f["F2_down"]), "blue"],
                    ["$\\vec{F}_3$", 180, L(f["F3_left"]), "blue"], ["$\\vec{F}_4$", 90, L(f["F4_up"]), "blue"]]}


def soccer() -> dict:
    """The book's Example 5.5: 0.400 kg ball, a = (3.00 i + 7.00 j) m/s^2."""
    s = data(5)["soccer"]
    a = tuple(s["a"])
    F = vec.mul(s["m"], a)
    return {"m": sf(s["m"], 3), "a": vec.vtex(a, dp=2, unit="m/s^2"), "F": vec.vtex(F, dp=2, unit="N"),
            "mag": sf(vec.mag(F), 3), "ang": sf(vec.angle(F), 3)}


def spec() -> dict:
    m, s, f, y = mower(), sled(), four(), soccer()
    slides = [
        slide("s01", "intro", TITLE, 2, ("the law that links force, mass and acceleration.", "push an empty cart and a "
              "full one equally: which speeds up more? (The empty one.)", "force makes acceleration."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one equation, used along each axis.", "what is the unit of force? (The newton.)", "F = ma."),
              [T("Tell outside forces from inside forces."), T("State and use Newton's second law."),
               T("Use it in component form."), T("Relate force to change of momentum.")]),

        slide("k01", "concepts", "Force, mass and acceleration", 3,
              ("a bigger net force gives more acceleration; more mass gives less.", "the same push on a ball and on "
               "a car: which accelerates more? (The ball.)", "push harder, faster change."),
              [T("Acceleration is in the direction of the net force.", "c_law"),
               EQ("a \\propto F_{net}, \\quad a \\propto \\frac{1}{m}"),
               EQ("\\vec{F}_{net} = \\sum\\vec{F} = m\\vec{a}")]),
        slide("k02", "concepts", "Choose the system first", 3,
              ("only forces from outside the system change its motion.", "can you lift yourself by your belt? (No: "
               "an inside force.)", "outside forces only."),
              [T("External forces act on the system from outside.", "c_sys"),
               T("Internal forces act between its parts and cancel.", "c_sys"),
               T("Pick the system before listing forces.", "c_sys")]),
        slide("k03", "concepts", "One axis at a time", 3,
              ("the vector equation is three ordinary equations.", "if the x forces balance, what is a_x? (Zero.)",
               "per axis."),
              [EQ("\\sum F_x = ma_x, \\quad \\sum F_y = ma_y, \\quad \\sum F_z = ma_z"),
               T("Each axis is solved on its own.", "c_comp")]),
        slide("k04", "concepts", "Newton's own form: momentum", 2,
              ("momentum is mass times velocity; force is its rate of change.", "which has more momentum, a train at "
               "10 m/s or at 2 m/s? (At 10 m/s.)", "force changes momentum."),
              [EQ("\\vec{p} = m\\vec{v}"),
               EQ("\\vec{F}_{net} = \\frac{d\\vec{p}}{dt} = m\\frac{d\\vec{v}}{dt} = m\\vec{a}"),
               T("The last step holds when the mass is constant.", "c_mom")]),

        slide("e1a", "example", "Example 1: pushing a lawn mower", 2,
              ("the book's Example 5.2; the net force is given.", "which way does it accelerate? (Along the net "
               "force.)", "a = F/m."),
              [T(f"The net force on a {m['m']} kg mower is {m['F']} N, horizontal."),
               T("Find its acceleration.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("divide the net force by the mass.", "is that a big acceleration? (About a fifth of g.)", "a = F/m."),
              [EQ(f"a = \\frac{{F_{{net}}}}{{m}} = \\frac{{{m['F']}}}{{{m['m']}}} = {m['a']}\\;\\mathrm{{m/s^2}}",
                  answer=True),
               T("In the direction of the net force.")]),

        slide("e2a", "example", "Example 2: a rocket sled", 2,
              ("the book's Example 5.4.", "which forces are horizontal? (Thrust and friction.)",
               "net force = ma, solve for thrust."),
              [T(f"{s['n']} rockets, each with thrust $T$, push a {s['m']} kg sled."),
               T(f"Friction is {s['f']} N; the acceleration is {s['a']} m/s²."),
               T("Find the thrust of each rocket.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("weight and normal force cancel; only the horizontal forces matter.", "why add the friction? (The "
               "rockets must beat it too.)", "net force = ma."),
              [EQ(f"{s['n']}T - f = ma"),
               EQ(f"{s['n']}T = ({s['m']})({s['a']}) + {s['f']} = {s['total']}\\;\\mathrm{{N}}", answer=True),
               EQ(f"T = {s['each']}\\;\\mathrm{{N}}", answer=True)]),

        slide("e3a", "example", "Example 3: four forces on a particle", 2,
              ("the book's Example 5.7.", "which forces have both x and y parts? (Only F₁.)", "split, then add."),
              [T(f"A {f['m']} kg particle feels four forces:"),
               T(f"$F_1 = {f['F1']}$ N at {f['deg']}° above +x."),
               T(f"$F_2 = {f['F2']}$ N down; $F_3 = {f['F3']}$ N left."),
               T(f"$F_4 = {f['F4']}$ N up."),
               T("Find its acceleration.")], diagram="d_four"),
        slide("e3b", "example", "Example 3: solution", 4,
              (f"unrounded parts give {f['mag']} m/s²; the book rounds the parts first and prints {f['book']}.",
               "why is a_y negative? (The 40 N pull down wins.)", "per axis, then combine."),
              [EQ(f"a_x = \\frac{{{f['F1']}\\cos {f['deg']}^\\circ - {f['F3']}}}{{{f['m']}}} = {f['ax']}\\;"
                  "\\mathrm{m/s^2}"),
               EQ(f"a_y = \\frac{{{f['F1']}\\sin {f['deg']}^\\circ + {f['F4']} - {f['F2']}}}{{{f['m']}}} = {f['ay']}"
                  "\\;\\mathrm{m/s^2}"),
               EQ(f"a = {f['mag']}\\;\\mathrm{{m/s^2}}, \\quad {f['ang']}^\\circ", answer=True),
               T(f"That is {f['below']}° below +x.")], diagram="d_four"),

        slide("y01", "example", "Your turn: kicking a ball", 2,
              ("the book's Example 5.5.", "which way does the force point? (Along a.)", "F = ma, per part."),
              [T(f"A {y['m']} kg ball has acceleration"),
               EQ(f"\\vec{{a}} = {y['a']}"),
               T("Find the net force, its size and direction.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("multiply each part by the mass.", "is the angle the same as a's? (Yes.)", "F = ma."),
              [EQ(f"\\vec{{F}}_{{net}} = {y['F']}", answer=True),
               EQ(f"F_{{net}} = {y['mag']}\\;\\mathrm{{N}}, \\quad \\theta = {y['ang']}^\\circ", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: mass and weight.", "what does doubling the mass do to a? (Halves it.)", "F = ma."),
              [T("$\\vec{F}_{net} = m\\vec{a}$, outside forces only."), T("Use it one axis at a time."),
               T("$\\vec{F}_{net} = d\\vec{p}/dt$; for constant mass, $m\\vec{a}$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 5.2, 5.4, 5.5 and 5.7.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Distinguish between external and internal forces.",
                   "Describe Newton's second law of motion.",
                   "Explain the dependence of acceleration on net force and mass.",
                   "Use the component form of the second law.",
                   "Relate force to the rate of change of momentum."],
                  slides,
                  [claim("c_law", "Acceleration is in the direction of the net external force, proportional to it and "
                                  "inversely proportional to mass: F_net = m a."),
                   claim("c_sys", "External forces act from outside the system; internal forces cancel."),
                   claim("c_comp", "The second law holds along each axis separately."),
                   claim("c_mom", "The net force equals the rate of change of momentum p = m v; for constant mass "
                                  "this is m a.")],
                  [drawing("d_four", "fbd", "The four forces on the particle (lengths grow with size).",
                           forces=f["fbd"], axes=["$x$", "$y$"])])
