"""14.05 Pascal's Principle and Hydraulics (OpenStax 14.3). Our own words and drawings. Book values come from
assets/up1/data/ch14.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "14.05"
TITLE = "Pascal's Principle and Hydraulics"


def brakes() -> dict:
    """The book's Example 14.5.1: 500 N on a pedal cylinder 0.500 cm across; wheel cylinders 2.50 cm across."""
    b = data(14)["brakes"]
    f1, r1, r2 = b["F1_N"], b["d_pedal_cm"] / 2 / 100, b["d_wheel_cm"] / 2 / 100
    a1, a2 = math.pi * r1 ** 2, math.pi * r2 ** 2
    f2 = f1 * a2 / a1
    assert abs(f2 - f1 * (r2 / r1) ** 2) < 1e-6 * f2 and abs(f1 / a1 - f2 / a2) < 1e-6 * f1 / a1
    return {"F1": f"{f1:.0f}", "d1": f"{b['d_pedal_cm']:.3f}", "d2": f"{b['d_wheel_cm']:.2f}",
            "r1": f"{100 * r1:.3f}", "r2": f"{100 * r2:.2f}", "F2": sci(f2, 3), "gain": f"{(r2 / r1) ** 2:.0f}",
            "p": sci(f1 / a1, 3)}


def jack() -> dict:
    """Your turn: a jack with pistons of radius 1.50 cm and 12.0 cm holds 1.20e4 N. The force on the small piston,
    and how far it moves to lift the load 1.00 cm (work in = work out)."""
    r1, r2, f2, lift = 1.50, 12.0, 1.20e4, 1.00
    gain = (r2 / r1) ** 2
    f1, d1 = f2 / gain, lift * gain
    assert abs(f1 * d1 - f2 * lift) < 1e-6 * f2
    return {"r1": f"{r1:.2f}", "r2": f"{r2:.1f}", "F2": sci(f2, 3), "lift": f"{lift:.2f}", "F1": sf(f1, 3),
            "d1": sf(d1, 3), "gain": f"{gain:.0f}"}


