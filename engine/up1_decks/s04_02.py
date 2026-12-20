"""4.02 Displacement and Velocity Vectors (OpenStax 4.1). Our own words and drawings. Book values come from
assets/up1/data/ch04.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks import vec
from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "4.02"
TITLE = "Displacement and Velocity Vectors"


def satellite() -> dict:
    """The book's Example 4.1: polar orbit 400 km up (r = 6770 km), from over the North Pole to latitude -45 deg.
    Origin at Earth's centre, +y north, +x east."""
    s = data(4)["satellite"]
    r = s["R_km"] + s["alt_km"]
    r1 = (0.0, float(r))
    r2 = vec.polar(r, s["lat_deg"])
    dr = vec.sub(r2, r1)
    return {"r": g(r), "R": g(s["R_km"]), "alt": g(s["alt_km"]), "lat": g(abs(s["lat_deg"])),
            "r1": vec.vtex(r1, dp=0, unit="km"), "r2": vec.vtex(r2, dp=0, unit="km"),
            "dr": vec.vtex(dr, dp=0, unit="km"), "m": f"{vec.mag(dr):,.0f}", "th": sf(vec.angle(dr), 3),
            "plot": [["$\\vec{r}_1$", *r1, "blue", 1.0], ["$\\Delta\\vec{r}$", *dr, "red", -1.0]]}


def brownian() -> dict:
    """The book's Example 4.2: four displacements in micrometres; total, its size and its angle in the xz plane."""
    ds = data(4)["brownian_um"]
    tot = vec.add(*ds)
    m = vec.mag(tot)
    ang = math.degrees(math.atan2(tot[2], tot[0]))
    return {"ds": [vec.vtex(d, dp=1) for d in ds], "tot": f"\\left({vec.vtex(tot, dp=1)}\\right)\\;\\mu\\mathrm{{m}}", "m": sf(m, 3),
            "z": sf(tot[2], 3), "book_z": sf(data(4)["brownian_book_z"], 2),
            "ang": sf(ang, 2)}


def velocity() -> dict:
    """The book's Example 4.3: r(t) = 2.0 t^2 i + (2.0 + 3.0 t) j + 5.0 t k m."""
    v = data(4)["vel_fn"]
    a, b0, b1, c = v["a"], v["b0"], v["b1"], v["c"]
    r = lambda t: (a * t * t, b0 + b1 * t, c * t)  # noqa: E731
    vt = lambda t: (2 * a * t, b1, c)  # noqa: E731
    t, t1, t2 = v["t"], v["t1"], v["t2"]
    avg = vec.mul(1 / (t2 - t1), vec.sub(r(t2), r(t1)))
    fn = (f"{sf(a, 2)}t^2\\,\\hat{{i}} + ({sf(b0, 2)} + {sf(b1, 2)}t)\\,\\hat{{j}} + {sf(c, 2)}t\\,\\hat{{k}}")
    return {"fn": fn, "t": sf(t, 2), "t1": sf(t1, 2), "t2": sf(t2, 2), "v": vec.vtex(vt(t), dp=1, unit="m/s"),
            "s": sf(vec.mag(vt(t)), 2), "r1": vec.vtex(r(t1), dp=0, unit="m"), "r2": vec.vtex(r(t2), dp=0, unit="m"),
            "avg": vec.vtex(avg, dp=1, unit="m/s")}


def turn() -> dict:
    """The book's Exercise 4.1: r(t) = 3.0 t^3 i + 4.0 j (m). v(3 s) against the average from 2 s to 4 s."""
    e = data(4)["ex41"]
    A = e["A"]
    v3 = 3 * A * e["t"] ** 2
    avg = (A * e["t2"] ** 3 - A * e["t1"] ** 3) / (e["t2"] - e["t1"])
    return {"A": sf(A, 2), "y": sf(e["y"], 2), "t": g(e["t"]), "t1": g(e["t1"]), "t2": g(e["t2"]),
            "dA": sf(3 * A, 2), "v3": g(v3), "avg": g(avg)}


