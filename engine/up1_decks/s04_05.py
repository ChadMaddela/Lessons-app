"""4.05 Uniform Circular Motion (OpenStax 4.4). Our own words and drawings. Book values come from
assets/up1/data/ch04.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "4.05"
TITLE = "Uniform Circular Motion"
G = data(4)["g"]


def jet() -> dict:
    """The book's Example 4.10: a jet at 134.1 m/s turns with a_c = 1 g = 9.8 m/s^2. r = v^2 / a_c."""
    v = data(4)["jet"]["v"]
    r = v * v / G
    return {"v": sf(v, 4), "g": g(G), "r": f"{r:,.0f}", "rk": sf(r / 1000, 3)}


def proton() -> dict:
    """The book's Example 4.11: v = 5e6 m/s on r = 0.175 m, counterclockwise from (0.175, 0) m; where at 2.0e-7 s?
    The book rounds omega first and gets 5.712 rad; unrounded it is 5.714 rad (same position to 3 figures)."""
    p = data(4)["proton"]
    v, r, t = p["v"], p["r"], p["t"]
    T_ = 2 * math.pi * r / v
    w = 2 * math.pi / T_
    th = w * t
    x, y = r * math.cos(th), r * math.sin(th)
    return {"v": sci(v, 1), "r": sf(r, 3), "t": sci(t, 2), "T": sci(T_, 3), "w": sci(w, 4), "th": sf(th, 4),
            "x": sf(x, 3), "y": sf(y, 2)}


def total() -> dict:
    """The book's Example 4.12: r = 2.0 m, speed v(t) = c1 - c2/t^2 with c1 = 4.0 m/s, c2 = 6.0 m s; at t = 2.0 s.
    The book rounds a_c to 3.1 m/s^2 before combining and prints 3.44 m/s^2."""
    n = data(4)["nonuniform"]
    r, c1, c2, t = n["r"], n["c1"], n["c2"], n["t"]
    v = c1 - c2 / t ** 2
    ac = v * v / r
    at = 2 * c2 / t ** 3
    a = math.hypot(ac, at)
    ang = math.degrees(math.atan2(ac, at))
    a_book = math.hypot(float(sf(ac, 2)), at)
    return {"r": sf(r, 2), "c1": sf(c1, 2), "c2": sf(c2, 2), "t": sf(t, 2), "v": sf(v, 2), "ac": sf(ac, 3),
            "at": sf(at, 2), "a": sf(a, 3), "ang": sf(ang, 2), "ab": sf(a_book, 3)}


def flywheel() -> dict:
    """The book's Exercise 4.5: r = 20.0 cm, a_c = 900.0 cm/s^2. v = sqrt(a_c r)."""
    f = data(4)["flywheel"]
    v = math.sqrt(f["a_cm_s2"] * f["r_cm"])
    return {"r": sf(f["r_cm"], 3), "a": sf(f["a_cm_s2"], 4), "v": sf(v, 3), "vm": sf(v / 100, 3)}


