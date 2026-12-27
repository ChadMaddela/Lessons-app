"""12.3 Magnetic Field Due to a Thin Straight Wire (University Physics Vol. 2, 12.3). Our own words; the three-wire
example and its exercise are the book's, the house wire is ours, with values in assets/up2/data/ch12.json, and every
number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "12.03"
TITLE = "Magnetic Field Due to a Thin Straight Wire"


def _k() -> float:
    return data(12)["const"]["k_mu"]


def house() -> dict:
    """Our example: the field near a house wire, compared with Earth's field."""
    o = data(12)["own"]
    b = 2 * _k() * o["house_I"] / o["house_r"]
    return {"I": sf(o["house_I"], 2), "r": sf(o["house_r"] * 100, 2), "rs": sci(o["house_r"], 2), "B": sci(b, 2),
            "E": sci(o["earth_B"], 1), "ratio": sf(b / o["earth_B"], 2), "k2": sci(2 * _k(), 1)}


def three() -> dict:
    """The book's example: three wires at the corners of a square, each carrying 2.0 A into the page."""
    p = data(12)["three"]
    b1 = 2 * _k() * p["I"] / p["a"]
    b2 = 2 * _k() * p["I"] / (math.sqrt(2) * p["a"])
    return {"I": sf(p["I"], 2), "a": sf(p["a"], 2), "acm": sf(p["a"] * 100, 2), "k2": sci(2 * _k(), 1),
            "B1": sci(b1, 2), "B2": sci(b2, 3), "B13": sci(math.sqrt(2) * b1, 3),
            "B": sci(math.sqrt(2) * b1 + b2, 3), "I2": sf(2 * p["I"], 2)}


