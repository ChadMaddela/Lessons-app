"""6.06 Centripetal Force (OpenStax 6.3). Our own words and drawings. Book values come from
assets/up1/data/ch06.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "6.06"
TITLE = "Centripetal Force"
G = data(6)["g"]


def flat() -> dict:
    """The book's Example 1 here: 900.0 kg car, r = 500.0 m, v = 25.00 m/s on a level curve. F = m v^2 / r;
    mu_s = v^2 / (r g)."""
    f = data(6)["flat_curve"]
    F = f["m"] * f["v"] ** 2 / f["r"]
    return {"m": sf(f["m"], 4), "r": sf(f["r"], 4), "v": sf(f["v"], 4), "F": f"{F:,.0f}", "Fp": f"{F:.0f}",
            "g": sf(G, 3), "mu": sf(f["v"] ** 2 / (f["r"] * G), 2)}


def banked() -> dict:
    """The book's Example 2 here: frictionless curve, r = 100.0 m, banked 31.0 deg. v = sqrt(r g tan th).
    The book uses tan 31.0 = 0.609 and gets 24.4 m/s, 'about 165 km/h'; exactly it is 24.3 m/s, about 87 km/h."""
    b = data(6)["banked"]
    tn = math.tan(math.radians(b["deg"]))
    v = math.sqrt(b["r"] * G * tn)
    return {"r": sf(b["r"], 4), "deg": sf(b["deg"], 3), "g": sf(G, 3), "tan": sf(tn, 3), "v": sf(v, 3),
            "kmh": sf(v * 3.6, 2), "btan": g(b["book_tan"]), "bv": g(b["book_v"]), "bkmh": g(b["book_kmh"])}


def turn() -> dict:
    """The book's exercise: 96.8 km/h on a flat curve of radius 182.9 m. mu_s = v^2 / (r g)."""
    t = data(6)["curve_turn"]
    v = t["v_kmh"] / 3.6
    return {"kmh": sf(t["v_kmh"], 3), "r": sf(t["r"], 4), "v": sf(v, 4), "g": sf(G, 3),
            "mu": sf(v * v / (t["r"] * G), 2)}


