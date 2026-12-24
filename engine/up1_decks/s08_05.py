"""8.05 Potential Energy Diagrams and Stability (OpenStax 8.4). Our own words and drawings. Book values come from
assets/up1/data/ch08.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "8.05"
TITLE = "Potential Energy Diagrams and Stability"


def U(x: float) -> float:
    """The book's Example 8.10: U(x) = 2(x^4 - x^2), U in J, x in m."""
    return 2 * (x ** 4 - x ** 2)


def well(E: float) -> dict:
    """Allowed where U <= E: 2(x^2 - 1/2)^2 <= E + 1/2, so 1/2 - r <= x^2 <= 1/2 + r with r = sqrt((E + 1/2)/2).
    Equilibria where dU/dx = 8x^3 - 4x = 0; d2U/dx2 = 24x^2 - 4 decides stable (> 0) or unstable (< 0)."""
    r = math.sqrt((E + 0.5) / 2)
    lo2, hi2 = 0.5 - r, 0.5 + r
    xq = math.sqrt(0.5)
    return {"E": g(E), "r2": g(round((E + 0.5) / 2, 6)), "r": sf(r, 3), "lo2": sf(lo2, 3), "hi2": sf(hi2, 3),
            "xp": sf(math.sqrt(lo2), 2) if lo2 > 0 else None, "xr": sf(math.sqrt(hi2), 2), "xr3": sf(math.sqrt(hi2), 3),"xq": sf(xq, 3),
            "d0": g(24 * 0 - 4), "dq": g(round(24 * xq ** 2 - 4, 6)), "Umin": g(round(U(xq), 6)),
            "Ep": g(round(E + 0.5, 6))}