def spec() -> dict:
    hs, th = house(), three()
    slides = [
        slide("s01", "intro", "Magnetic Field Due to a\nThin Straight Wire", 2,
              ("a long straight wire is the simplest current; its field circles the wire.", "what does a compass do "
               "near a wire with current? (It turns.)", "the field goes round the wire."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one formula and one right-hand rule.", "does the field get weaker away from the wire? (Yes.)",
               "size and direction."),
              [T("Find the field of a long straight wire."),
               T("Find its direction with the right-hand rule and add fields of several wires.")]),

        slide("k01", "concepts", "Long straight wire", 3,
              ("adding Biot-Savart pieces along a very long wire gives this.", "at double the distance? (Half the "
               "field.)", "one over R."),
              [EQ("B = \\frac{\\mu_0 I}{2\\pi r}"),
               EQ(f"\\frac{{\\mu_0}}{{2\\pi}} = {sci(2 * data(12)['const']['k_mu'], 1)}\\;\\mathrm{{T}}\\cdot\\mathrm{{m/A}}"),
               T("$r$: distance from the wire. The field lines are circles around the wire.", "wire"),
               T("Right hand: thumb along $I$, fingers curl the way $\\vec{B}$ goes.", "rhr")],
              diagram="d_wire"),
        slide("k02", "concepts", "Several wires", 2,
              ("fields are vectors: find each one, then add them as vectors.", "two equal fields at right angles "
               "add to what? (Root two times one.)", "add as vectors."),
              [T("Find each wire's field at the point: size from $\\mu_0 I/(2\\pi r)$, direction by the right-hand "
                 "rule.", "super"),
               T("Add the fields as vectors.", "super")]),

        slide("e1a", "example", "Example 1: a house wire", 1,
              ("our own example.", "is a house wire's field large? (Guess first.)", "one wire."),
              [T(f"A long wire carries {hs['I']} A. Find $B$ at {hs['r']} cm from it."),
               T(f"Compare it with Earth's field, about ${hs['E']}$ T.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("substitute mu0 over two pi from the concept slide.", "why can a wire disturb a compass? (Its field "
               "is bigger than Earth's.)", "close to a wire, B beats Earth's."),
              [EQ(f"B = \\frac{{\\mu_0 I}}{{2\\pi r}} = \\frac{{({hs['k2']})({hs['I']})}}{{{hs['rs']}}} = "
                  f"{hs['B']}\\;\\mathrm{{T}}", answer=True),
               T(f"That is {hs['ratio']} times Earth's field.")]),
        slide("e2a", "example", "Example 2: three wires", 1,
              ("the book's example.", "which way does B circle a wire with current into the page? (Clockwise.)",
               "three wires, one point."),
              [T(f"Three long wires sit at three corners of a square of side {th['acm']} cm. Each carries "
                 f"{th['I']} A into the page."),
               T("Find $B$ at the fourth corner P.")], diagram="d_sq"),
        slide("e2b", "example", "Example 2: solution", 3,
              ("wires 1 and 3 give equal fields at right angles; wire 2's field lies along their sum.",
               "why does wire 2 give less? (It is farther, root two a.)", "equal pair, then add the diagonal."),
              [EQ(f"B_1 = B_3 = \\frac{{\\mu_0 I}}{{2\\pi a}} = \\frac{{({th['k2']})({th['I']})}}{{{th['a']}}} = "
                  f"{th['B1']}\\;\\mathrm{{T}}"),
               EQ(f"B_2 = \\frac{{\\mu_0 I}}{{2\\pi\\sqrt{{2}}\\,a}} = {th['B2']}\\;\\mathrm{{T}}"),
               EQ(f"B = \\sqrt{{2}}\\,B_1 + B_2 = {th['B13']} + {th['B2']} = {th['B']}\\;\\mathrm{{T}}",
                  answer=True),
               T("Down and to the right: parallel to the line from wire 1 to wire 3, along $\\vec{B}_2$ and $\\vec{B}_1 + \\vec{B}_3$.", "super")]),

        slide("y01", "example", "Your turn: cancel the field", 2,
              ("the book's exercise, using Example 2.", "which wire can cancel the other two? (Wire 2, on the "
               "diagonal.)", "reverse and strengthen wire 2."),
              [T("In Example 2, wires 1 and 3 keep their currents."),
               T("What current in wire 2 (size and direction) makes the field at P zero?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("wire 2 must give the root two B1 of the pair, from root two times as far.", "what if wire 2 were "
               "closer? (Less current needed.)", "twice the current, reversed."),
              [EQ("\\frac{\\mu_0 I_2}{2\\pi\\sqrt{2}\\,a} = \\sqrt{2}\\,\\frac{\\mu_0 I}{2\\pi a} \\;\\Rightarrow\\; "
                  f"I_2 = 2I = {th['I2']}\\;\\mathrm{{A}}", answer=True),
               T("Out of the page.", "super")]),

        slide("z01", "close", "Summary", 2,
              ("next: the force between two parallel wires.", "how does B fall off from a wire? (One over R.)",
               "circles around the wire."),
              [T("Long wire: $B = \\mu_0 I/(2\\pi r)$, in circles around the wire (right-hand rule)."),
               T("Several wires: add the fields as vectors.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 2 and the exercise are the book's; "
               "example 1 is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how the Biot-Savart law is used to determine the magnetic field due to a thin, straight "
                   "wire.",
                   "Determine the dependence of the magnetic field from a thin, straight wire based on the distance "
                   "from it and the current flowing in the wire.",
                   "Sketch the magnetic field created from a thin, straight wire by using the second right-hand rule."],
                  slides,
                  [claim("wire", "A long straight wire carrying I makes B = mu0 I/(2 pi r) at distance r, in circles "
                                 "around the wire."),
                   claim("rhr", "With the right thumb along the current, the fingers curl in the direction of B."),
                   claim("super", "The fields of several wires add as vectors.")],
                  [drawing("d_wire", "m_source", "A wire with current out of the page; field lines circle it "
                                                 "counter-clockwise and B is tangent at distance r.", mode="wirefield",
                           labels=["$I$", "$\\vec{B}$", "$r$"]),
                   drawing("d_sq", "m_source", "Wires 1, 2 and 3 at three corners of a square of side a, all with "
                                               "current into the page, and their fields at the fourth corner P.",
                           mode="square", labels=["$a$", "P"])])
