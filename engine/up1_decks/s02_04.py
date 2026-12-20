"""2.04 Coordinate Systems and Components of a Vector, part 1 (OpenStax 2.2). Our own words and drawings. Book values
come from assets/up1/data/ch02.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks import vec
from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "2.04"
TITLE = "Coordinate Systems and Components of a Vector (Part 1)"


def direction(v) -> tuple[float, str]:
    """Angle counterclockwise from +x in [0, 360), and the quadrant note used on the slide."""
    t = vec.angle(v) % 360
    return t, ("second quadrant" if 90 < t < 180 else "third quadrant" if 180 < t < 270 else
               "fourth quadrant" if t > 270 else "first quadrant")


def pointer() -> dict:
    """The book's Examples 2.4.1-2.4.2: a mouse pointer moves from b(6.0, 1.6) cm to e(2.0, 4.5) cm."""
    p = data(2)["pointer_cm"]
    dv = vec.sub(p["e"], p["b"])
    t, quad = direction(dv)
    tan = dv[1] / dv[0]
    return {"bx": f"{p['b'][0]:.1f}", "by": f"{p['b'][1]:.1f}", "ex": f"{p['e'][0]:.1f}", "ey": f"{p['e'][1]:.1f}",
            "Dx": f"{dv[0]:+.1f}", "Dy": f"{dv[1]:+.1f}", "vec": vec.vtex(dv, dp=1, unit="cm"),
            "D": sf(vec.mag(dv), 2), "tan": f"{tan:.3f}", "raw": f"{math.degrees(math.atan(tan)):.1f}",
            "t": f"{t:.1f}", "quad": quad}


def trooper() -> list[dict]:
    """The book's Example 2.4.3: five legs of a search dog's route; +x east, +y north."""
    out = []
    for name, m, deg in data(2)["trooper"]:
        x, y = vec.polar(m, deg)
        out.append({"name": name, "m": f"{m:.1f}", "deg": deg, "x": vec.num(x, dp=1), "y": vec.num(y, dp=1)})
    return out


def fly() -> dict:
    """Your turn, the book's Exercises 2.4 and 2.5: a fly from (10.0, 8.0) cm to (5.0, 5.0) cm."""
    p = data(2)["fly_cm"]
    dv = vec.sub(p["e"], p["b"])
    t, quad = direction(dv)
    return {"b": f"({p['b'][0]:.1f}, {p['b'][1]:.1f})", "e": f"({p['e'][0]:.1f}, {p['e'][1]:.1f})",
            "vec": vec.vtex(dv, dp=1, unit="cm"), "D": sf(vec.mag(dv), 2), "t": f"{t:.0f}", "quad": quad}


