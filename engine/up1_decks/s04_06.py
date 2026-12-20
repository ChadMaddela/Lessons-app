"""4.06 Relative Motion in One and Two Dimensions (OpenStax 4.5). Our own words and drawings. Book values come
from assets/up1/data/ch04.json; every number on a slide is computed below. x east, y north."""

from __future__ import annotations

import math

from engine.up1_decks import vec
from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "4.06"
TITLE = "Relative Motion in One and Two Dimensions"


def train() -> dict:
    """The book's train: v_TE = 10 m/s east, a person walks to the back at 2 m/s. v_PE = v_PT + v_TE."""
    t = data(4)["train"]
    return {"te": g(t["v_TE"]), "pt": g(t["v_PT"]), "ptw": g(abs(t["v_PT"])), "pe": g(t["v_PT"] + t["v_TE"])}


def car_truck() -> dict:
    """The book's Example 4.13: car east at 80 km/h, truck south at 70 km/h. v_CT = v_CE + v_ET, v_ET = -v_TE."""
    c = data(4)["car_truck"]
    ce, te = (float(c["car_E"]), 0.0), (0.0, -float(c["truck_S"]))
    et = vec.mul(-1, te)
    ct = vec.add(ce, et)
    return {"ce": g(c["car_E"]), "ts": g(c["truck_S"]), "v": sf(vec.mag(ct), 3), "ang": sf(vec.angle(ct), 3),
            "ct": vec.vtex(ct, dp=0, unit="km/h"),
            "plot": [["$\\vec{v}_{CE}$", *ce, "blue", -1.0], ["$\\vec{v}_{ET}$", *et, "blue", -1.0]]}


def plane() -> dict:
    """The book's Example 4.14: airspeed 300 km/h, wind 90 km/h from the northeast (blowing toward the southwest);
    the ground track must be due north. East: v_PA sin(th) = wind component; north: v_PG = v_PA cos(th) - component.
    The book takes the heading as tan^-1(63.64/300) = 12 deg; sin^-1 gives 12.2 deg (both round to 12 deg)."""
    p = data(4)["plane_wind"]
    air, wind = p["air"], p["wind"]
    w = vec.polar(wind, 225)  # from the northeast = toward 225 deg
    th = math.asin(-w[0] / air)
    pa = (air * math.sin(th), air * math.cos(th))
    pg = vec.add(pa, w)
    assert abs(pg[0]) < 1e-9
    return {"air": g(air), "wind": g(wind), "wc": sf(abs(w[0]), 4), "th": sf(math.degrees(th), 3),
            "th2": sf(math.degrees(th), 2), "wd": g(225 - 180), "pg": sf(pg[1], 3), "pg2": sf(pg[1], 2), "pan": sf(pa[1], 4),
            "plot": [["$\\vec{v}_{PA}$", *pa, "blue", -1.0], ["$\\vec{v}_{AG}$", *w, "blue", -1.0]]}


def boat() -> dict:
    """The book's Exercise 4.6: boat heads north at 4.5 m/s across a river flowing east at 3.0 m/s."""
    b = data(4)["river"]
    v = math.hypot(b["boat_N"], b["river_E"])
    ang = math.degrees(math.atan2(b["river_E"], b["boat_N"]))
    return {"n": sf(b["boat_N"], 2), "e": sf(b["river_E"], 2), "v": sf(v, 3), "ang": sf(ang, 3)}


