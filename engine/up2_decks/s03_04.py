"""3.4 First Law of Thermodynamics (University Physics Vol. 2, 3.4). Our own words and drawings; the worked examples
and exercise are the book's, with values in assets/up2/data/ch03.json, and every number on a slide is computed
below. The two-path example prints W_ABC = 373 J and Q_ADC = 278 J; the values give 473 J (472.5) and 279 J, which
we show."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g
from engine.up2_decks.s03_03 import paths as path_graph

ID = "03.04"
TITLE = "First Law of Thermodynamics"


def states() -> dict:
    """The book's example: Q and W from A to B give Delta E; back to A gives -Delta E; a second path A to B with
    work done on the gas gives Q' = Delta E + W'."""
    s = data(3)["states"]
    de = s["Q_AB"] - s["W_AB"]
    return {"Q": g(s["Q_AB"]), "W": g(s["W_AB"]), "dE": g(de), "Won": g(s["W_on_second_path"]), "Wp": g(-s["W_on_second_path"]),
            "Qp": g(de - s["W_on_second_path"])}


def polish() -> dict:
    """The book's example: polishing a brass fitting. Work done on it W = -F v t, Q = 0, so Delta E = F v t;
    Delta T = Delta E / (m c)."""
    p = data(3)["polish"]
    t = p["t_min"] * 60
    w = p["F"] * p["v"] * t
    return {"m": sf(p["m"], 2), "tm": sf(p["t_min"], 2), "v": sf(p["v"], 2), "F": g(p["F"]), "c": g(p["c"]),
            "t": g(t), "W": sci(-w, 2), "dE": sci(w, 2), "dT": g(round(w / (p["m"] * p["c"])))}


def two_paths() -> dict:
    """The book's example: Q_ABC given; W_ABC = p1 (V2 - V1); Delta E = Q - W; W_ADC = p2 (V2 - V1); Q_ADC."""
    q = data(3)["paths"]
    dv = q["V2"] - q["V1"]
    w1, w2 = q["p1"] * dv, q["p2"] * dv
    de = q["Q_ABC"] - w1
    return {"Q": g(q["Q_ABC"]), "p1": sci(q["p1"], 3), "p2": sci(q["p2"], 3), "dV": sci(dv, 3),
            "V1": sci(q["V1"], 3), "V2": sci(q["V2"], 3), "W1": sf(round(w1, 6), 4), "dE": sf(round(de, 6), 3),
            "W2": sf(round(w2, 6), 4), "Q2": sf(round(de + w2, 6), 3), "bW": g(q["book_W_ABC"]), "bQ": g(q["book_Q"])}


def isothermal() -> dict:
    """The book's example: isothermal expansion to three times the volume; Delta E = 0 so Q = W = nRT ln 3
    (the book uses R = 8.314 here)."""
    i, r = data(3)["isothermal"], data(3)["const"]["R_iso"]
    w = i["n"] * r * i["T"] * math.log(i["ratio"])
    return {"n": sf(i["n"], 3), "T": g(i["T"]), "R": g(r), "k": g(i["ratio"]), "ln": sf(math.log(i["ratio"]), 3),
            "W": sci(w, 3)}


def vaporize() -> dict:
    """The book's example: boiling 1.00 g of water at 1 atm. W = p dV, Q = m L_v, Delta E = Q - W."""
    v, p = data(3)["vaporize"], data(3)["const"]["atm"]
    w, q = p * v["dV"], v["m_g"] * v["Lv_Jg"]
    return {"m": sf(v["m_g"], 3), "dV": sci(v["dV"], 3), "p": sci(p, 3), "Lv": sci(v["Lv_Jg"] * 1000, 3),
            "mkg": sci(v["m_g"] / 1000, 3),
            "W": g(round(w)), "Q": sci(q, 3), "dE": sci(q - w, 3)}


