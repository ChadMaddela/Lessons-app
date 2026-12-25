"""6.2 Electric Flux (University Physics Vol. 2, 6.2). Our own words; the tilted-plane example and the closed-cube
result are the book's, the second example and the exercise are ours, with values in assets/up2/data/ch06.json, and
every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "06.02"
TITLE = "Electric Flux"
UNIT = "\\;\\mathrm{N}\\cdot\\mathrm{m^2/C}"


def tilted() -> dict:
    """The book's example: Phi = E A cos(theta)."""
    t = data(6)["tilted"]
    return {"E": g(t["E"]), "A": sf(t["A"], 2), "th": g(t["theta"]),
            "phi": sf(t["E"] * t["A"] * math.cos(math.radians(t["theta"])), 2)}


def own(prefix: str) -> dict:
    """Our numbers: Phi = E A cos(theta)."""
    o = data(6)["own"]
    e, a, th = o[f"{prefix}_E"], o[f"{prefix}_A"], o[f"{prefix}_theta"]
    return {"E": sci(e, 3) if e >= 1000 else sf(e, 3), "A": sf(a, 3), "th": g(th),
            "cos": sf(math.cos(math.radians(th)), 3), "phi": sf(e * a * math.cos(math.radians(th)), 3)}


def spec() -> dict:
    tb, ex, ty = tilted(), own("fl"), own("y")
    slides = [
        slide("s01", "intro", TITLE, 2, ("hold a hoop in the wind: face it into the wind and lots of air goes "
              "through; turn it sideways and none does.", "when does the most air pass? (Facing the wind.)",
              "flux = how much field goes through."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("flux is the first step to Gauss's law.", "what two things decide the flow through a hoop? (Wind "
               "speed and how the hoop faces.)", "field, area and angle."),
              [T("Explain what electric flux means."),
               T("Find the flux of a uniform field through a flat surface."),
               T("Tell when the net flux through a closed surface is zero.")]),

        slide("k01", "concepts", "What is electric flux?", 2,
              ("think of flux as the number of field lines crossing a surface.", "more lines through the hoop: "
               "more or less flux? (More.)", "count the lines that go through."),
              [T("Electric flux $\\Phi$ measures how much field passes through a surface.", "c_flux"),
               T("Stronger field, or more area facing it: more flux.", "c_flux")]),
        slide("k02", "concepts", "Flux through a flat surface", 3,
              ("only the part of E along the normal goes through.", "at what angle is the flux zero? (Ninety "
               "degrees: surface parallel to E.)", "E A cos θ."),
              [EQ("\\Phi = \\vec{E}\\cdot\\vec{A} = EA\\cos\\theta"),
               T("$\\vec{A} = A\\hat{n}$: area times the unit normal $\\hat{n}$.", "c_flat"),
               T("$\\theta$: angle between $\\vec{E}$ and $\\hat{n}$. Units: N·m²/C.", "c_flat")], diagram="d_flux"),
        slide("k03", "concepts", "Which way is the normal?", 2,
              ("for a closed surface we always choose outward.", "field lines going into a closed box: + or −? "
               "(Negative.)", "out is +, in is −."),
              [T("Open surface: choose one side for $\\hat{n}$.", "c_sign"),
               T("Closed surface: $\\hat{n}$ points outward.", "c_sign"),
               T("Field going out counts +; field coming in counts −.", "c_sign")]),
        slide("k04", "concepts", "A closed box in a uniform field", 2,
              ("the book's cube: the same field enters the bottom and leaves the top.", "what about the four "
               "sides? (Zero: E runs along them.)", "in = out, so net zero."),
              [T("Field points up: in at the bottom, out at the top.", "c_cube"),
               T("Top: $+E_0A$. Bottom: $-E_0A$. Sides: $0$.", "c_cube"),
               EQ("\\Phi_{\\mathrm{net}} = E_0A - E_0A + 0 = 0"),
               T("No charge inside: what goes in comes out.", "c_cube")], diagram="d_box"),
        slide("k05", "concepts", "Curved surfaces", 2,
              ("split the surface into tiny flat patches and add their fluxes.", "why tiny patches? (Each is "
               "nearly flat.)", "add up E·dA."),
              [T("Split the surface into small patches $d\\vec{A}$ and add:", "c_int"),
               EQ("\\Phi = \\int_S \\vec{E}\\cdot d\\vec{A}, \\qquad \\Phi_{\\mathrm{closed}} = "
                  "\\oint_S \\vec{E}\\cdot d\\vec{A}")]),

        slide("e1a", "example", "Example 1: a tilted plane", 1,
              ("the book's example.", "is the flux less than EA? (Yes: cos θ < 1.)", "E A cos θ."),
              [T(f"A uniform field of {tb['E']} N/C makes {tb['th']}° with the normal of a plane."),
               T(f"The plane's area is {tb['A']} m². Find the flux.")], diagram="d_flux"),
        slide("e1b", "example", "Example 1: solution", 2,
              ("multiply, then take the cosine part.", "what if the field were along the normal? (Just EA.)",
               "plug in."),
              [EQ(f"\\Phi = EA\\cos\\theta = ({tb['E']})({tb['A']})\\cos {tb['th']}^\\circ"),
               EQ(f"\\Phi = {tb['phi']}{UNIT}", answer=True)]),
        slide("e2a", "example", "Example 2: a steeper tilt", 1,
              ("our own example.", "more tilt: more or less flux? (Less.)", "same formula."),
              [T(f"$E = {ex['E']}$ N/C makes {ex['th']}° with the normal of a {ex['A']} m² surface."),
               T("Find the flux.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("cos of this angle is one half.", "at what angle would it vanish? (Ninety degrees.)",
               "E A cos θ."),
              [EQ(f"\\Phi = ({ex['E']})({ex['A']})({ex['cos']})"),
               EQ(f"\\Phi = {ex['phi']}{UNIT}", answer=True)]),

        slide("y01", "example", "Your turn: flux through a frame", 2,
              ("our own exercise.", "which way should you turn the frame for the most flux? (Face the field.)",
               "E A cos θ."),
              [T(f"$E = {ty['E']}$ N/C makes {ty['th']}° with the normal of a {ty['A']} m² frame."),
               T("Find the flux.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("same steps.", "what is the most flux possible here? (EA.)", "multiply by cos θ."),
              [EQ(f"\\Phi = ({ty['E']})({ty['A']})({ty['cos']})"),
               EQ(f"\\Phi = {ty['phi']}{UNIT}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: Gauss's law links flux to charge.", "flux through a closed box with no charge? (Zero.)",
               "E A cos θ; out +, in −."),
              [T("Flat surface, uniform field: $\\Phi = EA\\cos\\theta$ (N·m²/C)."),
               T("Closed surface: normal outward; out counts +, in counts −."),
               T("Uniform field through a closed surface: net flux zero.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 and the cube are the book's; "
               "example 2 and the exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define the concept of flux.",
                   "Describe electric flux.",
                   "Calculate electric flux for a given situation."],
                  slides,
                  [claim("c_flux", "Electric flux measures the amount of field passing through a surface."),
                   claim("c_flat", "For a uniform field and a flat surface Phi = E . A = EA cos(theta), with theta "
                                   "between the field and the normal; units N m^2/C."),
                   claim("c_sign", "For an open surface either normal may be chosen; for a closed surface the normal "
                                   "points outward."),
                   claim("c_cube", "A uniform field through a closed cube gives +E0A on one face, -E0A on the "
                                   "opposite face and zero on the others: net flux zero."),
                   claim("c_int", "In general Phi = integral of E . dA over the surface; for a closed surface the "
                                  "integral is taken over the whole surface.")],
                  [drawing("d_flux", "e_flux", "A flat surface (edge on) in a uniform field; its normal makes the "
                           "angle theta with the field.", angle=float(data(6)["tilted"]["theta"])),
                   drawing("d_box", "e_gauss", "A closed cube (edge on) in a uniform upward field; normals point "
                           "outward.", mode="box")])
