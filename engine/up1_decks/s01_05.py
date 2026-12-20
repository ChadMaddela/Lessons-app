"""1.05 Dimensional Analysis (OpenStax 1.4). Our own words and drawing. Every dimension on a slide is worked out
below by a small dimension calculator (exponents of L, M, T), never typed by hand."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, drawing, lesson, slide

ID = "1.05"
TITLE = "Dimensional Analysis"

Dim = tuple[int, int, int]  # exponents of L, M, T
NONE: Dim = (0, 0, 0)
BASE = {"s": (1, 0, 0), "r": (1, 0, 0), "v": (1, 0, -1), "a": (1, 0, -2), "t": (0, 0, 1), "m": (0, 1, 0)}


def mul(*ds: Dim) -> Dim:
    return tuple(sum(x) for x in zip(*ds))  # type: ignore[return-value]


def power(dm: Dim, n: int) -> Dim:
    return tuple(n * x for x in dm)  # type: ignore[return-value]


def inv(dm: Dim) -> Dim:
    return power(dm, -1)


def show(dm: Dim) -> str:
    """LaTeX for a dimension in the usual M L T order, e.g. (1, 0, -1) -> L\\,T^{-1}; (0, 0, 0) -> 1."""
    parts = [f"\\mathrm{{{s}}}" + ("" if e == 1 else f"^{{{e}}}") for s, e in zip("MLT", (dm[1], dm[0], dm[2])) if e]
    return "\\,".join(parts) if parts else "1"


def term(*factors: str) -> Dim:
    """Dimension of a product of symbols; a trailing '/x' divides, '^n' raises (only what the examples need)."""
    out = NONE
    for f in factors:
        if f.startswith("/"):
            out = mul(out, inv(BASE[f[1:]]))
        elif "^" in f:
            sym, n = f.split("^")
            out = mul(out, power(BASE[sym], int(n)))
        else:
            out = mul(out, BASE[f])
    return out


def checks() -> dict:
    """The book's Examples 1.5.1 and 1.5.2 and Exercises 1.5.1-1.5.2, each decided by the calculator."""
    area, circ = term("r^2"), term("r")
    eq1 = [term("s"), term("v", "t"), term("a", "t^2")]
    eq2 = [term("s"), term("v", "t^2"), term("a", "t")]
    arg = term("a", "t^2", "/s")
    vol_a, vol_b = term("r^2"), term("r^3")
    vat = [term("v"), term("a", "t")]
    assert len(set(eq1)) == 1 and len(set(eq2)) == 3 and arg == NONE and term("v") != NONE
    assert vol_b == (3, 0, 0) and len(set(vat)) == 1
    return {"area": show(area), "circ": show(circ), "eq1": [show(x) for x in eq1], "eq2": [show(x) for x in eq2],
            "arg": show(arg), "v": show(term("v")), "vol_a": show(vol_a), "vol_b": show(vol_b),
            "vat": [show(x) for x in vat]}


