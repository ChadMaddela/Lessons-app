"""5.6 Calculating Electric Fields of Charge Distributions (University Physics Vol. 2, 5.6). Our own words; the
results for the line, ring, disk and planes are the book's; the book's examples are symbolic, so the numbers in the
examples and the exercise are ours, with values in assets/up2/data/ch05.json, and every number on a slide is computed
below. The book calls the units of rho coulombs per square meter; they are C/m^3."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "05.06"
TITLE = "Calculating Electric Fields of Charge Distributions"


def line() -> dict:
    """Our numbers: infinite line, E = 2 k lambda / z."""
    c, o = data(5)["const"], data(5)["own"]
    lam = o["line_lam_uC"] * 1e-6
    return {"lu": sf(o["line_lam_uC"], 3), "lam": sci(lam, 3), "z": sf(o["line_z"], 3), "k": sci(c["k"], 3),
            "E": sci(2 * c["k"] * lam / o["line_z"], 3)}


def ring() -> dict:
    """Our numbers: on the axis of a ring, E = k Q z / (z^2 + R^2)^(3/2)."""
    c, o = data(5)["const"], data(5)["own"]
    q, r, z = o["ring_Q_nC"] * 1e-9, o["ring_R"], o["ring_z"]
    return {"Qn": sf(o["ring_Q_nC"], 3), "Q": sci(q, 3), "R": sf(r, 3), "z": sf(z, 3), "k": sci(c["k"], 3),
            "E": sf(c["k"] * q * z / (z ** 2 + r ** 2) ** 1.5, 3)}


def plates() -> dict:
    """Our numbers: between two oppositely charged plates E = sigma / eps0."""
    c, o = data(5)["const"], data(5)["own"]
    s = o["plates_sigma_nC"] * 1e-9
    return {"sn": sf(o["plates_sigma_nC"], 3), "s": sci(s, 3), "eps": sci(c["eps0"], 3),
            "E": sf(s / c["eps0"], 3)}


def plane() -> dict:
    """Our exercise: one large plane, E = sigma / (2 eps0)."""
    c, o = data(5)["const"], data(5)["own"]
    s = o["plane_sigma_uC"] * 1e-6
    return {"su": sf(o["plane_sigma_uC"], 3), "s": sci(s, 3), "eps": sci(c["eps0"], 3),
            "E": sci(s / (2 * c["eps0"]), 3)}


def spec() -> dict:
    ln, rg, pl, pn = line(), ring(), plates(), plane()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a charged rod holds billions of electrons; we treat its charge as smooth.",
              "can we add billions of point fields one by one? (No: integrate.)", "chop into tiny pieces, add "
              "them up."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("this section uses integrals, but the key results are short formulas.", "what shapes might hold "
               "charge? (Rods, rings, plates.)", "know the shape, use its formula."),
              [T("Describe charge spread along a line, over a surface or through a volume."),
               T("Find the field of a line, a ring, a disk and a plane."),
               T("Use symmetry to make sideways parts cancel.")]),

        slide("k01", "concepts", "Charge densities", 3,
              ("charge per length, per area or per volume.", "units of σ? (C/m².)", "how packed the charge is."),
              [EQ("\\lambda = \\frac{dq}{dl}\\;(\\mathrm{C/m}), \\quad \\sigma = \\frac{dq}{dA}\\;(\\mathrm{C/m^2})"),
               EQ("\\rho = \\frac{dq}{dV}\\;(\\mathrm{C/m^3})"),
               T("Line: $\\lambda$. Surface: $\\sigma$. Volume: $\\rho$.", "c_dens")]),
        slide("k02", "concepts", "Add up the pieces", 2,
              ("each piece dq acts like a point charge.", "what does symmetry do? (Cancels sideways parts.)",
               "integral = sum of tiny fields."),
              [T("Each small piece $dq$ makes a point-charge field.", "c_int"),
               EQ("\\vec{E} = k\\int \\frac{dq}{r^2}\\hat{r}"),
               T("$\\hat{r}$: unit arrow from $dq$ toward the point.", "c_int"),
               T("Use symmetry first: matching pieces cancel sideways.", "c_int")]),
        slide("k03", "concepts", "A line segment", 3,
              ("the book's result for a point above the middle of a rod of length L.", "far away, what does it look "
               "like? (A point charge λL.)", "symmetry leaves only the upward part."),
              [T("Rod of length $L$, charge per length $\\lambda$; $P$ at height $z$ above its middle.", "c_line"),
               EQ("E = k\\frac{\\lambda L}{z\\sqrt{z^2 + L^2/4}}"),
               T("Far away ($z \\gg L$): $E \\to k\\lambda L/z^2$.", "c_line")], diagram="d_line"),
        slide("k04", "concepts", "An infinite line", 2,
              ("let L grow without limit.", "does E fall off as 1/z²? (No: 1/z.)", "slower fall-off."),
              [EQ("E = \\frac{2k\\lambda}{z} = \\frac{\\lambda}{2\\pi\\varepsilon_0 z}"),
               T("It falls off as $1/z$, not $1/z^2$.", "c_line")]),
        slide("k05", "concepts", "A ring", 3,
              ("the book's result on the axis of a ring of radius R.", "what is E at the centre? (Zero: all parts "
               "cancel.)", "only the axis part survives."),
              [T("Ring of radius $R$ and charge $Q$; $P$ on its axis at height $z$.", "c_ring"),
               EQ("E = k\\frac{Qz}{(z^2 + R^2)^{3/2}}"),
               T("At the centre ($z = 0$), $E = 0$; far away, $E \\to kQ/z^2$.", "c_ring")], diagram="d_ring"),
        slide("k06", "concepts", "A disk and an infinite plane", 3,
              ("a disk is many rings; a huge disk is a plane.", "does the plane's field depend on distance? (No.)",
               "a plane gives a uniform field."),
              [T("Disk of radius $R$; $P$ on its axis at height $z$:", "c_plane"),
               EQ("E_{\\mathrm{disk}} = 2\\pi k\\sigma\\left(1 - \\frac{z}{\\sqrt{R^2 + z^2}}\\right)"),
               T("Let $R \\to \\infty$ (infinite plane):", "c_plane"),
               EQ("E = \\frac{\\sigma}{2\\varepsilon_0}"),
               T("Same at every distance.", "c_plane")], diagram="d_disk"),
        slide("k07", "concepts", "Two oppositely charged plates", 2,
              ("the two plane fields add between the plates and cancel outside.", "what if both plates were "
               "positive? (Zero between, σ/ε₀ outside.)", "uniform field inside."),
              [T("Plates with $+\\sigma$ and $-\\sigma$:", "c_plates"),
               EQ("E = \\frac{\\sigma}{\\varepsilon_0}\\;\\text{between}, \\quad E = 0\\;\\text{outside}")],
              diagram="d_plates"),

        slide("e1a", "example", "Example 1: a long charged wire", 1,
              ("our numbers for the book's infinite-line result.", "is the wire long enough to count as infinite? "
               "(Yes, if much longer than z.)", "2kλ/z."),
              [T(f"A long straight wire carries $\\lambda = {ln['lu']}$ μC/m."),
               T(f"Find $E$ at {ln['z']} m from it.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("convert μC/m to C/m.", "at twice the distance? (Half the field.)", "1/z fall-off."),
              [EQ(f"E = \\frac{{2k\\lambda}}{{z}} = \\frac{{2({ln['k']})({ln['lam']})}}{{{ln['z']}}}"),
               EQ(f"E = {ln['E']}\\;\\mathrm{{N/C}}\\;\\text{{(away from the wire)}}", answer=True)]),
        slide("e2a", "example", "Example 2: a charged ring", 1,
              ("our numbers for the book's ring result.", "where on the axis is E zero? (At the centre.)",
               "kQz/(z²+R²)^(3/2)."),
              [T(f"A ring of radius {rg['R']} m carries {rg['Qn']} nC."),
               T(f"Find $E$ on its axis, {rg['z']} m from the centre.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("square, add, then raise to the power 3/2.", "far away, which formula is it close to? (kQ/z².)",
               "plug in carefully."),
              [EQ(f"E = \\frac{{({rg['k']})({rg['Q']})({rg['z']})}}{{({rg['z']}^2 + {rg['R']}^2)^{{3/2}}}}"),
               EQ(f"E = {rg['E']}\\;\\mathrm{{N/C}}\\;\\text{{(along the axis)}}", answer=True)]),
        slide("e3a", "example", "Example 3: parallel plates", 1,
              ("our numbers for the book's two-plate result.", "does it matter where between the plates? (No.)",
               "σ/ε₀."),
              [T(f"Two large plates carry $+{pl['sn']}$ and $-{pl['sn']}$ nC/m²."),
               T("Find the field between them and outside.")]),
        slide("e3b", "example", "Example 3: solution", 2,
              ("uniform between, zero outside.", "which way does E point? (From + to −.)", "σ/ε₀ inside."),
              [EQ(f"E = \\frac{{\\sigma}}{{\\varepsilon_0}} = \\frac{{{pl['s']}}}{{{pl['eps']}}}"),
               EQ(f"E = {pl['E']}\\;\\mathrm{{N/C}}\\;\\text{{between; 0 outside}}", answer=True)]),

        slide("y01", "example", "Your turn: one large plane", 2,
              ("our own exercise.", "does it matter how far away you are? (No.)", "σ/(2ε₀)."),
              [T(f"A large flat sheet carries $\\sigma = {pn['su']}$ μC/m²."),
               T("Find the field near it.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("half of the two-plate value.", "on the other side, which way? (Away from the sheet too.)",
               "uniform field."),
              [EQ(f"E = \\frac{{\\sigma}}{{2\\varepsilon_0}} = \\frac{{{pn['s']}}}{{2({pn['eps']})}}"),
               EQ(f"E = {pn['E']}\\;\\mathrm{{N/C}}\\;\\text{{(away from the sheet)}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: drawing fields with lines.", "which shape gives a uniform field? (A plane.)", "chop, add, use "
               "symmetry."),
              [T("Spread-out charge: chop into $dq$ pieces and integrate."),
               T("Infinite line: $E = 2k\\lambda/z$. Ring: $E = kQz/(z^2 + R^2)^{3/2}$."),
               T("Plane: $E = \\sigma/(2\\varepsilon_0)$. Two plates: $E = \\sigma/\\varepsilon_0$ between.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the field formulas are the book's; the numbers "
               "in the examples and the exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain what a continuous source charge distribution is and how it is related to the concept of "
                   "quantization of charge.",
                   "Describe line charges, surface charges, and volume charges.",
                   "Calculate the field of a continuous source charge distribution of either sign."],
                  slides,
                  [claim("c_dens", "Charge densities: lambda = dq/dl (C/m), sigma = dq/dA (C/m^2), rho = dq/dV "
                                   "(C/m^3)."),
                   claim("c_int", "The field of a continuous distribution is the integral of point-charge fields of "
                                  "its pieces dq; symmetry makes some components cancel."),
                   claim("c_line", "Above the middle of a segment E = (1/4 pi eps0) lambda L / (z sqrt(z^2 + L^2/4)); "
                                   "for an infinite line E = (1/4 pi eps0) 2 lambda / z."),
                   claim("c_ring", "On the axis of a ring E = (1/4 pi eps0) q z / (z^2 + R^2)^(3/2)."),
                   claim("c_plane", "On the axis of a disk E = (1/4 pi eps0)(2 pi sigma - 2 pi sigma z / sqrt(R^2 + "
                                    "z^2)); for an infinite plane E = sigma / (2 eps0)."),
                   claim("c_plates", "Between two infinite planes with equal and opposite sigma, E = sigma / eps0; "
                                     "outside, the fields cancel.")],
                  [drawing("d_line", "e_distribution", "A charged rod: matching pieces cancel sideways at P.",
                           kind="line"),
                   drawing("d_ring", "e_distribution", "A charged ring: only the field along the axis survives.",
                           kind="ring", size="$R$"),
                   drawing("d_disk", "e_distribution", "A disk is made of rings.", kind="disk", size="$R$"),
                   drawing("d_plates", "e_plates", "Two oppositely charged plates: uniform field between, none "
                           "outside.")])
