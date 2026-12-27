"""12.4 Magnetic Force between Two Parallel Currents (University Physics Vol. 2, 12.4). Our own words; the 5.0 mA
pair and the exercise are the book's, the cables are ours, with values in assets/up2/data/ch12.json, and every number
on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "12.04"
TITLE = "Magnetic Force between Two Parallel Currents"


def _k() -> float:
    return data(12)["const"]["k_mu"]


def _pair(p: dict) -> dict:
    (x1, y1), (x2, y2) = p["p1_cm"], p["p2_cm"]
    r = math.hypot(x2 - x1, y2 - y1) / 100
    f = 2 * _k() * p["I"][0] * p["I"][1] / r
    return {"I1": sf(p["I"][0] * 1e3, 2), "I2": sf(p["I"][1] * 1e3, 2), "I1s": sci(p["I"][0], 2),
            "I2s": sci(p["I"][1], 2), "p1": f"({sf(x1, 2)},\\ {sf(y1, 2)})", "p2": f"({sf(x2, 2)},\\ {sf(y2, 2)})",
            "dx": sf(abs(x2 - x1), 2), "dy": sf(abs(y2 - y1), 2), "r": sf(r, 2), "rcm": sf(r * 100, 2), "F": sci(f, 2), "k2": sci(2 * _k(), 1)}


def cables() -> dict:
    """Our example: two cables with opposite currents."""
    o = data(12)["own"]
    f = 2 * _k() * o["cab_I"][0] * o["cab_I"][1] / o["cab_r"] * o["cab_L"]
    return {"I1": sf(o["cab_I"][0], 2), "I2": sf(o["cab_I"][1], 2), "r": sf(o["cab_r"] * 100, 2),
            "rs": sf(o["cab_r"], 2), "L": sf(o["cab_L"], 2), "F": sci(f, 2), "k2": sci(2 * _k(), 1)}


def spec() -> dict:
    ex, yt, cb = _pair(data(12)["pair"]), _pair(data(12)["pair_ex"]), cables()
    slides = [
        slide("s01", "intro", "Magnetic Force between\nTwo Parallel Currents", 2,
              ("each wire sits in the other's field, so each feels a force.", "do two wires with current push or "
               "pull? (It depends on the directions.)", "wires push or pull each other."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one formula, one direction rule.", "same direction: attract or repel? (Attract.)",
               "size and direction."),
              [T("Find the force per length between two parallel currents."),
               T("Tell whether the wires attract or repel, and how the ampere is defined.")]),

        slide("k01", "concepts", "Force per length", 3,
              ("wire 1's field at wire 2 is mu0 I1 over two pi r; the force on a length l of wire 2 is I2 l B.",
               "if both currents double? (Four times the force.)", "field of one times current of the other."),
              [EQ("\\frac{F}{l} = \\frac{\\mu_0 I_1 I_2}{2\\pi r}"),
               EQ(f"\\frac{{\\mu_0}}{{2\\pi}} = {sci(2 * data(12)['const']['k_mu'], 1)}\\;\\mathrm{{T}}\\cdot\\mathrm{{m/A}}"),
               T("Same direction: the wires attract. Opposite directions: they repel.", "dir"),
               T("Each wire feels the same size of force (Newton's third law).", "dir")], diagram="d_pair"),
        slide("k02", "concepts", "The ampere", 2,
              ("the force between wires was once used to define the ampere.", "is the force between household "
               "wires large? (No, very small.)", "force defines current."),
              [T("1 A was defined as the current that, in two long parallel wires 1 m apart, gives a force of "
                 f"${sci(2 * _k(), 1)}$ N per metre.", "amp"),
               T("Today the ampere is fixed through the elementary charge $e$ instead (SI units).", "amp")]),

        slide("e1a", "example", "Example 1: two small currents", 1,
              ("the book's example.", "how far apart are the wires? (Use Pythagoras.)", "distance first."),
              [T(f"Two long parallel wires along $z$, each with {ex['I1']} mA in the same direction, pass through "
                 f"$(x, y) = {ex['p1']}$ cm and ${ex['p2']}$ cm."),
               T("Find the force per length and its direction.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("a three-four-five triangle.", "attract or repel? (Same direction: attract.)", "tiny force."),
              [EQ(f"r = \\sqrt{{{ex['dx']}^2 + {ex['dy']}^2}}\\;\\mathrm{{cm}} = {ex['rcm']}\\;\\mathrm{{cm}}"),
               EQ(f"\\frac{{F}}{{l}} = \\frac{{({ex['k2']})({ex['I1s']})({ex['I2s']})}}{{{ex['r']}}} = "
                  f"{ex['F']}\\;\\mathrm{{N/m}}", answer=True),
               T("Attractive: each wire is pulled toward the other.", "dir")]),
        slide("e2a", "example", "Example 2: two cables", 1,
              ("our own example.", "opposite currents: which way? (Repel.)", "opposite currents."),
              [T(f"Two long cables {cb['r']} cm apart carry {cb['I1']} A and {cb['I2']} A in opposite directions."),
               T(f"Find the force on a {cb['L']} m length of either cable.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("force per length times length.", "is this enough to move a cable? (Barely; clamps hold it.)",
               "multiply by length."),
              [EQ(f"F = \\frac{{\\mu_0 I_1 I_2}}{{2\\pi r}}\\,l = \\frac{{({cb['k2']})({cb['I1']})({cb['I2']})}}"
                  f"{{{cb['rs']}}}({cb['L']}) = {cb['F']}\\;\\mathrm{{N}}", answer=True),
               T("The cables repel.", "dir")]),

        slide("y01", "example", "Your turn: two wires", 2,
              ("the book's exercise.", "what do you find first? (The distance.)", "same steps as Example 1."),
              [T(f"Two long parallel wires along $z$ carry {yt['I1']} mA and {yt['I2']} mA and pass through "
                 f"$(x, y) = {yt['p1']}$ cm and ${yt['p2']}$ cm."),
               T("Find the size of the force per length.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("a five-twelve-thirteen triangle.", "how does F change if the distance doubles? (Half.)",
               "distance, then the formula."),
              [EQ(f"r = \\sqrt{{{yt['dx']}^2 + {yt['dy']}^2}}\\;\\mathrm{{cm}} = {yt['rcm']}\\;\\mathrm{{cm}}"),
               EQ(f"\\frac{{F}}{{l}} = \\frac{{({yt['k2']})({yt['I1s']})({yt['I2s']})}}{{{yt['r']}}} = "
                  f"{yt['F']}\\;\\mathrm{{N/m}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the field of a circular loop.", "same-direction currents? (Attract.)",
               "parallel attract, opposite repel."),
              [T("$F/l = \\mu_0 I_1 I_2/(2\\pi r)$."),
               T("Same direction: attract; opposite: repel.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 and the exercise are the book's; "
               "example 2 is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how parallel wires carrying currents can attract or repel each other.",
                   "Define the ampere and describe how it is related to current-carrying wires.",
                   "Calculate the force of attraction or repulsion between two current-carrying wires."],
                  slides,
                  [claim("dir", "Parallel wires with currents in the same direction attract; opposite directions "
                                "repel. Each feels a force of the same size per length, mu0 I1 I2/(2 pi r)."),
                   claim("amp", "The ampere was defined by the force per metre between two long parallel wires one "
                                "metre apart; since 2019 it is fixed through the elementary charge.")],
                  [drawing("d_pair", "m_source", "Two parallel wires with currents in the same direction; the field of "
                                                 "wire 1 at wire 2 points into the page and the wires attract.",
                           mode="pair", labels=["$I_1$", "$I_2$", "$r$", "$\\vec{F}$"])])
