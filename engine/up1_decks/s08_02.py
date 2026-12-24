"""8.02 Potential Energy of a System (OpenStax 8.1). Our own words and drawings. Book values come from
assets/up1/data/ch08.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "8.02"
TITLE = "Potential Energy of a System"
G = data(8)["g"]


def hiker(zero: str) -> dict:
    """The book's Example 2: a 75 kg hiker; the summit is 147 m above the base and 195 m above sea level.
    U = m g y with y measured from the chosen zero (the base, or sea level in the book's exercise)."""
    h = data(8)["hiker"]
    w = h["m"] * G
    base = 0.0 if zero == "base" else h["above_sea"] - h["above_base"]
    ys = {"base": base, "summit": base + h["above_base"], "sea": base - (h["above_sea"] - h["above_base"])}
    return {"m": g(h["m"]), "up": g(h["above_base"]), "sea_h": g(h["above_sea"]), "w": g(w), "g": g(G),
            **{f"y_{k}": g(round(v, 6)) for k, v in ys.items()},
            **{f"U_{k}": (sf(w * v / 1000, 3) if v else "0") for k, v in ys.items()}}


def spring() -> dict:
    """The book's Example 3: k = 4 N/cm, relaxed length 20 cm; stretched to 23 cm, then 26 cm. U = (1/2) k x^2."""
    s = data(8)["spring_pe"]
    k = s["k_Ncm"] * 100
    x1, x2 = (s["L1"] - s["L0"]) / 100, (s["L2"] - s["L0"]) / 100
    U1, U2 = 0.5 * k * x1 ** 2, 0.5 * k * x2 ** 2
    return {"kc": g(s["k_Ncm"]), "k": g(k), "L0": g(s["L0"]), "L1": g(s["L1"]), "L2": g(s["L2"]),
            "x1": g(round(x1, 6)), "x2": g(round(x2, 6)), "U1": sf(U1, 2), "U2": sf(U2, 2), "dU": sf(U2 - U1, 2)}


def vertical() -> dict:
    """The book's Example 4: a 1.2 N block on a spring of k = 6.0 N/m, released at the relaxed length (y = 0,
    U = 0). Lowest point: 0 = m g y_C + (1/2) k y_C^2, so y_C = -2 m g / k. Halfway, U_B; then K_B = -U_B."""
    v = data(8)["vspring"]
    yc = -2 * v["w"] / v["k"]
    yb = yc / 2
    ug, us = v["w"] * yb, 0.5 * v["k"] * yb ** 2
    UB = ug + us
    m = v["w"] / G
    return {"w": sf(v["w"], 2), "k": sf(v["k"], 2), "yc": sf(yc, 2), "yb": sf(yb, 2), "ug": sf(ug, 2),
            "us": sf(us, 2), "UB": sf(UB, 2), "KB": sf(-UB, 2), "m": sf(m, 3), "g": g(G),
            "v": sf(math.sqrt(2 * -UB / m), 2)}


def spec() -> dict:
    hb, hs, sp, vs = hiker("base"), hiker("sea"), spring(), vertical()
    slides = [
        slide("s01", "intro", TITLE, 2, ("stored energy that can turn back into motion.", "a book on a high shelf: "
              "where is its energy? (In its height: it can fall.)", "energy of position."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("potential energy belongs to a system, such as an object and Earth, or a spring.",
               "can potential energy be negative? "
               "(Yes, below the chosen zero.)", "mgy and ½kx²."),
              [T("Link a change in potential energy to work."), T("Choose where potential energy is zero."),
               T("Use $U = mgy$ and $U = \\tfrac{1}{2}kx^2$.")]),

        slide("k01", "concepts", "Potential energy from work", 3,
              ("the change in U is minus the work the force does.", "a ball falls: gravity does positive work; U goes "
               "up or down? (Down.)", "ΔU = −W."),
              [EQ("\\Delta U = U_B - U_A = -W_{AB}"),
               T("Only differences in $U$ matter.", "c_du"),
               T("With no friction or drag: $\\Delta K = -\\Delta U$.", "c_dk"),
               T("$U$ belongs to the system, for example the object and Earth.", "c_du")]),
        slide("k02", "concepts", "Choosing the zero", 2,
              ("you pick where U = 0; differences do not change.", "measure from the floor or the table: does ΔU "
               "change? (No.)", "pick a zero and stick to it."),
              [T("$U$ needs a reference point where it is zero.", "c_zero"),
               T("Choose it to make the numbers easy, often the lowest point.", "c_zero"),
               T("Below the zero, $U$ is negative.", "c_zero")]),
        slide("k03", "concepts", "Gravity and springs", 3,
              ("two potential energies we use all the time.", "stretch or squeeze a spring: sign of U? (Positive "
               "both ways.)", "mgy, ½kx²."),
              [EQ("U_{\\mathrm{grav}} = mgy, \\quad U_{\\mathrm{spring}} = \\tfrac{1}{2}kx^2"),
               T("$y$: height above the chosen zero (up is positive).", "c_forms"),
               T("$x$: stretch or squeeze from the relaxed length.", "c_forms"),
               T("Several forces: add their potential energies.", "c_forms")], diagram="d_spring"),

        slide("e1a", "example", "Example 1: a hiker on a hill", 2,
              ("the book's hiker example; zero at the base.", "what is U at sea level, below the base? (Negative.)",
               "mgy with y from the base."),
              [T(f"A {hb['m']} kg hiker climbs a hill {hb['up']} m high; the summit is {hb['sea_h']} m above sea "
                 "level."),
               T("Take $U = 0$ at the base. Find $U$ at the base, at the summit and at sea level.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"sea level is {hb['y_sea'].lstrip('-')} m below the base, so y is negative there.",
               f"what changes from base to summit? (U rises by mg times {hb['up']} m.)", "mgy."),
              [EQ(f"mg = ({hb['m']})({hb['g']}) = {hb['w']}\\;\\mathrm{{N}}"),
               EQ("U_{\\mathrm{base}} = 0"),
               EQ(f"U_{{\\mathrm{{summit}}}} = ({hb['w']})({hb['y_summit']}) = {hb['U_summit']}\\;\\mathrm{{kJ}}",
                  answer=True),
               EQ(f"U_{{\\mathrm{{sea}}}} = ({hb['w']})({hb['y_sea']}) = {hb['U_sea']}\\;\\mathrm{{kJ}}", answer=True)]),

        slide("e2a", "example", "Example 2: spring potential energy", 2,
              ("the book's spring example.", "twice the stretch: how many times the U? (Four times.)", "½kx²."),
              [T(f"A spring with $k$ = {sp['kc']} N/cm is {sp['L0']} cm long when relaxed."),
               T(f"(a) Find $U$ when it is {sp['L1']} cm long."),
               T(f"(b) How much more $U$ when it is {sp['L2']} cm long?")], diagram="d_spring"),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"{sp['kc']} N/cm = {sp['k']} N/m; x is the stretch, not the length.", "why is U at "
               f"{sp['L2']} cm four times U at {sp['L1']} cm? (Double the stretch, squared.) So the increase is three "
               "times (a).", "½kx²."),
              [EQ(f"(a)\\;\\; U = \\tfrac{{1}}{{2}}({sp['k']})({sp['x1']})^2 = {sp['U1']}\\;\\mathrm{{J}}",
                  answer=True),
               EQ(f"(b)\\;\\; U = \\tfrac{{1}}{{2}}({sp['k']})({sp['x2']})^2 = {sp['U2']}\\;\\mathrm{{J}}"),
               EQ(f"\\Delta U = {sp['U2']} - {sp['U1']} = {sp['dU']}\\;\\mathrm{{J}}", answer=True)]),

        slide("e3a", "example", "Example 3: a block on a hanging spring", 2,
              ("the book's vertical spring: gravity and the spring together.", "where does it stop for a moment? "
               "(At the lowest point: K = 0.)", "add both energies."),
              [T(f"A block of weight {vs['w']} N hangs from a spring with $k$ = {vs['k']} N/m."),
               T("It is let go from rest with the spring relaxed. Take $y = 0$ and $U = 0$ there, up positive."),
               T("C: the lowest point. B: halfway down, $y_B = y_C/2$."),
               T("(a) Find $y_C$. (b) Total $U$ at B? (c) Speed at B?")]),
        slide("e3b", "example", "Example 3: solution", 4,
              ("total energy stays zero, so K = −U at every point. The book's formula for U_B has a misprint; its "
               "number is right.", "is U negative halfway? (Yes: gravity's part wins.)", "K + U = 0."),
              [EQ(f"(a)\\;\\; mgy_C + \\tfrac{{1}}{{2}}ky_C^2 = 0 \\;\\Rightarrow\\; y_C = -\\frac{{2mg}}{{k}} = {vs['yc']}"
                  "\\;\\mathrm{m}", answer=True),
               EQ(f"(b)\\;\\; U_B = ({vs['w']})({vs['yb']}) + \\tfrac{{1}}{{2}}({vs['k']})({vs['yb']})^2 = {vs['UB']}"
                  "\\;\\mathrm{J}", answer=True),
               EQ(f"(c)\\;\\; K_B = {vs['KB']}\\;\\mathrm{{J}}, \\quad m = \\frac{{{vs['w']}}}{{{vs['g']}}} = {vs['m']}"
                  "\\;\\mathrm{kg}"),
               EQ(f"v = \\sqrt{{\\frac{{2K_B}}{{m}}}} = {vs['v']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("y01", "example", "Your turn: a new zero", 2,
              ("the book's exercise: the same hiker, zero at sea level.", "will ΔU from base to summit change? (No.)",
               "y from sea level."),
              [T(f"Take $U = 0$ at sea level for the hiker of Example 1."),
               T("Find $U$ at the base, at the summit and at sea level.")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("every value shifts by the same amount.", f"summit minus base? ({hb['U_summit']} kJ, as before.)",
               "new zero, same differences."),
              [EQ(f"U_{{\\mathrm{{base}}}} = ({hs['w']})({hs['y_base']}) = {hs['U_base']}\\;\\mathrm{{kJ}}", answer=True),
               EQ(f"U_{{\\mathrm{{summit}}}} = ({hs['w']})({hs['y_summit']}) = {hs['U_summit']}\\;\\mathrm{{kJ}}",
                  answer=True),
               EQ("U_{\\mathrm{sea}} = 0", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: which forces have a potential energy.", "what is ΔU in terms of work? (−W.)",
               "stored energy of position."),
              [T("$\\Delta U = -W$; only differences matter."), T("Pick the zero; stick to it."),
               T("$U = mgy$ and $U = \\tfrac{1}{2}kx^2$."),
               T("No friction: $\\Delta K = -\\Delta U$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's hiker, "
               "spring and hanging block, and its hiker exercise.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Relate the difference of potential energy to work done on a particle for a system without "
                   "friction or air drag.",
                   "Explain the meaning of the zero of the potential energy function for a system.",
                   "Calculate and apply the gravitational potential energy for an object near Earth's surface and the "
                   "elastic potential energy of a mass-spring system."],
                  slides,
                  [claim("c_du", "The change in potential energy is the negative of the work done by the force: "
                                 "Delta U = -W; potential energy belongs to a system."),
                   claim("c_dk", "Without friction or drag, Delta K = -Delta U."),
                   claim("c_zero", "Potential energy is defined relative to a chosen zero; only differences are "
                                   "physical."),
                   claim("c_forms", "Near Earth's surface U = m g y; for a spring U = (1/2) k x^2; the total is the "
                                    "sum over the forces.")],
                  [drawing("d_spring", "spring_block", "A stretched spring stores energy ½kx².", stretch=0.8)])
