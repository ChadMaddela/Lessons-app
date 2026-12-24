"""7.05 Power (OpenStax 7.4). Our own words and drawings. Book values come from assets/up1/data/ch07.json;
every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "7.05"
TITLE = "Power"
HP = data(7)["hp"]


def pullup() -> dict:
    """The book's Example 1: an 80 kg trainee lifts 90% of the body (arms excluded) 0.60 m in 0.8 s.
    P = 0.9 m g dy / t. The book calls 529 W 'more than one horsepower'; it is about 0.71 hp."""
    p = data(7)["pullup"]
    lift = p["frac"] * p["m"] * p["g"]
    W = lift * p["dy"]
    P = W / p["t"]
    return {"m": g(p["m"]), "frac": g(p["frac"]), "dy": sf(p["dy"], 2), "t": g(p["t"]), "g": g(p["g"]),
            "lift": sf(lift, 4), "W": sf(W, 3), "P": sf(P, 3), "hp": sf(P / HP, 2), "pc": g(round(p["frac"] * 100))}


def car() -> dict:
    """The book's Example 2: 1200 kg car up a 15% grade at 90 km/h; 25% of the engine power is lost, so
    0.75 P = m g v sin(theta) with tan(theta) = 0.15."""
    c = data(7)["car_hill"]
    th = math.atan(c["grade"])
    v = c["v_kmh"] / 3.6
    Pg = c["m"] * c["g"] * v * math.sin(th)
    P = Pg / c["useful"]
    return {"m": g(c["m"]), "pc": g(round(c["grade"] * 100)), "kmh": g(c["v_kmh"]), "v": g(v), "deg": sf(math.degrees(th), 3),
            "sin": sf(math.sin(th), 4), "g": g(c["g"]), "use": g(c["useful"]), "lost": g(round((1 - c["useful"]) * 100)), "lostf": g(round(1 - c["useful"], 6)),
            "Pg": sf(Pg / 1000, 3), "P": sf(P / 1000, 2), "hp": sf(P / HP, 2), "tan": g(c["grade"])}


def lifter() -> dict:
    """The book's exercise: a weightlifter raises 150 kg by 2 m in 3 s. P = m g dy / t (no answer printed)."""
    w = data(7)["lifter"]
    P = w["m"] * w["g"] * w["dy"] / w["t"]
    return {"m": g(w["m"]), "dy": g(w["dy"]), "t": g(w["t"]), "g": g(w["g"]), "P": sf(P, 2), "hp": sf(P / HP, 2)}


