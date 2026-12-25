"""8.2 Capacitors and Capacitance (University Physics Vol. 2, 8.2). Our own words; the parallel-plate and one-farad
examples are the book's, the isolated-sphere numbers and the exercise are ours, with values in
assets/up2/data/ch08.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "08.02"
TITLE = "Capacitors and Capacitance"


def plates() -> dict:
    """The book's example: C = eps0 A / d, then Q = C V."""
    c, p = data(8)["const"], data(8)["pp"]
    d = p["d_mm"] / 1000
    cap = c["eps0"] * p["A"] / d
    return {"A": sf(p["A"], 3), "dmm": sf(p["d_mm"], 3), "d": sci(d, 3), "V": sci(p["V"], 3), "eps": sci(c["eps0"], 3),
            "C": sci(cap, 3), "Q": sci(cap * p["V"], 3)}


def farad() -> dict:
    """The book's example: the plate area for a 1 F capacitor, A = C d / eps0."""
    c, f = data(8)["const"], data(8)["onefarad"]
    d = f["d_mm"] / 1000
    return {"C": sf(f["C"], 2), "dmm": sf(f["d_mm"], 2), "d": sci(d, 2), "eps": sci(c["eps0"], 3),
            "A": sci(f["C"] * d / c["eps0"], 2)}


def sphere() -> dict:
    """Our numbers for the book's isolated sphere: C = 4 pi eps0 R."""
    c, o = data(8)["const"], data(8)["own"]
    cap = 4 * math.pi * c["eps0"] * o["sph_R"]
    return {"R": sf(o["sph_R"], 3), "eps": sci(c["eps0"], 3), "C": sci(cap, 3), "pF": sf(cap * 1e12, 3)}


def turn() -> dict:
    """Our exercise: plate gap from C and A, d = eps0 A / C."""
    c, o = data(8)["const"], data(8)["own"]
    a, cap = o["y_A_cm2"] * 1e-4, o["y_C_pF"] * 1e-12
    d = c["eps0"] * a / cap
    return {"C": sf(o["y_C_pF"], 3), "Acm": sf(o["y_A_cm2"], 3), "A": sci(a, 3), "Cs": sci(cap, 3),
            "eps": sci(c["eps0"], 3), "d": sci(d, 3), "mm": sf(d * 1000, 3)}


