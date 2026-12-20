"""4.04 Projectile Motion (OpenStax 4.3). Our own words and drawings. Book values come from
assets/up1/data/ch04.json; every number on a slide is computed below. Up is positive; a_x = 0, a_y = -g."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "4.04"
TITLE = "Projectile Motion"
G = data(4)["g"]


def path(v0: float, deg: float, gg: float, n: int = 80) -> tuple[list, list]:
    """Points of a level-ground trajectory from launch to landing."""
    th = math.radians(deg)
    T_ = 2 * v0 * math.sin(th) / gg
    ts = [i * T_ / n for i in range(n + 1)]
    return [v0 * math.cos(th) * t for t in ts], [v0 * math.sin(th) * t - gg * t * t / 2 for t in ts]


def angles() -> dict:
    """Same launch speed at 15, 45 and 75 deg on level ground (the book's Figure 4.4.5 values: 50 m/s)."""
    v0, degs = data(4)["angles_v0"], (15, 45, 75)
    curves = []
    for k, dg in enumerate(degs):
        xs, ys = path(v0, dg, G)
        curves.append([f"{dg}°", xs, ys, ["blue", "red", "grey"][k], len(xs) // 2, "left"])
    R = [v0 ** 2 * math.sin(math.radians(2 * dg)) / G for dg in degs]
    return {"v0": g(v0), "degs": degs, "R": [sf(r, 3) for r in R], "curves": curves,
            "xticks": [[R[0], sf(R[0], 3)], [R[1], sf(R[1], 3)]]}


def firework() -> dict:
    """The book's Example 4.7: 70.0 m/s at 75.0 deg, explodes at the top; g = 9.80 m/s^2."""
    f = data(4)["firework"]
    v0, th, gg = f["v0"], math.radians(f["deg"]), f["g"]
    v0x, v0y = v0 * math.cos(th), v0 * math.sin(th)
    h = v0y ** 2 / (2 * gg)
    t = v0y / gg
    x = v0x * t
    s = math.hypot(x, h)
    ang = math.degrees(math.atan2(h, x))
    xs, ys = path(v0, f["deg"], gg)
    half = len(xs) // 2 + 1
    return {"v0": sf(v0, 3), "deg": sf(f["deg"], 3), "g": sf(gg, 3), "v0y": sf(v0y, 3), "v0x": sf(v0x, 3),
            "h": sf(h, 3), "t": sf(t, 3), "x": sf(x, 3), "s": sf(s, 3),
            "s_r": sf(math.hypot(float(sf(x, 3)), float(sf(h, 3))), 3), "ang": sf(ang, 3),
            "curve": [["", xs[:half], ys[:half], "red"]], "pt": [[x, h, "explodes", "ink", "right"]],
            "xt": [[x, sf(x, 3)]], "yt": [[h, sf(h, 3)]], "dashed": [[x, 0, x, h], [0, h, x, h]]}


def tennis() -> dict:
    """The book's Example 4.8: 30.0 m/s at 45 deg, caught 10.0 m above launch on the way down.
    The book prints the impact angle as -53.1 deg (ratio inverted); tan^-1(vy/vx) gives -36.9 deg."""
    t_ = data(4)["tennis"]
    v0, th, y = t_["v0"], math.radians(t_["deg"]), t_["y"]
    v0x, v0y = v0 * math.cos(th), v0 * math.sin(th)
    A, B, C = G / 2, -v0y, y
    disc = math.sqrt(B * B - 4 * A * C)
    t1, t2 = (-B - disc) / (2 * A), (-B + disc) / (2 * A)
    vy = v0y - G * t2
    return {"v0": sf(v0, 3), "deg": g(t_["deg"]), "y": sf(y, 3), "v0y": sf(v0y, 3), "A": sf(A, 3), "C": sf(C, 3),
            "t1": sf(t1, 2), "t2": sf(t2, 3), "vx": sf(v0x, 3), "vy": sf(vy, 3), "v": sf(math.hypot(v0x, vy), 3),
            "ang": sf(math.degrees(math.atan2(vy, v0x)), 3), "book": sf(t_["book_angle"], 3)}


def golf() -> dict:
    """The book's Example 4.9: both shots land 90 m away on level ground, at 30 and 70 deg. v0 = sqrt(R g / sin 2 th).
    Trajectory y = tan(th) x - g x^2 / (2 v0^2 cos^2 th)."""
    gd = data(4)["golf"]
    R = gd["R"]
    rows, curves = [], []
    for k, dg in enumerate(gd["deg"]):
        th = math.radians(dg)
        v0 = math.sqrt(R * G / math.sin(2 * th))
        c2 = G / (2 * v0 ** 2 * math.cos(th) ** 2)
        rows.append((g(dg), sf(v0, 3), sf(math.tan(th), 3 if dg > 45 else 2), sf(c2, 3 if dg > 45 else 2)))
        xs, ys = path(v0, dg, G)
        curves.append([f"{dg}°", xs, ys, ["blue", "red"][k], len(xs) // 2, "left"])
    return {"R": g(R), "rows": rows, "curves": curves, "xt": [[R, g(R)]]}


def rock() -> dict:
    """The book's Exercise 4.3: thrown horizontally at 15.0 m/s off a 100.0 m cliff. Velocity at impact."""
    r = data(4)["rock"]
    t = math.sqrt(2 * r["h"] / G)
    vy = -G * t
    v = math.hypot(r["v"], vy)
    return {"h": sf(r["h"], 4), "v0": sf(r["v"], 3), "t": sf(t, 3), "vy": sf(vy, 3), "v": sf(v, 3),
            "ang": sf(math.degrees(math.atan2(vy, r["v"])), 3)}


def spec() -> dict:
    a, f, t, gf, y = angles(), firework(), tennis(), golf(), rock()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a thrown ball, a kicked football, a water jet: all follow the same kind of "
              "curve.", "what shape does a thrown ball trace? (An arch, a parabola.)", "sideways steady, up-down "
              "free fall."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("split the motion into x and y and solve each.", "what is the x acceleration? (Zero.)",
               "two simple motions at once."),
              [T("Analyse projectile motion as two straight-line motions."),
               T("Find the time of flight, maximum height and range."),
               T("Handle a landing at a different height."),
               T("Write the equation of the path.")]),

        slide("k01", "concepts", "Two motions at once", 3,
              ("gravity pulls down only, so the sideways velocity never changes.", "does a faster sideways throw "
               "fall slower? (No.)", "steady sideways, free fall down."),
              [T("A projectile moves under gravity alone; we ignore air.", "c_proj"),
               T(f"Horizontal: $a_x = 0$, so $v_x$ stays the same.", "c_proj"),
               T(f"Vertical: $a_y = -g = -{g(G)}$ m/s², free fall.", "c_proj"),
               T("The two share only the time.", "c_proj")], diagram="d_angles"),
        slide("k02", "concepts", "The equations", 4,
              ("split the launch velocity first, then use one set per axis.", "which part of v₀ sets how high it "
               "goes? (v₀ sin θ.)", "split, then two sets."),
              [EQ("v_{0x} = v_0\\cos\\theta_0, \\quad v_{0y} = v_0\\sin\\theta_0"),
               EQ("x = x_0 + v_{0x}t"),
               EQ("v_y = v_{0y} - gt, \\quad y = y_0 + v_{0y}t - \\frac{1}{2}gt^2"),
               EQ("v_y^2 = v_{0y}^2 - 2g(y - y_0)")]),
        slide("k03", "concepts", "Level ground: three results", 3,
              ("only when it lands at the launch height.", f"which angle goes farthest? (45°.)",
               "time, height, range."),
              [EQ("T = \\frac{2v_0\\sin\\theta_0}{g}, \\quad h = \\frac{v_{0y}^2}{2g}"),
               EQ("R = \\frac{v_0^2\\sin 2\\theta_0}{g}"),
               T("Use these only when launch and landing are at the same height.", "c_level"),
               T(f"Range is largest at 45°; angles that add to 90° give the same range.", "c_level")],
              diagram="d_angles"),
        slide("k04", "concepts", "The path is a parabola", 2,
              ("remove t between x and y and you get y as a quadratic in x.", "what shape is y = bx − cx²? "
               "(A parabola.)", "a quadratic curve."),
              [EQ("y = (\\tan\\theta_0)\\,x - \\frac{g}{2(v_0\\cos\\theta_0)^2}\\,x^2"),
               T("With $x_0 = y_0 = 0$; the path is a parabola.", "c_path"),
               T(f"Same speed ({a['v0']} m/s): {a['degs'][0]}° and {a['degs'][2]}° both land {a['R'][0]} m away; "
                 f"{a['degs'][1]}° lands {a['R'][1]} m away.", "c_level")], diagram="d_angles"),

        slide("e1a", "example", "Example 1: a firework", 2,
              ("the book's Example 4.7.", "what is v_y at the top? (Zero.)", "top: v_y = 0."),
              [T(f"A shell is fired at {f['v0']} m/s, {f['deg']}° above the horizontal."),
               T("It explodes at its highest point."),
               T("Find the height and time of the explosion, how far across it is, and the total displacement.")]),
        slide("e1b", "example", "Example 1: solution", 4,
              (f"use g = {f['g']} m/s², as the book does; t = v₀y/g. Unrounded values give {f['s']} m; the slide "
               f"uses the rounded {f['x']} and {f['h']} m, as the book does.", "is the displacement along the launch line? (No: "
               "the path curves.)", "vertical first, then horizontal."),
              [EQ(f"v_{{0y}} = {f['v0y']}, \\quad v_{{0x}} = {f['v0x']}\\;\\mathrm{{m/s}}"),
               EQ(f"h = \\frac{{{f['v0y']}^2}}{{2({f['g']})}} = {f['h']}\\;\\mathrm{{m}}", answer=True),
               EQ(f"t = \\frac{{v_{{0y}}}}{{g}} = {f['t']}\\;\\mathrm{{s}}", answer=True),
               EQ(f"x = ({f['v0x']})({f['t']}) = {f['x']}\\;\\mathrm{{m}}", answer=True),
               T(f"Displacement: √({f['x']}² + {f['h']}²) = {f['s_r']} m at {f['ang']}° above the horizontal.")],
              diagram="d_fw"),

        slide("e2a", "example", "Example 2: a tennis ball", 2,
              ("the book's Example 4.8; it lands higher than it started.", "can we use the level-ground range? "
               "(No.)", "solve y(t) for t."),
              [T(f"A ball leaves the racket at {t['v0']} m/s, {t['deg']}° above the horizontal."),
               T(f"A spectator catches it {t['y']} m above the launch point, on the way down."),
               T("Find the time, and the speed and direction when caught.")]),
        slide("e2b", "example", "Example 2: solution", 4,
              (f"two roots: {t['t1']} s on the way up, {t['t2']} s on the way down. The book prints −{t['book']}° "
               "for the angle; that inverts the ratio.", "why take the later time? (Caught on the way down.)",
               "quadratic, then components."),
              [EQ(f"{t['y']} = {t['v0y']}t - {t['A']}t^2 \\;\\Rightarrow\\; t = {t['t2']}\\;\\mathrm{{s}}", answer=True),
               EQ(f"v_x = {t['vx']}, \\quad v_y = {t['vy']}\\;\\mathrm{{m/s}}"),
               EQ(f"v = {t['v']}\\;\\mathrm{{m/s}}, \\quad \\theta = {t['ang']}^\\circ", answer=True),
               T("The angle is below the horizontal.")]),

        slide("e3a", "example", "Example 3: two golf shots", 2,
              ("the book's Example 4.9; both land on level ground.", "which needs the faster launch? (Work it "
               "out.)", "range formula backwards."),
              [T(f"Two shots must each land {gf['R']} m away on level ground."),
               T(f"One is launched at {gf['rows'][0][0]}°, the other at {gf['rows'][1][0]}°."),
               T("Find each launch speed and the equation of each path.")]),
        slide("e3b", "example", "Example 3: solution", 4,
              ("rearrange the range formula for v₀.", "which goes higher? (The steeper shot.)",
               "same range, different paths."),
              [EQ("v_0 = \\sqrt{\\frac{Rg}{\\sin 2\\theta_0}}"),
               *[e for r in gf["rows"] for e in (
                   EQ(f"{r[0]}^\\circ:\\; v_0 = {r[1]}\\;\\mathrm{{m/s}}", answer=True),
                   EQ(f"y = {r[2]}x - {r[3]}x^2"))]], diagram="d_golf"),

        slide("y01", "example", "Your turn: a rock off a cliff", 2,
              ("the book's Exercise 4.3; thrown horizontally, so v₀y = 0.", "where do you put the origin? "
               "(At the throw.)", "fall time from the height."),
              [T(f"A rock is thrown horizontally at {y['v0']} m/s off a {y['h']} m cliff."),
               T("Find the time to land and the velocity at impact.")]),
        slide("y02", "example", "Your turn: answers", 3,
              ("the horizontal speed does not change.", "which part of the impact velocity is bigger? (Vertical.)",
               "fall time, then components."),
              [EQ(f"t = \\sqrt{{\\frac{{2({y['h']})}}{{{g(G)}}}}} = {y['t']}\\;\\mathrm{{s}}", answer=True),
               EQ(f"v_x = {y['v0']}, \\quad v_y = {y['vy']}\\;\\mathrm{{m/s}}"),
               EQ(f"v = {y['v']}\\;\\mathrm{{m/s}}, \\quad \\theta = {y['ang']}^\\circ", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 4.5: circular motion.", "what is a_x for a projectile? (Zero.)",
               "steady sideways, free fall down."),
              [T("Split $v_0$; $v_x$ is constant; $y$ is free fall."),
               T("Level ground: $T$, $h$ and $R$ formulas."),
               T("Other landings: solve $y(t)$ for $t$."),
               T("The path is a parabola.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 4.7 to 4.9, the angle comparison uses its Figure 4.4.5 speed, and the rock is its Exercise "
               "4.3.", "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Use one-dimensional motion in perpendicular directions to analyze projectile motion.",
                   "Calculate the range, time of flight, and maximum height of a projectile that is launched and "
                   "impacts a flat, horizontal surface.",
                   "Find the time of flight and impact velocity of a projectile that lands at a different height "
                   "from that of launch.",
                   "Calculate the trajectory of a projectile."],
                  slides,
                  [claim("c_proj", "A projectile moves under gravity alone: a_x = 0 and a_y = -g, sharing the time."),
                   claim("c_level", "Time of flight, maximum height and range formulas apply only for launch and "
                                    "impact at the same height; range is largest at 45 degrees."),
                   claim("c_path", "The trajectory of a projectile is a parabola.")],
                  [drawing("d_angles", "graph", "Same launch speed at three angles on level ground.",
                           curves=a["curves"], xlabel="$x$ (m)", ylabel="$y$ (m)", xticks=a["xticks"]),
                   drawing("d_fw", "graph", "The shell's path up to the explosion at the top.", curves=f["curve"],
                           points=f["pt"], dashed=f["dashed"], xlabel="$x$ (m)", ylabel="$y$ (m)", xticks=f["xt"],
                           yticks=f["yt"]),
                   drawing("d_golf", "graph", "Two paths with the same range: the steeper one rises much higher.",
                           curves=gf["curves"], xlabel="$x$ (m)", ylabel="$y$ (m)", xticks=gf["xt"])])