def spec() -> dict:
    pu, cr, lf = pullup(), car(), lifter()
    slides = [
        slide("s01", "intro", TITLE, 2, ("power is how fast work is done.", "you and a friend climb the same stairs; "
              "the faster one has more what? (Power.)", "work per second."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("same work, less time: more power.", "what is a watt? (One joule per second.)", "W/t and Fv."),
              [T("Relate work done in a time to the power."), T("Find the power a force delivers to a moving body.")]),

        slide("k01", "concepts", "Power", 3,
              ("divide the work by the time it took.", "lift a box slowly or quickly to the same shelf: same work? "
               "(Yes; quicker means more power.)", "work per second."),
              [EQ("P_{ave} = \\frac{\\Delta W}{\\Delta t}, \\quad P = \\frac{dW}{dt}"),
               T("Unit: 1 watt (W) = 1 J/s.", "c_power"),
               T(f"1 horsepower (hp) = {HP} W.", "c_hp"),
               T("Constant power: $W = P\\,\\Delta t$.", "c_power")]),
        slide("k02", "concepts", "Power from force and speed", 3,
              ("each second the force moves the body v metres.", "a car at steady speed on a level road: does the "
               "engine still deliver power? (Yes: against air and friction.)", "force times speed."),
              [EQ("P = \\vec{F}\\cdot\\vec{v} = Fv\\cos\\theta"),
               T("Only the part of the force along the velocity counts.", "c_fv"),
               T("Lifting at steady speed: $P = mgv$.", "c_fv")]),

        slide("e1a", "example", "Example 1: a pull-up", 2,
              ("the book's first example; it estimates some numbers.", "do the arms rise too? (Hardly: the book "
               "leaves them out.)", "work to lift, over time."),
              [T(f"An {pu['m']} kg trainee does a pull-up in {pu['t']} s, rising {pu['dy']} m."),
               T(f"The arms are not lifted: take {pu['pc']}% of the body mass."),
               T("Estimate the power of the muscles.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"the book says this is more than one horsepower; it is about {pu['hp']} hp.", "how many pull-ups in a "
               "row at this power? (Few: muscles tire.)", "mg Δy over t."),
              [EQ(f"W = ({pu['frac']})({pu['m']})({pu['g']})({pu['dy']}) = {pu['W']}\\;\\mathrm{{J}}"),
               EQ(f"P = \\frac{{W}}{{t}} = \\frac{{{pu['W']}}}{{{pu['t']}}} = {pu['P']}\\;\\mathrm{{W}}", answer=True),
               T(f"About {pu['hp']} hp.")]),

        slide("e2a", "example", "Example 2: a car going uphill", 2,
              (f"a {cr['pc']}% grade rises {cr['tan']} m for each metre across.", "where does the rest of the power go? "
               "(Air drag and friction, as heat.)", "P = Fv with F = mg sin θ."),
              [T(f"A {cr['m']} kg car climbs a {cr['pc']}% grade at a steady {cr['kmh']} km/h."),
               T(f"{cr['lost']}% of the engine power is lost to air drag and friction."),
               T("What power must the engine deliver?")], diagram="d_hill"),
        slide("e2b", "example", "Example 2: solution", 4,
              ("convert km/h to m/s by dividing by 3.6.", "is that a lot for a car? (Normal for a small car.)",
               "lift power, then divide by the useful share."),
              [EQ(f"\\theta = \\tan^{{-1}}({cr['tan']}) = {cr['deg']}^\\circ"),
               EQ(f"v = \\frac{{{cr['kmh']}}}{{3.6}} = {cr['v']}\\;\\mathrm{{m/s}}"),
               EQ(f"mgv\\sin\\theta = ({cr['m']})({cr['g']})({cr['v']})({cr['sin']}) = {cr['Pg']}\\;\\mathrm{{kW}}"),
               T(f"Useful share: 1 − {cr['lostf']} = {cr['use']}."),
               EQ(f"P = \\frac{{{cr['Pg']}}}{{{cr['use']}}} = {cr['P']}\\;\\mathrm{{kW}}", answer=True),
               T(f"About {cr['hp']} hp.")]),

        slide("y01", "example", "Your turn: a weightlifter", 2,
              ("the book's exercise; it prints no answer.", "which takes more power: this lift or the pull-up? "
               "(Work it out.)", "mg Δy over t."),
              [T(f"A weightlifter raises a {lf['m']} kg barbell {lf['dy']} m in {lf['t']} s."),
               T("Estimate the power.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the same steps as the pull-up.", "more than a horsepower? (Yes.)", "mg Δy over t."),
              [EQ(f"P = \\frac{{mg\\,\\Delta y}}{{t}} = \\frac{{({lf['m']})({lf['g']})({lf['dy']})}}{{{lf['t']}}}"),
               EQ(f"P = {lf['P']}\\;\\mathrm{{W}}", answer=True),
               T(f"About {lf['hp']} hp.")]),

        slide("z01", "close", "Summary", 2,
              ("next chapter: potential energy and conservation of energy.", "what is a watt? (A joule per second.)",
               "work per second."),
              [T("$P = dW/dt$, in watts (J/s)."), T("$P = \\vec{F}\\cdot\\vec{v}$."),
               T(f"1 hp = {HP} W.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "pull-up and uphill car, and its weightlifter exercise.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    th = math.degrees(math.atan(data(7)["car_hill"]["grade"]))
    return lesson(ID, TITLE,
                  ["Relate the work done during a time interval to the power delivered.",
                   "Find the power expended by a force acting on a moving body."],
                  slides,
                  [claim("c_power", "Power is the rate of doing work, P = dW/dt; average power is W / t; the unit is "
                                    "the watt, 1 J/s."),
                   claim("c_hp", "One horsepower is 746 W."),
                   claim("c_fv", "The power delivered by a force is P = F . v.")],
                  [drawing("d_hill", "incline", "The car on the grade (angle exaggerated): weight, normal force and "
                           "the drive force up the slope.", theta=max(th, 25.0), angle_text="$\\theta$",
                           forces=[["$\\vec{w}$", "weight", 1.0, "red"], ["$\\vec{N}$", "normal", 0.9, "blue"],
                                   ["$\\vec{F}$", "up", 0.6, "blue"]])])