def spec() -> dict:
    b, j = brakes(), jack()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a mechanic lifts a car with one hand on a jack handle.",
              "how is that possible? (Liquid in a closed system.)", "pressure spreads through a closed fluid."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("one principle, then machines built on it.", "where are hydraulics used? (Brakes, jacks, lifts.)",
               "small force in, big force out."),
              [T("State Pascal’s principle."), T("Find the forces in a hydraulic system."),
               T("Explain why a hydraulic system does not create energy.")]),

        slide("k01", "concepts", "Pascal’s principle", 4,
              ("squeeze a closed bottle of water: the push is felt everywhere in it, not just where you press.",
               "if you squeeze a toothpaste tube in the middle, where does it come out? (At the open end.)",
               "push here, felt everywhere."),
              [T("Push on a fluid in a closed container.", "c_pascal"),
               T("The added pressure reaches every part of the fluid and the walls, undiminished.", "c_pascal"),
               T("Add $\\Delta p$ at one place: $\\Delta p$ is added everywhere.", "c_pascal")]),
        slide("k02", "concepts", "The hydraulic press", 4,
              ("both pistons feel the same pressure, but the big one has more area to push on.",
               "which piston gets the bigger force? (The big one.)", "same pressure, bigger area, bigger force."),
              [T("Two pistons share one liquid: the same pressure acts on both.", "c_hyd"),
               EQ("\\frac{F_1}{A_1} = \\frac{F_2}{A_2}"),
               T("Small force on a small piston holds up a large force on a large one.", "c_hyd")],
              diagram="d_hyd"),
        slide("k03", "concepts", "How big is the gain?", 3,
              ("for round pistons, area goes with radius squared.",
               f"double the big piston's radius: how much more force? ({2 ** 2} times.)", "gain = area ratio."),
              [EQ("F_2 = \\frac{A_2}{A_1} F_1"),
               T("Round pistons, $A = \\pi r^2$: the gain is $(r_2/r_1)^2$.", "c_gain"),
               T("Pistons at the same height; friction ignored.", level=1)]),
        slide("k04", "concepts", "Nothing for free", 3,
              ("the small piston must move much farther than the big one.",
               "is a jack like a lever? (Yes: force traded for distance.)", "work in = work out."),
              [T("The liquid’s volume is fixed, so $A_1 d_1 = A_2 d_2$.", "c_work"),
               EQ("F_1 d_1 = F_2 d_2"),
               T("The small piston moves much farther: force is traded for distance.", "c_work")]),
        slide("k05", "concepts", "Where it is used", 2,
              ("liquids are used because they barely compress.",
               "would air work in brakes? (Badly: it squashes, and the pedal sinks.)",
               "brakes, jacks, lifts, diggers."),
              [T("Car brakes, jacks, lifts and excavators.", "c_use"),
               T("The liquid must be hard to compress: a gas would squeeze instead.", "c_use")]),

        slide("e1a", "example", "Example 1: car brakes", 1,
              ("the book's Example 14.5.1.", "guess: bigger or smaller force at the wheels? (Much bigger.)",
               "same pressure everywhere in the brake fluid."),
              [T(f"A force of {b['F1']} N pushes on the pedal cylinder, {b['d1']} cm across."),
               T(f"Each wheel cylinder is {b['d2']} cm across. Find the force on each wheel cylinder.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"the radii are {b['r1']} cm and {b['r2']} cm; the pressure in the fluid is {b['p']} Pa.",
               f"why does every wheel get the full {b['F2']} N? (Each feels the same pressure.)",
               "force grows with area."),
              [EQ(f"F_2 = \\left(\\frac{{r_2}}{{r_1}}\\right)^2 F_1 = {b['F2']}\\;\\mathrm{{N}}", answer=True),
               T(f"That is {b['gain']} times the force on the pedal cylinder, at every wheel.")]),

        slide("y01", "example", "Your turn: a car jack", 3,
              ("two parts: force, then distance.", "which moves farther? (The small piston.)",
               "force gain, then work in = work out."),
              [T(f"A jack has pistons of radius {j['r1']} cm and {j['r2']} cm. "
                 f"The big piston holds ${j['F2']}$ N."),
               T(f"Find the force on the small piston, and how far it moves to lift the load {j['lift']} cm.")],
              diagram="d_hyd"),
        slide("y02", "example", "Your turn: answer", 2,
              (f"the gain is {j['gain']}.", "how does a real jack manage that distance? (Many short pumps.)",
               "small force, long push."),
              [EQ(f"F_1 = \\left(\\frac{{r_1}}{{r_2}}\\right)^2 F_2 = {j['F1']}\\;\\mathrm{{N}}", answer=True),
               EQ(f"d_1 = \\left(\\frac{{r_2}}{{r_1}}\\right)^2 d_2 = {j['d1']}\\;\\mathrm{{cm}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 14.6: why things float.", "what is traded for force in a jack? (Distance.)",
               "same pressure, different areas."),
              [T("Pressure added to a closed fluid reaches everywhere."), T("$F_1/A_1 = F_2/A_2$."),
               T("Force gain $=(r_2/r_1)^2$ for round pistons."), T("$F_1 d_1 = F_2 d_2$: no free energy.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); Example 1 is the book's "
               "Example 14.5.1.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["State Pascal's principle.", "Find the forces in a hydraulic system.",
                   "Explain why a hydraulic system does not create energy."],
                  slides,
                  [claim("c_pascal", "A pressure change applied to an enclosed fluid is transmitted undiminished "
                                     "to all parts of the fluid and to the container walls."),
                   claim("c_hyd", "In a hydraulic system F1/A1 = F2/A2."),
                   claim("c_gain", "With round pistons the force ratio is (r2/r1)^2."),
                   claim("c_work", "Work input equals work output: F1 d1 = F2 d2 (no friction)."),
                   claim("c_use", "Hydraulic brakes and jacks use liquids because liquids are nearly "
                                  "incompressible.")],
                  [drawing("d_hyd", "hydraulic", "A hydraulic press: F1 on A1 holds F2 on A2.")])