def spec() -> dict:
    f, b, y = flat(), banked(), turn()
    th = data(6)["banked"]["deg"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("to go round a curve, something must pull you toward the centre.", "what "
              "keeps a car on a curve? (Friction from the road.)", "a pull toward the centre."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the net force on circular motion points to the centre.", "is centripetal force a new kind of force? "
               "(No: a job some force does.)", "F = mv²/r."),
              [T("Find the centripetal force for circular motion."), T("Find the friction a flat curve needs."),
               T("Find the ideal speed on a banked curve."), T("Explain 'centrifugal' and Coriolis effects.")]),

        slide("k01", "concepts", "Centripetal force", 3,
              ("it is the net force toward the centre, supplied by some real force.", "a ball on a string goes round: "
               "which force is centripetal? (The tension.)", "net force to the centre."),
              [EQ("F_c = m\\frac{v^2}{r} = mr\\omega^2"),
               T("It points to the centre, at right angles to the velocity.", "c_fc"),
               T("Tension, gravity, friction or a normal force can supply it.", "c_fc"),
               T("More force, same speed: a tighter circle.", "c_fc")]),
        slide("k02", "concepts", "A flat curve", 3,
              ("on a level road only static friction points to the centre.", "does a heavier car need a rougher road? "
               "(No: the mass cancels.)", "friction does the turning."),
              [T("On a level curve, static friction supplies $F_c$.", "c_flat"),
               EQ("\\mu_s mg \\ge m\\frac{v^2}{r} \\;\\Rightarrow\\; \\mu_s \\ge \\frac{v^2}{rg}"),
               T("The mass cancels.", "c_flat")], diagram="d_flat"),
        slide("k03", "concepts", "A banked curve", 3,
              ("tilt the road so the normal force leans in and does the turning.", "why are race tracks banked? "
               "(To turn fast without relying on friction.)", "tilt the road."),
              [EQ("N\\sin\\theta = m\\frac{v^2}{r}, \\quad N\\cos\\theta = mg"),
               EQ("\\tan\\theta = \\frac{v^2}{rg}"),
               T("At this ideal speed no friction is needed.", "c_bank")], diagram="d_bank"),
        slide("k04", "concepts", "'Centrifugal' and Coriolis", 2,
              ("in a turning car you feel thrown out, but nothing pushes you; the car turns under you.",
               "which way do northern hurricanes spin? (Counter-clockwise.)", "feelings in a turning frame."),
              [T("'Centrifugal force' is felt only in a turning frame; it is fictitious.", "c_fict"),
               T("Seen from the ground, you simply tend to go straight.", "c_fict"),
               T("The Coriolis effect turns winds: hurricanes spin counter-clockwise in the north.", "c_fict")]),

        slide("e1a", "example", "Example 1: a car on a flat curve", 2,
              ("the book's first example here.", "which force does the turning? (Static friction.)",
               "F = mv²/r, then μ."),
              [T(f"A {f['m']} kg car takes a level curve of radius {f['r']} m at {f['v']} m/s."),
               T("Find the centripetal force, and the smallest $\\mu_s$ that works.")], diagram="d_flat"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("friction must supply the whole centripetal force.", "would a heavier car need more μ? (No.)",
               "mv²/r, then v²/rg."),
              [EQ(f"F_c = \\frac{{mv^2}}{{r}} = \\frac{{{f['m']} \\times {f['v']}^2}}{{{f['r']}}} = {f['Fp']}\\;\\mathrm{{N}}",
                  answer=True),
               EQ(f"\\mu_s = \\frac{{v^2}}{{rg}} = \\frac{{{f['v']}^2}}{{({f['r']})({f['g']})}} = {f['mu']}",
                  answer=True),
               T("Any road with a larger $\\mu_s$ will do.")]),

        slide("e2a", "example", "Example 2: a steeply banked curve", 2,
              ("the book's second example here; no friction.", "what does the turning? (The normal force's inward "
               "part.)", "tan θ = v²/rg."),
              [T(f"A frictionless curve of radius {b['r']} m is banked at {b['deg']}°."),
               T("Find the ideal speed.")], diagram="d_bank"),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"the book uses tan 31.0° = {b['btan']} and gets {b['bv']} m/s; it also says about {b['bkmh']} km/h, "
               f"which is a slip: it is about {b['kmh']} km/h.", "faster than ideal: which way would it slide? (Up the "
               "bank.)", "v = √(rg tan θ)."),
              [EQ("v = \\sqrt{rg\\tan\\theta}"),
               EQ(f"v = \\sqrt{{({b['r']})({b['g']})({b['tan']})}} = {b['v']}\\;\\mathrm{{m/s}}", answer=True),
               T(f"That is about {b['kmh']} km/h.")]),

        slide("y01", "example", "Your turn: a country curve", 2,
              ("the book's exercise; change km/h to m/s first.", "how? (Divide by 3.6.)", "v²/rg."),
              [T(f"A car takes a flat curve of radius {y['r']} m at {y['kmh']} km/h."),
               T("What is the smallest $\\mu_s$ that keeps it from slipping?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("convert, then the same formula.", "is that possible on dry concrete? (Yes, μ_s ≈ 1.)", "v²/rg."),
              [EQ(f"v = \\frac{{{y['kmh']}}}{{3.6}} = {y['v']}\\;\\mathrm{{m/s}}"),
               EQ(f"\\mu_s = \\frac{{{y['v']}^2}}{{({y['r']})({y['g']})}} = {y['mu']}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: drag and terminal speed.", "what supplies F_c on a flat curve? (Friction.)", "net force inward."),
              [T("$F_c = mv^2/r$, toward the centre, from some real force."),
               T("Flat curve: $\\mu_s \\ge v^2/rg$."), T("Banked curve: $\\tan\\theta = v^2/rg$."),
               T("'Centrifugal force' is felt only in a turning frame.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's flat "
               "and banked curves, and its exercise.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the equation for centripetal acceleration.",
                   "Apply Newton's second law to uniform circular motion.",
                   "Use circular motion concepts to solve problems involving banked curves.",
                   "Describe inertial forces and noninertial frames."],
                  slides,
                  [claim("c_fc", "The net force in uniform circular motion points to the centre: F_c = m v^2 / r; "
                                 "any force can supply it."),
                   claim("c_flat", "On an unbanked curve static friction supplies the centripetal force, so "
                                   "mu_s >= v^2 / (r g), independent of mass."),
                   claim("c_bank", "On an ideally banked curve tan(theta) = v^2 / (r g) and no friction is needed."),
                   claim("c_fict", "Centrifugal force is a fictitious force of rotating frames; the Coriolis effect "
                                   "deflects winds, so northern hurricanes rotate counterclockwise.")],
                  [drawing("d_flat", "fbd", "The car on a flat curve (centre to the left): friction points to the "
                           "centre.", forces=[["$\\vec{N}$", 90, 0.8, "blue"], ["$\\vec{w}$", -90, 0.8, "red"],
                                              ["$\\vec{f}_s$", 180, 0.6, "blue"]], accel=[180, "$\\vec{a}_c$"]),
                   drawing("d_bank", "fbd", "The car on a banked curve (centre to the left): the normal force leans "
                           "in.", forces=[["$\\vec{N}$", 90 + th, 0.95, "blue"], ["$\\vec{w}$", -90, 0.8, "red"]],
                           axes=["", ""], accel=[180, "$\\vec{a}_c$"])])