def spec() -> dict:
    s, b, v, y = satellite(), brownian(), velocity(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("in chapter 3 motion was along a line; now it can go anywhere in a plane "
              "or in space.", "how would you describe where a drone is? (Three numbers: x, y, z.)",
              "same ideas, now as vectors."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("each chapter 3 idea becomes a vector.", "what is new? (Directions in 2D and 3D.)",
               "one equation per axis."),
              [T("Write position vectors."), T("Find displacement in two or three dimensions."),
               T("Find the velocity vector from the position vector."), T("Find the average velocity.")]),

        slide("k01", "concepts", "The position vector", 3,
              ("an arrow from the origin to the object; its components are the coordinates.",
               "if the object moves, what changes? (The components, with time.)", "coordinates as one arrow."),
              [EQ("\\vec{r}(t) = x(t)\\,\\hat{i} + y(t)\\,\\hat{j} + z(t)\\,\\hat{k}"),
               T("It points from the origin to the object.", "c_pos"),
               T("Each coordinate can change with time.", "c_pos")], diagram="d_axes"),
        slide("k02", "concepts", "Displacement", 3,
              ("subtract the old position vector from the new one.", "does the path matter? (No, only start "
               "and end.)", "end minus start, as vectors."),
              [EQ("\\Delta\\vec{r} = \\vec{r}(t_2) - \\vec{r}(t_1)"),
               T("Subtract component by component.", "c_disp"),
               T("Only the start and end points matter.", "c_disp")]),
        slide("k03", "concepts", "Velocity in 2D and 3D", 4,
              ("take the slope of each coordinate separately.", "which way does the velocity point? (Along the "
               "path, tangent to it.)", "slope of each component."),
              [EQ("\\vec{v} = \\frac{d\\vec{r}}{dt} = v_x\\hat{i} + v_y\\hat{j} + v_z\\hat{k}"),
               EQ("v_x = \\frac{dx}{dt}, \\quad v_y = \\frac{dy}{dt}, \\quad v_z = \\frac{dz}{dt}"),
               T("It is tangent to the path.", "c_vel"),
               EQ("\\vec{v}_{\\mathrm{avg}} = \\frac{\\vec{r}(t_2) - \\vec{r}(t_1)}{t_2 - t_1}")]),
        slide("k04", "concepts", "Each direction on its own", 3,
              ("drop one ball and throw another sideways at the same moment: they land together.",
               "what does the sideways speed change about the fall? (Nothing.)", "x and y do not talk."),
              [T("Motions along perpendicular axes are independent.", "c_indep"),
               T("Solve the x motion and the y motion separately.", "c_indep"),
               T("Time is the one thing they share.", "c_indep")]),

        slide("e1a", "example", "Example 1: a satellite moves", 2,
              ("the book's Example 4.1; origin at Earth's centre.", "how long is each position vector? "
               f"(Radius + height = {s['r']} km.)", "two arrows from the centre."),
              [T(f"A satellite orbits {s['alt']} km above Earth (radius {s['R']} km)."),
               T(f"It moves from over the North Pole to latitude {s['lat']}° south."),
               T("Find its displacement: size and direction.")], diagram="d_sat"),
        slide("e1b", "example", "Example 1: solution", 4,
              ("+y north and +x east; the angle is measured from +x.", "why is the displacement longer than "
               "the radius? (It cuts across the circle.)", "new minus old."),
              [EQ(f"\\vec{{r}}_1 = {s['r1']}"), EQ(f"\\vec{{r}}_2 = {s['r2']}"),
               EQ(f"\\Delta\\vec{{r}} = {s['dr']}"),
               EQ(f"|\\Delta\\vec{{r}}| = {s['m']}\\;\\mathrm{{km}}, \\quad \\theta = {s['th']}^\\circ",
                  answer=True)], diagram="d_sat"),

        slide("e2a", "example", "Example 2: a particle jiggles", 2,
              ("the book's Example 4.2: Brownian motion, in micrometres.", "how do you add four displacements? "
               "(Component by component.)", "add each column."),
              [T("Four displacements (µm):"), *[EQ(f"\\Delta\\vec{{r}}_{i + 1} = {d}") for i, d in enumerate(b["ds"])],
               T("Find the total displacement and its size.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"the y parts cancel, so the result lies in the xz plane. The book prints {b['book_z']} for the z "
               f"part, but its four listed displacements add to {b['z']}.", "where does the particle end up? "
               "(Mostly along z.)", "sum, then size."),
              [EQ(f"\\Delta\\vec{{r}}_{{\\mathrm{{total}}}} = {b['tot']}", answer=True),
               EQ(f"|\\Delta\\vec{{r}}_{{\\mathrm{{total}}}}| = {b['m']}\\;\\mu\\mathrm{{m}}", answer=True),
               T(f"It makes {b['ang']}° with the x axis, in the xz plane.")]),

        slide("e3a", "example", "Example 3: velocity from r(t)", 2,
              ("the book's Example 4.3.", "which components change with time? (x, y and z.)",
               "slope of each part."),
              [EQ(f"\\vec{{r}}(t) = {v['fn']}\\;\\mathrm{{m}}"),
               T(f"(a) Find the velocity and speed at $t = {v['t']}$ s."),
               T(f"(b) Find the average velocity from {v['t1']} s to {v['t2']} s.")]),
        slide("e3b", "example", "Example 3: solution", 4,
              ("(a) take each slope; (b) two positions, divide by the time.", "why are (a) and (b) the same "
               "here? (x grows as t², and the interval is centred on 2 s.)", "slope vs chord."),
              [EQ(f"(a)\\;\\vec{{v}}({v['t']}) = {v['v']}, \\quad v = {v['s']}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"\\vec{{r}}({v['t1']}) = {v['r1']}, \\quad \\vec{{r}}({v['t2']}) = {v['r2']}"),
               EQ(f"(b)\\;\\vec{{v}}_{{\\mathrm{{avg}}}} = {v['avg']}", answer=True)]),

        slide("y01", "example", "Your turn: instant vs average", 2,
              ("the book's Exercise 4.1.", "will they be equal? (Check.)", "slope vs chord."),
              [EQ(f"\\vec{{r}}(t) = {y['A']}t^3\\,\\hat{{i}} + {y['y']}\\,\\hat{{j}}\\;\\mathrm{{m}}"),
               T(f"(a) Find the velocity at $t = {y['t']}$ s."),
               T(f"(b) Is the average velocity from {y['t1']} s to {y['t2']} s the same?")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("for t³ the average over a centred interval is bigger than the slope at the middle.",
               "why? (The curve bends up.)", "they differ."),
              [EQ(f"(a)\\;\\vec{{v}} = {y['dA']}t^2\\,\\hat{{i}} \\;\\Rightarrow\\; \\vec{{v}}({y['t']}) = "
                  f"{y['v3']}\\,\\hat{{i}}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"(b)\\;\\vec{{v}}_{{\\mathrm{{avg}}}} = {y['avg']}\\,\\hat{{i}}\\;\\mathrm{{m/s}}: "
                  "\\text{not the same}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 4.3: the acceleration vector.", "what do x and y share? (Time.)",
               "chapter 3, one axis at a time."),
              [T("Position vector: $\\vec{r} = x\\hat{i} + y\\hat{j} + z\\hat{k}$."),
               T("Displacement: $\\Delta\\vec{r} = \\vec{r}_2 - \\vec{r}_1$."),
               T("Velocity: slope of each component; tangent to the path."),
               T("Perpendicular motions are independent.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 4.1 to 4.3 and the exercise is its Exercise 4.1.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Calculate position vectors in a multidimensional displacement problem.",
                   "Solve for the displacement in two or three dimensions.",
                   "Calculate the velocity vector given the position vector as a function of time.",
                   "Calculate the average velocity in multiple dimensions."],
                  slides,
                  [claim("c_pos", "The position vector runs from the origin to the particle; its components are the "
                                  "coordinates."),
                   claim("c_disp", "Displacement is the difference of the final and initial position vectors."),
                   claim("c_vel", "The velocity vector is dr/dt and is tangent to the path."),
                   claim("c_indep", "Motions along perpendicular axes are independent of each other.")],
                  [drawing("d_axes", "axes3d", "Right-handed axes; the position vector runs from the origin."),
                   drawing("d_sat", "vector_plot", "r1 from Earth's centre, the displacement, and r2.",
                           vecs=s["plot"], mode="chain", resultant=["$\\vec{r}_2$", "blue", -1.0],
                           axes=["$x$ (east)", "$y$ (north)"])])
