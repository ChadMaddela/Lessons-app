"""6.07 Drag Force and Terminal Speed (OpenStax 6.4). Our own words and drawings. Book values come from
assets/up1/data/ch06.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "6.07"
TITLE = "Drag Force and Terminal Speed"
G = data(6)["g"]


def diver(m: float) -> dict:
    """Terminal speed v_T = sqrt(2 m g / (rho C A)) for the book's skydiver (85 kg, rho 1.21, C 1.0, A 0.70)."""
    s = data(6)["skydiver"]
    top = 2 * m * G
    bot = s["rho"] * s["C"] * s["A"]
    v = math.sqrt(top / bot)
    return {"m": sf(m, 2), "rho": sf(s["rho"], 3), "C": sf(s["C"], 2), "A": sf(s["A"], 2), "g": sf(G, 3),
            "top": sf(top, 4), "bot": sf(bot, 3), "v": sf(v, 2), "v3": sf(v, 3), "kmh": sf(v * 3.6, 2)}


def boat() -> dict:
    """The book's motorboat: engine off at 4.0 m/s, slows to 1.0 m/s in 10 s with F = -b v.
    v = v0 exp(-b t / m), so b/m = ln(v0/v1) / t; it coasts x_max = v0 / (b/m)."""
    b = data(6)["boat"]
    k = math.log(b["v0"] / b["v1"]) / b["t"]
    ratio = b["v0"] / b["v1"]
    return {"v0": sf(b["v0"], 2), "v1": sf(b["v1"], 2), "t": sf(b["t"], 2), "ratio": sf(ratio, 2),
            "k": sf(k, 2), "k3": sf(k, 3), "x": sf(b["v0"] / k, 2), "x3": sf(b["v0"] / k, 3)}


