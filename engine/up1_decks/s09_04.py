"""9.04 Impulse and Collisions, part 2 (OpenStax 9.2). Our own words and drawings. Book values come from
assets/up1/data/ch09.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "9.04"
TITLE = "Impulse and Collisions (Part 2)"
G = data(9)["g"]
PU = "\\;\\mathrm{kg}\\cdot\\mathrm{m/s}"


def enterprise() -> dict:
    """The book's starship: 2 x 10^9 kg from rest to a quarter of 3.0 x 10^8 m/s in 60 s; F = m dv / dt.
    The book prints dv = 7.35 x 10^7 m/s (a misprint for 7.5 x 10^7). Its exercise: the shortest time for an
    average acceleration of at most 10 g, dt = dv / (10 g)."""
    e = data(9)["enterprise"]
    dv = e["frac"] * e["c"]
    F = e["m"] * dv / e["t"]
    amax = e["limit_g"] * G
    t = dv / amax
    return {"c": sci(e["c"], 2), "dv": sci(dv, 2), "t": g(e["t"]), "m": sci(e["m"], 1), "F": sci(F, 2),
            "book": sci(e["book_dv"], 3), "n": g(e["limit_g"]), "g": g(G), "amax": g(amax), "tl": sci(t, 2),
            "days": sf(t / 86400, 2)}


def phone() -> dict:
    """The book's Example 2: a 0.172 kg phone dropped 1.5 m stops in the time it takes to travel its own length,
    0.14 m. v = sqrt(2 g h); dt = L / v; F = m v / dt. The book's weight 1.68 N is 0.172 x 9.8 = 1.69 N."""
    p = data(9)["phone"]
    v = math.sqrt(2 * G * p["h"])
    dt = p["L"] / v
    F = p["m"] * v / dt
    W = p["m"] * G
    return {"m": g(p["m"]), "h": g(p["h"]), "L": g(p["L"]), "g": g(G), "v": sf(v, 3), "dp": sf(p["m"] * v, 3),
            "dt": sf(dt, 2), "dt3": sf(dt, 3), "F": sf(F, 2), "W": sf(W, 3), "r": sf(F / W, 2), "bookW": g(p["book_W"])}


def serve() -> dict:
    """The book's Example 3: a 0.057 kg ball leaves the racquet at 58 m/s after 5.0 ms of contact; F = dp / dt.
    The book's weight 0.57 N is 0.057 x 9.8 = 0.56 N."""
    s = data(9)["serve"]
    dp = s["m"] * s["v"]
    F = dp / (s["t_ms"] / 1000)
    return {"m": g(s["m"]), "v": g(s["v"]), "kmh": g(s["kmh"]), "t": sf(s["t_ms"], 2), "ts": sci(s["t_ms"] / 1000, 2),
            "dp": sf(dp, 2), "dp3": sf(dp, 3), "F": sci(F, 2), "W": sf(s["m"] * G, 2), "r": sci(F / (s["m"] * G), 1), "bookW": g(s["book_W"])}


