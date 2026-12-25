"""6.5 Conductors in Electrostatic Equilibrium (University Physics Vol. 2, 6.5). Our own words; the parallel-plate
example is the book's, the conducting-sphere example and the exercise are ours, with values in
assets/up2/data/ch06.json, and every number on a slide is computed below. The book writes delta for the surface
charge density in its text; we use sigma throughout."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "06.05"
TITLE = "Conductors in Electrostatic Equilibrium"


def plates() -> dict:
    """The book's example: E = sigma / eps0 between oppositely charged plates."""
    c, p = data(6)["const"], data(6)["plates"]
    return {"s": sci(p["sigma"], 3), "l": sf(p["l_mm"], 3), "eps": sci(c["eps0"], 3),
            "E": sci(p["sigma"] / c["eps0"], 3)}


def ball() -> dict:
    """Our example: conducting sphere; sigma = q / (4 pi R^2), E = sigma / eps0 = k q / R^2."""
    c, o = data(6)["const"], data(6)["own"]
    q, r = o["cs_q_nC"] * 1e-9, o["cs_R"]
    s = q / (4 * math.pi * r ** 2)
    return {"qn": sf(o["cs_q_nC"], 3), "q": sci(q, 3), "R": sf(r, 3), "s": sci(s, 3), "eps": sci(c["eps0"], 3),
            "E1": sci(s / c["eps0"], 3), "k": sci(c["k"], 3), "E2": sci(c["k"] * q / r ** 2, 3)}


def turn() -> dict:
    """Our exercise: charge in a cavity of a neutral conductor; and a charged conducting plate."""
    c, o = data(6)["const"], data(6)["own"]
    s = o["plate_sigma_uC"] * 1e-6
    return {"qn": sf(o["cav_q_nC"], 3), "su": sf(o["plate_sigma_uC"], 3), "s": sci(s, 3), "eps": sci(c["eps0"], 3),
            "E": sci(s / c["eps0"], 3)}


