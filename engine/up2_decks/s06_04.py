"""6.4 Applying Gauss's Law (University Physics Vol. 2, 6.4). Our own words; the field results for the sphere,
cylinder and plane are the book's; its examples are symbolic, so the numbers in the examples and the exercise are
ours, with values in assets/up2/data/ch06.json, and every number on a slide is computed below. The book writes rho
for rho_0 in the uniform sphere and calls 2 pi R sigma 'R sigma' for the cylindrical shell; we use the derivation's
values."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "06.04"
TITLE = "Applying Gauss's Law"


def sphere() -> dict:
    """Our numbers: uniformly charged ball, E = kQ/r^2 outside and kQr/R^3 inside."""
    c, o = data(6)["const"], data(6)["own"]
    q, rr, ro, ri = o["sph_Q_nC"] * 1e-9, o["sph_R"], o["sph_r_out"], o["sph_r_in"]
    return {"Qn": sf(o["sph_Q_nC"], 3), "Q": sci(q, 3), "R": sf(rr, 3), "ro": sf(ro, 3), "ri": sf(ri, 3),
            "k": sci(c["k"], 3), "Eo": sci(c["k"] * q / ro ** 2, 3), "Ei": sci(c["k"] * q * ri / rr ** 3, 3)}


def line() -> dict:
    """Our numbers: long line, E = lambda / (2 pi eps0 r)."""
    c, o = data(6)["const"], data(6)["own"]
    lam = o["line_lam_uC"] * 1e-6
    return {"lu": sf(o["line_lam_uC"], 3), "lam": sci(lam, 3), "r": sf(o["line_r"], 3), "eps": sci(c["eps0"], 3),
            "E": sci(lam / (2 * math.pi * c["eps0"] * o["line_r"]), 3)}


def plane() -> dict:
    """Our exercise: large sheet, E = sigma / (2 eps0)."""
    c, o = data(6)["const"], data(6)["own"]
    s = o["plane_sigma_uC"] * 1e-6
    return {"su": sf(o["plane_sigma_uC"], 3), "s": sci(s, 3), "eps": sci(c["eps0"], 3),
            "E": sci(s / (2 * c["eps0"]), 3)}


def profile() -> dict:
    """E against r for a uniform ball (shape only): rises linearly to r = R, then falls as 1/r^2."""
    xin = [i / 10 for i in range(11)]
    xout = [1 + i / 10 for i in range(21)]
    return {"curves": [["", xin, xin, "red"], ["", xout, [1 / x ** 2 for x in xout], "red"]],
            "xticks": [[1, "$R$"]], "dashed": [[1, 0, 1, 1]],
            "texts": [[0.12, 0.62, "$\\propto r$", "red", "left"], [2.0, 0.42, "$\\propto 1/r^2$", "red", "left"]],
            "xlabel": "$r$", "ylabel": "$E$"}


def spec() -> dict:
    sp, ln, pl, pr = sphere(), line(), plane(), profile()
    slides = [
        slide("s01", "intro", TITLE, 2, ("Gauss's law gives E in one line when the charge is arranged "
              "symmetrically.", "what shapes are symmetric? (Ball, long rod, flat sheet.)", "pick a surface that "
              "matches the shape."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("with symmetry, E is the same size all over the Gaussian surface and the integral becomes E × area.",
               "why does symmetry help? (E is constant on the surface.)", "flux = E × area."),
              [T("Recognize spherical, cylindrical and planar symmetry."),
               T("Choose a Gaussian surface that matches the symmetry."),
               T("Find $E$ for a ball, a long line and a flat sheet.")]),

        slide("k01", "concepts", "Using symmetry", 3,
              ("choose the surface so E is the same size everywhere on it and points straight through it.",
               "what if the charge were lopsided? (Gauss's law is true but does not give E easily.)",
               "E × area = q_enc / ε₀."),
              [T("Choose a closed surface where $E$ has one size and crosses at right angles.", "c_sym"),
               EQ("EA = \\frac{q_{\\mathrm{enc}}}{\\varepsilon_0} \\;\\Rightarrow\\; "
                  "E = \\frac{q_{\\mathrm{enc}}}{\\varepsilon_0 A}"),
               T("Three cases: sphere, cylinder, plane.", "c_sym")]),
        slide("k02", "concepts", "Spherical symmetry", 3,
              ("a Gaussian sphere of radius r around the centre.", "outside the ball, does its size matter? (No: "
               "only its total charge.)", "acts like a point charge."),
              [EQ("E(4\\pi r^2) = \\frac{q_{\\mathrm{enc}}}{\\varepsilon_0} \\;\\Rightarrow\\; "
                  "E = k\\frac{q_{\\mathrm{enc}}}{r^2}"),
               T("Here $k = 1/(4\\pi\\varepsilon_0)$.", "c_sphere"),
               T("Outside ($r \\ge R$): $q_{\\mathrm{enc}} = Q$, like a point charge at the centre.", "c_sphere"),
               T("Inside: only the charge within $r$ counts.", "c_sphere")], diagram="d_sphere"),
        slide("k03", "concepts", "Inside a uniform ball", 3,
              ("inside, the enclosed charge grows as r³ while the area grows as r².", "where is E largest? (At "
               "the surface, r = R.)", "up inside, down outside."),
              [T("Uniform ball, $r < R$: $q_{\\mathrm{enc}} = Q\\,r^3/R^3$.", "c_ball"),
               EQ("E_{\\mathrm{in}} = k\\frac{Qr}{R^3} = \\frac{\\rho_0 r}{3\\varepsilon_0}"),
               T("$\\rho_0$: charge per volume (C/m³). $E$ peaks at $R$.", "c_ball")], diagram="d_profile"),
        slide("k04", "concepts", "Cylindrical symmetry", 3,
              ("a Gaussian cylinder around a long line: E crosses the curved side; the flat ends get no flux.",
               "why no flux through the ends? (E runs along them.)", "same answer as the long line, quicker."),
              [EQ("E(2\\pi rL) = \\frac{\\lambda L}{\\varepsilon_0} \\;\\Rightarrow\\; "
                  "E = \\frac{\\lambda}{2\\pi\\varepsilon_0 r}"),
               T("$\\lambda$: charge per length; $r$: distance from the line.", "c_cyl"),
               T("Charged tube of radius $R$: $E = 0$ inside; outside, $\\lambda = 2\\pi R\\sigma$.", "c_cyl")],
              diagram="d_cyl"),
        slide("k05", "concepts", "Planar symmetry", 2,
              ("a Gaussian box through the sheet: flux leaves both faces.", "does E depend on distance? (No.)",
               "two faces, so 2EA."),
              [EQ("E(2A) = \\frac{\\sigma A}{\\varepsilon_0} \\;\\Rightarrow\\; E = \\frac{\\sigma}{2\\varepsilon_0}"),
               T("Points away from a + sheet on both sides.", "c_plane")], diagram="d_plane"),

        slide("e1a", "example", "Example 1: a charged ball", 1,
              ("our numbers for the book's sphere results.", "which formula for each point? (Outside: point "
               "charge; inside: kQr/R³.)", "check r against R first."),
              [T(f"A ball of radius {sp['R']} m holds {sp['Qn']} nC spread evenly."),
               T(f"Find $E$ at {sp['ro']} m and at {sp['ri']} m from the centre.")]),
        slide("e1b", "example", "Example 1: outside", 2,
              ("the point is outside, so all the charge counts.", "would a point charge give the same? (Yes.)",
               "kQ/r²."),
              [EQ(f"E = k\\frac{{Q}}{{r^2}} = \\frac{{({sp['k']})({sp['Q']})}}{{({sp['ro']})^2}}"),
               EQ(f"E = {sp['Eo']}\\;\\mathrm{{N/C}}\\;\\text{{(outward)}}", answer=True)]),
        slide("e1c", "example", "Example 1: inside", 2,
              ("the point is inside, so only part of the charge counts.", "what is E at the centre? (Zero.)",
               "kQr/R³."),
              [EQ(f"E = k\\frac{{Qr}}{{R^3}} = \\frac{{({sp['k']})({sp['Q']})({sp['ri']})}}{{({sp['R']})^3}}"),
               EQ(f"E = {sp['Ei']}\\;\\mathrm{{N/C}}\\;\\text{{(outward)}}", answer=True)]),
        slide("e2a", "example", "Example 2: a long charged rod", 1,
              ("our numbers for the book's cylinder result.", "which Gaussian surface? (A cylinder.)",
               "λ/(2πε₀r)."),
              [T(f"A long thin rod carries $\\lambda = {ln['lu']}$ μC/m."),
               T(f"Find $E$ at {ln['r']} m from it.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("same answer as 2kλ/r from the last chapter.", "at twice the distance? (Half.)", "1/r fall-off."),
              [EQ(f"E = \\frac{{\\lambda}}{{2\\pi\\varepsilon_0 r}} = \\frac{{{ln['lam']}}}"
                  f"{{2\\pi({ln['eps']})({ln['r']})}}"),
               EQ(f"E = {ln['E']}\\;\\mathrm{{N/C}}\\;\\text{{(away from the rod)}}", answer=True)]),

        slide("y01", "example", "Your turn: a charged sheet", 2,
              ("our own exercise.", "which Gaussian surface? (A box through the sheet.)", "σ/(2ε₀)."),
              [T(f"A large flat sheet carries $\\sigma = {pl['su']}$ μC/m²."),
               T("Use Gauss's law to find $E$ near it.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("flux leaves through both faces of the box.", "would E change farther away? (No.)",
               "2EA = σA/ε₀."),
              [EQ("E(2A) = \\frac{\\sigma A}{\\varepsilon_0}"),
               EQ(f"E = \\frac{{\\sigma}}{{2\\varepsilon_0}} = \\frac{{{pl['s']}}}{{2({pl['eps']})}} = {pl['E']}"
                  "\\;\\mathrm{N/C}", answer=True),
               T("Direction: away from the sheet, on both sides.")]),

        slide("z01", "close", "Summary", 2,
              ("next: conductors.", "which surface for a long rod? (A cylinder.)", "match the surface to the "
               "shape."),
              [T("Sphere: $E = kq_{\\mathrm{enc}}/r^2$; uniform ball inside: $E = kQr/R^3$."),
               T("Long line: $E = \\lambda/(2\\pi\\varepsilon_0 r)$."),
               T("Sheet: $E = \\sigma/(2\\varepsilon_0)$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the field results are the book's; the numbers "
               "in the examples and the exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain what spherical, cylindrical, and planar symmetry are.",
                   "Recognize whether or not a given system possesses one of these symmetries.",
                   "Apply Gauss's law to determine the electric field of a system with one of these symmetries."],
                  slides,
                  [claim("c_sym", "With symmetry, E has constant magnitude on a suitable Gaussian surface and is "
                                  "normal to it, so EA = q_enc / eps0."),
                   claim("c_sphere", "For spherical symmetry E = q_enc / (4 pi eps0 r^2); outside, q_enc is the "
                                     "total charge, as for a point charge at the centre."),
                   claim("c_ball", "Inside a uniformly charged sphere E = rho0 r / (3 eps0); E grows linearly to "
                                   "r = R and falls as 1/r^2 outside."),
                   claim("c_cyl", "For cylindrical symmetry E = lambda_enc / (2 pi eps0 r); a charged cylindrical "
                                  "shell has E = 0 inside and lambda = 2 pi R sigma outside."),
                   claim("c_plane", "For an infinite plane E = sigma / (2 eps0), pointing away on both sides for "
                                    "positive charge.")],
                  [drawing("d_sphere", "e_gauss", "A charged ball inside a Gaussian sphere of radius r.",
                           mode="sphere"),
                   drawing("d_profile", "graph", "E against r for a uniformly charged ball (shape only).", **pr),
                   drawing("d_cyl", "e_gauss", "A Gaussian cylinder of radius r and length L around a line charge.",
                           mode="cylinder"),
                   drawing("d_plane", "e_gauss", "A Gaussian box through a charged sheet (edge on).",
                           mode="plane")])
