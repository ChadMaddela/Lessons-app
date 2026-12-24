"""9.03 Impulse and Collisions, part 1 (OpenStax 9.2). Our own words and drawings. Book values come from
assets/up1/data/ch09.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "9.03"
TITLE = "Impulse and Collisions (Part 1)"
G = data(9)["g"]


def meteor() -> dict:
    """The book's Example 1: an iron meteor, radius 25 m, density 7970 kg/m^3, hits at 1.28 x 10^4 m/s and stops
    in about 2 s. m = rho (4/3) pi R^3; F_ave = m dv / dt; Earth's acceleration a = F / M_E. The book prints
    3.33 x 10^12 N; its inputs give 3.34 x 10^12 N."""
    m = data(9)["meteor"]
    V = 4 / 3 * math.pi * m["R"] ** 3
    M = m["rho"] * V
    J = M * m["v"]
    F = J / m["t"]
    return {"R": g(m["R"]), "rho": g(m["rho"]), "v": sci(m["v"], 3), "t": g(m["t"]), "V": sci(V, 4), "M": sci(M, 3),
            "J": sci(J, 3), "F": sci(F, 3), "book": sci(m["book_F"], 3), "E": sci(m["earth_m"], 3),
            "a": sci(F / m["earth_m"], 2)}


def airbag() -> dict:
    """The book's Example 2: an 860 N driver stops from 27 m/s in 2.5 s (seatbelt and airbag) or in 0.20 s (the
    steering wheel). F = m dv / dt with m = W/g. The book prints 11,853 N from the rounded mass 87.8 kg.
    Your turn (ours): the stopping time that keeps the force to 2 W, dt = m dv / (2 W)."""
    a = data(9)["airbag"]
    m = a["W"] / G
    F1, F2 = m * a["v"] / a["t_bag"], m * a["v"] / a["t_wheel"]
    n = a["limit_assumed"]
    return {"W": g(a["W"]), "v": g(a["v"]), "t1": g(a["t_bag"]), "t2": sf(a["t_wheel"], 2), "g": g(G), "m": sf(m, 4), "m3": sf(m, 3),
            "F1": sf(F1, 3), "F2": sci(F2, 3), "r1": sf(F1 / a["W"], 2), "r2": sf(F2 / a["W"], 2),
            "book2": f"{a['book_F_wheel']:,}", "n": g(n), "nW": g(n * a["W"]), "tn": sf(m * a["v"] / (n * a["W"]), 3)}


def pulse() -> dict:
    """A schematic force pulse F(t) = sin^2(pi t / T) for the area picture; its average over 0..T is exactly 1/2."""
    ts = [i / 60 for i in range(61)]
    return {"ts": ts, "fs": [math.sin(math.pi * t) ** 2 for t in ts]}


def spec() -> dict:
    me, ab, pu = meteor(), airbag(), pulse()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a force acting for a time changes momentum: that is impulse.",
              "why do you bend your knees when you land from a jump? (A longer stop means a smaller force.)",
              "force times time."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("impulse links forces to changes in momentum.", "which matters more in a crash, the force or the time? "
               "(Both.)", "J = FΔt."),
              [T("Explain what an impulse is and what it does."), T("Relate impulses to collisions."),
               T("Use the impulse-momentum theorem.")]),

        slide("k01", "concepts", "Impulse", 3,
              ("a constant force for a time: impulse is the product.", "a small force for a long time and a big force "
               "for a short time: same impulse? (They can be.)", "force times time."),
              [EQ("\\vec{J} = \\vec{F}\\,\\Delta t"),
               T("That is for a constant force. In general:", "c_imp"),
               EQ("\\vec{J} = \\int_{t_i}^{t_f} \\vec{F}(t)\\,dt"),
               T("Unit: N·s, the same as kg·m/s.", "c_imp")]),
        slide("k02", "concepts", "Average force", 3,
              ("the area under the force-time graph is the impulse.", "is the average force bigger or smaller than "
               "the peak? (Smaller.)", "same area, flat top."),
              [T("Impulse = area under the $F$-$t$ graph.", "c_avg"),
               EQ("\\vec{F}_{\\mathrm{ave}} = \\frac{\\vec{J}}{\\Delta t}"),
               T("A constant $F_{\\mathrm{ave}}$ over $\\Delta t$ gives the same area.", "c_avg")], diagram="d_pulse"),
        slide("k03", "concepts", "Impulse changes momentum", 3,
              ("from F = ma: impulse equals mass times the change in velocity.", "to stop a car with less force, what "
               "must you change? (The stopping time.)", "J = mΔv."),
              [EQ("\\vec{J} = m\\vec{v}_f - m\\vec{v}_i = m\\,\\Delta\\vec{v}"),
               T("Same change in momentum, longer time: smaller force.", "c_thm"),
               T("Usual plan: find $J$ from $m\\Delta v$, then $F_{\\mathrm{ave}} = J/\\Delta t$.", "c_thm")]),

        slide("e1a", "example", "Example 1: a meteor strike", 2,
              ("the book's Arizona crater example.", "huge force or tiny force on Earth? (Huge force, tiny "
               "acceleration.)", "mass, then J, then F."),
              [T(f"An iron meteor of radius {me['R']} m and density {me['rho']} kg/m³ hits the ground at "
                 f"${me['v']}$ m/s."),
               T(f"It stops in about {me['t']} s."),
               T("Find the average force, and Earth's acceleration from it.")]),
        slide("e1b", "example", "Example 1: solution", 4,
              (f"the book prints ${me['book']}$ N; its own inputs give ${me['F']}$ N.", "why is Earth's acceleration "
               "so small? (Its mass is enormous.)", "m, J = mΔv, F = J/Δt."),
              [EQ(f"V = \\tfrac{{4}}{{3}}\\pi R^3 = \\tfrac{{4}}{{3}}\\pi ({me['R']})^3 = {me['V']}\\;\\mathrm{{m}}^3"),
               EQ(f"m = \\rho V = ({me['rho']})({me['V']}) = {me['M']}\\;\\mathrm{{kg}}"),
               EQ(f"J = m\\,\\Delta v = ({me['M']})({me['v']}) = {me['J']}\\;\\mathrm{{N}}\\cdot\\mathrm{{s}}"),
               EQ(f"F_{{\\mathrm{{ave}}}} = \\frac{{J}}{{\\Delta t}} = {me['F']}\\;\\mathrm{{N}}", answer=True),
               EQ(f"a_E = \\frac{{F}}{{M_E}} = \\frac{{{me['F']}}}{{{me['E']}}} = {me['a']}\\;\\mathrm{{m/s}}^2",
                  answer=True)]),

        slide("e2a", "example", "Example 2: seatbelt and airbag", 2,
              ("the book's car-crash example.", f"which stop hurts more, {ab['t1']} s or {ab['t2']} s? (The short one.)",
               "same Δp, different Δt."),
              [T(f"A driver weighing {ab['W']} N is in a car moving at {ab['v']} m/s that crashes."),
               T(f"Belt and airbag stop the driver in {ab['t1']} s; without them the steering wheel does it in "
                 f"{ab['t2']} s."),
               T("Find the average force on the driver each time.")]),
        slide("e2b", "example", "Example 2: solution", 4,
              (f"the book rounds the mass to {ab['m3']} kg first and prints {ab['book2']} N.", "how many times the driver's "
               f"weight? (About {ab['r1']} and {ab['r2']}.)", "F = mΔv/Δt."),
              [EQ(f"m = \\frac{{W}}{{g}} = \\frac{{{ab['W']}}}{{{ab['g']}}} = {ab['m']}\\;\\mathrm{{kg}}"),
               EQ(f"F_{{\\mathrm{{bag}}}} = \\frac{{({ab['m']})({ab['v']})}}{{{ab['t1']}}} = {ab['F1']}\\;\\mathrm{{N}}",
                  answer=True),
               EQ(f"F_{{\\mathrm{{wheel}}}} = \\frac{{({ab['m']})({ab['v']})}}{{{ab['t2']}}} = {ab['F2']}"
                  "\\;\\mathrm{N}", answer=True),
               T("The force points backward, against the motion.")]),

        slide("y01", "example", "Your turn: gentler than the wheel", 2,
              ("our own follow-up to Example 2.", "longer or shorter than the airbag's time? (Shorter.)",
               "Δt = mΔv/F."),
              [T(f"For the driver of Example 2, how long must the stop take so the average force is only "
                 f"{ab['n']} times the driver's weight?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("solve the impulse equation for the time.", "half the force means what time? (Twice as long.)",
               "Δt = mΔv/F."),
              [EQ(f"F = {ab['n']}W = {ab['nW']}\\;\\mathrm{{N}}"),
               EQ(f"\\Delta t = \\frac{{m\\,\\Delta v}}{{F}} = \\frac{{({ab['m']})({ab['v']})}}{{{ab['nW']}}} = "
                  f"{ab['tn']}\\;\\mathrm{{s}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the impulse-momentum theorem in more examples.", "what is the area under F-t? (The impulse.)",
               "force times time."),
              [T("$\\vec{J} = \\int \\vec{F}\\,dt = \\vec{F}_{\\mathrm{ave}}\\Delta t$."),
               T("$\\vec{J} = m\\Delta\\vec{v}$."), T("Longer stop: smaller force.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's meteor "
               "and airbag; the exercise is ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain what an impulse is, physically.", "Describe what an impulse does.",
                   "Relate impulses to collisions.", "Apply the impulse-momentum theorem to solve problems."],
                  slides,
                  [claim("c_imp", "Impulse is the integral of force over time, J = integral F dt, equal to F Delta t "
                                  "for a constant force; unit N s."),
                   claim("c_avg", "The impulse is the area under the force-time curve; the average force is "
                                  "J / Delta t."),
                   claim("c_thm", "Impulse equals the change in momentum, J = m Delta v; a longer collision time "
                                  "gives a smaller average force for the same change.")],
                  [drawing("d_pulse", "graph", "A collision force F(t) (red) and the constant average force with the "
                           "same area (blue).",
                           curves=[["$F(t)$", pu["ts"], pu["fs"], "red", 36, "left"],
                                   ["$F_{\\mathrm{ave}}$", [0, 1], [0.5, 0.5], "blue", 1, "left"]],
                           xlabel="$t$", ylabel="$F$", xticks=[[0, "$t_i$"], [1, "$t_f$"]])])
