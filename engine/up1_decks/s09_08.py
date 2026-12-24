"""9.08 Collisions in Multiple Dimensions (OpenStax 9.5). Our own words and drawings. Book values come from
assets/up1/data/ch09.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "9.08"
TITLE = "Collisions in Multiple Dimensions"
PU = "\\;\\mathrm{kg}\\cdot\\mathrm{m/s}"


def traffic(swap: bool = False) -> dict:
    """The book's Example 1: a 1200 kg car going east at 60 km/h and a 3000 kg truck going north at 40 km/h lock
    together. v_x = m_c v_c / M, v_y = m_T v_T / M, speed and angle from east. The book prints its angle formula
    upside down and calls 59 degrees 'east of north'; it is 59 degrees north of east (31 degrees east of north).
    Your turn (ours): the two speeds swapped."""
    t = data(9)["traffic"]
    kc, kT = (t["vT_kmh"], t["vc_kmh"]) if swap else (t["vc_kmh"], t["vT_kmh"])
    f = t["kmh_per_ms"]
    vc, vT = kc / f, kT / f
    M = t["mc"] + t["mT"]
    vx, vy = t["mc"] * vc / M, t["mT"] * vT / M
    v = math.hypot(vx, vy)
    th = math.degrees(math.atan2(vy, vx))
    return {"mc": g(t["mc"]), "mT": g(t["mT"]), "kc": g(kc), "kT": g(kT), "vc": sf(vc, 4), "vT": sf(vT, 4), "M": g(M),
            "vx": sf(vx, 3), "vy": sf(vy, 3), "v": sf(v, 3), "kmh": sf(v * f, 3), "f": g(f), "th": sf(th, 2),
            "co": sf(90 - th, 2), "pc": t["mc"] * vc, "pT": t["mT"] * vT}


def scuba() -> dict:
    """The book's Example 2: a 31.7 lb tank at rest bursts into three pieces: 10 lb at 235 mi/h along +x, 7 lb at
    172 mi/h at 19 degrees to the first; find the third. Units converted here with 1 lb = 0.45359 kg and
    1 mi/h = 0.44704 m/s; the book rounds kilograms first (6.7 kg, 106 m/s, 6.49 degrees)."""
    s = data(9)["scuba"]
    M, m1, m2 = s["tank_lb"] * s["lb_kg"], s["m1_lb"] * s["lb_kg"], s["m2_lb"] * s["lb_kg"]
    v1, v2 = s["v1_mph"] * s["mph_ms"], s["v2_mph"] * s["mph_ms"]
    m3 = M - m1 - m2
    c, sn = math.cos(math.radians(s["deg"])), math.sin(math.radians(s["deg"]))
    px, py = -(m1 * v1 + m2 * v2 * c), -(m2 * v2 * sn)
    p3 = math.hypot(px, py)
    return {"lb": [g(s["tank_lb"]), g(s["m1_lb"]), g(s["m2_lb"])], "mph": [g(s["v1_mph"]), g(s["v2_mph"])],
            "deg": g(s["deg"]), "M": sf(M, 4), "m1": sf(m1, 4), "m2": sf(m2, 4), "m3": sf(m3, 3), "v1": sf(v1, 5),
            "v2": sf(v2, 4), "px": sf(px, 3), "py": sf(py, 3), "p3": sf(p3, 3), "v3": sf(p3 / m3, 3),
            "phi": sf(math.degrees(math.atan2(-py, -px)), 3), "cos": sf(c, 4), "sin": sf(sn, 4),
            "lbkg": g(s["lb_kg"]), "mphms": g(s["mph_ms"]), "bm": g(s["book_m3"]), "bv": g(s["book_v3"]),
            "bp": g(s["book_phi"]), "vec": [m1 * v1, 0.0, m2 * v2 * c, m2 * v2 * sn, px, py]}


def spec() -> dict:
    tr, ts, sc = traffic(), traffic(swap=True), scuba()
    k = 1 / 10000
    slides = [
        slide("s01", "intro", TITLE, 2, ("momentum is a vector, so it is conserved in each direction separately.",
              "two cars meet at a crossroads and stick: which way does the wreck slide? (Between their two "
              "directions.)", "x and y separately."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("same law, now with components.", "how many conservation equations in 2D? (Two.)", "split into x and y."),
              [T("Write momentum as a 2D vector."), T("Write conservation in components."),
               T("Find the final momentum as a vector.")]),

        slide("k01", "concepts", "Components", 3,
              ("Newton's second law holds in each direction.", "a force only in x: can it change p_y? (No.)",
               "x and y do not mix."),
              [EQ("F_x = \\frac{dp_x}{dt}, \\quad F_y = \\frac{dp_y}{dt}"),
               T("Closed system: $p_x$ and $p_y$ are each conserved.", "c_comp"),
               EQ("p_{f,x} = p_{1i,x} + p_{2i,x}, \\quad p_{f,y} = p_{1i,y} + p_{2i,y}")]),
        slide("k02", "concepts", "Steps", 3,
              ("four steps, the last one is Pythagoras.", "where does the angle come from? (tan θ = v_y / v_x.)",
               "x, then y, then combine."),
              [T("1. Choose a closed system and axes.", "c_steps"),
               T("2. Conserve momentum in $x$; solve.", "c_steps"),
               T("3. Conserve momentum in $y$; solve.", "c_steps"),
               T("4. Combine:", "c_steps"),
               EQ("v = \\sqrt{v_x^2 + v_y^2}, \\quad \\tan\\theta = \\frac{v_y}{v_x}")]),

        slide("e1a", "example", "Example 1: a crash at a crossroads", 2,
              ("the book's traffic example; east is +x, north is +y.", "which way will the wreck go? (North of east, "
               "nearer north: the truck's momentum is bigger.)", "x and y separately."),
              [T(f"A {tr['mc']} kg car going east at {tr['kc']} km/h hits a {tr['mT']} kg truck going north at "
                 f"{tr['kT']} km/h."),
               T("They lock together. Find the velocity of the wreck just after.")], diagram="d_traffic"),
        slide("e1b", "example", "Example 1: components", 2,
              ("convert to m/s, then conserve momentum in x and in y.", "is kinetic energy conserved? (No: they "
               "stick.)", "x and y separately."),
              [EQ(f"v_c = \\frac{{{tr['kc']}}}{{{tr['f']}}} = {tr['vc']}\\;\\mathrm{{m/s}}, \\quad v_T = "
                  f"\\frac{{{tr['kT']}}}{{{tr['f']}}} = {tr['vT']}\\;\\mathrm{{m/s}}"),
               EQ(f"x:\\;\\; m_c v_c = M v_x \\;\\Rightarrow\\; v_x = \\frac{{({tr['mc']})({tr['vc']})}}{{{tr['M']}}} = "
                  f"{tr['vx']}\\;\\mathrm{{m/s}}"),
               EQ(f"y:\\;\\; m_T v_T = M v_y \\;\\Rightarrow\\; v_y = \\frac{{({tr['mT']})({tr['vT']})}}{{{tr['M']}}} = "
                  f"{tr['vy']}\\;\\mathrm{{m/s}}")]),
        slide("e1c", "example", "Example 1: speed and direction", 2,
              (f"the book writes its angle formula upside down; {tr['th']}° is measured from east, which is "
               f"{tr['co']}° east of north.", "in km/h? (About "
               f"{tr['kmh']}.)", "Pythagoras, then tan."),
              [EQ(f"v = \\sqrt{{{tr['vx']}^2 + {tr['vy']}^2}} = {tr['v']}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"\\theta = \\tan^{{-1}}\\frac{{{tr['vy']}}}{{{tr['vx']}}} = {tr['th']}^\\circ", answer=True),
               T("North of east.")], diagram="d_traffic"),

        slide("e2a", "example", "Example 2: a bursting tank", 2,
              ("the book's scuba-tank example; the tank was at rest, so the total momentum is zero.", "which way "
               "does the third piece go? (Back and down, opposite the other two.)", "zero before, zero after."),
              [T(f"A {sc['lb'][0]} lb tank at rest bursts into three pieces, moving in one plane."),
               T(f"Piece 1: {sc['lb'][1]} lb at {sc['mph'][0]} mi/h along $+x$."),
               T(f"Piece 2: {sc['lb'][2]} lb at {sc['mph'][1]} mi/h, at {sc['deg']}° above $+x$."),
               T("Find the mass and velocity of piece 3.")], diagram="d_scuba"),
        slide("e2b", "example", "Example 2: units and mass", 2,
              (f"convert to SI first: 1 lb is {sc['lbkg']} kg, 1 mi/h is {sc['mphms']} m/s.", "where does the mass come from? "
               "(What is left of the tank.)", "SI first."),
              [EQ(f"M = ({sc['lb'][0]})({sc['lbkg']}) = {sc['M']}\\;\\mathrm{{kg}}"),
               EQ(f"m_1 = {sc['m1']}, \\quad m_2 = {sc['m2']}\\;\\mathrm{{kg}}"),
               EQ(f"v_1 = {sc['v1']}, \\quad v_2 = {sc['v2']}\\;\\mathrm{{m/s}}"),
               EQ(f"m_3 = {sc['M']} - {sc['m1']} - {sc['m2']} = {sc['m3']}\\;\\mathrm{{kg}}", answer=True)]),
        slide("e2c", "example", "Example 2: momentum of piece 3", 4,
              (f"the book rounds kilograms first and prints {sc['bm']} kg, {sc['bv']} m/s at {sc['bp']}°.", "why the minus signs? (Piece 3 "
               "cancels the other two.)", "zero total in x and in y."),
              [EQ(f"p_{{3x}} = -[({sc['m1']})({sc['v1']}) + ({sc['m2']})({sc['v2']})({sc['cos']})] = {sc['px']}"),
               EQ(f"p_{{3y}} = -({sc['m2']})({sc['v2']})({sc['sin']}) = {sc['py']}"),
               EQ(f"p_3 = {sc['p3']}{PU}, \\quad v_3 = \\frac{{{sc['p3']}}}{{{sc['m3']}}} = {sc['v3']}"
                  "\\;\\mathrm{m/s}", answer=True),
               T(f"Direction: {sc['phi']}° below the $-x$ axis.")]),

        slide("y01", "example", "Your turn: speeds swapped", 2,
              ("our own variation of Example 1.", "nearer north than before? (Yes.)", "same steps."),
              [T(f"Repeat Example 1 with the car at {ts['kc']} km/h and the truck at {ts['kT']} km/h.")]),
        slide("y02", "example", "Your turn: answer", 3,
              ("only the speeds change.", "faster or slower wreck than before? (Faster: more momentum.)",
               "x, y, combine."),
              [EQ(f"v_x = \\frac{{({ts['mc']})({ts['vc']})}}{{{ts['M']}}} = {ts['vx']}, \\quad "
                  f"v_y = \\frac{{({ts['mT']})({ts['vT']})}}{{{ts['M']}}} = {ts['vy']}"),
               EQ(f"v = {ts['v']}\\;\\mathrm{{m/s}}, \\quad \\theta = {ts['th']}^\\circ", answer=True),
               T("The angle is measured north of east.")]),

        slide("z01", "close", "Summary", 2,
              ("next: centre of mass.", "how many equations in 3D? (Three.)", "one law per direction."),
              [T("Momentum is conserved in each direction separately."), T("Solve $x$ and $y$, then combine."),
               T("Convert units to SI first.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "crossroads crash and bursting scuba tank; the exercise is ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    v = sc["vec"]
    return lesson(ID, TITLE,
                  ["Express momentum as a two-dimensional vector.",
                   "Write equations for momentum conservation in component form.",
                   "Calculate momentum in two dimensions, as a vector quantity."],
                  slides,
                  [claim("c_comp", "Momentum is conserved independently in each direction for a closed system."),
                   claim("c_steps", "Strategy: conserve momentum in x, then in y, then combine with the Pythagorean "
                                    "theorem and find the angle.")],
                  [drawing("d_traffic", "vector_plot", "The car's momentum (east) plus the truck's (north) gives the "
                           "wreck's momentum; drawn to scale.",
                           vecs=[["$\\vec{p}_c$", tr["pc"] * k, 0.0, "blue", -1.0],
                                 ["$\\vec{p}_T$", 0.0, tr["pT"] * k, "blue", -1.0]],
                           resultant=["$\\vec{p}_w$", "red", 1.0], axes=["E", "N"]),
                   drawing("d_scuba", "vector_plot", "The three pieces' momenta, drawn to scale from the origin; they "
                           "add to zero.",
                           vecs=[["$\\vec{p}_1$", v[0] / 100, v[1] / 100, "blue", -1.0],
                                 ["$\\vec{p}_2$", v[2] / 100, v[3] / 100, "blue", 1.0],
                                 ["$\\vec{p}_3$", v[4] / 100, v[5] / 100, "red", -1.0]],
                           mode="origin", axes=["$x$", "$y$"])])
