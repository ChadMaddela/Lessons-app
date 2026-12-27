"""12.2 The Biot-Savart Law (University Physics Vol. 2, 12.2). Our own words; the short-segment example and its
half-field exercise are the book's, the semicircular arc is ours, with values in assets/up2/data/ch12.json, and every
number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "12.02"
TITLE = "The Biot-Savart Law"


def mu() -> dict:
    k = data(12)["const"]["k_mu"]
    return {"k": f"10^{{{round(math.log10(k))}}}"}


def segment() -> dict:
    """The book's example: a 1.0 cm segment carrying 2.0 A, seen from 1.0 m away along its perpendicular."""
    p, k = data(12)["segment"], data(12)["const"]["k_mu"]
    th = 90.0 - math.degrees(math.atan(p["L"] / p["x"]))
    b = k * p["I"] * p["L"] * math.sin(math.radians(th)) / p["x"] ** 2
    return {"L": sf(p["L"] * 100, 2), "Ls": sf(p["L"], 2), "I": sf(p["I"], 2), "x": sf(p["x"], 2), "th": sf(th, 3),
            "B": sci(b, 2), "x2": sf(p["x"] * math.sqrt(2), 3)}


def arc() -> dict:
    """Our example: the field at the centre of a semicircular arc."""
    o, k = data(12)["own"], data(12)["const"]["k_mu"]
    return {"R": sf(o["arc_R"] * 100, 2), "Rs": sf(o["arc_R"], 2), "I": sf(o["arc_I"], 2),
            "B": sci(k * o["arc_I"] * math.pi / o["arc_R"], 2)}