def spec() -> dict:
    p, tr, fl = pointer(), trooper(), fly()
    angles = ", ".join(f"{t['deg']}°" for t in tr)
    slides = [
        slide("s01", "intro", TITLE, 2, ("drawing vectors is slow and rough; components turn them into numbers.",
              "how does a map give a location? (Two numbers: across and up.)", "break a vector into x and y."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("components are the main tool for the rest of the course.", "what is a grid on a map for? "
               "(Locating points.)", "x part and y part."),
              [T("Write a vector in components along $\\hat{i}$ and $\\hat{j}$."),
               T("Find a vector's magnitude and direction from its components."),
               T("Find the components from the magnitude and direction.")]),

        slide("k01", "concepts", "Components", 4,
              ("any arrow in a plane equals an x-arrow plus a y-arrow.",
               "what are $\\hat{i}$ and $\\hat{j}$? (Unit vectors along x and y.)", "x part + y part."),
              [EQ("\\vec{A} = A_x \\hat{i} + A_y \\hat{j}"),
               T("$A_x$ and $A_y$ are the scalar components; they can be negative.", "c_comp"),
               T("From the start point b to the end point e: $A_x = x_e - x_b$, $A_y = y_e - y_b$.", "c_comp")],
              diagram="d_comp"),
        slide("k02", "concepts", "Magnitude and direction", 4,
              ("Pythagoras gives the size; the tangent gives the angle.",
               "can the magnitude be negative? (No.)", "size from Pythagoras."),
              [EQ("A = \\sqrt{A_x^2 + A_y^2}, \\qquad \\tan\\theta_A = \\frac{A_y}{A_x}"),
               T("$\\theta_A$ is measured counterclockwise from +x.", "c_mag"),
               T("In the second or third quadrant, add 180° to the calculator's angle.", "c_mag")],
              diagram="d_comp"),
        slide("k03", "concepts", "From size and angle to components", 3,
              ("the reverse trip: cosine for x, sine for y.",
               "which component uses sine? (y, when θ is from +x.)", "cos for x, sin for y."),
              [EQ("A_x = A\\cos\\theta_A, \\qquad A_y = A\\sin\\theta_A"),
               T("Use the angle from +x, counterclockwise, and the signs come out right.", "c_polar"),
               T("Compass directions must first be turned into that angle.", "c_polar")], diagram="d_comp"),

        slide("e1a", "example", "Example 1: a mouse pointer", 1,
              ("the book's Examples 2.4.1 and 2.4.2.", "which way does the pointer move? (Left and up.)",
               "end minus start."),
              [T(f"A pointer moves from b({p['bx']}, {p['by']}) cm to e({p['ex']}, {p['ey']}) cm."),
               T("Find its displacement in components, then its magnitude and direction.")]),
        slide("e1b", "example", "Example 1: solution", 4,
              (f"tan θ = {p['tan']}; the calculator gives {p['raw']}°, but the vector is in the {p['quad']}, "
               "so add 180°.", "why add 180°? (x is negative, y positive.)", "end − start, then Pythagoras."),
              [EQ(f"\\vec{{D}} = {p['vec']}"),
               EQ(f"D = {p['D']}\\;\\mathrm{{cm}}, \\quad \\theta_D = {p['t']}^\\circ", answer=True),
               T(f"The angle is in the {p['quad']}.")]),
        slide("e2a", "example", "Example 2: a search dog", 1,
              ("the book's Example 2.4.3.", "what angle is \"south\"? (270°.)", "compass to angle, then cos and sin."),
              [T("A dog runs five legs; +x is east and +y is north:"),
               T("; ".join(f"{t['m']} m {t['name']}" for t in tr[:3]) + ";"),
               T("; ".join(f"{t['m']} m {t['name']}" for t in tr[3:]) + ". Find each leg's components.")]),
        slide("e2b", "example", "Example 2: solution", 4,
              ("turn each compass direction into an angle from +x first.",
               "which legs have a negative x? (Those heading west.)", "cos for x, sin for y."),
              [T(f"Angles from +x: {angles}."),
               T("; ".join(f"({t['x']}, {t['y']})" for t in tr[:3]) + " m;"),
               T("; ".join(f"({t['x']}, {t['y']})" for t in tr[3:]) + " m.")]),

        slide("y01", "example", "Your turn: a fly", 3,
              ("the book's Exercises 2.4 and 2.5.", "which quadrant? (Both components negative.)",
               "end − start."),
              [T(f"A fly walks on graph paper from {fl['b']} cm to {fl['e']} cm."),
               T("Find its displacement in components, its magnitude and its direction.")]),
        slide("y02", "example", "Your turn: answers", 2,
              (f"the vector is in the {fl['quad']}, so add 180° to the calculator's angle.",
               "does the answer point down-left? (Yes.)", "check the quadrant."),
              [EQ(f"\\vec{{D}} = {fl['vec']}"),
               EQ(f"D = {fl['D']}\\;\\mathrm{{cm}}, \\quad \\theta = {fl['t']}^\\circ", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 2.5: polar coordinates and three dimensions.", "what do you add for the second "
               "quadrant? (180°.)", "x part and y part."),
              [T("$\\vec{A} = A_x\\hat{i} + A_y\\hat{j}$."), T("Magnitude by Pythagoras; $\\tan\\theta = A_y/A_x$."),
               T("$A_x = A\\cos\\theta$, $A_y = A\\sin\\theta$, θ from +x."), T("Always check the quadrant.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 2.4.1-2.4.3.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe vectors in two dimensions in terms of their components.",
                   "Find the magnitude and direction angle of a vector from its components.",
                   "Find the components of a vector from its magnitude and direction."],
                  slides,
                  [claim("c_comp", "A vector in a plane is the sum of its x and y vector components, A = Ax i + "
                                   "Ay j; components from endpoints are differences of coordinates."),
                   claim("c_mag", "A = sqrt(Ax^2 + Ay^2); tan(theta) = Ay/Ax with theta counterclockwise from +x, "
                                  "adding 180 degrees in quadrants II and III."),
                   claim("c_polar", "Ax = A cos(theta) and Ay = A sin(theta) for theta measured counterclockwise "
                                    "from +x.")],
                  [drawing("d_comp", "components2", "A vector A and its components Ax and Ay.")])
