"""3.3 Work, Heat, and Internal Energy (University Physics Vol. 2, 3.3). Our own words and drawings. The section's
worked example (a van der Waals gas) is symbolic; the numerical examples and exercise are ours, with values in
assets/up2/data/ch03.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "03.03"
TITLE = "Work, Heat, and Internal Energy"


def paths() -> dict:
    """Two paths from A to C on a pV diagram (the book's two-path figure, shape from the 3.4 example's values):
    A(V1, p1) -> B(V2, p1) -> C(V2, p2) and A -> D(V1, p2) -> C. Axes in litres and 10^5 Pa."""
    q = data(3)["paths"]
    v1, v2, p1, p2 = q["V1"] * 1e3, q["V2"] * 1e3, q["p1"] / 1e5, q["p2"] / 1e5
    return {"curves": [["", [v1, v2, v2], [p1, p1, p2], "red"], ["", [v1, v1, v2], [p1, p2, p2], "blue"]],
            "arrows": [[(v1 + v2) / 2 - 0.05, p1, (v1 + v2) / 2 + 0.05, p1, "red"],
                       [v2, (p1 + p2) / 2 + 0.03, v2, (p1 + p2) / 2 - 0.03, "red"],
                       [v1, (p1 + p2) / 2 + 0.03, v1, (p1 + p2) / 2 - 0.03, "blue"],
                       [(v1 + v2) / 2 - 0.05, p2, (v1 + v2) / 2 + 0.05, p2, "blue"]],
            "points": [[v1, p1, "A", "ink", "right"], [v2, p1, "B", "ink", "left"], [v2, p2, "C", "ink", "left"],
                       [v1, p2, "D", "ink", "right"]],
            "dashed": [[v1, 0, v1, p2], [v2, 0, v2, p2]],
            "xt": [[v1, "$V_1$"], [v2, "$V_2$"]], "yt": [[p1, "$p_1$"], [p2, "$p_2$"]]}


def isobaric() -> dict:
    """Our example: work at constant pressure, W = p dV."""
    o = data(3)["own"]
    dv = o["isobar_dV_L"] / 1000
    return {"p": sci(o["isobar_p"], 3), "dVL": sf(o["isobar_dV_L"], 2), "dV": sci(dv, 2),
            "W": sci(o["isobar_p"] * dv, 2)}


def doubling() -> dict:
    """Our example: isothermal expansion to twice the volume, W = nRT ln(V2/V1)."""
    o, r = data(3)["own"], data(3)["const"]["R"]
    w = o["double_n"] * r * o["double_T"] * math.log(2)
    return {"n": sf(o["double_n"], 3), "T": g(o["double_T"]), "R": sf(r, 3), "ln": sf(math.log(2), 3),
            "W": sci(w, 3)}


def eint() -> dict:
    """Our exercise: internal energy of a monatomic ideal gas, (3/2) nRT."""
    o, r = data(3)["own"], data(3)["const"]["R"]
    return {"n": sf(o["eint_n"], 3), "T": g(o["eint_T"]), "R": sf(r, 3), "E": sci(1.5 * o["eint_n"] * r * o["eint_T"], 3)}


def spec() -> dict:
    pa, ib, db, ei = paths(), isobaric(), doubling(), eint()
    slides = [
        slide("s01", "intro", TITLE, 2, ("pump up a bicycle tyre and the pump gets warm; let gas out of a spray can and "
              "it gets cold.", "what did you do to the air in the pump? (Pushed on it: work.)",
              "work and heat both change a gas's energy."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("three quantities: work done by the system, heat into it, and its internal energy.", "which of these "
               "does a gas have? (Internal energy only.)", "W, Q and E_int."),
              [T("Describe work, heat and internal energy."),
               T("Calculate the work done by a gas."),
               T("Find the internal energy of an ideal gas.")]),

        slide("k01", "concepts", "Work done by a gas", 3,
              ("the gas pushes the piston with force pA; moving it dx does work pA dx = p dV.", "if the gas is "
               "compressed, is its work positive or negative? (Negative.)", "dW = p dV."),
              [EQ("dW = F\\,dx = pA\\,dx = p\\,dV"),
               EQ("W = \\int_{V_1}^{V_2} p\\,dV"),
               T("$A$: piston area. Valid for slow (quasi-static) changes.", "c_work")], diagram="d_system"),
        slide("k02", "concepts", "Work depends on the path", 3,
              ("the work is the area under the path on a pV diagram. ABC and ADC start and end at the same states but "
               "have different areas.", "which path does more work? (ABC: higher pressure while expanding.)",
               "work = area under the path."),
              [T("Work = area under the path on a $pV$ diagram.", "c_path"),
               T("Path ABC: $W = p_1(V_2 - V_1)$.", "c_path"),
               T("Path ADC: $W = p_2(V_2 - V_1)$, less.", "c_path")], diagram="d_paths"),
        slide("k03", "concepts", "Three simple cases", 3,
              ("constant pressure is a rectangle; constant volume has no area; constant temperature follows p = nRT/V.",
               "a gas heated in a rigid tank: how much work? (None.)", "isobaric, isochoric, isothermal."),
              [T("Constant pressure: $W = p(V_2 - V_1)$.", "c_cases"),
               T("Constant volume: $W = 0$.", "c_cases"),
               T("Constant temperature (ideal gas):", "c_cases"),
               EQ("W = nRT\\,\\ln\\frac{V_2}{V_1}")]),
        slide("k04", "concepts", "Internal energy", 3,
              ("internal energy is the total kinetic and potential energy of all the molecules. For an ideal monatomic "
               "gas it is all kinetic.", "what does E_int depend on for an ideal gas? (Only T.)", "E_int = (3/2)nRT."),
              [T("$E_{\\mathrm{int}}$: sum of the molecules' kinetic and potential energies.", "c_eint"),
               T("Ideal monatomic gas:", "c_eint"),
               EQ("E_{\\mathrm{int}} = \\tfrac{3}{2}nRT")]),
        slide("k05", "concepts", "Heat and work are transfers", 2,
              ("a gas has internal energy, not heat or work; heat and work are energy crossing the boundary.",
               "can two paths between the same states need different heat? (Yes.)", "Q and W depend on the path."),
              [T("Heat $Q$ and work $W$ are energy in transit.", "c_transfer"),
               T("Both depend on the path; $E_{\\mathrm{int}}$ depends only on the state.", "c_transfer")]),

        slide("e1a", "example", "Example 1: constant pressure", 2,
              ("our own example.", "joules or kilojoules? (Guess.)", "W = pΔV."),
              [T(f"A gas at a constant ${ib['p']}$ Pa expands by {ib['dVL']} L."),
               T("How much work does it do?")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("litres to cubic metres first.", "and if it were compressed by the same amount? (The same work, "
               "negative.)", "1 L = 10⁻³ m³."),
              [EQ(f"\\Delta V = {ib['dVL']}\\;\\mathrm{{L}} = {ib['dV']}\\;\\mathrm{{m^3}}"),
               EQ(f"W = p\\,\\Delta V = ({ib['p']})({ib['dV']}) = {ib['W']}\\;\\mathrm{{J}}", answer=True)]),
        slide("e2a", "example", "Example 2: constant temperature", 2,
              ("our own example: the gas is kept at constant temperature while its volume doubles.", "more or less "
               "than at constant pressure? (Depends on p; just compute.)", "W = nRT ln(V₂/V₁)."),
              [T(f"{db['n']} mol of an ideal gas at {db['T']} K expands slowly to twice its volume."),
               T("The temperature stays constant. Find the work done.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("V₂/V₁ = 2, so the log is ln 2.", "what if it were compressed to half? (Same size, negative.)",
               "nRT ln 2."),
              [EQ(f"W = nRT\\,\\ln 2 = ({db['n']})({db['R']})({db['T']})({db['ln']})"),
               EQ(f"W = {db['W']}\\;\\mathrm{{J}}", answer=True)]),
        slide("e3a", "example", "Example 3: a van der Waals gas", 2,
              ("the book's example, done with symbols. Real molecules take up room (b) and attract each other (a).",
               "will a real gas do more or less work than an ideal one? (Depends on a and b.)", "same method, "
               "harder p(V)."),
              [T("One mole of a van der Waals gas expands slowly from $V_1$ to $V_2$ at constant $T$."),
               T("$V$: volume of one mole; $a$, $b$: constants for the gas."),
               EQ("p = \\frac{RT}{V - b} - \\frac{a}{V^2}"),
               T("Find the work done by the gas.")]),
        slide("e3b", "example", "Example 3: solution", 2,
              ("integrate p dV term by term.", "what happens if a = b = 0? (It becomes the ideal gas result.)",
               "W = ∫p dV."),
              [EQ("W = \\int_{V_1}^{V_2}\\left(\\frac{RT}{V - b} - \\frac{a}{V^2}\\right)dV"),
               EQ("W = RT\\ln\\frac{V_2 - b}{V_1 - b} + a\\left(\\frac{1}{V_2} - \\frac{1}{V_1}\\right)"),
               T("With $a = b = 0$ it becomes $RT\\ln(V_2/V_1)$.", "c_vdw")]),

        slide("y01", "example", "Your turn: internal energy", 2,
              ("our own exercise.", "kilojoules? (Yes.)", "E_int = (3/2)nRT."),
              [T(f"Find the internal energy of {ei['n']} mol of an ideal monatomic gas at {ei['T']} K.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("only temperature matters for an ideal gas.", "and at twice the temperature? (Twice the energy.)",
               "(3/2)nRT."),
              [EQ(f"E_{{\\mathrm{{int}}}} = \\tfrac{{3}}{{2}}({ei['n']})({ei['R']})({ei['T']}) = {ei['E']}"
                  "\\;\\mathrm{J}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the first law ties Q, W and E_int together.", "what is the work on a pV diagram? (The area under "
               "the path.)", "W = ∫p dV."),
              [T("$W = \\int p\\,dV$: the area under the path; it depends on the path."),
               T("Isobaric $W = p\\Delta V$; isochoric $W = 0$; isothermal $W = nRT\\ln(V_2/V_1)$."),
               T("Ideal monatomic gas: $E_{\\mathrm{int}} = \\frac{3}{2}nRT$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); example 3 is the book's; the "
               "numerical examples and the exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the work done by a system, heat transfer between objects, and internal energy change of "
                   "a system.",
                   "Calculate the work, heat transfer, and internal energy change in a simple process."],
                  slides,
                  [claim("c_work", "The work done by a gas in a quasi-static process is W = integral of p dV."),
                   claim("c_path", "Work equals the area under the path on a pV diagram and depends on the path, e.g. "
                                   "p1(V2 - V1) along ABC and p2(V2 - V1) along ADC."),
                   claim("c_cases", "At constant pressure W = p(V2 - V1); at constant volume W = 0; isothermal ideal "
                                    "gas W = nRT ln(V2/V1)."),
                   claim("c_eint", "Internal energy is the sum of the molecules' mean kinetic and potential energies; "
                                   "an ideal monatomic gas has E_int = (3/2) nRT."),
                   claim("c_transfer", "Heat and work are energy transferred across the boundary and depend on the "
                                       "path; internal energy is a property of the state."),
                   claim("c_vdw", "For one mole of a van der Waals gas at constant T, W = RT ln((V2 - b)/(V1 - b)) "
                                  "+ a(1/V2 - 1/V1).")],
                  [drawing("d_system", "system_box", "A gas pushing a piston of area A."),
                   drawing("d_paths", "graph", "Two paths from A to C: ABC (red) and ADC (blue).",
                           curves=pa["curves"], points=pa["points"], dashed=pa["dashed"], arrows=pa["arrows"], xlabel="$V$",
                           ylabel="$p$", xticks=pa["xt"], yticks=pa["yt"])])
