"""6.05 Friction, Part 2 (OpenStax 6.2). Our own words and drawings. Book values come from
assets/up1/data/ch06.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "6.05"
TITLE = "Friction (Part 2)"
G = data(6)["g"]


def skier() -> dict:
    """The book's Example 1 here: 62 kg skier on a 25 deg slope, friction 45.0 N. The book also says 'constant
    velocity', which would need f = m g sin(theta) (mu_k = tan theta); with 45.0 N she speeds up instead."""
    s = data(6)["skier_mu"]
    c = math.cos(math.radians(s["deg"]))
    sn = math.sin(math.radians(s["deg"]))
    N = s["m"] * G * c
    return {"fsteady": sf(s["m"] * G * sn, 3), "gs": sf(G * sn, 3), "fm": sf(s["f"] / s["m"], 2),
            "acc": sf(G * sn - s["f"] / s["m"], 2),"m": g(s["m"]), "deg": g(s["deg"]), "f": sf(s["f"], 3), "g": sf(G, 3), "cos": sf(c, 3), "N": sf(N, 3),
            "mu": sf(s["f"] / N, 2), "tan": sf(math.tan(math.radians(s["deg"])), 3)}


def truck() -> dict:
    """The book's Example 3 here: 50.0 kg crate on a truck bed, mu_s = 0.400, mu_k = 0.300; truck a = 2.00, 5.00."""
    t = data(6)["truck"]
    N = t["m"] * G
    fmax, fk = t["mus"] * N, t["muk"] * N
    a1, a2 = t["a"]
    need1, need2 = t["m"] * a1, t["m"] * a2
    assert need1 <= fmax < need2
    ac = fk / t["m"]
    return {"m": sf(t["m"], 3), "mus": sf(t["mus"], 3), "muk": sf(t["muk"], 3), "a1": sf(a1, 3), "a2": sf(a2, 3),
            "N": sf(N, 3), "fmax": sf(fmax, 3), "n1": sf(need1, 3), "n2": sf(need2, 3), "fk": sf(fk, 3),
            "ac": sf(ac, 3), "rel": sf(ac - a2, 3)}


def snowboard() -> dict:
    """The book's Example 4 here: 13 deg slope, mu_k = 0.20 (the working misprints 0.520). a = g(sin - mu cos).
    Its exercise: a 10.0 deg slope (mu_k assumed the same)."""
    s = data(6)["snowboard"]
    a = lambda d: G * (math.sin(math.radians(d)) - s["muk"] * math.cos(math.radians(d)))  # noqa: E731
    return {"deg": g(s["deg"]), "mu": sf(s["muk"], 2), "g": sf(G, 3), "a": sf(a(s["deg"]), 2),
            "deg2": sf(s["deg2"], 3), "a2": sf(a(s["deg2"]), 2), "a2m": sf(abs(a(s["deg2"])), 2),
            "crit": sf(math.degrees(math.atan(s["muk"])), 3)}


