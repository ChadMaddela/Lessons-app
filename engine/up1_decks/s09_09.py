"""9.09 Center of Mass, part 1 (OpenStax 9.6). Our own words and drawings. Book values come from
assets/up1/data/ch09.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "9.09"
TITLE = "Center of Mass (Part 1)"


def earth_moon() -> dict:
    """The book's Example 1: origin at Earth's centre, Moon at 3.82 x 10^8 m. R = m_m r / (m_e + m_m); depth below
    the surface = R_E - R. The book gives r as 3.82 x 10^5 m (it uses 10^8) and puts 5.98 x 10^24 kg in the
    denominator, printing 4.64 x 10^6 m."""
    e = data(9)["earth_moon"]
    R = e["mm"] * e["r"] / (e["me"] + e["mm"])
    return {"me": sci(e["me"], 3), "mm": sci(e["mm"], 3), "r": sci(e["r"], 3), "R": sci(R, 3), "Re": sci(e["Re"], 3),
            "depth": sci(e["Re"] - R, 3), "km": g(round((e["Re"] - R) / 1000, -1)), "book": sci(e["book_R"], 3),
            "frac": sf(R / e["Re"], 2), "bme": sci(e["book_me_used"], 3), "br": sci(e["book_r_given"], 3)}


def nacl() -> dict:
    """The book's Example 2: a cubic NaCl cell of edge 2.36 x 10^-10 m, Na and Cl ions on alternate corners
    (Cl at the origin). Masses from atomic mass units (1 u = 1.660 x 10^-27 kg). Each coordinate of the centre
    of mass is the mass-weighted mean over the eight corners."""
    n = data(9)["nacl"]
    a, mNa, mCl = n["a"], n["Na_u"] * n["u"], n["Cl_u"] * n["u"]
    corners = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    ms = [mCl if (i + j + k) % 2 == 0 else mNa for i, j, k in corners]
    M = sum(ms)
    r = [sum(m * c[q] * a for m, c in zip(ms, corners)) / M for q in range(3)]
    face = sum(m for m, c in zip(ms, corners) if c[0] == 1)
    return {"a": sci(a, 3), "mNa": sci(mNa, 4), "mCl": sci(mCl, 4), "M": sci(M, 4), "face": sci(face, 4),
            "x": sci(r[0], 3), "y": sci(r[1], 3), "z": sci(r[2], 3), "r": sci(math.sqrt(sum(q * q for q in r)), 3),
            "Na": g(n["Na_u"]), "Cl": g(n["Cl_u"]), "u": sci(n["u"], 4)}


def triangle() -> dict:
    """Our own exercise: three point masses (assumed values); x_CM = sum m x / M, y_CM = sum m y / M."""
    t = data(9)["triangle_assumed"]
    M = sum(t["m"])
    x = sum(m * v for m, v in zip(t["m"], t["x"])) / M
    y = sum(m * v for m, v in zip(t["m"], t["y"])) / M
    return {"m": [g(v) for v in t["m"]], "x": [g(v) for v in t["x"]], "y": [g(v) for v in t["y"]], "M": g(M),
            "sx": g(sum(m * v for m, v in zip(t["m"], t["x"]))), "px": " + ".join(f"({g(m)})({g(v)})" for m, v in zip(t["m"], t["x"])),
            "py": " + ".join(f"({g(m)})({g(v)})" for m, v in zip(t["m"], t["y"])), "sy": g(sum(m * v for m, v in zip(t["m"], t["y"]))),
            "xc": sf(x, 3), "yc": sf(y, 3), "raw": (t, x, y)}


def spec() -> dict:
    em, na, tr = earth_moon(), nacl(), triangle()
    t, xc, yc = tr["raw"]
    pts = [[x, y, f"{g(m)} kg", 0.12 + 0.05 * m] for m, x, y in zip(t["m"], t["x"], t["y"])]
    slides = [
        slide("s01", "intro", TITLE, 2, ("one point moves as if all the mass were there and all the outside forces "
              "acted on it.", "a spinning thrown hammer: does any point follow a smooth curve? (Yes, the centre of "
              "mass.)", "the balance point."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("where it is, and how it moves.", "must the centre of mass be inside the object? (No: think of a "
               "ring.)", "weighted average position."),
              [T("Explain what the centre of mass is and why it helps."), T("Calculate it in two and three "
                                                                           "dimensions."),
               T("Find its velocity and acceleration.")]),

        slide("k01", "concepts", "Where the centre of mass is", 3,
              ("a mass-weighted average of positions.", "two equal masses: where is it? (Halfway between.)",
               "heavier pieces pull it closer."),
              [EQ("\\vec{r}_{\\mathrm{CM}} = \\frac{1}{M}\\sum_j m_j\\vec{r}_j, \\quad M = \\sum_j m_j"),
               EQ("x_{\\mathrm{CM}} = \\frac{1}{M}\\sum_j m_j x_j"),
               T("The same for $y$ and $z$.", "c_pos"),
               T("It need not sit on any mass: a ring, a hollow ball.", "c_pos")]),
        slide("k02", "concepts", "Velocity of the centre of mass", 2,
              ("differentiate the position formula.", "no outside force: what does v_CM do? (Stays the same.)",
               "weighted average of velocities."),
              [EQ("\\vec{v}_{\\mathrm{CM}} = \\frac{1}{M}\\sum_j m_j\\vec{v}_j = \\frac{\\vec{p}_{\\mathrm{tot}}}{M}"),
               T("Steps: choose axes; locate each mass; add the masses; use the formula for each "
                 "coordinate.", "c_pos")]),

        slide("k03", "concepts", "Internal forces cancel", 3,
              ("inside a system the forces come in third-law pairs.", "can you lift yourself by your own belt? (No: "
               "internal forces cancel.)", "only outside forces count."),
              [T("Internal forces cancel in pairs.", "c_ext"),
               EQ("\\vec{F}_{\\mathrm{ext}} = \\frac{d\\vec{p}_{\\mathrm{tot}}}{dt} = M\\vec{a}_{\\mathrm{CM}}"),
               T("The centre of mass moves like one particle of mass $M$.", "c_ext")]),

        slide("e1a", "example", "Example 1: Earth and Moon", 2,
              ("the book's Earth-Moon example; origin at Earth's centre.", "outside Earth or inside? (Inside.)",
               "x_CM with Earth at zero."),
              [T(f"Earth: ${em['me']}$ kg. Moon: ${em['mm']}$ kg, ${em['r']}$ m from Earth's centre."),
               T("Find the centre of mass of the pair, and compare with Earth's radius, "
                 f"${em['Re']}$ m.")], diagram="d_em"),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"the book prints ${em['book']}$ m: it uses ${em['bme']}$ kg in one place; it also gives the "
               f"distance as ${em['br']}$ m.", "so what do Earth and Moon orbit? (A point inside Earth.)", "Earth's term is "
               "zero."),
              [EQ(f"R = \\frac{{m_m r}}{{m_e + m_m}} = \\frac{{({em['mm']})({em['r']})}}{{{em['me']} + {em['mm']}}}"),
               EQ(f"R = {em['R']}\\;\\mathrm{{m}}", answer=True),
               EQ(f"R_E - R = {em['Re']} - {em['R']} = {em['depth']}\\;\\mathrm{{m}}"),
               T(f"About {em['km']} km below Earth's surface.")]),

        slide("e2a", "example", "Example 2: a salt crystal cell", 2,
              ("the book's NaCl example: a cube with sodium and chloride ions on alternate corners.", "where do you "
               "guess it is? (The centre of the cube.)", "same formula, three coordinates."),
              [T(f"A cube of edge ${na['a']}$ m has 4 Na and 4 Cl ions on alternate corners, Cl at the origin."),
               T(f"Masses: Na {na['Na']} u, Cl {na['Cl']} u; 1 u = ${na['u']}$ kg."),
               T("Find the centre of mass.")]),
        slide("e2b", "example", "Example 2: solution", 4,
              ("on the face x = a sit two Na and two Cl, half the total mass.", "why are x, y and z equal? (The cube "
               "looks the same along each axis.)", "half the mass at x = a."),
              [EQ(f"m_{{\\mathrm{{Na}}}} = {na['mNa']}, \\quad m_{{\\mathrm{{Cl}}}} = {na['mCl']}, \\quad M = {na['M']}\\;\\mathrm{{kg}}"),
               T(f"Mass on the face $x = a$: $2m_{{\\mathrm{{Na}}}} + 2m_{{\\mathrm{{Cl}}}} = {na['face']}$ kg."),
               EQ(f"x_{{\\mathrm{{CM}}}} = \\frac{{({na['face']})({na['a']})}}{{{na['M']}}} = {na['x']}\\;\\mathrm{{m}}"),
               EQ(f"x_{{\\mathrm{{CM}}}} = y_{{\\mathrm{{CM}}}} = z_{{\\mathrm{{CM}}}} = {na['x']}\\;\\mathrm{{m}}",
                  answer=True),
               T(f"The centre of the cube; ${na['r']}$ m from the origin.")]),

        slide("y01", "example", "Your turn: three masses", 2,
              ("our own exercise.", "nearer the 2 kg or the 3 kg mass? (The 3 kg.)", "weighted average."),
              [T(f"{tr['m'][0]} kg at ({tr['x'][0]}, {tr['y'][0]}), {tr['m'][1]} kg at ({tr['x'][1]}, {tr['y'][1]}) "
                 f"and {tr['m'][2]} kg at ({tr['x'][2]}, {tr['y'][2]}), in metres."),
               T("Find the centre of mass.")], diagram="d_tri_q"),
        slide("y02", "example", "Your turn: answer", 2,
              ("add the masses, then each coordinate.", "is it inside the triangle? (Yes.)", "Σmx/M, Σmy/M."),
              [EQ(f"M = {tr['M']}\\;\\mathrm{{kg}}"),
               EQ(f"\\sum m x = {tr['px']} = {tr['sx']},\\quad \\sum m y = {tr['py']} = {tr['sy']}"),
               EQ(f"x_{{\\mathrm{{CM}}}} = \\frac{{{tr['sx']}}}{{{tr['M']}}} = {tr['xc']}\\;\\mathrm{{m}}", answer=True),
               EQ(f"y_{{\\mathrm{{CM}}}} = \\frac{{{tr['sy']}}}{{{tr['M']}}} = {tr['yc']}\\;\\mathrm{{m}}", answer=True)],
              diagram="d_tri"),

        slide("z01", "close", "Summary", 2,
              ("next: continuous objects and motion of the centre of mass.", "what moves the centre of mass? "
               "(Only external forces.)", "weighted average."),
              [T("$\\vec{r}_{\\mathrm{CM}} = \\sum m_j\\vec{r}_j / M$."),
               T("$\\vec{F}_{\\mathrm{ext}} = M\\vec{a}_{\\mathrm{CM}}$."),
               T("$\\vec{v}_{\\mathrm{CM}} = \\vec{p}_{\\mathrm{tot}}/M$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Earth-Moon pair and salt cell; the exercise is ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the meaning and usefulness of the concept of center of mass.",
                   "Calculate the center of mass of a given system.",
                   "Apply the center of mass concept in two and three dimensions.",
                   "Calculate the velocity and acceleration of the center of mass."],
                  slides,
                  [claim("c_ext", "Internal forces cancel in pairs, so the net external force equals the rate of "
                                  "change of total momentum, F_ext = M a_CM."),
                   claim("c_pos", "The center of mass is r_CM = (1/M) sum m_j r_j, component by component; it need "
                                  "not coincide with any mass.")],
                  [drawing("d_em", "masses", "Earth at the origin and the Moon (not to scale); the cross marks the "
                           "centre of mass, inside Earth.",
                           points=[[0, 0, "Earth", 0.55], [5, 0, "Moon", 0.18]], cm=[0.6, 0, "CM"], axes=["$x$", ""]),
                   drawing("d_tri_q", "masses", "Three point masses; positions in metres.", points=pts, axes=["$x$", "$y$"]),
                   drawing("d_tri", "masses", f"The centre of mass (cross) at ({tr['xc']}, {tr['yc']}) m.", points=pts,
                           cm=[xc, yc, "CM"], axes=["$x$", "$y$"])])