def ammonia() -> dict:
    """The book's in-text exercise: vaporizing 1.00 g of ammonia at 1 atm; Delta E = m L_v - p (V2 - V1)."""
    a, p = data(3)["ammonia"], data(3)["const"]["atm"]
    dv = (a["V2_cm3"] - a["V1_cm3"]) * 1e-6
    m = a["m_g"] / 1000
    w, q = p * dv, m * a["Lv"]
    return {"m": sf(a["m_g"], 3), "TC": sf(a["T_C"], 3), "V1": g(a["V1_cm3"]), "V2": g(a["V2_cm3"]),
            "Lv": sci(a["Lv"], 3), "mkg": sci(m, 3), "dV": sci(dv, 3), "p": sci(p, 3), "W": g(round(w)),
            "Q": g(round(q)), "dE": sci(q - w, 3)}


def spec() -> dict:
    st, po, tp, iso, va, am = states(), polish(), two_paths(), isothermal(), vaporize(), ammonia()
    pa = path_graph()
    slides = [
        slide("s01", "intro", TITLE, 2, ("energy is never lost: heat in either raises the internal energy or comes out "
              "as work.", "where does the energy from a stove go into a pot of water? (It warms the water.)",
              "energy in = energy stored + energy out."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the first law is energy conservation with heat included.", "which of Q, W, ΔE_int depends only on the "
               "state? (ΔE_int.)", "ΔE = Q − W."),
              [T("State the first law of thermodynamics."),
               T("Use the sign rules for heat and work."),
               T("Solve problems with the first law.")]),

        slide("k01", "concepts", "The first law", 3,
              ("heat added goes into internal energy, or out as work done by the system.", "if Q = 0 and the gas "
               "does work, what happens to E_int? (It drops.)", "ΔE = Q − W."),
              [EQ("\\Delta E_{\\mathrm{int}} = Q - W"),
               T("$Q$: heat into the system; $W$: work done by the system.", "c_first"),
               T("$\\Delta E_{\\mathrm{int}}$ depends only on the start and end states.", "c_first")],
              diagram="d_system"),
        slide("k02", "concepts", "Sign rules", 3,
              ("the signs follow the system: energy coming in is positive for Q; energy going out as work is positive "
               "for W.", "a gas is compressed: sign of W? (Negative.)", "Q in +, W out +."),
              [T("$Q > 0$: heat into the system; $Q < 0$: heat out.", "c_signs"),
               T("$W > 0$: the system does work (expands).", "c_signs"),
               T("$W < 0$: work is done on the system (compressed).", "c_signs"),
               T("Round trip to the same state: $\\Delta E_{\\mathrm{int}} = 0$.", "c_signs")]),

        slide("e1a", "example", "Example 1: changes of state", 2,
              ("the book's example.", "is the second-path heat in or out? (Guess.)", "ΔE = Q − W each time."),
              [T(f"A gas goes from A to B: {st['Q']} J of heat in, {st['W']} J of work done by it."),
               T("Find $\\Delta E_{\\mathrm{int}}$ from A to B, and from B back to A."),
               T(f"On another path from A to B, {st['Won']} J of work is done on the gas. Find $Q'$.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("E_int depends only on the state, so every path from A to B has the same ΔE.", "what does Q′ < 0 mean? "
               "(Heat leaves the gas.)", "same states, same ΔE."),
              [EQ(f"\\Delta E_{{\\mathrm{{int}},AB}} = Q - W = {st['Q']} - {st['W']} = {st['dE']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"\\Delta E_{{\\mathrm{{int}},BA}} = -{st['dE']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"Q' = \\Delta E_{{\\mathrm{{int}},AB}} + W' = {st['dE']} + ({st['Wp']}) = {st['Qp']}\\;\\mathrm{{J}}",
                  answer=True)]),
        slide("e2a", "example", "Example 2: polishing a fitting", 2,
              ("the book's example: friction does work on the metal; no heat is added.", "does it get warm? (Yes.)",
               "W on the fitting raises E_int."),
              [T(f"A {po['m']} kg brass fitting is polished for {po['tm']} min."),
               T(f"The cloth moves at {po['v']} m/s against a friction force of {po['F']} N."),
               T(f"Brass: $c$ = {po['c']} J/(kg·°C). Find $\\Delta E_{{\\mathrm{{int}}}}$ and the rise in temperature."),
               T("Assume no heat flows in or out ($Q = 0$).")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("work is done on the fitting, so W is negative; Q = 0.", "where did the energy come from? (Your arm.)",
               "W = −Fvt."),
              [EQ(f"W = -Fvt = -({po['F']})({po['v']})({po['t']}) = {po['W']}\\;\\mathrm{{J}}"),
               EQ(f"\\Delta E_{{\\mathrm{{int}}}} = Q - W = 0 - ({po['W']}) = {po['dE']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"\\Delta T = \\frac{{\\Delta E_{{\\mathrm{{int}}}}}}{{mc}} = \\frac{{{po['dE']}}}{{({po['m']})({po['c']})}}"
                  f" \\approx {po['dT']}\\;^\\circ\\mathrm{{C}}", answer=True)]),
        slide("e3a", "example", "Example 3: two paths", 2,
              (f"the book's example. Its text prints W = {tp['bW']} J and Q = {tp['bQ']} J; the numbers give "
               f"{tp['W1']} J and {tp['Q2']} J.", "which path needs more heat? (ABC.)", "work = area under the path."),
              [T(f"Along ABC, {tp['Q']} J of heat goes into a gas."),
               T(f"$p_1 = {tp['p1']}$\u00a0Pa"),
               T(f"$p_2 = {tp['p2']}$\u00a0Pa"),
               T(f"$V_1 = {tp['V1']}$\u00a0m³"),
               T(f"$V_2 = {tp['V2']}$\u00a0m³"),
               T("Find $\\Delta E_{\\mathrm{int}}$ from A to C, and the heat along ADC.")], diagram="d_paths"),
        slide("e3b", "example", "Example 3: solution", 3,
              ("only the horizontal parts do work; the vertical parts have no volume change.", "is ΔE the same on "
               "ADC? (Yes: same end states.)", "W, then ΔE, then Q."),
              [EQ(f"W_{{ABC}} = p_1(V_2 - V_1) = ({tp['p1']})({tp['dV']}) = {tp['W1']}\\;\\mathrm{{J}}"),
               EQ(f"\\Delta E_{{\\mathrm{{int}}}} = {tp['Q']} - {tp['W1']} = {tp['dE']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"W_{{ADC}} = p_2(V_2 - V_1) = ({tp['p2']})({tp['dV']}) = {tp['W2']}\\;\\mathrm{{J}}"),
               EQ(f"Q_{{ADC}} = {tp['dE']} + {tp['W2']} = {tp['Q2']}\\;\\mathrm{{J}}", answer=True),
               T(f"The book prints {tp['bW']} J and {tp['bQ']} J; the values give {tp['W1']} J and {tp['Q2']} J.")]),
        slide("e4a", "example", "Example 4: isothermal expansion", 2,
              ("the book's example: an ideal gas at constant T has constant E_int.", "Q bigger, smaller or equal to W? "
               "(Equal.)", "ΔE = 0."),
              [T(f"{iso['n']} mol of an ideal gas at {iso['T']} K expands slowly to {iso['k']} times its volume."),
               T("The temperature stays constant. How much heat goes in?")]),
        slide("e4b", "example", "Example 4: solution", 2,
              ("the book takes R = 8.314 here.", "and if it were compressed? (Heat flows out.)", "Q = W."),
              [EQ("\\Delta E_{\\mathrm{int}} = 0 \\;\\Rightarrow\\; Q = W = nRT\\,\\ln 3"),
               EQ(f"Q = ({iso['n']})({iso['R']})({iso['T']})({iso['ln']}) = {iso['W']}\\;\\mathrm{{J}}", answer=True)]),
        slide("e5a", "example", "Example 5: boiling water", 2,
              ("the book's example: most of the heat goes into pulling molecules apart, a little into pushing the air "
               "back.", "most of Q into W or E_int? (E_int.)", "Q = mL_v, W = pΔV."),
              [T(f"{va['m']} g of water at 100 °C and 1 atm boils into steam."),
               T(f"Its volume grows by ${va['dV']}$ m³; $L_v = {va['Lv']}$ J/kg."),
               T("Find the work done and $\\Delta E_{\\mathrm{int}}$.")]),
        slide("e5b", "example", "Example 5: solution", 3,
              ("steam takes far more room than water, so the gas pushes the atmosphere back.", "why is ΔE_int not zero "
               "at constant T? (Water is not an ideal gas; bonds break.)", "ΔE = mL_v − pΔV."),
              [EQ(f"W = p\\,\\Delta V = ({va['p']})({va['dV']}) = {va['W']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"Q = mL_v = ({va['mkg']})({va['Lv']}) = {va['Q']}\\;\\mathrm{{J}}"),
               EQ(f"\\Delta E_{{\\mathrm{{int}}}} = {va['Q']} - {va['W']} = {va['dE']}\\;\\mathrm{{J}}", answer=True)]),

        slide("y01", "example", "Your turn: boiling ammonia", 2,
              ("from the book's in-text exercise.", "cm³ to m³? (× 10⁻⁶.)", "same steps as boiling water."),
              [T(f"{am['m']} g of ammonia boils at {am['TC']} °C and 1 atm."),
               T(f"Its volume goes from {am['V1']} cm³ to {am['V2']} cm³; $L_v = {am['Lv']}$ J/kg."),
               T("Find $\\Delta E_{\\mathrm{int}}$.")]),
        slide("y02", "example", "Your turn: answer", 3,
              ("convert grams to kilograms for L_v in J/kg.", "W or ΔE bigger? (ΔE.)", "Q − W."),
              [EQ(f"Q = mL_v = ({am['mkg']})({am['Lv']}) = {am['Q']}\\;\\mathrm{{J}}"),
               EQ(f"W = p\\,\\Delta V = ({am['p']})({am['dV']}) = {am['W']}\\;\\mathrm{{J}}"),
               EQ(f"\\Delta E_{{\\mathrm{{int}}}} = {am['Q']} - {am['W']} = {am['dE']}\\;\\mathrm{{J}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the special processes, isobaric, isochoric, isothermal and adiabatic.", "what is ΔE_int for a "
               "full cycle? (Zero.)", "ΔE = Q − W."),
              [T("$\\Delta E_{\\mathrm{int}} = Q - W$: heat in, work out."),
               T("$\\Delta E_{\\mathrm{int}}$ depends only on the states; $Q$ and $W$ depend on the path."),
               T("Ideal gas at constant $T$: $\\Delta E_{\\mathrm{int}} = 0$, so $Q = W$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples and the exercise are "
               "the book's.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["State the first law of thermodynamics and explain how it is applied.",
                   "Explain how heat transfer, work done, and internal energy change are related in any thermodynamic "
                   "process."],
                  slides,
                  [claim("c_first", "First law: Delta E_int = Q - W, with Q the heat into the system and W the work "
                                    "done by it; Delta E_int depends only on the end states."),
                   claim("c_signs", "Q is positive into the system; W is positive when the system does work and "
                                    "negative when work is done on it; a closed cycle has Delta E_int = 0.")],
                  [drawing("d_system", "system_box", "A system: heat Q in, work W out."),
                   drawing("d_paths", "graph", "Two paths from A to C: ABC (red) and ADC (blue).",
                           curves=pa["curves"], points=pa["points"], dashed=pa["dashed"], arrows=pa["arrows"], xlabel="$V$",
                           ylabel="$p$", xticks=pa["xt"], yticks=pa["yt"])])