def spec() -> dict:
    sk, tr, sb = skier(), truck(), snowboard()
    slides = [
        slide("s01", "intro", TITLE, 2, ("friction on slopes, and friction that speeds things up.", "how could friction "
              "make a crate speed up? (A truck bed drags it along.)", "friction on slopes and beds."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("tilted axes again, now with friction.", "on a slope, what is N? (mg cos θ.)", "slope plus friction."),
              [T("Solve friction problems on slopes."), T("Measure μ from a steady slide."),
               T("Decide whether static friction can hold, or the object slips.")]),

        slide("k01", "concepts", "Friction on a slope", 3,
              ("across the slope N balances mg cos θ; along it, friction fights mg sin θ.", "on a steeper slope, is "
               "friction bigger or smaller? (Smaller: N is smaller.)", "tilt the axes."),
              [EQ("N = mg\\cos\\theta, \\quad f_k = \\mu_k mg\\cos\\theta"),
               EQ("a = g(\\sin\\theta - \\mu_k\\cos\\theta)"),
               T("Down the slope is positive here.", "c_slope"),
               T("If $a$ comes out negative, the object slows down.", "c_slope")], diagram="d_slope"),
        slide("k02", "concepts", "Measuring μ with a slope", 3,
              ("tilt until it slides steadily; then mg sin θ = μ_k mg cos θ.", "a coin slides steadily on a book "
               "tilted 20°: μ_k? (tan 20°.)", "μ = tan θ."),
              [EQ("\\mu_k mg\\cos\\theta = mg\\sin\\theta \\;\\Rightarrow\\; \\mu_k = \\tan\\theta"),
               T("Steady sliding: the net force is zero.", "c_tan"),
               T("It takes a steeper slope to start it: $\\mu_s > \\mu_k$.", "c_tan")]),
        slide("k03", "concepts", "Static friction can drive motion", 3,
              ("the truck bed drags the crate forward by static friction, up to its limit.", "brake hard with a box "
               "on the seat: what happens? (It slides forward.)", "friction can push forward."),
              [T("Static friction can speed an object up, as on a truck bed.", "c_drive"),
               T("It can supply at most $\\mu_sN$.", "c_drive"),
               T("If more is needed, the object slips and $f_k = \\mu_kN$.", "c_drive")]),
        slide("k04", "concepts", "Why N, not area?", 2,
              ("only the high spots touch; pressing harder makes more of them touch.", "does a wide tyre have more "
               "friction than a narrow one, same car? (About the same.)", "true contact grows with N."),
              [T("Only tiny high spots of the surfaces actually touch.", "c_area"),
               T("Pressing harder makes more of them touch, so friction grows with $N$.", "c_area"),
               T("So a wide tyre and a narrow one grip about the same.", "c_area")]),

        slide("e1a", "example", "Example 1: a skier on a slope", 2,
              ("the book's first example here.", "what does friction depend on? (N, not the weight.)", "f over N."),
              [T(f"A {sk['m']} kg skier slides down a {sk['deg']}° slope."),
               T(f"Friction on the skier is {sk['f']} N."),
               T("Find the coefficient of kinetic friction.")], diagram="d_ski"),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"the book also says 'constant velocity', which would need f = {sk['fsteady']} N (μ_k = tan "
               f"{sk['deg']}° = {sk['tan']}); with {sk['f']} N she speeds up at {sk['gs']} − {sk['fm']} = "
               f"{sk['acc']} m/s².", "why use N and not the weight? "
               "(Only the part of the weight into the slope presses on it.)", "f over N."),
              [EQ("N = mg\\cos\\theta"),
               EQ(f"N = ({sk['m']})({sk['g']})({sk['cos']}) = {sk['N']}\\;\\mathrm{{N}}"),
               EQ(f"\\mu_k = \\frac{{f_k}}{{N}} = \\frac{{{sk['f']}}}{{{sk['N']}}} = {sk['mu']}", answer=True)],
              diagram="d_ski"),

        slide("e2a", "example", "Example 2: a crate on a truck", 2,
              ("the book's third example here.", "which friction acts if it does not slip? (Static.)",
               "how much is needed, how much is available?"),
              [T(f"A {tr['m']} kg crate sits on a truck bed: $\\mu_s = {tr['mus']}$, $\\mu_k = {tr['muk']}$."),
               T(f"The truck speeds up at (a) {tr['a1']} m/s² and (b) {tr['a2']} m/s²."),
               T("Find the friction on the crate in each case.")]),
        slide("e2b", "example", "Example 2: solution", 4,
              (f"in (b) the crate slides back at {tr['rel'].lstrip('-')} m/s² relative to the truck.", "what force speeds up the "
               "crate? (Friction from the bed.)", "needed versus available."),
              [EQ(f"f_s(\\mathrm{{max}}) = ({tr['mus']})({tr['N']}) = {tr['fmax']}\\;\\mathrm{{N}}"),
               EQ(f"(a)\\;\\; \\mathrm{{need}}\\; ma = {tr['n1']}\\;\\mathrm{{N}}: \\; f_s = {tr['n1']}\\;\\mathrm{{N}}",
                  answer=True),
               EQ(f"(b)\\;\\; \\mathrm{{need}}\\; {tr['n2']}\\;\\mathrm{{N}} > {tr['fmax']}\\;\\mathrm{{N}}"),
               EQ(f"f_k = ({tr['muk']})({tr['N']}) = {tr['fk']}\\;\\mathrm{{N}}", answer=True),
               T(f"In (b) the crate's acceleration is {tr['ac']} m/s².")]),

        slide("e3a", "example", "Example 3: a snowboarder", 2,
              ("the book's fourth example here.", "does the mass matter? (No, it cancels.)", "a = g(sin − μ cos)."),
              [T(f"A snowboarder goes down a {sb['deg']}° slope with $\\mu_k = {sb['mu']}$."),
               T("Find the acceleration.")]),
        slide("e3b", "example", "Example 3: solution", 2,
              (f"the book's working shows 0.520 by mistake; the given μ_k = {sb['mu']} gives its answer.",
               "which term wins? (sin, barely.)", "a = g(sin − μ cos)."),
              [EQ(f"a = ({sb['g']})(\\sin {sb['deg']}^\\circ - {sb['mu']}\\cos {sb['deg']}^\\circ)"),
               EQ(f"a = {sb['a']}\\;\\mathrm{{m/s^2}}", answer=True),
               T("Down the slope.")]),

        slide("y01", "example", "Your turn: a gentler slope", 2,
              (f"the book's exercise; we keep μ_k = {sb['mu']}.", "will it speed up? (Check the sign.)",
               "same formula."),
              [T(f"The same snowboarder, already moving, rides onto a {sb['deg2']}° slope."),
               T("Find the acceleration.")]),
        slide("y02", "example", "Your turn: answer", 2,
              (f"below about {sb['crit']}° (where tan θ = μ_k) the board slows down.", "what does the minus sign mean? "
               "(Slowing down.)", "negative means slowing."),
              [EQ(f"a = ({sb['g']})(\\sin {sb['deg2']}^\\circ - {sb['mu']}\\cos {sb['deg2']}^\\circ) = {sb['a2']}\\;"
                  "\\mathrm{m/s^2}", answer=True),
               T(f"Its speed drops by {sb['a2m']} m/s each second.")]),

        slide("z01", "close", "Summary", 2,
              ("next: centripetal force.", "what does μ_k = tan θ need? (Steady sliding.)", "slopes and limits."),
              [T("On a slope: $N = mg\\cos\\theta$; $a = g(\\sin\\theta - \\mu_k\\cos\\theta)$."),
               T("Steady sliding gives $\\mu_k = \\tan\\theta$."),
               T("Static friction can push things forward, up to $\\mu_sN$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's skier, "
               "truck and snowboarder, and its follow-up exercise.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Solve friction problems on inclines.",
                   "Find a coefficient of kinetic friction from steady sliding.",
                   "Decide whether static friction can hold an object or it slips."],
                  slides,
                  [claim("c_slope", "On an incline N = m g cos(theta) and, with kinetic friction, "
                                    "a = g(sin(theta) - mu_k cos(theta)); a negative value means slowing down."),
                   claim("c_tan", "Sliding at constant velocity on an incline gives mu_k = tan(theta)."),
                   claim("c_drive", "Static friction can accelerate an object, up to mu_s N; beyond that it slips."),
                   claim("c_area", "Friction depends on the normal force, not the apparent area, because only high "
                                   "spots touch.")],
                  [drawing("d_slope", "incline", "On a slope: weight, normal force and kinetic friction up the slope.",
                           theta=25, angle_text="$\\theta$",
                           forces=[["$\\vec{w}$", "weight", 1.0, "red"], ["$\\vec{N}$", "normal", 0.85, "blue"],
                                   ["$\\vec{f}_k$", "up", 0.5, "grey"]]),
                   drawing("d_ski", "incline", "The skier: weight, normal force and friction.",
                           theta=float(data(6)["skier_mu"]["deg"]),
                           forces=[["$\\vec{w}$", "weight", 1.0, "red"], ["$\\vec{N}$", "normal", 0.9, "blue"],
                                   ["$\\vec{f}$", "up", 0.15, "grey"]])])
