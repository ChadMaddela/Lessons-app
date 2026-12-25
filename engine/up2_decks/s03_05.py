"""3.5 Thermodynamic Processes (University Physics Vol. 2, 3.5). Our own words and drawings; the example and the
exercise are ours, with values in assets/up2/data/ch03.json, and every number on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "03.05"
TITLE = "Thermodynamic Processes"


def four() -> dict:
    """Four processes from one state (V, p) = (1, 1) in arbitrary units: isobaric, isochoric, isothermal pV = 1
    and adiabatic pV^gamma = 1 (gamma = 1.40, a diatomic gas)."""
    gam = data(3)["own"]["adia_gamma"]
    vs = [1 + 0.05 * i for i in range(31)]
    return {"curves": [["isobaric", [1, 2.5], [1, 1], "grey", 1, "left"],
                       ["isochoric", [1, 1], [1, 2.2], "grey", 1, "left"],
                       ["", vs, [round(1 / v, 4) for v in vs], "blue"],
                       ["", vs, [round(v ** -gam, 4) for v in vs], "red"]],
            "texts": [[2.5, 0.48, "isothermal", "blue", "left"], [2.5, 0.2, "adiabatic", "red", "left"]],
            "points": [[1, 1, "A", "ink", "right"]]}


def cycle() -> dict:
    """Our example: a rectangular cycle 1 (V1, p1) -> 2 (V2, p1) -> 3 (V2, p2) -> 4 (V1, p2) -> 1; the net work is
    the enclosed area (p1 - p2)(V2 - V1), and Q = W because Delta E_int = 0."""
    o = data(3)["own"]
    p1, p2, v1, v2 = o["cycle_p1"], o["cycle_p2"], o["cycle_V1"], o["cycle_V2"]
    w = (p1 - p2) * (v2 - v1)
    gr = {"curves": [["", [v1 * 1e3, v2 * 1e3, v2 * 1e3, v1 * 1e3, v1 * 1e3], [p1 / 1e5, p1 / 1e5, p2 / 1e5, p2 / 1e5,
                                                                               p1 / 1e5], "red"]],
          "points": [[v1 * 1e3, p1 / 1e5, "A", "ink", "right"], [v2 * 1e3, p1 / 1e5, "B", "ink", "left"],
                     [v2 * 1e3, p2 / 1e5, "C", "ink", "left"], [v1 * 1e3, p2 / 1e5, "D", "ink", "right"]],
          "arrows": [[2 - 0.1, p1 / 1e5, 2 + 0.1, p1 / 1e5, "red"], [v2 * 1e3, 1.5 + 0.05, v2 * 1e3, 1.5 - 0.05, "red"],
                     [2 + 0.1, p2 / 1e5, 2 - 0.1, p2 / 1e5, "red"], [v1 * 1e3, 1.5 - 0.05, v1 * 1e3, 1.5 + 0.05, "red"]],
          "dashed": [[v1 * 1e3, 0, v1 * 1e3, p2 / 1e5], [v2 * 1e3, 0, v2 * 1e3, p2 / 1e5]],
          "xt": [[v1 * 1e3, "$V_1$"], [v2 * 1e3, "$V_2$"]], "yt": [[p1 / 1e5, "$p_1$"], [p2 / 1e5, "$p_2$"]]}
    return {"p1": sci(p1, 2), "p2": sci(p2, 2), "V1": sci(v1, 2), "V2": sci(v2, 2), "dp": sci(p1 - p2, 2),
            "dV": sci(v2 - v1, 2), "mdV": sci(v1 - v2, 2), "W12": g(round(p1 * (v2 - v1))), "W34": g(round(-p2 * (v2 - v1))),
            "W": g(round(w)), "graph": gr}


def isobar() -> dict:
    """Our exercise: an ideal gas heated at constant pressure; W = p dV = nR dT."""
    o, r = data(3)["own"], data(3)["const"]["R"]
    dt = o["isobar_T2"] - o["isobar_T1"]
    return {"n": sf(o["isobar_n"], 3), "T1": g(o["isobar_T1"]), "T2": g(o["isobar_T2"]), "R": sf(r, 3),
            "dT": g(dt), "W": g(round(o["isobar_n"] * r * dt))}


def spec() -> dict:
    fo, cy, ib = four(), cycle(), isobar()
    gr = cy["graph"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("a car engine takes its gas through the same set of steps thousands of times "
              "a minute.", "what can stay fixed while a gas changes? (p, V or T.)", "processes are named by what "
              "stays fixed."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("four named processes and the cycle.", "which process does no work? (Constant volume.)",
               "isobaric, isochoric, isothermal, adiabatic."),
              [T("Name the four basic thermodynamic processes."),
               T("Show them on a $pV$ diagram."),
               T("Find the work in a cycle.")]),

        slide("k01", "concepts", "Slow and reversible", 3,
              ("a quasi-static process moves slowly through equilibrium states, so it has a path on a pV diagram. If "
               "it can also run backward exactly, it is reversible.", "is a real piston reversible? (No: friction.)",
               "slow = a drawable path."),
              [T("Quasi-static: so slow the system is always near equilibrium.", "c_quasi"),
               T("Reversible: can be run back exactly, with no friction or loss.", "c_quasi"),
               T("Real processes are irreversible; we use these as ideal models.", "c_quasi")]),
        slide("k02", "concepts", "Four basic processes", 4,
              ("each is named for what stays fixed; adiabatic means no heat in or out.", "which of the four is "
               "steepest at A? (Adiabatic, apart from the vertical one.)", "fixed p, V, T, or Q = 0."),
              [T("Isobaric: constant $p$.", "c_four"),
               T("Isochoric: constant $V$, so $W = 0$.", "c_four"),
               T("Isothermal: constant $T$.", "c_four"),
               T("Adiabatic: $Q = 0$.", "c_four")], diagram="d_four"),
        slide("k03", "concepts", "The first law in each process", 3,
              ("put each condition into ΔE = Q − W.", "an ideal gas at constant T: where does the heat go? (All into "
               "work.)", "one term drops out each time."),
              [T("Isochoric: $W = 0$, so $\\Delta E_{\\mathrm{int}} = Q$.", "c_law"),
               T("Isothermal ideal gas: $\\Delta E_{\\mathrm{int}} = 0$, so $Q = W$.", "c_law"),
               T("Adiabatic: $Q = 0$, so $\\Delta E_{\\mathrm{int}} = -W$.", "c_law"),
               T("Isobaric: $W = p\\Delta V$.", "c_law")]),
        slide("k04", "concepts", "Cycles", 3,
              ("a cycle returns to its start, so E_int returns too. The net work is the area inside the loop.",
               "clockwise loop: is net work positive? (Yes.)", "cycle: Q = W."),
              [T("A cyclic process ends where it started: $\\Delta E_{\\mathrm{int}} = 0$.", "c_cycle"),
               T("So $Q = W$ for the whole cycle.", "c_cycle"),
               T("Net work = area enclosed; positive if the loop runs clockwise.", "c_cycle")]),

        slide("e1a", "example", "Example 1: a rectangular cycle", 2,
              ("our own example: two isobaric and two isochoric steps, clockwise.", "positive or negative net work? "
               "(Positive: clockwise.)", "area of the rectangle."),
              [T("A gas goes round the cycle A → B → C → D → A."),
               T(f"$p_1 = {cy['p1']}$\u00a0Pa, $p_2 = {cy['p2']}$\u00a0Pa."),
               T(f"$V_1 = {cy['V1']}$\u00a0m³."),
               T(f"$V_2 = {cy['V2']}$\u00a0m³."),
               T("Find the net work and the net heat.")], diagram="d_cycle"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("only the horizontal steps do work: + on the way out, − on the way back.", "what if it ran "
               "anticlockwise? (W and Q negative.)", "W = (Δp)(ΔV)."),
              [EQ(f"W_{{AB}} = p_1(V_2 - V_1) = ({cy['p1']})({cy['dV']}) = {cy['W12']}\\;\\mathrm{{J}}"),
               EQ(f"W_{{CD}} = p_2(V_1 - V_2) = ({cy['p2']})({cy['mdV']}) = {cy['W34']}\\;\\mathrm{{J}}"),
               EQ(f"W = (p_1 - p_2)(V_2 - V_1) = ({cy['dp']})({cy['dV']}) = {cy['W']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"\\Delta E_{{\\mathrm{{int}}}} = 0 \\;\\Rightarrow\\; Q = W = {cy['W']}\\;\\mathrm{{J}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: heating at constant pressure", 2,
              ("our own exercise.", "do you need the pressure? (No: pV = nRT gives pΔV = nRΔT.)", "W = nRΔT."),
              [T(f"{ib['n']} mol of an ideal gas is heated at constant pressure from {ib['T1']} K to {ib['T2']} K."),
               T("How much work does it do?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("pΔV = nRΔT at constant pressure.", "and at constant volume? (Zero.)", "nRΔT."),
              [EQ(f"W = p\\,\\Delta V = nR\\,\\Delta T = ({ib['n']})({ib['R']})({ib['dT']}) = {ib['W']}\\;\\mathrm{{J}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: how much heat a gas needs at constant volume and at constant pressure.", "what is Q for a full "
               "cycle? (Equal to W.)", "four processes; cycle Q = W."),
              [T("Isobaric, isochoric ($W = 0$), isothermal, adiabatic ($Q = 0$)."),
               T("Each makes one term of $\\Delta E_{\\mathrm{int}} = Q - W$ simple."),
               T("Cycle: $\\Delta E_{\\mathrm{int}} = 0$, so $Q = W$ = the\u00a0enclosed\u00a0area.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example and the exercise are "
               "ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define a thermodynamic process.",
                   "Distinguish between quasi-static and non-quasi-static processes.",
                   "Calculate physical quantities, such as the heat transferred, work done, and internal energy "
                   "change for isothermal, adiabatic, and cyclical thermodynamic processes."],
                  slides,
                  [claim("c_quasi", "A quasi-static process stays near equilibrium throughout; a reversible process "
                                    "can be run backward exactly; real processes are irreversible."),
                   claim("c_four", "Isobaric: constant pressure; isochoric: constant volume and no work; "
                                   "isothermal: constant temperature; adiabatic: no heat transfer."),
                   claim("c_law", "Isochoric Delta E = Q; isothermal ideal gas Q = W; adiabatic Delta E = -W; "
                                  "isobaric W = p Delta V."),
                   claim("c_cycle", "In a cyclic process Delta E_int = 0, so Q = W; the net work is the area "
                                    "enclosed, positive for a clockwise loop.")],
                  [drawing("d_four", "graph", "Four processes from state A (not to scale).", curves=fo["curves"],
                           points=fo["points"], texts=fo["texts"], xlabel="$V$", ylabel="$p$"),
                   drawing("d_cycle", "graph", "A clockwise rectangular cycle.",
                           curves=gr["curves"], points=gr["points"], dashed=gr["dashed"], arrows=gr["arrows"], xlabel="$V$",
                           ylabel="$p$", xticks=gr["xt"], yticks=gr["yt"])])
