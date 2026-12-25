"""6.3 Explaining Gauss's Law (University Physics Vol. 2, 6.3). Our own words; the five-surface example and the
cube exercise are the book's (it gives the answers to 2 significant figures, as here), the exercise is ours, with
values in assets/up2/data/ch06.json, and every number on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "06.03"
TITLE = "Explaining Gauss's Law"
UNIT = "\\;\\mathrm{N}\\cdot\\mathrm{m^2/C}"


def uc(v: float) -> str:
    """A charge in microcoulombs as printed, with a sign."""
    return ("+" if v > 0 else "−") + sf(abs(v), 2)


def flux_of(qs_uC: list) -> tuple[str, str]:
    """(enclosed charge in uC, flux to 2 s.f.)."""
    q = sum(qs_uC)
    phi = q * 1e-6 / data(6)["const"]["eps0"]
    return sf(q, 2) if q else "0", (sci(phi, 2) if q else "0")


def cases() -> dict:
    gc = data(6)["gauss_cases"]
    out = {}
    for k in "abcde":
        qin, phi = flux_of(gc[k])
        out[k] = {"in": ", ".join(uc(v) for v in gc[k]), "out": ", ".join(uc(v) for v in gc.get(k + "_out", [])),
                  "qin": qin, "phi": phi}
    return out


def cube() -> dict:
    """The book's exercise: +3.0 uC inside a cube, other charges outside."""
    qin, phi = flux_of([3.0])
    return {"qin": qin, "phi": phi, "eps": sci(data(6)["const"]["eps0"], 3)}


def turn() -> dict:
    o = data(6)["own"]
    qin, phi = flux_of(o["g_in_uC"])
    return {"in": ", ".join(uc(v) for v in o["g_in_uC"]), "out": ", ".join(uc(v) for v in o["g_out_uC"]),
            "qin": qin, "phi": phi, "eps": sci(data(6)["const"]["eps0"], 3),
            "sum": " + ".join(f"({uc(v)})" if v < 0 else sf(v, 2) for v in o["g_in_uC"])}


