"""15.3 Energy in Simple Harmonic Motion (OpenStax 15.3). Our own words and drawings. The section has no worked
example; ours reuse the block on a spring of 15.2 (assets/up1/data/ch15.json). Every number is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "15.03"
TITLE = "Energy in Simple Harmonic Motion"
N = 60


def block() -> dict:
    """Our example: the 15.2 block (m = 2.00 kg, k = 32.00 N/m, A = 0.02 m). E = k A^2 / 2; at x the potential
    energy is k x^2 / 2, the kinetic energy is E - U and |v| = sqrt((k/m)(A^2 - x^2)). Your turn: K = U where
    x = A / sqrt 2, and there v = v_max / sqrt 2."""
    b = data(15)["block"]
    x = data(15)["own"]["energy_x"]
    m, k, A = b["m"], b["k"], b["A"]
    E = 0.5 * k * A ** 2
    U = 0.5 * k * x ** 2
    v = math.sqrt(k / m * (A ** 2 - x ** 2))
    assert abs(0.5 * m * v ** 2 - (E - U)) < 1e-15
    vmax = A * math.sqrt(k / m)
    xh = A / math.sqrt(2)
    return {"m": sf(m, 3), "k": sf(k, 4), "A": g(A), "x": g(x), "E": sci(E, 3), "U": sci(U, 3), "K": sci(E - U, 3),
            "v": sf(v, 3), "vmax": g(round(vmax, 6)), "w2": sf(k / m, 3), "xh": sf(xh, 3), "vh": sf(vmax / math.sqrt(2), 3),
            "A2": sci(A ** 2, 3), "x2": sci(x ** 2, 3)}


def curves() -> dict:
    """Graph points: U = x^2 with A = 1 and E = 1, split at x = 0.5 into U and K; U = x^3 - 3x with a maximum
    at x = -1 and a minimum at x = 1; and the Lennard-Jones curve U / eps = 4 [(1/x)^12 - (1/x)^6] in units of
    sigma, with its minimum (U = -eps) at x = 2^(1/6)."""
    xs = [-1 + 2 * i / N for i in range(N + 1)]
    xe = 0.5
    ue = xe ** 2
    energy = {"curves": [["", xs, [x * x for x in xs], "red"],
                         ["$E$", [-1.0, 1.0], [1.0, 1.0], "blue", 1, "left"]],
              "dashed": [[xe, 0, xe, 1.0]], "xt": [[-1, "$-A$"], [0, "$0$"], [xe, "$x$"], [1, "$A$"]],
              "texts": [[xe, ue / 2, "$U$", "red", "left"], [xe, (1 + ue) / 2, "$K$", "grey", "left"]]}
    sx = [-2.1 + 4.2 * i / N for i in range(N + 1)]
    stab = {"curves": [["", sx, [x ** 3 - 3 * x for x in sx], "red"]],
            "points": [[-1, 2, "unstable", "blue", "center"], [1, -2, "", "blue"]],
            "texts": [[1, -2.75, "stable", "blue"]]}
    lx = [0.98 + 2.0 * i / N for i in range(N + 1)]
    lj = [4 * (x ** -12 - x ** -6) for x in lx]
    xm = 2 ** (1 / 6)
    lennard = {"curves": [["", lx, lj, "red"]], "points": [[xm, -1, "", "blue"]],
               "texts": [[xm, -1, "lowest point", "blue", "left"]], "xt": [[2, "$2\\sigma$"]], "yt": [[-1, "$-\\epsilon$"]], "xm": sf(xm, 3)}
    return {"energy": energy, "stab": stab, "lj": lennard}


def spec() -> dict:
    b, cu = block(), curves()
    en, st, lj = cu["energy"], cu["stab"], cu["lj"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("a swing goes high, slows, speeds up at the bottom: energy keeps changing "
              "form.", "where is a swing fastest? (At the bottom.)", "the energy moves between two forms."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("we follow the energy, not the forces.", "what kinds of energy does a moving spring have? (Kinetic "
               "and stored.)", "K + U stays fixed."),
              [T("Describe the energy conservation of a mass on a spring."),
               T("Describe stable and unstable equilibrium.")]),

        slide("k01", "concepts", "Two kinds of energy", 3,
              ("the stretched spring stores energy; the moving block carries energy.", "with no friction, can the "
               "total change? (No.)", "E = U + K is constant."),
              [EQ("U = \\tfrac{1}{2}kx^2, \\qquad K = \\tfrac{1}{2}mv^2"),
               EQ("E = \\tfrac{1}{2}kx^2 + \\tfrac{1}{2}mv^2 = \\tfrac{1}{2}kA^2"),
               T("With no friction, $E$ stays the same all the time.", "c_energy")], diagram="d_spring"),
        slide("k02", "concepts", "Energy swaps back and forth", 3,
              ("at the ends the block stops: all energy is in the spring. At x = 0 the spring is relaxed: all is "
               "kinetic.", "at x = ±A, what is K? (Zero.)", "U up, K down; the sum stays."),
              [T("At $x = \\pm A$: all potential, $K = 0$.", "c_swap"),
               T("At $x = 0$: all kinetic, $U = 0$.", "c_swap"),
               T("In between, the gap from the $U$ curve up to $E$ is $K$.", "c_swap")], diagram="d_energy"),
        slide("k03", "concepts", "Speed at any position", 3,
              ("solve E = U + K for v.", "how could you lower the maximum speed? (A smaller amplitude, or a heavier "
               "block.)", "|v| from the energy."),
              [EQ("\\tfrac{1}{2}mv^2 = \\tfrac{1}{2}kA^2 - \\tfrac{1}{2}kx^2"),
               EQ("|v| = \\sqrt{\\frac{k}{m}\\left(A^2 - x^2\\right)}"),
               EQ("v_{\\max} = \\sqrt{\\frac{k}{m}}\\,A = A\\omega")]),

        slide("e1a", "example", "Example: energy of the block", 2,
              ("our example: the block on a spring from 15.2.", "where is the block fastest? (At x = 0.)",
               "E first, then split it."),
              [T(f"A {b['m']} kg block on a spring ($k$ = {b['k']} N/m) swings with amplitude {b['A']} m."),
               T("(a) Find its total energy."),
               T(f"(b) Find $U$, $K$ and its speed at $x$ = {b['x']} m.")], diagram="d_spring"),
        slide("e1b", "example", "Example: solution", 4,
              (f"check: ½mv² = K gives the same v. v_max is {b['vmax']} m/s.", "is the speed at x below v_max? "
               "(Yes.)", "E = ½kA²; K = E − U."),
              [EQ(f"E = \\tfrac{{1}}{{2}}kA^2 = \\tfrac{{1}}{{2}}({b['k']})({b['A']})^2 = {b['E']}\\;\\mathrm{{J}}",
                  answer=True),
               EQ(f"U = \\tfrac{{1}}{{2}}({b['k']})({b['x']})^2 = {b['U']}\\;\\mathrm{{J}}"),
               EQ(f"K = E - U = {b['K']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"|v| = \\sqrt{{({b['w2']})({b['A2']} - {b['x2']})}} = {b['v']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("k04", "concepts", "Force from the energy curve", 3,
              ("the force is minus the slope of U: it pushes downhill.", "where is the force zero? (Where the curve "
               "is flat.)", "F = −dU/dx."),
              [EQ("F = -\\frac{dU}{dx}"),
               T("Flat point: $F = 0$, an equilibrium.", "c_stable"),
               T("At a valley it is stable: a small push brings it back.", "c_stable"),
               T("At a hilltop it is unstable: a small push sends it away.", "c_stable")], diagram="d_stab"),
        slide("k05", "concepts", "Two atoms in a molecule", 3,
              ("the Lennard-Jones curve: atoms repel when close, attract when far.", "where do the atoms sit at "
               "rest? (At the bottom of the valley.)", "near the valley, it acts like a spring."),
              [EQ("U(x) = 4\\epsilon\\left[\\left(\\frac{\\sigma}{x}\\right)^{12} - "
                  "\\left(\\frac{\\sigma}{x}\\right)^{6}\\right]"),
               T(f"Lowest point: $x = 2^{{1/6}}\\sigma \\approx {lj['xm']}\\sigma$, where $U = -\\epsilon$.",
                 "c_lj"),
               T("Near the bottom the curve is a parabola: small vibrations are SHM.", "c_lj")], diagram="d_lj"),

        slide("y01", "example", "Your turn: equal shares", 2,
              ("our own question, same block.", "is the point nearer the middle or the end? (Nearer the end.)",
               "set U = E/2."),
              [T(f"The same block: $A$ = {b['A']} m, $v_{{\\max}}$ = {b['vmax']} m/s."),
               T("(a) Where is $K$ equal to $U$?"),
               T("(b) What is the speed there?")]),
        slide("y02", "example", "Your turn: answer", 3,
              ("each share is half of E.", "why is it not at A/2? (U grows as x².)", "x = A/√2."),
              [EQ("\\tfrac{1}{2}kx^2 = \\tfrac{1}{2}\\left(\\tfrac{1}{2}kA^2\\right) \\;\\Rightarrow\\; "
                  "x = \\frac{A}{\\sqrt{2}}"),
               EQ(f"x = \\frac{{{b['A']}}}{{\\sqrt{{2}}}} = {b['xh']}\\;\\mathrm{{m}}", answer=True),
               EQ(f"\\tfrac{{1}}{{2}}mv^2 = \\tfrac{{1}}{{2}}E \\;\\Rightarrow\\; v = \\frac{{v_{{\\max}}}}{{\\sqrt{{2}}}} "
                  f"= {b['vh']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: SHM seen as the shadow of circular motion.", "a ruler snaps back harder than a loose spring: "
               "why? (Same stretch, larger k: more force and more stored energy.)", "E = ½kA²."),
              [T("$E = \\tfrac{1}{2}kx^2 + \\tfrac{1}{2}mv^2 = \\tfrac{1}{2}kA^2$."),
               T("Energy swaps between $U$ and $K$; the sum stays."),
               T("$F = -dU/dx$: valleys are stable, hilltops unstable.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the section has no worked "
               "example, so ours use the block from 15.2.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the energy conservation of the system of a mass and a spring.",
                   "Explain the concepts of stable and unstable equilibrium points."],
                  slides,
                  [claim("c_energy", "For a mass on a spring with no friction, the total energy E = kx^2/2 + mv^2/2 "
                                     "= kA^2/2 is constant."),
                   claim("c_swap", "At the turning points the energy is all potential; at equilibrium it is all "
                                   "kinetic."),
                   claim("c_stable", "The force is F = -dU/dx; equilibrium is stable at a minimum of U and unstable "
                                     "at a maximum."),
                   claim("c_lj", "The Lennard-Jones potential U = 4 eps[(sigma/x)^12 - (sigma/x)^6] has its minimum "
                                 "-eps at x = 2^(1/6) sigma; near it, small oscillations are approximately SHM.")],
                  [drawing("d_spring", "spring_amp", "A block on a spring between its turning points.", at=0.5,
                           velocity="$\\vec{v}$"),
                   drawing("d_energy", "graph", "Potential energy against position; the total energy is constant.",
                           curves=en["curves"], dashed=en["dashed"], texts=en["texts"], xlabel="$x$",
                           ylabel="energy", xticks=en["xt"]),
                   drawing("d_stab", "graph", "An energy curve with a hilltop and a valley.", curves=st["curves"],
                           points=st["points"], texts=st["texts"], xlabel="$x$", ylabel="$U$"),
                   drawing("d_lj", "graph", "The Lennard-Jones potential between two atoms.", curves=lj["curves"],
                           points=lj["points"], texts=lj["texts"], xlabel="$x$", ylabel="$U$", xticks=lj["xt"], yticks=lj["yt"])])
