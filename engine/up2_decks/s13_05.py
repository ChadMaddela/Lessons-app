"""13.5 Induced Electric Fields (University Physics Vol. 2, 13.5). Our own words; the examples and exercises are the
book's, with values in assets/up2/data/ch13.json, and every number on a
slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "13.05"
TITLE = "Induced Electric Fields"


def _mu() -> tuple[float, str]:
    k = data(13)["const"]["k_mu"]
    return 4 * math.pi * k, f"4\\pi\\times 10^{{{round(math.log10(k))}}}"


def profile() -> dict:
    """E against r around a solenoid, in units of R and of (R/2) dB/dt: rises as r inside, falls as R/r outside."""
    xs = [0.05 * i for i in range(81)]
    ys = [x if x <= 1 else 1 / x for x in xs]
    return {"curve": [["", xs, ys, "red"]], "xt": [[1.0, "$R$"]], "dashed": [[1.0, 0.0, 1.0, 1.0]]}


def coil() -> dict:
    """The book's example: E around the fading-field coil of 13.3."""
    p = data(13)["decay"]
    e0 = p["alpha"] * p["B0"] * math.pi * p["r"] ** 2
    emfs = [e0 * math.exp(-p["alpha"] * t) for t in p["t"]]
    return {"r": sf(p["r"], 2), "t": [sf(t, 2) if t else "0" for t in p["t"]], "emf": [sf(e, 2) for e in emfs],
            "E": [sf(e / (2 * math.pi * p["r"]), 2) for e in emfs]}


def outside() -> dict:
    """The book's exercise: E outside a solenoid whose current decays, at t = 0."""
    p, (m, ms) = data(13)["sol_E"], _mu()
    dBdt = m * p["n"] * p["I0"] * p["alpha"]
    return {"n": p["n"], "R": sf(p["R"] * 100, 2), "r": sf(p["r"] * 100, 2), "Rs": sf(p["R"], 2), "rs": sf(p["r"], 2),
            "I0": sf(p["I0"], 2), "a": sf(p["alpha"], 2), "mu": ms, "dB": sf(dBdt, 3),
            "E": sci(dBdt * p["R"] ** 2 / (2 * p["r"]), 2)}


def ring() -> dict:
    """The book's exercise: a wide coil around a solenoid whose current falls."""
    p, (m, ms) = data(13)["sol_ring"], _mu()
    n = p["n_cm"] * 100
    emf = m * n * p["A"] * p["N"] * p["dIdt"]
    return {"A": sf(p["A"] * 1e4, 2), "As": sci(p["A"], 2), "ncm": p["n_cm"], "n": sci(n, 2), "N": p["N"],
            "r": sf(p["r"] * 100, 2), "rs": sf(p["r"], 2), "dI": sf(p["dIdt"], 2), "mu": ms, "emf": sci(emf, 2),
            "E": sci(emf / (p["N"] * 2 * math.pi * p["r"]), 2)}