def spec() -> dict:
    mk, sg, ar = mu(), segment(), arc()
    slides = [
        slide("s01", "intro", TITLE, 2, ("currents make magnetic fields; this law adds up the field of every small "
              "piece of wire.", "what makes the field of an electromagnet? (The current in its coil.)",
              "each bit of current adds a bit of B."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one rule for a tiny piece, then add the pieces.", "near or far from the wire: where is B larger? "
               "(Near.)", "small piece, then sum."),
              [T("Find the field made by a small piece of current."),
               T("Find the field of a short straight segment and of a circular arc.")]),

        slide("k01", "concepts", "The law", 3,
              ("each small piece of current makes a small field that falls off as one over r squared.", "what "
               "happens to dB at double the distance? (A quarter.)", "like Coulomb, but with a cross product."),
              [EQ("d\\vec{B} = \\frac{\\mu_0}{4\\pi}\\,\\frac{I\\,d\\vec{l}\\times\\hat{r}}{r^2}"),
               EQ("dB = \\frac{\\mu_0}{4\\pi}\\,\\frac{I\\,dl\\sin\\theta}{r^2}"),
               EQ(f"\\frac{{\\mu_0}}{{4\\pi}} = {mk['k']}\\;\\mathrm{{T}}\\cdot\\mathrm{{m/A}}"),
               T("θ is the angle between $d\\vec{l}$ (along $I$) and $\\hat{r}$ (from the piece to the point).",
                 "law")], diagram="d_seg"),
        slide("k02", "concepts", "Direction", 2,
              ("the cross product makes dB perpendicular to both the wire and r.", "is there any field straight "
               "ahead along the wire? (No: sin zero.)", "perpendicular to both."),
              [T("$d\\vec{B}$ is perpendicular to both $d\\vec{l}$ and $\\hat{r}$ (right-hand rule).", "law"),
               T("Points along the line of the wire get no field from it.", "law")]),
        slide("k03", "concepts", "Circular arc", 2,
              ("at the centre of an arc every piece is the same distance away and at right angles.", "a full circle "
               "has what angle? (Two pi.)", "all pieces add."),
              [T("At the centre of an arc of radius $R$ and angle φ (in radians):", "arc"),
               EQ("B = \\frac{\\mu_0 I\\varphi}{4\\pi R}, \\qquad \\text{full circle: } B = \\frac{\\mu_0 I}{2R}")]),

        slide("e1a", "example", "Example 1: a short segment", 1,
              ("the book's example.", "is the segment short compared with the distance? (Yes.)",
               "one small piece."),
              [T(f"A {sg['L']} cm piece of wire carries {sg['I']} A upward."),
               T(f"Find $B$ at a point P {sg['x']} m to the right of the piece, level with its lower end.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("the piece is so short that it acts as one small element.", "which way is B? (Up crossed with "
               "toward P: into the page.)", "one term of the law."),
              [EQ(f"\\theta = 90^{{\\circ}} - \\tan^{{-1}}\\frac{{\\Delta l}}{{x}} = {sg['th']}^{{\\circ}}, \\qquad "
                  "\\sin\\theta \\approx 1"),
               EQ(f"B = \\frac{{\\mu_0}}{{4\\pi}}\\,\\frac{{I\\,\\Delta l}}{{x^2}} = ({mk['k']})"
                  f"\\frac{{({sg['I']})({sg['Ls']})}}{{({sg['x']})^2}} = {sg['B']}\\;\\mathrm{{T}}", answer=True),
               T("Into the page.", "law")]),
        slide("e2a", "example", "Example 2: a semicircle", 1,
              ("our own example.", "what angle is a semicircle? (Pi radians.)", "arc formula."),
              [T(f"A wire bent into a semicircle of radius {ar['R']} cm carries {ar['I']} A."),
               T("Find $B$ at the centre.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("phi equals pi for half a circle.", "how does it compare with a full loop? (Half.)",
               "phi = pi."),
              [EQ(f"B = \\frac{{\\mu_0 I\\pi}}{{4\\pi R}} = ({mk['k']})\\frac{{({ar['I']})\\pi}}{{{ar['Rs']}}} = {ar['B']}"
                  "\\;\\mathrm{T}", answer=True)]),

        slide("y01", "example", "Your turn: half the field", 2,
              ("the book's exercise, using Example 1.", "how does B depend on distance here? (One over x "
               "squared.)", "inverse square."),
              [T("In Example 1, how far away must the point be to get half the field?")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("half of one over x squared needs x times root two.", "and for a quarter? (Twice as far.)",
               "times root two."),
              [EQ(f"B \\propto \\frac{{1}}{{x^2}} \\;\\Rightarrow\\; x' = \\sqrt{{2}}\\,x = {sg['x2']}\\;\\mathrm{{m}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the field of a long straight wire.", "how does dB fall off? (One over r squared.)",
               "add up small pieces."),
              [T("$dB = \\dfrac{\\mu_0}{4\\pi}\\dfrac{I\\,dl\\sin\\theta}{r^2}$, perpendicular to $d\\vec{l}$ and "
                 "$\\hat{r}$."),
               T("Arc centre: $B = \\mu_0 I\\varphi/(4\\pi R)$; full loop $\\mu_0 I/(2R)$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 and the exercise are the book's; "
               "example 2 is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how to derive a magnetic field from an arbitrary current in a line segment.",
                   "Calculate magnetic field from the Biot-Savart law in specific geometries, such as a current in a "
                   "line and a current in a circular arc."],
                  slides,
                  [claim("law", "The Biot-Savart law gives the field of a current element as dB = (mu0/4pi) I dl x r-hat "
                                "/ r^2, perpendicular to the element and to r-hat."),
                   claim("arc", "At the centre of a circular arc of radius R and angle phi the field is "
                                "mu0 I phi/(4 pi R); for a full circle mu0 I/(2R).")],
                  [drawing("d_seg", "m_source", "A current element I dl, the vector r to the point P and the angle "
                                                "theta between them.", mode="segment",
                           labels=["$I\\,d\\vec{l}$", "$\\vec{r}$", "$\\theta$", "P"])])
