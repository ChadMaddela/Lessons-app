"""8.03 Conservative and Non-Conservative Forces (OpenStax 8.2). Our own words. Book values come from
assets/up1/data/ch08.json; every derivative and number on a slide is computed below (SymPy for the tests)."""

from __future__ import annotations

import sympy as sp

from engine.up1_decks.common import EQ, T, claim, data, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "8.03"
TITLE = "Conservative and Non-Conservative Forces"
X, Y, A, B = sp.symbols("x y a b", positive=True)


def tests() -> list[dict]:
    """The book's Example 1: three 2D forces; conservative when dF_x/dy = dF_y/dx."""
    out = []
    for fx, fy in data(8)["forces"]:
        Fx, Fy = sp.sympify(fx, locals={"a": A, "b": B, "x": X, "y": Y}), sp.sympify(fy, locals={"a": A, "b": B,
                                                                                                    "x": X, "y": Y})
        dx, dy = sp.simplify(sp.diff(Fx, Y)), sp.simplify(sp.diff(Fy, X))
        out.append({"Fx": sp.latex(Fx, ln_notation=True), "Fy": sp.latex(Fy, ln_notation=True), "dx": sp.latex(dx, ln_notation=True), "dy": sp.latex(dy, ln_notation=True),
                    "same": sp.simplify(dx - dy) == 0})
    return out


def quartic() -> dict:
    """The book's Example 2: U = (1/4) c x^4, c = 8 N/m^3, E = 2 J. K = 0 where U = E; F = -dU/dx = -c x^3.
    The book prints +-8 N i; with F = -c x^3 it is -+8 N i, toward the origin as its text says."""
    q = data(8)["quartic"]
    x = (4 * q["E"] / q["c"]) ** 0.25
    return {"c": g(q["c"]), "E": g(q["E"]), "x4": g(round(4 * q["E"] / q["c"], 6)), "x": g(round(x, 6)),
            "F": g(round(q["c"] * x ** 3, 6))}


def turn() -> dict:
    """The force of section 7.2's curved-path example: F = (5 N/m) y i + (10 N/m) x j. dF_x/dy = 5, dF_y/dx = 10."""
    t = data(8)["force_turn"]
    return {"cx": g(t["cx"]), "cy": g(t["cy"])}


