"""9.11 Rocket Propulsion (OpenStax 9.7). Our own words and drawings. Book values come from
assets/up1/data/ch09.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "9.11"
TITLE = "Rocket Propulsion"
G = data(9)["g"]


def thrust() -> dict:
    """The book's Example 1: fuel thrown back at 2.5 x 10^2 m/s relative to the craft, at 2.0 x 10^2 kg/s, initial
    mass 2.0 x 10^4 kg, burn 30 s. F = u |dm/dt|; a(t) = F / (m0 - rate t). The book asks for a(35 s) but gives no
    value: the burn is over, so a = 0. Our follow-up: dv = u ln(m0/m) over the burn, and whether the same craft
    could lift off from Earth (thrust against weight m0 g)."""
    t = data(9)["thrust"]
    F = t["u"] * t["rate"]
    acc = {}
    for s in t["times"]:
        acc[s] = F / (t["m0"] - t["rate"] * s) if s <= t["burn"] else 0.0
    mf = t["m0"] - t["rate"] * t["burn"]
    dv = t["u"] * math.log(t["m0"] / mf)
    W = t["m0"] * G
    return {"u": sci(t["u"], 2), "rate": sci(t["rate"], 2), "m0": sci(t["m0"], 2), "burn": g(t["burn"]),
            "F": sci(F, 2), "times": [g(s) for s in t["times"]], "a": [sf(acc[s], 2) if acc[s] else "0" for s in t["times"]],
            "mf": sci(mf, 2), "ratio": sf(t["m0"] / mf, 4), "ln": sf(math.log(t["m0"] / mf), 4), "dv": sf(dv, 3),
            "g": g(G), "W": sci(W, 3), "x": sf(W / F, 2), "gt": g(G * t["burn"])}


def spec() -> dict:
    th = thrust()
    a, ts = th["a"], th["times"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("a rocket pushes gas backward; the gas pushes the rocket forward.",
              "let go of a blown-up balloon: why does it fly? (Air rushes out backward.)", "throw mass back, go "
              "forward."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("momentum conservation when the mass changes.", "does a rocket need air to push on? (No.)",
               "mass changes, momentum is conserved."),
              [T("Apply momentum conservation when the mass changes."),
               T("Find a rocket's speed in empty space."), T("Find it in Earth's gravity.")]),

        slide("k01", "concepts", "The idea", 3,
              ("rocket plus fuel is a closed system in deep space.", "which way does the exhaust go? (Backward.)",
               "small mass back, big mass forward."),
              [T("Rocket + fuel: closed system, total momentum conserved.", "c_idea"),
               T("Each bit of fuel $dm_g$ leaves at speed $u$ backward, relative to the rocket.", "c_idea"),
               EQ("m\\,dv = u\\,dm_g = -u\\,dm"),
               T("$dm = -dm_g$: the rocket's mass falls.", "c_idea")], diagram="d_rocket"),
        slide("k02", "concepts", "The rocket equation", 3,
              ("integrate the last line from the start mass to the end mass.", "double the exhaust speed: double "
               "the Δv? (Yes.)", "Δv grows with u and the mass ratio."),
              [EQ("\\int dv = -u\\int_{m_0}^{m}\\frac{dm}{m}"),
               EQ("\\Delta v = u\\,\\ln\\frac{m_0}{m}"),
               T("$m_0$: start mass; $m$: mass left.", "c_eq"),
               T("Burning more fuel helps less and less (the log).", "c_eq")]),
        slide("k03", "concepts", "Thrust and gravity", 3,
              ("thrust is the exhaust speed times the burn rate.", "in gravity, why burn fast? (Gravity takes g "
               "each second, gΔt in total.)", "F = u|dm/dt|; subtract gΔt."),
              [EQ("F = u\\left|\\frac{dm}{dt}\\right|"),
               T("Lifting off in gravity:", "c_grav"),
               EQ("\\Delta v = u\\,\\ln\\frac{m_0}{m} - g\\,\\Delta t")]),

        slide("e1a", "example", "Example 1: thrust in deep space", 2,
              ("the book's spacecraft example; no gravity.", "will the acceleration grow or shrink? (Grow: the mass "
               "drops.)", "F first, then a = F/m."),
              [T(f"A craft starts with mass ${th['m0']}$ kg, including fuel."),
               T(f"It burns ${th['rate']}$ kg/s, thrown back at ${th['u']}$ m/s, for {th['burn']} s."),
               T(f"Find the thrust, and the acceleration at $t$ = {', '.join(ts)} s.")], diagram="d_rocket"),
        slide("e1b", "example", "Example 1: solution", 4,
              (f"the book asks for {ts[-1]} s but gives no value: the burn is over, so there is no thrust.",
               f"why is a larger at {ts[2]} s? (Less mass to push.)", "a = F / m(t)."),
              [EQ(f"F = u\\left|\\frac{{dm}}{{dt}}\\right| = ({th['u']})({th['rate']}) = {th['F']}\\;\\mathrm{{N}}",
                  answer=True),
               EQ(f"a(t) = \\frac{{{th['F']}}}{{{th['m0']} - ({th['rate']})\\,t}}"),
               EQ(f"a({ts[0]}) = {a[0]},\\; a({ts[1]}) = {a[1]},\\; a({ts[2]}) = {a[2]}\\;\\mathrm{{m/s}}^2", answer=True),
               T(f"At {ts[-1]} s the engine is off: $a$ = {a[-1]}.")]),

        slide("e2a", "example", "Example 2: the speed gained", 2,
              ("our own follow-up with the book's numbers.", "more or less than a times t at the start? (More: a "
               "grows.)", "rocket equation."),
              [T("For the craft of Example 1, how much speed does it gain during the burn?")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("mass left = start mass − rate × time.", "what would doubling the exhaust speed give? (Twice the Δv.)",
               "Δv = u ln(m₀/m)."),
              [EQ(f"m = {th['m0']} - ({th['rate']})({th['burn']}) = {th['mf']}\\;\\mathrm{{kg}}"),
               EQ(f"\\Delta v = ({th['u']})\\ln({th['ratio']}) = ({th['u']})({th['ln']})"),
               EQ(f"\\Delta v = {th['dv']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("y01", "example", "Your turn: could it lift off?", 2,
              ("our own question with the book's craft.", "what must the thrust beat? (The weight.)",
               "thrust against weight."),
              [T("Could the craft of Example 1 lift off from Earth's surface?"),
               T("Compare its thrust with its starting weight.")]),
        slide("y02", "example", "Your turn: answer", 2,
              (f"gravity would also take gΔt = {th['gt']} m/s over the burn, more than the {th['dv']} m/s gained.",
               "how do real rockets lift off? (Huge burn rates.)", "thrust < weight: no."),
              [EQ(f"W = m_0 g = ({th['m0']})({th['g']}) = {th['W']}\\;\\mathrm{{N}}"),
               EQ(f"F = {th['F']}\\;\\mathrm{{N}} < W", answer=True),
               T(f"No: the weight is about {th['x']} times the thrust.")]),

        slide("z01", "close", "Summary", 2,
              ("end of the chapter.", "what sets Δv? (Exhaust speed and mass ratio.)", "throw mass back."),
              [T("$\\Delta v = u\\,\\ln(m_0/m)$."), T("Thrust $F = u\\,|dm/dt|$."),
               T("In gravity subtract $g\\Delta t$: burn fast.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example is the book's "
               "spacecraft thrust; the follow-up and exercise are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the application of conservation of momentum when the mass changes with time, as well as "
                   "the velocity.",
                   "Calculate the speed of a rocket in empty space, at some time, given initial conditions.",
                   "Calculate the speed of a rocket in Earth's gravity field, at some time, given initial conditions."],
                  slides,
                  [claim("c_idea", "A rocket and its fuel form a closed system in deep space; ejecting mass dm_g "
                                   "backward at speed u gives m dv = -u dm."),
                   claim("c_eq", "The rocket equation: Delta v = u ln(m0/m)."),
                   claim("c_grav", "Thrust is F = u |dm/dt|; in a uniform gravitational field Delta v = u ln(m0/m) "
                                   "- g Delta t.")],
                  [drawing("d_rocket", "rocket", "The rocket (mass m) throws fuel dm_g backward at u relative to it, "
                           "and moves forward at v.")])