def spec() -> dict:
    w, t = well(data(8)["well"]["E"]), well(data(8)["well"]["E_turn"])
    xs = [i / 50 for i in range(-58, 59)]
    E = data(8)["well"]["E"]
    xq = math.sqrt(0.5)
    r = math.sqrt((E + 0.5) / 2)
    turns = [[s * math.sqrt(0.5 + k * r), E, "", "red"] for s in (-1, 1) for k in (-1, 1)]
    well_graph = {"curves": [["$U(x)$", xs, [U(x) for x in xs], "red", len(xs) - 1, "left"]],
                  "xlabel": "$x$ (m)", "ylabel": "$U$ (J)",
                  "xticks": [[-0.5, "−0.5"], [0, "0"], [0.5, "0.5"]],
                  "yticks": [[E, w["E"].replace("-", "−")], [U(xq), w["Umin"].replace("-", "−")]],
                  "dashed": [[xs[0], E, xs[-1], E]], "texts": [[xs[-1], E, "$E$", "grey", "left"]],
                  "points": [[xq, U(xq), "Q", "ink", "center"], [-xq, U(xq), "−Q", "ink", "center"]]}
    slides = [
        slide("s01", "intro", TITLE, 2, ("a graph of U tells you where an object can go and where it rests.",
              "a marble in a bowl: where does it settle? (At the bottom.)", "read motion from a U graph."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("turning points, equilibrium and stability from one graph.", "can an object be where U > E? (No.)",
               "U below E: allowed."),
              [T("Draw and read potential energy graphs."), T("Find turning points and allowed regions."),
               T("Tell stable from unstable equilibrium.")]),

        slide("k01", "concepts", "Where can it go?", 3,
              ("K = E − U can never be negative.", "on the graph, where is the object fastest? (Where U is lowest.)",
               "only where U ≤ E."),
              [EQ("K = E - U(x) \\ge 0 \\;\\Rightarrow\\; U(x) \\le E"),
               T("Turning points: $U = E$, $K = 0$.", "c_turn"),
               T("The gap between the $E$ line and the curve is $K$.", "c_turn")], diagram="d_well"),
        slide("k02", "concepts", "Force from the slope", 2,
              ("the force is minus the slope: it pushes downhill on the graph.", "where the curve is flat, what is "
               "F? (Zero.)", "F = −dU/dx."),
              [EQ("F = -\\frac{dU}{dx}"),
               T("Flat point ($dU/dx = 0$): equilibrium.", "c_eq")]),
        slide("k03", "concepts", "Stable or unstable", 3,
              ("a valley pulls back; a hilltop pushes away.", "pencil on its tip: stable? (No.)",
               "valley stable, hilltop unstable."),
              [T("Minimum of $U$: stable; a small push brings it back.", "c_stab"),
               T("Maximum of $U$: unstable; a small push sends it away.", "c_stab"),
               T("Test: $d^2U/dx^2 > 0$ stable, $< 0$ unstable.", "c_stab")], diagram="d_well"),
        slide("k04", "concepts", "Two simple graphs", 2,
              ("a thrown ball and a spring.", "spring: where is the speed largest? (At x = 0.)",
               "line and bowl."),
              [T("Gravity: $U = mgy$ ($U = 0$ at $y = 0$), a straight line; top at $y_{\\mathrm{max}} = E/mg$.",
                 "c_simple"),
               T("Spring: $U = \\tfrac{1}{2}kx^2$, a bowl; turning points $\\pm\\sqrt{2E/k}$.", "c_simple")]),

        slide("e1a", "example", "Example 1: a double well", 2,
              ("the book's example: two valleys with a hump between.", "with E below zero, can it cross the hump? "
               "(No.)", "where is U ≤ E?"),
              [EQ("U(x) = 2(x^4 - x^2)"),
               T(f"$U$ in J, $x$ in m; the total energy is $E$ = {w['E']} J."),
               T("(a) Where can the particle move?"),
               T("(b) Where are the equilibrium points, and are they stable?")],
              diagram="d_well"),
        slide("e1b", "example", "Example 1: solution (a)", 3,
              ("complete the square to solve U ≤ E. It stays in one valley: it cannot get over the hump at x = 0.",
               "how many regions? (Two, one in each valley.)", "U ≤ E."),
              [EQ("2(x^4 - x^2) = 2\\left(x^2 - \\tfrac{1}{2}\\right)^2 - \\tfrac{1}{2}"),
               EQ(f"2\\left(x^2 - \\tfrac{{1}}{{2}}\\right)^2 - \\tfrac{{1}}{{2}} \\le {w['E']} \\;\\Rightarrow\\; "
                  f"\\left(x^2 - \\tfrac{{1}}{{2}}\\right)^2 \\le {w['r2']}"),
               EQ(f"\\left|x^2 - \\tfrac{{1}}{{2}}\\right| \\le {w['r']} \\;\\Rightarrow\\; {w['lo2']} \\le x^2 \\le "
                  f"{w['hi2']}"),
               EQ(f"{w['xp']} \\le |x| \\le {w['xr']}\\;\\mathrm{{m}}", answer=True)]),
        slide("e1c", "example", "Example 1: solution (b)", 3,
              ("flat points from dU/dx = 0, then the second derivative.", "which point is unstable? (The hump at "
               "x = 0.)", "valley stable, hump unstable."),
              [EQ("\\frac{dU}{dx} = 8x^3 - 4x = 0 \\;\\Rightarrow\\; x = 0,\\; \\pm\\tfrac{1}{\\sqrt{2}}"),
               EQ("\\frac{d^2U}{dx^2} = 24x^2 - 4"),
               EQ(f"U''(0) = {w['d0']}, \\quad U''(\\pm {w['xq']}) = +{w['dq']}"),
               T(f"$x = 0$: unstable. $x = \\pm{w['xq']}$ m: stable.")], diagram="d_well_a"),

        slide("y01", "example", "Your turn: more energy", 2,
              ("the book's exercise: raise E above zero.", "can it cross the hump now? (Yes: E > U(0) = 0.)",
               "same steps, new E."),
              [T(f"Repeat Example 1(a) with $E$ = +{t['E']} J.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the lower limit on x² is now negative, so x = 0 is allowed.", "equilibrium points change? (No: they "
               "depend only on U.)", "U ≤ E."),
              [EQ(f"2\\left(x^2 - \\tfrac{{1}}{{2}}\\right)^2 \\le {t['Ep']} \\;\\Rightarrow\\; "
                  f"\\left|x^2 - \\tfrac{{1}}{{2}}\\right| \\le {t['r']}"),
               EQ(f"{t['lo2']} \\le x^2 \\le {t['hi2']} \\;\\Rightarrow\\; x^2 \\le {t['hi2']}"),
               EQ(f"|x| \\le {t['xr3']}\\;\\mathrm{{m}}", answer=True),
               T("One region: it swings across both valleys.")]),

        slide("z01", "close", "Summary", 2,
              ("next: where our energy comes from.", "where is K largest? (Where U is lowest.)", "read the graph."),
              [T("Allowed where $U \\le E$; turning points where $U = E$."), T("$F = -dU/dx$."),
               T("Valley: stable. Hilltop: unstable.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example is the book's double "
               "well, and its exercise.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Create and interpret graphs of potential energy.",
                   "Explain the connection between stability and potential energy."],
                  slides,
                  [claim("c_turn", "Motion is allowed only where U <= E; turning points are where U = E and K = 0."),
                   claim("c_eq", "The force is F = -dU/dx; equilibrium is where dU/dx = 0."),
                   claim("c_stab", "A minimum of U is a stable equilibrium and a maximum is unstable."),
                   claim("c_simple", "For gravity U = m g y (a line); for a spring U = (1/2) k x^2 (a parabola), with "
                                     "turning points at +-sqrt(2E/k).")],
                  [drawing("d_well", "graph", f"U(x) = 2(x⁴ − x²), with the energy E = {w['E']} J (dashed).", **well_graph),
                   drawing("d_well_a", "graph", f"U(x) = 2(x⁴ − x²) and E = {w['E']} J: the turning points "
                           f"|x| = {w['xp']} m and {w['xr']} m (dots) and the valley bottoms Q.",
                           **{**well_graph, "points": well_graph["points"] + turns})])
