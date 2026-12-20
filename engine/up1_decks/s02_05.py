"""2.05 Coordinate Systems and Components of a Vector, part 2 (OpenStax 2.2). Our own words and drawings. Book values
come from assets/up1/data/ch02.json; every number on a slide is computed below."""

from __future__ import annotations

from fractions import Fraction

from engine.up1_decks import vec
from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "2.05"
TITLE = "Coordinate Systems and Components of a Vector (Part 2)"


def coins() -> dict:
    """The book's Example 2.5.1: silver coin 20.0 m at 20 deg north of east; gold 10.0 m at 20 deg north of west.
    The book prints x = 18.9 m for the silver coin; 20.0 cos 20 deg = 18.8 m."""
    c = data(2)["coins"]
    out = {}
    for name in ("silver", "gold"):
        r, deg = c[name]
        x, y = vec.polar(r, deg)
        q = Fraction(deg, 180)
        rad = ("" if q.numerator == 1 else str(q.numerator)) + f"π/{q.denominator}"
        out[name] = {"r": f"{r:.1f}", "deg": deg, "rad": rad, "from_w": 180 - deg, "x": f"{x:.1f}", "y": f"{y:.1f}"}
    assert out["silver"]["x"] == "18.8"
    return out


def drone() -> dict:
    """The book's Example 2.5.2: from (300, 200, 100) m to (1200, 2100, 250) m. The book prints D = 4.44 km, which is
    D^2 in km^2; D = 2.11 km."""
    p = data(2)["drone_m"]
    dv = vec.sub(p["e"], p["b"])
    d2 = sum(x * x for x in dv) / 1e6
    return {"b": ", ".join(f"{x:.0f}" for x in p["b"]), "e": ", ".join(f"{x:.0f}" for x in p["e"]),
            "vec": vec.vtex(dv, dp=0, unit="m"), "D": sf(vec.mag(dv) / 1000, 3), "d2": f"{d2:.2f}"}


def speed() -> dict:
    """Your turn, the book's Exercise 2.7: u = (15.0, 31.7, 2.5) m/s; find its magnitude."""
    u = data(2)["drone_u_m_s"]
    return {"vec": vec.vtex(u, dp=1, unit="m/s"), "u": sf(vec.mag(u), 3)}