def spec() -> dict:
    ts, q, y = tests(), quartic(), turn()
    verdict = ["conservative" if t["same"] else "not conservative" for t in ts]
    slides = [
        slide("s01", "intro", "Conservative and\nNon-Conservative Forces", 2, ("some forces give back the work done against them; others lose it.",
              "lift a book and let it fall: do you get the energy back? (Yes, as speed.)", "give back or lose."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("three ways to recognise a conservative force.", "is friction conservative? (No.)",
               "path does not matter."),
              [T("Describe a conservative force in several ways."), T("Test a force with derivatives."),
               T("Find a force from its potential energy.")]),

        slide("k01", "concepts", "Path does not matter", 3,
              ("for gravity or a spring, the work from A to B is the same by any route.", "carry a box upstairs by "
               "the lift or the stairs: same work against gravity? (Yes.)", "same start, same end, same work."),
              [T("Conservative force: the work from A to B is the same along every path.", "c_path"),
               EQ("\\oint \\vec{F}\\cdot d\\vec{r} = 0"),
               T("So around any closed loop it does no net work.", "c_path"),
               T("Examples: gravity, a spring force.", "c_path")]),
        slide("k02", "concepts", "Non-conservative forces", 2,
              ("friction and air drag lose energy; the longer the path, the more they take.", "push a box round a "
               "room and back: net work by friction? (Negative, not zero.)", "depends on the path."),
              [T("Friction and air drag depend on the path: they are non-conservative.", "c_nc"),
               T("Their energy goes to heat and sound, not back into motion.", "c_nc"),
               T("They have no potential energy.", "c_nc")]),
        slide("k03", "concepts", "A test with derivatives", 3,
              ("in two dimensions one check tells you if a force is conservative.", "why must the two derivatives "
               "match? (So the work does not depend on the path.)", "compare two slopes."),
              [EQ("\\frac{\\partial F_x}{\\partial y} = \\frac{\\partial F_y}{\\partial x}"),
               T("$\\partial F_x/\\partial y$: differentiate $F_x$ with respect to $y$, holding $x$ fixed.", "c_test"),
               EQ("\\frac{\\partial}{\\partial y}(axy^3) = 3axy^2"),
               T("Equal: conservative. Not equal: not conservative.", "c_test")]),
        slide("k04", "concepts", "Force from potential energy", 3,
              ("the force is minus the slope of U.", "where U is flat, what is the force? (Zero.)",
               "downhill on the U graph."),
              [EQ("F_x = -\\frac{dU}{dx}"),
               EQ("\\vec{F} = -\\frac{\\partial U}{\\partial x}\\hat{i} - \\frac{\\partial U}{\\partial y}\\hat{j}"),
               T("The force points toward lower potential energy.", "c_grad")]),

        slide("e1a", "example", "Example 1: conservative or not?", 2,
              ("the book's first example; a and b are constants.", "which do you guess? (Try the test.)",
               "∂F_x/∂y against ∂F_y/∂x."),
              [T("Which of these forces are conservative?"),
               *[EQ(f"({chr(97 + i)})\\;\\; \\vec{{F}} = \\left({t['Fx']}\\right)\\hat{{i}} + \\left({t['Fy']}\\right)\\hat{{j}}")
                 for i, t in enumerate(ts)]]),
        slide("e1b", "example", "Example 1: solution", 4,
              ("take each derivative, then compare.", "in (b), why does 2ay ln(x/b) give 2ay/x? (The derivative "
               "of ln x is 1/x.)", "equal means conservative."),
              [*[EQ(f"({chr(97 + i)})\\;\\; \\frac{{\\partial F_x}}{{\\partial y}} = {t['dx']}, \\quad "
                    f"\\frac{{\\partial F_y}}{{\\partial x}} = {t['dy']}", answer=False) for i, t in enumerate(ts)],
               T(f"(a) {verdict[0]}; (b) {verdict[1]}; (c) {verdict[2]}.")]),

        slide("e2a", "example", "Example 2: a quartic potential", 2,
              ("the book's second example: a particle in a steep-walled bowl.", "where does it stop for an instant? "
               "(Where U = E.)", "U = E, then F = −dU/dx."),
              [T(f"$U(x) = \\tfrac{{1}}{{4}}cx^4$ with $c$ = {q['c']} N/m³; the total energy is {q['E']} J."),
               T("(a) Where is the kinetic energy zero?"),
               T("(b) What is the force there?")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the book prints ±8 N î; the signs are the other way round: the force points back to the origin.",
               "why toward the origin? (U falls that way.)", "U = E, then −dU/dx."),
              [EQ(f"(a)\\;\\; \\tfrac{{1}}{{4}}({q['c']})x^4 = {q['E']} \\;\\Rightarrow\\; x^4 = {q['x4']}"
                  f" \\;\\Rightarrow\\; x = \\pm {q['x']}\\;\\mathrm{{m}}", answer=True),
               EQ("(b)\\;\\; F_x = -\\frac{dU}{dx} = -cx^3"),
               EQ(f"F_x = -({q['c']})(\\pm {q['x']})^3", answer=False),
               T(f"$F_x$ = −{q['F']} N at $x$ = +{q['x']} m; +{q['F']} N at $x$ = −{q['x']} m: toward the origin.")]),

        slide("y01", "example", "Your turn: the curved-path force", 2,
              ("this is the force of the curved-path example in section 7.2.", "what do you need? (Two derivatives.)",
               "the derivative test."),
              [EQ(f"\\vec{{F}} = ({y['cx']}\\;\\mathrm{{N/m}})\\,y\\,\\hat{{i}} + ({y['cy']}\\;\\mathrm{{N/m}})\\,x\\,\\hat{{j}}"),
               T("Is this force conservative?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the two slopes differ.", "so does its work depend on the path? (Yes.)", "unequal: not conservative."),
              [EQ(f"\\frac{{\\partial F_x}}{{\\partial y}} = {y['cx']}\\;\\mathrm{{N/m}}, \\quad "
                  f"\\frac{{\\partial F_y}}{{\\partial x}} = {y['cy']}\\;\\mathrm{{N/m}}"),
               T("They are not equal: not conservative.")]),

        slide("z01", "close", "Summary", 2,
              ("next: conservation of energy.", "name a non-conservative force. (Friction.)", "path matters or not."),
              [T("Conservative: path-independent work; zero round a loop."),
               T("Test: $\\partial F_x/\\partial y = \\partial F_y/\\partial x$."),
               T("$F_x = -dU/dx$; friction has no $U$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's three forces and "
               "quartic potential; the exercise force is from its section 7.2 example.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Characterize a conservative force in several different ways.",
                   "Specify mathematical conditions that must be satisfied by a conservative force and its components.",
                   "Relate the conservative force between particles of a system to the potential energy of the system.",
                   "Calculate the components of a conservative force in various cases."],
                  slides,
                  [claim("c_path", "A conservative force does the same work along any path between two points, so "
                                   "zero work around any closed path; gravity and spring forces are conservative."),
                   claim("c_nc", "Friction and air resistance are non-conservative (dissipative); they have no "
                                 "potential energy."),
                   claim("c_test", "A 2D force is conservative when dF_x/dy = dF_y/dx."),
                   claim("c_grad", "A conservative force is the negative gradient of its potential energy, "
                                   "F_x = -dU/dx.")],
                  [])