def spec() -> dict:
    cl, ot, rg, pr = coil(), outside(), ring(), profile()
    t, E = cl["t"], cl["E"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("what pushes the charges in a loop with changing flux? An electric field made "
              "by the changing magnetic field.", "is there a battery in the loop? (No.)",
              "changing B makes E."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the emf is the work per charge of an electric field around the loop.", "do these E field lines start "
               "on charges? (No: they close on themselves.)", "emf as an E field."),
              [T("Connect Faraday's emf to an induced electric field."),
               T("Find the induced field around a coil and around a solenoid.")]),

        slide("k01", "concepts", "The induced field", 3,
              ("the emf equals E added up around the loop.", "is this field like the field of a charge? (No: its "
               "lines form closed loops.)", "E around the loop."),
              [EQ("\\oint \\vec{E}\\cdot d\\vec{l} = -\\frac{d\\Phi_m}{dt}"),
               T("Its field lines are closed loops, so it is not a conservative field.", "ind"),
               T("On a circle of radius $r$ with symmetry: $E = \\varepsilon/(2\\pi r)$.", "ind")]),
        slide("k02", "concepts", "Around a solenoid", 2,
              ("inside, E grows with r; outside it falls as one over r.", "where is E largest? (At the solenoid's "
               "surface.)", "rises, then falls."),
              [EQ("r < R:\\; E = \\frac{r}{2}\\frac{dB}{dt}"),
               EQ("r > R:\\; E = \\frac{R^2}{2r}\\frac{dB}{dt}"),
               T(f"$R$: solenoid radius; $dB/dt = \\mu_0 n\\, dI/dt$; $\\mu_0 = {_mu()[1]}$ T·m/A.", "sol")],
              diagram="d_prof"),

        slide("e1a", "example", "Example 1: the fading coil", 1,
              ("the book's example, the coil from Lenz's law.", "what is the path length? (Two pi r.)",
               "emf over circumference."),
              [T(f"The coil of radius {cl['r']} m from section 13.3 has emfs {cl['emf'][0]}, {cl['emf'][1]} and "
                 f"{cl['emf'][2]} V at {t[0]}, {t[1]} and {t[2]} s."),
               T("Find the induced electric field in the coil at each time.")]),
        slide("e1b", "example", "Example 1: solution", 1,
              ("divide each emf by the circumference.", "which way does E point? (Counter-clockwise, with the "
               "current.)", "emf over two pi r."),
              [EQ(f"E = \\frac{{\\varepsilon}}{{2\\pi r}} = {E[0]},\\ {E[1]},\\ {E[2]}\\;\\mathrm{{V/m}}", answer=True),
               T("Counter-clockwise, the same way as the induced current.", "ind")]),
        slide("e2a", "example", "Example 2: outside a solenoid", 1,
              ("the book's exercise.", "inside or outside formula? (Outside.)", "dB/dt first."),
              [T(f"A long solenoid of radius {ot['R']} cm has {ot['n']} turns/m and current "
                 f"$I = I_0 e^{{-\\alpha t}}$, with $I_0$ = {ot['I0']} A and α = {ot['a']} s⁻¹."),
               T(f"Find $E$ at $t$ = 0, {ot['r']} cm from the axis.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("at the start the rate of change of I is alpha times I0.", "and later? (Smaller, as the current fades.)",
               "rate, then outside formula."),
              [EQ(f"\\left|\\frac{{dB}}{{dt}}\\right| = \\mu_0 n \\alpha I_0 = ({ot['mu']})({ot['n']})({ot['a']})"
                  f"({ot['I0']}) = {ot['dB']}\\;\\mathrm{{T/s}}"),
               EQ(f"E = \\frac{{R^2}}{{2r}}\\left|\\frac{{dB}}{{dt}}\\right| = \\frac{{({ot['Rs']})^2}}{{2({ot['rs']})}}"
                  f"({ot['dB']}) = {ot['E']}\\;\\mathrm{{V/m}}", answer=True)]),

        slide("y01", "example", "Your turn: a coil round a solenoid", 2,
              ("the book's exercise.", "does the coil's size change the emf? (No: only the solenoid's flux.)",
               "flux is inside the solenoid only."),
              [T(f"A long solenoid of cross-section {rg['A']} cm² and {rg['ncm']} turns/cm carries a current falling "
                 f"at {rg['dI']} A/s."),
               T(f"A {rg['N']}-turn coil of radius {rg['r']} cm surrounds it. Find the emf in the coil and the "
                 "induced field in its wire.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the field per turn is the emf of one turn over its circumference.", "why so small? (A weak, slow "
               "change.)", "emf, then E."),
              [EQ(f"\\varepsilon = \\mu_0 n A N \\left|\\frac{{dI}}{{dt}}\\right| = ({rg['mu']})({rg['n']})"
                  f"({rg['As']})({rg['N']})({rg['dI']}) = {rg['emf']}\\;\\mathrm{{V}}", answer=True),
               EQ(f"E = \\frac{{\\varepsilon}}{{N \\cdot 2\\pi r}} = {rg['E']}\\;\\mathrm{{V/m}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: eddy currents in solid metal.", "what makes the induced E? (A changing magnetic field.)",
               "changing B makes looping E."),
              [T("$\\oint \\vec{E}\\cdot d\\vec{l} = -d\\Phi_m/dt$: closed E-field loops, no charges needed."),
               T("Solenoid: $E$ grows as $r$ inside, falls as $1/r$ outside.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the examples and exercise are the book's; the "
               "coil's field is found along the whole wire, N turns long.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Connect the relationship between an induced emf from Faraday's law to an electric field, thereby "
                   "showing that a changing magnetic flux creates an electric field.",
                   "Solve for the electric field based on a changing magnetic flux in time."],
                  slides,
                  [claim("ind", "A changing magnetic flux induces an electric field whose line integral around a path "
                                "equals the emf; its field lines close on themselves, so it is non-conservative."),
                   claim("sol", "Around a long solenoid with changing field, the induced E is (r/2) dB/dt inside and "
                                "(R^2/2r) dB/dt outside.")],
                  [drawing("d_prof", "graph", "The induced field against distance from the axis: it rises inside "
                                              "the solenoid and falls as one over r outside.",
                           curves=pr["curve"], xlabel="$r$", ylabel="$E$", xticks=pr["xt"], yticks=[],
                           dashed=pr["dashed"])])
