"""12.6 Ampère's Law (University Physics Vol. 2, 12.6). Our own words; the arbitrary-path example is the book's (its
part c misprints the result), the thick wire numbers are ours, with values in assets/up2/data/ch12.json, and every
number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "12.06"
TITLE = "Ampère's Law"


def _mu0() -> tuple[float, str]:
    k = data(12)["const"]["k_mu"]
    return 4 * math.pi * k, f"4\\pi\\times 10^{{{round(math.log10(k))}}}"


def paths() -> dict:
    """The book's example: count the enclosed current (down = positive) and multiply by mu0."""
    p, (m, ms) = data(12)["paths"], _mu0()
    out = {"mu": ms}
    for key in ("a", "b", "c"):
        down, up = p[key]["down"], p[key]["up"]
        net = sum(down) - sum(up)
        out[key] = {"down": " A and ".join(sf(i, 2) for i in down), "up": " A and ".join(sf(i, 2) for i in up),
                    "sum": " + ".join(sf(i, 2) for i in down), "sub": " - ".join(sf(i, 2) for i in up),
                    "net": sf(net, 2), "val": sci(m * net, 3) if net else "0"}
    out["b"]["out"] = " A and ".join(sf(i, 2) for i in p["b"]["outside"])
    return out


def thick() -> dict:
    """Our example: a thick wire with uniform current, inside and outside."""
    o, k = data(12)["own"], data(12)["const"]["k_mu"]
    a, I = o["thick_a_mm"] / 1000, o["thick_I"]
    rows = []
    for r_mm in o["thick_r_mm"]:
        r = r_mm / 1000
        b = 2 * k * I * r / a ** 2 if r <= a else 2 * k * I / r
        rows.append((sf(r_mm, 2), sci(b, 2), "inside" if r < a else "at the surface" if r == a else "outside"))
    return {"a": sf(o["thick_a_mm"], 2), "I": sf(I, 2), "rows": rows}