def spec() -> dict:
    pl, fa, sp, ty = plates(), farad(), sphere(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a camera flash charges up, then dumps its energy in a moment: a "
              "capacitor stores the charge.", "where have you seen a flash charge up? (Phone or camera.)",
              "two conductors that hold opposite charge."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("capacitance says how much charge a pair of conductors holds per volt.", "does a bigger capacitor "
               "hold more charge at the same voltage? (Yes.)", "charge per volt."),
              [T("Explain what a capacitor and its capacitance are."),
               T("Find the capacitance of parallel plates."),
               T("Find the capacitance of spheres and cylinders.")]),

        slide("k01", "concepts", "What is a capacitor?", 3,
              ("two conductors, usually close together, with +Q on one and −Q on the other.", "what is the total "
               "charge of a charged capacitor? (Zero.)", "+Q and −Q, kept apart."),
              [T("A capacitor: two conductors holding equal and opposite charges $\\pm Q$.", "c_cap"),
               T("A battery moves charge from one conductor to the other.", "c_cap"),
               T("The field between them stores energy.", "c_cap")], diagram="d_plates"),
        slide("k02", "concepts", "Capacitance", 3,
              ("C depends only on the shape, size and what is between the conductors, not on Q or V.", "double "
               "the voltage: what happens to Q? (Doubles.)", "C = Q/V."),
              [EQ("C = \\frac{Q}{V}, \\qquad 1\\;\\mathrm{F} = 1\\;\\mathrm{C/V}"),
               T("$Q$: charge on each conductor; $V$: voltage between them.", "c_c"),
               T("A farad is huge; we usually see μF, nF or pF.", "c_c")]),
        slide("k03", "concepts", "Parallel plates", 3,
              ("bigger plates hold more charge; closer plates hold more charge.", "move the plates apart: C up or "
               "down? (Down.)", "C = ε₀A/d."),
              [EQ("C = \\frac{\\varepsilon_0 A}{d}"),
               T("$A$: area of each plate; $d$: gap between them.", "c_pp"),
               T("$\\varepsilon_0 = 8.85\\times 10^{-12}$ F/m.", "c_pp")]),
        slide("k04", "concepts", "Spheres and cylinders", 3,
              ("same recipe: assume Q, find E, find V, divide.", "a lone sphere: where is the other conductor? "
               "(Very far away.)", "Q, then E, then V, then C."),
              [T("Recipe: assume $Q$, find $E$ (Gauss), find $V$, then $C = Q/V$.", "c_shapes"),
               EQ("C_{\\mathrm{sphere}} = 4\\pi\\varepsilon_0 R, \\qquad C_{\\mathrm{cyl}} = "
                  "\\frac{2\\pi\\varepsilon_0 l}{\\ln(R_2/R_1)}"),
               T("$R$: sphere's radius; $l$: cylinder length; $R_1$, $R_2$: inner and outer radii.", "c_shapes")]),

        slide("e1a", "example", "Example 1: a parallel-plate capacitor", 1,
              ("the book's example.", "will C be large or small? (Small: nanofarads.)", "ε₀A/d, then Q = CV."),
              [T(f"Plates of area {pl['A']} m² are {pl['dmm']} mm apart, with nothing between."),
               T(f"Find $C$, and the charge stored at ${pl['V']}$ V.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("convert mm to m.", "even a square metre of plate gives only nanofarads: why? (ε₀ is tiny.)",
               "C first, then Q."),
              [EQ(f"C = \\frac{{\\varepsilon_0 A}}{{d}} = \\frac{{({pl['eps']})({pl['A']})}}{{{pl['d']}}} = "
                  f"{pl['C']}\\;\\mathrm{{F}}", answer=True),
               EQ(f"Q = CV = ({pl['C']})({pl['V']}) = {pl['Q']}\\;\\mathrm{{C}}", answer=True)]),
        slide("e2a", "example", "Example 2: a one-farad capacitor", 1,
              ("the book's example.", "guess the plate size first. (Kilometres.)", "solve for A."),
              [T(f"A {fa['C']} F parallel-plate capacitor has a {fa['dmm']} mm gap."),
               T("How large must each plate be?")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("that is a square about ten kilometres on a side: a farad is enormous.", "how do real one-farad "
               "parts fit in your hand? (Tiny gaps and special materials.)", "A = Cd/ε₀."),
              [EQ(f"A = \\frac{{Cd}}{{\\varepsilon_0}} = \\frac{{({fa['C']})({fa['d']})}}{{{fa['eps']}}}"),
               EQ(f"A = {fa['A']}\\;\\mathrm{{m^2}}", answer=True)]),
        slide("e3a", "example", "Example 3: a lone sphere", 1,
              ("our numbers for the book's isolated sphere.", "bigger sphere: more or less C? (More.)",
               "4πε₀R."),
              [T(f"A metal sphere of radius {sp['R']} m stands alone."),
               T("Find its capacitance.")]),
        slide("e3b", "example", "Example 3: solution", 2,
              ("the other conductor is imagined very far away.", "is this big or small? (Small: picofarads.)",
               "4πε₀R."),
              [EQ(f"C = 4\\pi\\varepsilon_0 R = 4\\pi({sp['eps']})({sp['R']})"),
               EQ(f"C = {sp['C']}\\;\\mathrm{{F}} = {sp['pF']}\\;\\mathrm{{pF}}", answer=True)]),

        slide("y01", "example", "Your turn: find the gap", 2,
              ("our own exercise.", "how do you turn cm² into m²? (Divide by ten thousand.)", "solve ε₀A/d for d."),
              [T(f"A {ty['C']} pF parallel-plate capacitor has plates of area {ty['Acm']} cm²."),
               T("How far apart are the plates?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("rearrange C = ε₀A/d.", "smaller gap: more or less C? (More.)", "d = ε₀A/C."),
              [EQ(f"d = \\frac{{\\varepsilon_0 A}}{{C}} = \\frac{{({ty['eps']})({ty['A']})}}{{{ty['Cs']}}}"),
               EQ(f"d = {ty['d']}\\;\\mathrm{{m}} = {ty['mm']}\\;\\mathrm{{mm}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: joining capacitors together.", "what sets C? (Shape, size and what is between.)",
               "C = Q/V; plates ε₀A/d."),
              [T("$C = Q/V$, in farads; it depends only on shape, size and what is between."),
               T("Parallel plates: $C = \\varepsilon_0 A/d$."),
               T("Lone sphere: $C = 4\\pi\\varepsilon_0 R$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 and 2 are the book's; example 3's "
               "numbers and the exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the concepts of a capacitor and its capacitance.",
                   "Describe how to evaluate the capacitance of a system of conductors."],
                  slides,
                  [claim("c_cap", "A capacitor is two conductors carrying equal and opposite charge; energy is "
                                  "stored in the field between them."),
                   claim("c_c", "Capacitance C = Q/V, in farads (1 F = 1 C/V); it depends only on geometry and the "
                                "material between the conductors."),
                   claim("c_pp", "A parallel-plate capacitor has C = eps0 A / d, with eps0 = 8.85e-12 F/m."),
                   claim("c_shapes", "Capacitance is found by assuming Q, finding E and V; an isolated sphere has "
                                     "C = 4 pi eps0 R and a cylindrical capacitor C = 2 pi eps0 l / ln(R2/R1).")],
                  [drawing("d_plates", "e_plates", "A charged parallel-plate capacitor: +Q and −Q, field between.",
                           left="$+Q$", right="$-Q$", inside="$E$", outside="")])