def spec() -> dict:
    d, bt = diver(data(6)["skydiver"]["m"]), boat()
    y = diver(data(6)["skydiver_turn"]["m"])
    slides = [
        slide("s01", "intro", TITLE, 2, ("air and water push back on anything moving through them.", "why does a "
              "parachute work? (Big area, big drag.)", "air pushes back."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("drag grows with speed until it balances weight.", "does a falling stone speed up for ever? (No.)",
               "drag stops the speeding up."),
              [T("Describe the drag force and what it depends on."), T("Find the terminal speed of a falling body."),
               T("Use Stokes' law for small, slow objects.")]),

        slide("k01", "concepts", "The drag force", 3,
              ("drag points opposite to the velocity and grows with speed.", "hand out of a car window: faster, more "
               "push? (Yes, much more.)", "push from the air, against the motion."),
              [EQ("F_D = \\tfrac{1}{2}C\\rho A v^2"),
               T("$C$: drag coefficient (shape); $\\rho$: density of the air or water.", "c_drag"),
               T("$A$: area facing the flow; $v$: speed.", "c_drag"),
               T("Double the speed: four times the drag.", "c_drag")]),
        slide("k02", "concepts", "Drag coefficients", 2,
              ("shape matters: streamlined bodies have small C.", "why do cyclists crouch? (Less area, smaller C.)",
               "smooth shapes slip through."),
              [T("Typical $C$: about 0.3 for a car, 1.0 for a skydiver spread out.", "c_coef"),
               T("A skydiver in a dive has a much smaller $C$ and $A$.", "c_coef"),
               T("$C$ is found by experiment, for example in wind tunnels.", "c_coef")]),
        slide("k03", "concepts", "Terminal speed", 3,
              ("as speed rises, drag rises, until it equals the weight; then a = 0.", "after that, does the diver stop? "
               "(No: falls at steady speed.)", "drag = weight."),
              [T("At terminal speed the net force is zero.", "c_term"),
               EQ("mg = \\tfrac{1}{2}C\\rho A v_T^2"),
               EQ("v_T = \\sqrt{\\frac{2mg}{\\rho C A}}")], diagram="d_fall"),
        slide("k04", "concepts", "Small and slow: Stokes' law", 2,
              ("for tiny slow objects drag grows with v, not v².", "which falls faster in syrup, a big or small bead? "
               "(Big.)", "slow and small: drag ∝ v."),
              [EQ("F_{St} = 6\\pi r\\eta v"),
               T("$r$: radius of a sphere; $\\eta$: viscosity of the fluid.", "c_stokes"),
               T("Linear drag $F = -bv$ also models a coasting boat.", "c_stokes")]),

        slide("e1a", "example", "Example 1: a skydiver", 2,
              ("the book's example; spread out, so C is large.", "which forces act? (Weight down, drag up.)",
               "set drag = weight."),
              [T(f"Mass {d['m']} kg, $C$ = {d['C']}, $A$ = {d['A']} m², air $\\rho$ = {d['rho']} kg/m³."),
               T("Find the terminal speed.")], diagram="d_fall"),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"put the numbers in; {d['v3']} m/s rounds to {d['v']} m/s.", "is that fast? (About highway speed "
               "and more.)", "square root of 2mg/ρCA."),
              [EQ(f"2mg = 2({d['m']})({d['g']}) = {d['top']}\\;\\mathrm{{N}}"),
               EQ(f"\\rho C A = ({d['rho']})({d['C']})({d['A']}) = {d['bot']}\\;\\mathrm{{kg/m}}"),
               EQ(f"v_T = \\sqrt{{\\frac{{{d['top']}}}{{{d['bot']}}}}} = {d['v']}\\;\\mathrm{{m/s}}", answer=True),
               T(f"That is about {d['kmh']} km/h.")]),

        slide("e2a", "example", "Example 2: a coasting motorboat", 2,
              ("the book's example of linear drag, F = −bv.", "does the boat ever stop exactly? (No, but it gets "
               "close.)", "speed falls by the same factor each second."),
              [T(f"The engine stops at {bt['v0']} m/s; {bt['t']} s later the speed is {bt['v1']} m/s."),
               T("Drag is $F = -bv$. Find $b/m$ and how far the boat coasts.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"b/m is about {bt['k']} s⁻¹; keep {bt['k3']} for the distance. Adding up v dt for all time gives "
               "x_max = v₀/(b/m).", "why ln? (The speed decays "
               "exponentially.)", "v = v₀e^(−bt/m)."),
              [EQ("v = v_0 e^{-bt/m}"),
               EQ(f"\\frac{{b}}{{m}} = \\frac{{\\ln({bt['v0']}/{bt['v1']})}}{{{bt['t']}}} = {bt['k3']}\\;\\mathrm{{s^{{-1}}}}",
                  answer=True),
               EQ(f"x_{{max}} = \\frac{{v_0}}{{b/m}} = \\frac{{{bt['v0']}}}{{{bt['k3']}}} = {bt['x']}\\;\\mathrm{{m}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: a lighter skydiver", 2,
              ("same shape and area, less mass.", "faster or slower than the 85 kg diver? (Slower.)",
               "same formula, new m."),
              [T(f"A {y['m']} kg skydiver has the same $C$ and $A$ as in Example 1."),
               T("Find the terminal speed.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("only m changes.", "why slower? (Less weight to balance.)", "√(2mg/ρCA)."),
              [EQ(f"v_T = \\sqrt{{\\frac{{2({y['m']})({y['g']})}}{{{y['bot']}}}}} = {y['v']}\\;\\mathrm{{m/s}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next chapter: work and energy.", "what sets terminal speed? (Drag = weight.)", "drag grows with speed."),
              [T("$F_D = \\tfrac{1}{2}C\\rho A v^2$, against the motion."),
               T("Terminal speed: $v_T = \\sqrt{2mg/(\\rho C A)}$."),
               T("Small, slow objects: $F_{St} = 6\\pi r\\eta v$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "skydiver and motorboat, and its exercise.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Express the drag force mathematically.",
                   "Describe applications of the drag force.",
                   "Define terminal velocity.",
                   "Determine an object's terminal velocity given its mass."],
                  slides,
                  [claim("c_drag", "The drag force is F_D = (1/2) C rho A v^2, opposite to the velocity."),
                   claim("c_coef", "The drag coefficient depends on shape and is found experimentally; a car is "
                                   "about 0.3 and a spread-out skydiver about 1.0."),
                   claim("c_term", "At terminal velocity drag equals weight, so v_T = sqrt(2 m g / (rho C A))."),
                   claim("c_stokes", "For small, slow spheres Stokes' law gives F_s = 6 pi r eta v.")],
                  [drawing("d_fall", "fbd", "A falling skydiver: drag up, weight down.",
                           forces=[["$\\vec{F}_D$", 90, 0.8, "blue"], ["$\\vec{w}$", -90, 0.8, "red"]],
                           axes=["", ""])])