def spec() -> dict:
    j, p, n, y = jet(), proton(), total(), flywheel()
    slides = [
        slide("s01", "intro", TITLE, 2, ("going round a circle at steady speed is still accelerated motion, because "
              "the direction keeps changing.", "a car on a roundabout at constant speed: accelerating? (Yes.)",
              "steady speed, changing direction."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the acceleration points to the centre.", "which way does the acceleration point? (Inward.)",
               "inward acceleration."),
              [T("Find the centripetal acceleration on a circular path."),
               T("Write position, velocity and acceleration for circular motion."),
               T("Tell centripetal from tangential acceleration."),
               T("Combine them into the total acceleration.")]),

        slide("k01", "concepts", "Centripetal acceleration", 4,
              ("the velocity turns toward the centre all the time, so the acceleration points inward.",
               "double the speed: what happens to a_c? (Four times bigger.)", "v² over r, inward."),
              [EQ("a_c = \\frac{v^2}{r}"),
               T("It points toward the centre of the circle.", "c_ac"),
               T("The velocity is tangent to the circle, at 90° to $\\vec{a}_c$.", "c_ac"),
               T("Faster or tighter turns need more acceleration.", "c_ac")], diagram="d_circ"),
        slide("k02", "concepts", "Circular motion with ω", 4,
              ("ω is the angle swept per second, in rad/s; one turn is 2π rad.", "how are v and ω related? "
               "(v = rω.)", "angle grows steadily."),
              [EQ("\\vec{r}(t) = r\\cos\\omega t\\,\\hat{i} + r\\sin\\omega t\\,\\hat{j}"),
               EQ("\\omega = \\frac{2\\pi}{T}, \\quad v = r\\omega"),
               EQ("\\vec{a}(t) = -\\omega^2\\,\\vec{r}(t), \\quad a_c = r\\omega^2"),
               T("$T$ is the period: the time for one turn.", "c_omega")]),
        slide("k03", "concepts", "When the speed changes", 3,
              ("now there are two parts: one changes direction, one changes speed.", "at 90° to each other? (Yes.)",
               "inward part plus along-the-path part."),
              [T("Tangential acceleration changes the speed:", "c_at"),
               EQ("a_T = \\frac{d|\\vec{v}|}{dt}"),
               T("Total: $\\vec{a} = \\vec{a}_c + \\vec{a}_T$, with the two at 90°.", "c_at")], diagram="d_circ_t"),

        slide("e1a", "example", "Example 1: a 1 g turn", 2,
              ("the book's Example 4.10.", "rearrange a_c = v²/r for r.", "r = v²/a."),
              [T(f"A jet flies at {j['v']} m/s and turns in a level circle."),
               T(f"What radius gives a centripetal acceleration of 1 g ({j['g']} m/s²)?")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("the circle is almost 4 km across.", "what if the pilot wanted 2 g? (Half the radius.)", "v² ÷ a."),
              [EQ(f"r = \\frac{{v^2}}{{a_c}} = \\frac{{{j['v']}^2}}{{{j['g']}}} = {j['r']}\\;\\mathrm{{m}}", answer=True),
               T(f"That is about {j['rk']} km.")]),

        slide("e2a", "example", "Example 2: a proton on a circle", 2,
              ("the book's Example 4.11; counterclockwise, starting on the +x axis.", "what do we need first? "
               "(ω, from v and r.)", "find the angle, then x and y."),
              [T(f"A proton moves at ${p['v']}$ m/s on a circle of radius {p['r']} m."),
               T(f"At $t = 0$ it is at ({p['r']} m, 0), moving counterclockwise."),
               T(f"Where is it at $t = {p['t']}$ s?")]),
        slide("e2b", "example", "Example 2: solution", 4,
              ("the angle is just under 2π, so it is nearly back at the start, below the x axis.",
               "how many turns is that? (Just under one.)", "ω, angle, then cos and sin."),
              [EQ(f"T = \\frac{{2\\pi r}}{{v}} = {p['T']}\\;\\mathrm{{s}}, \\quad \\omega = {p['w']}\\;\\mathrm{{rad/s}}"),
               EQ(f"\\omega t = {p['th']}\\;\\mathrm{{rad}}"),
               EQ(f"\\vec{{r}} = ({p['x']}\\,\\hat{{i}} {p['y']}\\,\\hat{{j}})\\;\\mathrm{{m}}", answer=True)]),

        slide("e3a", "example", "Example 3: speeding up on a circle", 2,
              ("the book's Example 4.12.", "how many acceleration parts now? (Two.)", "a_c and a_T."),
              [T(f"A particle moves on a circle of radius {n['r']} m."),
               EQ(f"v(t) = {n['c1']} - \\frac{{{n['c2']}}}{{t^2}}\\;\\mathrm{{m/s}}"),
               T(f"Find its total acceleration at $t = {n['t']}$ s.")], diagram="d_circ_t"),
        slide("e3b", "example", "Example 3: solution", 4,
              (f"the book rounds a_c to two figures first and gets {n['ab']} m/s².",
               "which part is bigger here? (The centripetal part.)", "two parts at 90°, Pythagoras."),
              [EQ(f"v = {n['v']}\\;\\mathrm{{m/s}}, \\quad a_c = \\frac{{v^2}}{{r}} = {n['ac']}\\;\\mathrm{{m/s^2}}"),
               EQ(f"a_T = \\frac{{2({n['c2']})}}{{t^3}} = {n['at']}\\;\\mathrm{{m/s^2}}"),
               EQ(f"a = \\sqrt{{a_c^2 + a_T^2}} = {n['a']}\\;\\mathrm{{m/s^2}}", answer=True),
               T(f"It points {n['ang']}° from the tangent, toward the inside.")], diagram="d_circ_t"),

        slide("y01", "example", "Your turn: a flywheel", 2,
              ("the book's Exercise 4.5.", "rearrange a_c = v²/r for v.", "v = √(a r)."),
              [T(f"A point on the rim of a flywheel of radius {y['r']} cm has a centripetal acceleration of "
                 f"{y['a']} cm/s²."),
               T("Find its speed.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("keep the units together: cm and cm/s².", "in m/s? (Divide by 100.)", "√(a r)."),
              [EQ(f"v = \\sqrt{{a_c r}} = \\sqrt{{({y['a']})({y['r']})}} = {y['v']}\\;\\mathrm{{cm/s}}", answer=True),
               T(f"That is {y['vm']} m/s.")]),

        slide("z01", "close", "Summary", 2,
              ("next, section 4.6: relative motion.", "which way does a_c point? (To the centre.)",
               "v² over r, inward."),
              [T("$a_c = v^2/r$, toward the centre."), T("$\\omega = 2\\pi/T$, $v = r\\omega$."),
               T("Changing speed adds $a_T$ along the path; add the two at 90°.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 4.10 to 4.12 and the flywheel is its Exercise 4.5.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Solve for the centripetal acceleration of an object moving on a circular path.",
                   "Use the equations of circular motion to find the position, velocity, and acceleration of a "
                   "particle executing circular motion.",
                   "Explain the differences between centripetal acceleration and tangential acceleration resulting "
                   "from nonuniform circular motion.",
                   "Evaluate centripetal and tangential acceleration in nonuniform circular motion, and find the total "
                   "acceleration vector."],
                  slides,
                  [claim("c_ac", "In uniform circular motion the acceleration has magnitude v^2/r and points to the "
                                 "centre, perpendicular to the velocity."),
                   claim("c_omega", "omega = 2 pi / T; the acceleration is -omega^2 r."),
                   claim("c_at", "Tangential acceleration is the rate of change of speed; the total acceleration is the "
                                 "vector sum of perpendicular centripetal and tangential parts.")],
                  [drawing("d_circ", "circular", "Velocity along the tangent; acceleration toward the centre."),
                   drawing("d_circ_t", "circular", "Centripetal and tangential parts add to the total acceleration.",
                           tangential=True)])