def spec() -> dict:
    en, ph, sv = enterprise(), phone(), serve()
    slides = [
        slide("s01", "intro", TITLE, 2, ("impulse equals the change in momentum; force is the rate of change.",
              "a dropped phone: why does a soft case help? (It makes the stop last longer.)", "J = Δp."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("three worked collisions with one idea.", "is impulse a vector? (Yes.)", "J = Δp."),
              [T("State the impulse-momentum theorem."), T("Write Newton's second law with momentum."),
               T("Find average forces in collisions.")]),

        slide("k01", "concepts", "The impulse-momentum theorem", 3,
              ("the impulse is added to the momentum, as vectors.", "can an impulse reverse the momentum? (Yes, if it "
               "is large enough and opposite.)", "final = initial + impulse."),
              [EQ("\\vec{J} = \\Delta\\vec{p} = \\vec{p}_f - \\vec{p}_i"),
               T("Impulse is a vector; its direction matters.", "c_thm"),
               T("Subtract initial from final, keeping signs.", "c_thm")], diagram="d_jp"),
        slide("k02", "concepts", "Force as the rate of change of momentum", 3,
              ("Newton's own form of the second law.", "when the mass is fixed, what does this become? (F = ma.)",
               "F = dp/dt."),
              [EQ("\\vec{F}_{\\mathrm{ave}} = \\frac{\\Delta\\vec{p}}{\\Delta t}, \\quad \\vec{F} = \\frac{d\\vec{p}}{dt}"),
               T("Net external force = rate of change of momentum.", "c_rate"),
               T("Constant mass: $\\vec{F} = m\\vec{a}$. It also works when mass changes (rockets).", "c_rate")]),
        slide("k03", "concepts", "Steps", 2,
              ("the same three steps in every example.", "do we need the force's shape in time? (No, only the "
               "average.)", "FΔt = mΔv."),
              [T("1. Write the impulse as $F\\,\\Delta t$.", "c_steps"),
               T("2. Write it as $m\\,\\Delta v$.", "c_steps"),
               T("3. Set them equal and solve.", "c_steps")]),

        slide("e1a", "example", "Example 1: a starship", 2,
              ("the book's science-fiction example.", "a big force or small? (Enormous.)", "F = mΔv/Δt."),
              [T(f"A starship of mass ${en['m']}$ kg starts from rest."),
               T(f"It reaches a quarter of the speed of light (${en['c']}$ m/s) in {en['t']} s."),
               T("Find the average force from its engines.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"the book prints Δv = ${en['book']}$ m/s; a quarter of ${en['c']}$ is ${en['dv']}$.",
               "would the crew survive that acceleration? (No.)", "FΔt = mΔv."),
              [EQ(f"\\Delta v = \\tfrac{{1}}{{4}}({en['c']}) = {en['dv']}\\;\\mathrm{{m/s}}"),
               EQ(f"F = \\frac{{m\\,\\Delta v}}{{\\Delta t}} = \\frac{{({en['m']})({en['dv']})}}{{{en['t']}}}"),
               EQ(f"F = {en['F']}\\;\\mathrm{{N}}", answer=True)]),

        slide("e2a", "example", "Example 2: a dropped phone", 2,
              ("the book's phone example; ignore the bounce.", "how long does the stop take? (About the time to move "
               "its own length.)", "speed, time, force."),
              [T(f"A {ph['m']} kg phone falls from rest {ph['h']} m onto a hard floor and does not bounce."),
               T(f"Assume it stops in the time it takes to move its own length, {ph['L']} m."),
               T("Find the average force from the floor.")]),
        slide("e2b", "example", "Example 2: solution", 4,
              (f"about {ph['r']} times its weight of {ph['W']} N; the book prints {ph['bookW']} N for the weight.",
               "if it bounced, more or less force? (More: a bigger Δp.)", "v, Δt, then F."),
              [EQ(f"v = \\sqrt{{2gh}} = \\sqrt{{2({ph['g']})({ph['h']})}} = {ph['v']}\\;\\mathrm{{m/s}}"),
               EQ(f"\\Delta t = \\frac{{L}}{{v}} = \\frac{{{ph['L']}}}{{{ph['v']}}} = {ph['dt3']}\\;\\mathrm{{s}}"),
               EQ(f"F = \\frac{{m v}}{{\\Delta t}} = \\frac{{({ph['m']})({ph['v']})}}{{{ph['dt3']}}} = {ph['F']}"
                  "\\;\\mathrm{N}", answer=True),
               T("Upward, on the phone.")]),

        slide("e3a", "example", "Example 3: a tennis serve", 2,
              ("the book's serve example; the ball starts nearly at rest.", "is gravity important during contact? "
               "(No: far too small.)", "F = Δp/Δt."),
              [T(f"A {sv['m']} kg tennis ball leaves the racquet at {sv['v']} m/s ({sv['kmh']} km/h)."),
               T(f"The contact lasts {sv['t']} ms. Find the average force on the ball.")]),
        slide("e3b", "example", "Example 3: solution", 3,
              (f"gravity is only {sv['W']} N, so ignoring it is safe; the book prints {sv['bookW']} N.", "how many times the "
               f"ball's weight? (About ${sv['r']}$.)", "Δp, then divide by Δt."),
              [EQ(f"\\Delta p = mv = ({sv['m']})({sv['v']}) = {sv['dp3']}{PU}"),
               EQ(f"F = \\frac{{\\Delta p}}{{\\Delta t}} = \\frac{{{sv['dp3']}}}{{{sv['ts']}}} = {sv['F']}"
                  "\\;\\mathrm{N}", answer=True)]),

        slide("y01", "example", "Your turn: a gentler starship", 2,
              ("the book's exercise for Example 1.", "minutes, hours or days? (Days.)", "Δt = Δv/a."),
              [T(f"How long must the starship of Example 1 accelerate so its average acceleration is at most "
                 f"{en['n']}$g$?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("same Δv, smaller acceleration, longer time.", "how many days? (About "
               f"{en['days']}.)", "Δt = Δv/a."),
              [EQ(f"a = {en['n']}g = {en['n']}({en['g']}) = {en['amax']}\\;\\mathrm{{m/s}}^2"),
               EQ(f"\\Delta t = \\frac{{\\Delta v}}{{a}} = \\frac{{{en['dv']}}}{{{en['amax']}}} = {en['tl']}"
                  "\\;\\mathrm{s}", answer=True),
               T(f"About {en['days']} days.")]),

        slide("z01", "close", "Summary", 2,
              ("next: momentum is conserved.", "F = ? in terms of momentum. (dp/dt.)", "J = Δp."),
              [T("$\\vec{J} = \\Delta\\vec{p}$."), T("$\\vec{F} = d\\vec{p}/dt$; $\\vec{F}_{\\mathrm{ave}} = "
                                                     "\\Delta\\vec{p}/\\Delta t$."),
               T("Steps: $F\\Delta t = m\\Delta v$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "starship, phone drop and tennis serve, and its starship exercise.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain what an impulse is, physically.", "Describe what an impulse does.",
                   "Relate impulses to collisions.", "Apply the impulse-momentum theorem to solve problems."],
                  slides,
                  [claim("c_thm", "The impulse-momentum theorem: the impulse equals the change of momentum, "
                                  "J = Delta p, as vectors."),
                   claim("c_rate", "The net external force equals the rate of change of momentum, F = dp/dt; for "
                                   "constant mass this is F = m a."),
                   claim("c_steps", "Strategy: express the impulse as F Delta t and as m Delta v, equate, and solve.")],
                  [drawing("d_jp", "vector_plot", "Initial momentum plus impulse gives the final momentum.",
                           vecs=[["$\\vec{p}_i$", 3.0, 0.6, "blue", 1.0], ["$\\vec{J}$", 0.6, 2.0, "red", -1.0]],
                           resultant=["$\\vec{p}_f$", "ink", 1.0])])