def spec() -> dict:
    c, dr, u = coins(), drone(), speed()
    s, g = c["silver"], c["gold"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("a radar screen gives distance and angle, not x and y; a drone also has "
              "height.", "how many numbers fix a point in a room? (Three.)", "two ways to locate a point."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("polar coordinates and the third dimension.", "where have you seen distance-and-angle? (Radar, "
               "compass bearings.)", "r and φ, or x, y, z."),
              [T("Change between polar and Cartesian coordinates."),
               T("Write a vector in three dimensions."), T("Find the magnitude of a 3D vector.")]),

        slide("k01", "concepts", "Polar coordinates", 4,
              ("a point can be given by its distance r from the origin and its angle φ from +x.",
               "what is φ for a point straight up the y axis? (90°, or π/2.)", "distance and angle."),
              [T("A point is $(r, \\varphi)$: distance from the origin and angle from +x.", "c_polar"),
               EQ("x = r\\cos\\varphi, \\qquad y = r\\sin\\varphi"),
               T("φ is often given in radians: 180° = π rad.", "c_polar")], diagram="d_polar"),
        slide("k02", "concepts", "Three dimensions", 4,
              ("add a third axis, z, at right angles to x and y.",
               "point x at you and y to your right: where is z? (Up.)", "x, y, z all at 90°."),
              [T("Right-handed axes: curl your fingers from x to y; your thumb points along z.", "c_3d"),
               EQ("\\vec{A} = A_x\\hat{i} + A_y\\hat{j} + A_z\\hat{k}"),
               T("Components from end points: $A_z = z_e - z_b$, like x and y.", "c_3d")], diagram="d_axes"),
        slide("k03", "concepts", "Magnitude in 3D", 2,
              ("Pythagoras again, with one more term.", "can a 3D vector be shorter than one component? (No.)",
               "square, add, square root."),
              [EQ("A = \\sqrt{A_x^2 + A_y^2 + A_z^2}"),
               T("Each component is a projection, so none is longer than $A$.", "c_mag3")]),

        slide("e1a", "example", "Example 1: buried coins", 1,
              ("the book's Example 2.5.1.", "which coin has a negative x? (The gold one, to the west.)",
               "angle from +x first."),
              [T(f"From a well (the origin, east = +x): a silver coin {s['r']} m away at {s['deg']}° north of east."),
               T(f"A gold coin {g['r']} m away at {g['from_w']}° north of west."),
               T("Give each in polar and Cartesian coordinates.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"north of west means φ = 180° − {g['from_w']}° = {g['deg']}°. The book prints 18.9 m for the silver coin's x; "
               f"20.0 cos 20° = {s['x']} m.", "why is the gold coin's y positive? (It is north.)",
               "cos for x, sin for y."),
              [T(f"Silver: $({s['r']}\\;\\mathrm{{m}}, {s['deg']}^\\circ)$ → $({s['x']}, {s['y']})$ m."),
               T(f"Gold: $({g['r']}\\;\\mathrm{{m}}, {g['deg']}^\\circ)$ → $({g['x']}, {g['y']})$ m."),
               T(f"In radians, {s['deg']}° = {s['rad']} and {g['deg']}° = {g['rad']}.")]),
        slide("e2a", "example", "Example 2: a drone takes off", 1,
              ("the book's Example 2.5.2.", "what are the three axes? (East, north, up.)", "end minus start."),
              [T("Axes from the control tower: x east, y north, z up."),
               T(f"The drone moves from ({dr['b']}) m to ({dr['e']}) m."),
               T("Find its displacement vector and its magnitude.")], diagram="d_axes"),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"subtract component by component. The book prints 4.44 km; that is $D^2$ = {dr['d2']} km² before the "
               "square root.", "does the answer look reasonable? (A drone flying about 2 km.)",
               "subtract, then Pythagoras."),
              [EQ(f"\\vec{{D}} = {dr['vec']}"),
               EQ(f"D = {dr['D']}\\;\\mathrm{{km}}", answer=True)]),

        slide("y01", "example", "Your turn: speed of the drone", 2,
              ("the book's Exercise 2.7.", "which component matters most? (The largest, y.)",
               "square, add, root."),
              [T("The drone's average velocity is"), EQ(f"\\vec{{u}} = {u['vec']}"),
               T("Find its speed (the magnitude).")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("speed is the magnitude of velocity.", "is it bigger than every component? (Yes.)",
               "Pythagoras in 3D."),
              [EQ(f"u = {u['u']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 2.6: adding vectors with components.", "how many components in 3D? (Three.)",
               "r and φ; or x, y, z."),
              [T("Polar: $x = r\\cos\\varphi$, $y = r\\sin\\varphi$."), T("Right-handed axes: x, y, z."),
               T("$\\vec{A} = A_x\\hat{i} + A_y\\hat{j} + A_z\\hat{k}$."),
               T("Magnitude: Pythagoras with three terms.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 2.5.1-2.5.2 and Exercise 2.7.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the relation between polar and Cartesian coordinates in a plane.",
                   "Describe vectors in three dimensions in terms of their components.",
                   "Find the magnitude of a vector in three dimensions."],
                  slides,
                  [claim("c_polar", "Polar coordinates (r, phi) relate to Cartesian by x = r cos(phi), y = r "
                                    "sin(phi), phi counterclockwise from +x."),
                   claim("c_3d", "In a right-handed system A = Ax i + Ay j + Az k; Az = ze - zb."),
                   claim("c_mag3", "A = sqrt(Ax^2 + Ay^2 + Az^2).")],
                  [drawing("d_polar", "polar", "A point at distance r and angle phi from +x."),
                   drawing("d_axes", "axes3d", "Right-handed axes with unit vectors i, j, k.")])