def spec() -> dict:
    t, c, p, y = train(), car_truck(), plane(), boat()
    slides = [
        slide("s01", "intro", TITLE, 2, ("how fast you are moving depends on who is watching.", "sitting on a moving "
              "bus, are you moving? (To the bus, no; to the road, yes.)", "velocity depends on the frame."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one rule with subscripts handles every case.", "what is a reference frame? (The thing you measure "
               "from.)", "add velocities as vectors."),
              [T("Explain reference frames."), T("Write the relative-velocity equation."),
               T("Draw the velocity vectors."), T("Solve relative-motion problems in 1D and 2D.")]),

        slide("k01", "concepts", "Reference frames", 3,
              (f"the walker's velocity is {t['pt']} m/s to the train but {t['pe']} m/s to the ground.",
               "which answer is right? (Both, each in its own frame.)", "say: relative to what?"),
              [T("A velocity is always measured relative to a frame.", "c_frame"),
               T(f"A train moves at {t['te']} m/s east; a passenger walks {t['ptw']} m/s toward the back.", "c_frame"),
               EQ(f"v_{{PE}} = v_{{PT}} + v_{{TE}} = {t['pt']} + {t['te']} = {t['pe']}\\;\\mathrm{{m/s}}")]),
        slide("k02", "concepts", "The subscript rule", 4,
              ("inner subscripts match and cancel: P S′ + S′ S gives P S.", "what is v_BA if you know v_AB? "
               "(Its negative.)", "chain the letters."),
              [EQ("\\vec{v}_{PS} = \\vec{v}_{PS'} + \\vec{v}_{S'S}"),
               T("The inner letters match, like links in a chain.", "c_chain"),
               EQ("\\vec{v}_{AB} = -\\vec{v}_{BA}"),
               T("Add them as vectors, using components.", "c_chain")]),
        slide("k03", "concepts", "Acceleration in moving frames", 2,
              ("if one frame moves at constant velocity relative to the other, both see the same acceleration.",
               "a ball dropped in a smooth train: same fall as on the ground? (Yes.)", "same a."),
              [EQ("\\vec{a}_{PS} = \\vec{a}_{PS'} + \\vec{a}_{S'S}"),
               T("If $S'$ moves at constant velocity, $\\vec{a}_{PS} = \\vec{a}_{PS'}$.", "c_acc")]),

        slide("e1a", "example", "Example 1: a car seen from a truck", 2,
              ("the book's Example 4.13; x east, y north.", "what does the truck driver see? (Write v_CT.)",
               "car relative to truck."),
              [T(f"A truck drives south at {c['ts']} km/h toward a crossing."),
               T(f"A car drives east at {c['ce']} km/h toward the same crossing."),
               T("Find the velocity of the car relative to the truck.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("v_ET is the truck's velocity reversed, so it points north.", "why does the car seem to move "
               "north-east? (The truck moves south.)", "chain, then Pythagoras."),
              [EQ("\\vec{v}_{CT} = \\vec{v}_{CE} + \\vec{v}_{ET}, \\quad \\vec{v}_{ET} = -\\vec{v}_{TE}"),
               EQ(f"\\vec{{v}}_{{CT}} = {c['ct']}"),
               EQ(f"v_{{CT}} = {c['v']}\\;\\mathrm{{km/h}}", answer=True),
               T(f"Direction: {c['ang']}° north of east.")], diagram="d_ct"),

        slide("e2a", "example", "Example 2: flying in a wind", 2,
              ("the book's Example 4.14; the wind comes from the northeast, so it blows toward the southwest.",
               "which way must the plane point? (A little east of north.)", "plane = air + wind."),
              [T(f"A plane flies at {p['air']} km/h relative to the air."),
               T(f"A {p['wind']} km/h wind blows from the northeast."),
               T("The plane must travel due north. Find its heading and its ground speed.")]),
        slide("e2b", "example", "Example 2: solution", 4,
              (f"the book uses tan for the heading and also gets about {p['th2']}°.",
               "why is the ground speed less than 300? (A head wind part.)", "cancel the east part."),
              [EQ("\\vec{v}_{PG} = \\vec{v}_{PA} + \\vec{v}_{AG}"),
               T(f"Wind east part: −{p['wind']} sin {p['wd']}° = −{p['wc']} km/h."),
               T("θ = heading east of north. East parts cancel:"),
               EQ(f"{p['air']}\\sin\\theta = {p['wc']} \\;\\Rightarrow\\; \\theta = {p['th']}^\\circ", answer=True),
               T("North parts:"),
               EQ(f"v_{{PG}} = {p['pan']} - {p['wc']} = {p['pg']}\\;\\mathrm{{km/h}}", answer=True)],
              diagram="d_wind"),

        slide("y01", "example", "Your turn: crossing a river", 2,
              ("the book's Exercise 4.6.", "does the boat go straight across? (No, it drifts east.)",
               "boat + river."),
              [T(f"A boat heads north at {y['n']} m/s relative to the water."),
               T(f"The river flows east at {y['e']} m/s."),
               T("Find the boat's velocity relative to the Earth.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the two velocities are at 90°.", "which way does it drift? (East.)", "Pythagoras."),
              [EQ(f"v = \\sqrt{{{y['n']}^2 + {y['e']}^2}} = {y['v']}\\;\\mathrm{{m/s}}", answer=True),
               T(f"Direction: {y['ang']}° east of north.")]),

        slide("z01", "close", "Summary", 2,
              ("next, chapter 5: Newton's laws.", "what is v_BA? (−v_AB.)", "chain the subscripts."),
              [T("A velocity is relative to a frame."), T("$\\vec{v}_{PS} = \\vec{v}_{PS'} + \\vec{v}_{S'S}$."),
               T("Frames at constant relative velocity measure the same acceleration.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the train is the book's, the "
               "examples are its Examples 4.13 and 4.14, and the boat is its Exercise 4.6.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the concept of reference frames.",
                   "Write the position and velocity vector equations for relative motion.",
                   "Draw the position and velocity vectors for relative motion.",
                   "Analyze one-dimensional and two-dimensional relative motion problems using the position and "
                   "velocity vector equations."],
                  slides,
                  [claim("c_frame", "A velocity is stated relative to a reference frame."),
                   claim("c_chain", "The velocity of a particle relative to S equals its velocity relative to S' plus "
                                    "the velocity of S' relative to S."),
                   claim("c_acc", "Frames moving at constant velocity relative to each other measure the same "
                                  "acceleration.")],
                  [drawing("d_ct", "vector_plot", "The car's ground velocity plus the reversed truck velocity.",
                           vecs=c["plot"], mode="chain", resultant=["$\\vec{v}_{CT}$", "red", 1.0],
                           axes=["E", "N"]),
                   drawing("d_wind", "vector_plot", "Air velocity plus wind gives a ground velocity due north.",
                           vecs=p["plot"], mode="chain", resultant=["$\\vec{v}_{PG}$", "red", 1.0, 0.4],
                           axes=["E", "N"])])