def spec() -> dict:
    pl, bl, ty = plates(), ball(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("in a metal the free electrons move until they stop pushing each other "
              "around; then the charge is still.", "why would charge stop moving? (The field inside becomes "
              "zero.)", "no field inside a conductor."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("a car in a lightning storm keeps you safe for this reason.", "where does extra charge on a metal "
               "go? (To the outside surface.)", "inside zero, outside at right angles."),
              [T("Describe the field inside a conductor at rest."),
               T("Find the field just outside a charged conductor."),
               T("Explain where charge sits on a conductor.")]),

        slide("k01", "concepts", "No field inside", 3,
              ("if there were a field inside, free electrons would move, so the charge would not be at rest.",
               "is the field zero inside the metal itself? (Yes.)", "E = 0 inside."),
              [T("In electrostatic equilibrium, $\\vec{E} = 0$ inside a conductor.", "c_zero"),
               T("Any extra charge sits on the outer surface.", "c_zero"),
               T("Gauss's law: a surface just inside has $q_{\\mathrm{enc}} = 0$.", "c_zero")],
              diagram="d_cond"),
        slide("k02", "concepts", "Field just outside", 3,
              ("a field along the surface would push charge along it, so the field must be at right angles.",
               "why σ/ε₀ and not σ/(2ε₀)? (No flux through the inside face.)", "only one face has flux."),
              [T("Just outside, $\\vec{E}$ is at right angles to the surface.", "c_out"),
               EQ("E = \\frac{\\sigma}{\\varepsilon_0}"),
               T("Gaussian box: one face in the metal ($E = 0$), so only the outside face has flux.", "c_out"),
               T("$\\sigma$: charge per area on that face (C/m²).", "c_out")], diagram="d_pill"),
        slide("k03", "concepts", "A charged conducting sphere", 2,
              ("all the charge spreads evenly over the outside.", "what is E at the centre? (Zero.)",
               "outside like a point charge."),
              [T("Inside ($r < R$): $E = 0$.", "c_ball"),
               T("Outside ($r \\ge R$): $E = kq/r^2$, like a point charge at the centre.", "c_ball")]),
        slide("k04", "concepts", "Charge inside a hollow", 3,
              ("the charge in the hollow pulls an equal and opposite charge onto the hollow's wall.", "where does "
               "the matching + go? (To the outer surface.)", "−q on the wall, +q outside."),
              [T("A charge $+q$ in a hollow of a neutral conductor:", "c_cavity"),
               T("$-q$ gathers on the hollow's wall; $+q$ appears on the outer surface.", "c_cavity"),
               T("The conductor stays neutral overall.", "c_cavity")], diagram="d_cavity"),

        slide("e1a", "example", "Example 1: parallel plates", 1,
              ("the book's example.", "does the gap matter? (No.)", "σ/ε₀ between the plates."),
              [T(f"Two large plates carry $\\pm{pl['s']}$ C/m² and are {pl['l']} mm apart."),
               T("Find the field between them.")], diagram="d_plates"),
        slide("e1b", "example", "Example 1: solution", 2,
              ("the field points from the + plate to the − plate.", "what is E outside the plates? (Zero.)",
               "σ/ε₀."),
              [T("Charge sits on the inner faces: field just outside a conductor, $\\sigma/\\varepsilon_0$."),
               EQ(f"E = \\frac{{\\sigma}}{{\\varepsilon_0}} = \\frac{{{pl['s']}}}{{{pl['eps']}}}"),
               EQ(f"E = {pl['E']}\\;\\mathrm{{N/C}}\\;\\text{{(from + to −)}}", answer=True),
               T("The gap is not needed: the field is the same everywhere between.")]),
        slide("e2a", "example", "Example 2: a charged metal ball", 1,
              ("our own example.", "where does the charge sit? (On the surface.)", "two ways, same answer."),
              [T(f"A metal ball of radius {bl['R']} m carries {bl['qn']} nC."),
               T("Find $\\sigma$ and the field just outside, two ways.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("σ/ε₀ and kq/R² agree, as they must.", "what is E inside the ball? (Zero.)", "check one way with "
               "the other."),
              [EQ(f"\\sigma = \\frac{{q}}{{4\\pi R^2}} = \\frac{{{bl['q']}}}{{4\\pi({bl['R']})^2}} = {bl['s']}"
                  "\\;\\mathrm{C/m^2}"),
               EQ(f"E = \\frac{{\\sigma}}{{\\varepsilon_0}} = {bl['E1']}\\;\\mathrm{{N/C}}", answer=True),
               EQ(f"\\text{{Check: }} k\\frac{{q}}{{R^2}} = \\frac{{({bl['k']})({bl['q']})}}{{({bl['R']})^2}} = "
                  f"{bl['E2']}\\;\\mathrm{{N/C}}")]),

        slide("y01", "example", "Your turn: hollow and plate", 2,
              ("our own exercise, two short parts.", "does the charge in the hollow show outside? (Yes, as +q on "
               "the surface.)", "induced charges; σ/ε₀."),
              [T(f"(a) +{ty['qn']} nC sits in a hollow of a neutral metal block."),
               T("What charge is on the hollow's wall, and on the outer surface?"),
               T(f"(b) A metal plate's face has $\\sigma = {ty['su']}$ μC/m². Find $E$ just outside it.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the wall gets the opposite charge; the outside gets the rest.", "is the block still neutral? "
               "(Yes.)", "−q wall, +q outside; σ/ε₀."),
              [T(f"(a) Wall: −{ty['qn']} nC. Outer surface: +{ty['qn']} nC."),
               EQ(f"\\text{{(b)}}\\; E = \\frac{{\\sigma}}{{\\varepsilon_0}} = \\frac{{{ty['s']}}}{{{ty['eps']}}} = "
                  f"{ty['E']}\\;\\mathrm{{N/C}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("end of chapter 6.", "E inside a metal at rest? (Zero.)", "inside zero, outside σ/ε₀."),
              [T("Inside a conductor at rest, $E = 0$; extra charge sits on the surface."),
               T("Just outside: $E = \\sigma/\\varepsilon_0$, at right angles to the surface."),
               T("A charge in a hollow induces $-q$ on the wall and $+q$ outside.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 is the book's; example 2 and the "
               "exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the electric field within a conductor at equilibrium.",
                   "Describe the electric field immediately outside the surface of a charged conductor at "
                   "equilibrium.",
                   "Explain why if the field is not as described in the first two objectives, the conductor is not "
                   "at equilibrium."],
                  slides,
                  [claim("c_zero", "In electrostatic equilibrium the field inside a conductor is zero and any excess "
                                   "charge resides on its surface."),
                   claim("c_out", "Just outside a conductor the field is perpendicular to the surface with magnitude "
                                  "sigma / eps0."),
                   claim("c_ball", "For an isolated conducting sphere E = 0 inside and E = q / (4 pi eps0 r^2) "
                                   "outside."),
                   claim("c_cavity", "A charge +q in a cavity of a neutral conductor induces -q on the cavity wall "
                                     "and +q on the outer surface.")],
                  [drawing("d_cond", "e_gauss", "A charged conductor: charge on the surface, no field inside, "
                           "field at right angles outside.", mode="conductor"),
                   drawing("d_cavity", "e_gauss", "A charge in a hollow: −q on the hollow's wall, +q on the outer "
                           "surface.", mode="cavity", charge="$+q$"),
                   drawing("d_pill", "e_gauss", "A small Gaussian box across a conductor's surface: no field in the "
                           "metal, field at right angles outside.", mode="pillbox"),
                   drawing("d_plates", "e_plates", "Two oppositely charged plates: uniform field between, none "
                           "outside.")])