def spec() -> dict:
    pt, tk = paths(), thick()
    a, b, c = pt["a"], pt["b"], pt["c"]
    inside = [f"$r$ = {r} mm: $B$ = ${bv}$ T ({where})" for r, bv, where in tk["rows"]]
    slides = [
        slide("s01", "intro", TITLE, 2, ("a shortcut for the field when the current is very symmetric.", "can we avoid "
              "adding up every piece of wire? (Sometimes, yes.)", "go around a loop, count the current."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one rule about closed paths.", "what does the path have to enclose? (Current.)",
               "path and enclosed current."),
              [T("Use Ampère's law to find the field of a symmetric current."),
               T("Find the field inside and outside a thick wire.")]),

        slide("k01", "concepts", "The law", 3,
              ("walk around any closed path, add B along the path; the total is mu0 times the current through it.",
               "does a current outside the path count? (No.)", "around the path = mu0 times current inside."),
              [EQ("\\oint \\vec{B}\\cdot d\\vec{l} = \\mu_0 I_{\\mathrm{enc}}"),
               T("$I_{\\mathrm{enc}}$: net current through the path. Currents outside it do not count.", "law"),
               T("Sign: curl the right fingers along the path; current along the thumb counts as positive.", "law")],
              diagram="d_amp"),
        slide("k02", "concepts", "When it helps", 2,
              ("choose a path where B is the same size everywhere and along the path.", "why is it hard for a short "
               "wire? (No symmetry.)", "needs symmetry."),
              [T("Choose a path on which $B$ is constant and along $d\\vec{l}$; then $\\oint \\vec{B}\\cdot d\\vec{l} = B\\,\\times$ "
                 "(path length).", "use"),
               T("Long straight wires, solenoids and toroids work; a short wire or a single loop does not.", "use")]),

        slide("e1a", "example", "Example 1: counting current", 1,
              ("the book's example, part c.", "which way is positive? (Into the page, by the path's direction.)",
               "add with signs."),
              [T(f"A closed path encloses wires carrying {c['down']} A into the page and {c['up']} A out of it."),
               T("The path runs counter-clockwise, so into the page counts as positive. Find "
                 "$\\oint \\vec{B}\\cdot d\\vec{l}$.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("subtract the current going the other way.", "would the shape of the path change this? (No.)",
               "net current times mu0."),
              [EQ(f"I_{{\\mathrm{{enc}}}} = {c['sum']} - {c['sub']} = {c['net']}\\;\\mathrm{{A}}"),
               EQ(f"\\oint \\vec{{B}}\\cdot d\\vec{{l}} = ({pt['mu']})({c['net']}) = {c['val']}\\;\\mathrm{{T}}"
                  "\\cdot\\mathrm{m}", answer=True)]),
        slide("e2a", "example", "Example 2: a thick wire", 2,
              ("our own numbers for the book's thick-wire case.", "inside the wire, how much current is enclosed? "
               "(Only the part inside r.)", "inside: a fraction of I."),
              [T(f"A long wire of radius $a$ = {tk['a']} mm carries {tk['I']} A spread evenly over its cross-section."),
               EQ("r \\le a:\\; B = \\frac{\\mu_0 I r}{2\\pi a^2}, \\qquad r \\ge a:\\; B = \\frac{\\mu_0 I}{2\\pi r}"),
               T("Find $B$ at " + ", ".join(f"{r}" for r, _, _ in tk["rows"]) + " mm from the axis.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("B grows inside, peaks at the surface, then falls as one over r.", "where is B largest? (At the "
               "surface.)", "rises, then falls."),
              [T(line) for line in inside]),

        slide("y01", "example", "Your turn: two paths", 2,
              ("the book's example, parts a and b.", "do the wires outside count in b? (No.)",
               "only enclosed current."),
              [T(f"(a) A path encloses {a['down']} A into the page and {a['up']} A out of it."),
               T(f"(b) A path encloses {b['down']} A into the page; wires of {b['out']} A lie outside it."),
               T("Both paths run counter-clockwise (into the page positive). Find "
                 "$\\oint \\vec{B}\\cdot d\\vec{l}$ for each.")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("net current only.", "is B zero everywhere on path a? (Not necessarily; only the total is zero.)",
               "count, then multiply."),
              [EQ(f"(a)\\; I_{{\\mathrm{{enc}}}} = {a['net']}\\;\\mathrm{{A}} \\;\\Rightarrow\\; \\oint \\vec{{B}}\\cdot d\\vec{{l}} = {a['val']}",
                  answer=True),
               EQ(f"(b)\\; \\oint \\vec{{B}}\\cdot d\\vec{{l}} = ({pt['mu']})({b['net']}) = {b['val']}\\;\\mathrm{{T}}\\cdot\\mathrm{{m}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: solenoids and toroids, where Ampère's law shines.", "what counts in I enclosed? (Only current "
               "through the path.)", "symmetry makes it easy."),
              [T("$\\oint \\vec{B}\\cdot d\\vec{l} = \\mu_0 I_{\\mathrm{enc}}$."),
               T("Thick wire: $B$ grows as $r$ inside, falls as $1/r$ outside.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 and the exercise are the book's "
               "(the book misprints part c's result); example 2's numbers are ours.", "where can you read more? "
               "(The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how Ampère's law relates the magnetic field produced by a current to the value of the "
                   "current.",
                   "Calculate the magnetic field from a long straight wire, either thin or thick, by Ampère's law."],
                  slides,
                  [claim("law", "The line integral of B around a closed path equals mu0 times the net current through "
                                "the path; current along the right thumb (fingers along the path) is positive."),
                   claim("use", "Ampere's law gives B easily only when symmetry makes B constant and along the path, "
                                "as for long wires, solenoids and toroids.")],
                  [drawing("d_amp", "m_source", "A wire with current out of the page, a dashed circular path of radius "
                                                "r around it and a path element dl.", mode="amperian",
                           labels=["$I$", "$r$", "$d\\vec{l}$"])])