def spec() -> dict:
    k = checks()
    rho, force, acc = show(mul(BASE["m"], power(BASE["r"], -3))), show(mul(BASE["m"], BASE["a"])), show(BASE["a"])
    slides = [
        slide("s01", "intro", TITLE, 2, ("you forget a formula: was it $\\pi r^2$ or $2\\pi r$?",
              "is there a way to check without a book? (Yes: dimensions.)", "units can check your algebra."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("a quick check that catches many algebra mistakes.", "what does \"dimension\" mean to you?",
               "length, mass, time."),
              [T("Find the dimensions of an expression."),
               T("Decide whether an equation is dimensionally consistent.")]),

        slide("k01", "concepts", "What a dimension is", 3,
              ("a dimension says what kind of quantity it is, not which unit.",
               "metres, feet and miles: same dimension? (Yes, length.)", "dimension = kind of quantity."),
              [T("Length L, mass M, time T (plus current, temperature, amount and light).", "c_dim"),
               T("We write the dimension of $x$ as $[x]$.", "c_dim"),
               T("Metres, feet and miles all have dimension L.", "c_dim")]),
        slide("k02", "concepts", "Dimensions of common quantities", 3,
              ("build the dimension from the definition: speed is length over time.",
               "what is the dimension of acceleration? (Speed over time.)", "follow the definition."),
              [T(f"Area ${k['area']}$; volume ${k['vol_b']}$; speed ${k['v']}$."),
               T(f"Acceleration ${acc}$; density ${rho}$; force ${force}$."),
               T("A pure number like 2 or $\\pi$ has no dimension.", "c_pure")]),
        slide("k03", "concepts", "Two rules", 4,
              ("you can only add or compare like with like: no adding metres to seconds.",
               "can 3 m + 2 s make sense? (No.)", "same kind on both sides."),
              [T("Every term in an equation must have the same dimension.", "c_rule1"),
               T("What goes inside sin, cos, log or exp must be dimensionless.", "c_rule2"),
               T("Passing the check does not prove an equation right: numbers like ½ are invisible.", "c_pure")]),
        slide("k04", "concepts", "Derivatives and integrals", 2,
              ("a derivative divides by the dimension of what you differentiate by; an integral multiplies.",
               "what is $[dx/dt]$? (L over T: a speed.)", "d/dt divides by T."),
              [EQ("\\left[\\frac{dv}{dt}\\right] = \\frac{[v]}{[t]}"),
               EQ("\\left[\\int v\\,dt\\right] = [v]\\,[t]")]),

        slide("e1a", "example", "Example 1: which is the area?", 1,
              ("the book's Example 1.5.1.", "guess first, then check with dimensions.", "area must be L²."),
              [T("A circle has radius $r$. One of $\\pi r^2$ and $2\\pi r$ is its area. Which?")],
              diagram="d_circle_q"),
        slide("e1b", "example", "Example 1: solution", 2,
              ("$\\pi$ and 2 are pure numbers, so only the powers of $r$ matter.",
               "what is $2\\pi r$ then? (The rim: a length.)", "count the powers of length."),
              [EQ(f"[\\pi r^2] = {k['area']}"), EQ(f"[2\\pi r] = {k['circ']}"),
               T("Only $\\pi r^2$ has dimension L², so it is the area.")], diagram="d_circle"),
        slide("e2a", "example", "Example 2: check three equations", 1,
              ("the book's Example 1.5.2.", "which ones look wrong to you?", "check each term."),
              [T(f"$[s] = {show(BASE['s'])}$, $[v] = {k['v']}$, $[a] = {acc}$, $[t] = \\mathrm{{T}}$."),
               T("(a) $s = vt + 0.5at^2$"), T("(b) $s = vt^2 + 0.5at$"), T("(c) $v = \\sin(at^2/s)$")]),
        slide("e2b", "example", "Example 2: solution", 4,
              ("(a) passes; (b) mixes three different kinds; (c) has a sine, which is a pure number, equal to a speed.",
               "does (a) passing prove it right? (No, but it is right.)", "every term the same kind."),
              [T(f"(a) $[s] = {k['eq1'][0]}$, $[vt] = {k['eq1'][1]}$, $[at^2] = {k['eq1'][2]}$: consistent."),
               T(f"(b) $[s] = {k['eq2'][0]}$, $[vt^2] = {k['eq2'][1]}$, $[at] = {k['eq2'][2]}$: not consistent."),
               T(f"(c) $at^2/s$ has no dimension, so the sine is a pure number; but $[v] = {k['v']}$: "
                 "not consistent.")]),

        slide("y01", "example", "Your turn: check these", 2,
              ("the book's Exercises 1.5.1 and 1.5.2.", "what dimension must a volume have? (L³.)",
               "count dimensions."),
              [T("(a) Which is the volume of a sphere: $4\\pi r^2$ or $\\frac{4}{3}\\pi r^3$?"),
               T("(b) Is $v = at$ dimensionally consistent?")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("(a) $4\\pi r^2$ is the sphere's surface area. (b) both sides are a speed.",
               "does (b) passing prove it is right? (No, only possible.)", "match the kinds."),
              [T(f"(a) $[4\\pi r^2] = {k['vol_a']}$, $[\\frac{{4}}{{3}}\\pi r^3] = {k['vol_b']}$: "
                 "the volume is $\\frac{4}{3}\\pi r^3$."),
               T(f"(b) $[v] = {k['vat'][0]}$ and $[at] = {k['vat'][1]}$: consistent.")]),

        slide("z01", "close", "Summary", 2,
              ("next, section 1.6: estimates.", "what must be true of every term in an equation? "
               "(Same dimension.)", "same kind on both sides."),
              [T("A dimension is the kind of quantity: L, M, T."),
               T("Every term in an equation has the same dimension."),
               T("Arguments of sin, log and exp are dimensionless."),
               T("The check catches errors but cannot prove an equation right.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawing are our own, from the LibreTexts copy (CC BY 4.0); Examples 1-2 are the book's "
               "Examples 1.5.1-1.5.2.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Find the dimensions of a mathematical expression involving physical quantities.",
                   "Determine whether an equation involving physical quantities is dimensionally consistent."],
                  slides,
                  [claim("c_dim", "The dimension of a quantity is expressed through base quantities L, M, T, I, "
                                  "Θ, N, J; [x] denotes the dimension of x."),
                   claim("c_rule1", "Every term in a physical equation must have the same dimensions."),
                   claim("c_rule2", "Arguments of trigonometric, logarithmic and exponential functions must be "
                                    "dimensionless."),
                   claim("c_pure", "Pure numbers are dimensionless, so dimensional analysis cannot check them.")],
                  [drawing("d_circle_q", "circle_r", "A circle of radius r.", labels=False),
                   drawing("d_circle", "circle_r", "A circle of radius r: the inside is an area, the rim a length.")])