def spec() -> dict:
    cs, cb, ty = cases(), cube(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("put a charge inside any closed bag: the field lines poking out tell you "
              "how much charge is inside.", "does the bag's shape matter? (No.)", "flux out = charge in / ε₀."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("Gauss's law is one of the four basic laws of electricity and magnetism.", "what is a closed "
               "surface? (One with no holes, like a balloon.)", "only the charge inside counts."),
              [T("State Gauss's law."),
               T("Explain which charges count."),
               T("Find the flux through a closed surface from the charge inside.")]),

        slide("k01", "concepts", "Flux from a point charge", 3,
              ("on a sphere around q the field has the same size everywhere and points straight out.", "does a "
               "bigger sphere catch more flux? (No: same lines.)", "the R² cancels."),
              [T("Sphere of radius $R$ around $q$: $E = kq/R^2$ everywhere on it.", "c_point"),
               EQ("\\Phi = \\frac{kq}{R^2}(4\\pi R^2) = \\frac{q}{\\varepsilon_0}, \\qquad "
                  "k = \\frac{1}{4\\pi\\varepsilon_0}"),
               T("$\\varepsilon_0 = 8.85\\times 10^{-12}$ C²/(N·m²): permittivity of free space.", "c_point"),
               T("The same for any radius.", "c_point")]),
        slide("k02", "concepts", "Gauss's law", 3,
              ("any closed surface we imagine works: a Gaussian surface.", "which charges count in the picture? "
               "(Only q₁ and q₂.)", "flux out = charge inside over ε₀."),
              [EQ("\\Phi = \\oint_S \\vec{E}\\cdot d\\vec{A} = \\frac{q_{\\mathrm{enc}}}{\\varepsilon_0}"),
               T("$q_{\\mathrm{enc}}$: total charge inside the closed surface $S$.", "c_gauss"),
               T("Any closed surface works.", "c_gauss")], diagram="d_surface"),
        slide("k03", "concepts", "What counts", 3,
              ("charges outside change E on the surface, but their lines go in and come out again.", "+ and − of "
               "equal size inside: net flux? (Zero.)", "outside charges give zero net flux."),
              [T("Charges outside add zero net flux.", "c_count"),
               T("+ inside: flux out (+). − inside: flux in (−).", "c_count"),
               T("$E$ on the surface comes from all charges, inside and out.", "c_count")]),

        slide("e1a", "example", "Example 1: five surfaces", 2,
              ("the book's example; charges in μC.", "which charges do we ignore? (Those outside.)",
               "add the charges inside."),
              [T(f"Charges in μC. (a) inside {cs['a']['in']}. (b) inside {cs['b']['in']}."),
               T(f"(c) inside {cs['c']['in']}; outside {cs['c']['out']}."),
               T(f"(d) inside {cs['d']['in']}; outside {cs['d']['out']}."),
               T(f"(e) inside {cs['e']['in']}; outside {cs['e']['out']}."),
               T("Find the flux through each surface.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("divide the enclosed charge by ε₀ each time.", "why is (e) zero when charges are inside? (They add "
               "to zero.)", "q_enc / ε₀."),
              [EQ(f"\\text{{(a)}}\\; \\Phi = \\frac{{{cs['a']['qin']}\\times 10^{{-6}}}}{{{cb['eps']}}} = "
                  f"{cs['a']['phi']}{UNIT}"),
               T(f"(b) same method: $\\Phi = {cs['b']['phi']}$ N·m²/C."),
               T(f"(c) only {cs['c']['qin']} μC counts: $\\Phi = {cs['c']['phi']}$ N·m²/C."),
               T(f"(d) $q_{{\\mathrm{{enc}}}}$ = {cs['d']['qin']} μC: $\\Phi = {cs['d']['phi']}$ N·m²/C."),
               T(f"(e) $q_{{\\mathrm{{enc}}}}$ = {cs['e']['qin']} μC: $\\Phi = {cs['e']['phi']}$.")]),
        slide("e2a", "example", "Example 2: a cube", 1,
              ("the book's exercise.", "do the charges outside matter? (No.)", "only the inside charge."),
              [T(f"A cube encloses +{cb['qin']} μC; other charges sit outside it."),
               T("Find the flux through the cube.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("convert μC to C.", "what if the inside charge were negative? (Same size, negative.)",
               "q_enc / ε₀."),
              [EQ(f"\\Phi = \\frac{{q_{{\\mathrm{{enc}}}}}}{{\\varepsilon_0}} = \\frac{{{cb['qin']}\\times 10^{{-6}}}}"
                  f"{{{cb['eps']}}}"),
               EQ(f"\\Phi = {cb['phi']}{UNIT}", answer=True)]),

        slide("y01", "example", "Your turn: a closed bag", 2,
              ("our own exercise; charges in μC.", "which charge do you ignore? (The one outside.)",
               "add the inside charges first."),
              [T(f"Inside a closed surface: {ty['in']} μC. Outside: {ty['out']} μC."),
               T("Find the net flux.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the net inside charge is negative, so the flux is inward.", "does the outside charge change the "
               "field on the surface? (Yes, but not the net flux.)", "negative flux = inward."),
              [EQ(f"q_{{\\mathrm{{enc}}}} = {ty['sum']} = {ty['qin']}\\;\\mu\\mathrm{{C}}"),
               EQ(f"\\Phi = \\frac{{{ty['qin']}\\times 10^{{-6}}}}{{{ty['eps']}}} = {ty['phi']}{UNIT}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: using Gauss's law to find E.", "what counts in q_enc? (Charge inside only.)",
               "flux out = q_enc / ε₀."),
              [T("Gauss's law: $\\Phi = q_{\\mathrm{enc}}/\\varepsilon_0$ for any closed surface."),
               T("Charges outside give zero net flux."),
               T("+ inside: flux out; − inside: flux in.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 and 2 are the book's; the "
               "exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["State Gauss's law.",
                   "Explain the conditions under which Gauss's law may be used.",
                   "Apply Gauss's law in appropriate systems."],
                  slides,
                  [claim("c_point", "The flux of a point charge through any sphere centred on it is q/eps0, "
                                    "independent of the radius."),
                   claim("c_gauss", "Gauss's law: the flux through any closed surface equals the enclosed charge "
                                    "divided by eps0."),
                   claim("c_count", "Charges outside the surface contribute zero net flux; the field on the surface "
                                    "is the total field of all charges.")],
                  [drawing("d_surface", "e_gauss", "A closed surface S: q1 and q2 are inside, q3 is outside.",
                           mode="charges", items=[[-0.5, 0.3, "+", "$q_1$"], [0.55, -0.45, "-", "$q_2$"],
                                                  [2.1, 1.3, "+", "$q_3$"]])])
