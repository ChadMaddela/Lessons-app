"""3.7 Adiabatic Processes for an Ideal Gas (University Physics Vol. 2, 3.7). Our own words and drawings; the engine
example is the book's, the exercise is ours, with values in assets/up2/data/ch03.json, and every number on a slide
is computed below. The book gives 600 K as 328 C; 600 - 273 = 327 C, which we show."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "03.07"
TITLE = "Adiabatic Processes for an Ideal Gas"


def steeper() -> dict:
    """An isotherm pV = 1 and an adiabat pV^gamma = 1 through the same state A = (1, 1), arbitrary units."""
    gam = data(3)["own"]["adia_gamma"]
    vs = [0.5 + 0.05 * i for i in range(41)]
    return {"curves": [["", vs, [round(1 / v, 4) for v in vs], "blue"],
                       ["", vs, [round(v ** -gam, 4) for v in vs], "red"]],
            "texts": [[2.5, 0.48, "isothermal", "blue", "left"], [2.5, 0.2, "adiabatic", "red", "left"]],
            "points": [[1, 1, "A", "ink", "left"]]}


def engine() -> dict:
    """The book's example: adiabatic compression in an engine cylinder; p2 = p1 (V1/V2)^gamma,
    T2 = T1 (V1/V2)^(gamma - 1), W = (p1 V1 - p2 V2) / (gamma - 1)."""
    e, k = data(3)["engine"], data(3)["const"]["K_add"]
    t1 = e["T_C"] + k
    ratio = e["V1_cm3"] / e["V2_cm3"]
    gam = e["gamma"]
    p2 = e["p1"] * ratio ** gam
    t2 = t1 * ratio ** (gam - 1)
    v1, v2 = e["V1_cm3"] * 1e-6, e["V2_cm3"] * 1e-6
    w = (e["p1"] * v1 - p2 * v2) / (gam - 1)
    return {"TC": g(e["T_C"]), "T1": g(t1), "p1": sci(e["p1"], 3), "V1": g(e["V1_cm3"]), "V2": g(e["V2_cm3"]),
            "gam": sf(gam, 3), "gm1": sf(gam - 1, 2), "r": g(ratio), "rg": sf(ratio ** gam, 3),
            "rg1": sf(ratio ** (gam - 1), 3), "p2": sci(p2, 3), "T2": g(round(t2)), "T2C": g(round(t2) - k),
            "v1": sci(v1, 2), "v2": sci(v2, 2), "W": g(round(w)), "bTC": g(e["book_T2_C"])}


def doubling() -> dict:
    """Our exercise: an ideal diatomic gas expands adiabatically to twice its volume; T2 = T1 (1/2)^(gamma - 1)."""
    o = data(3)["own"]
    gam = o["adia_gamma"]
    f = (1 / o["adia_ratio"]) ** (gam - 1)
    return {"T1": g(o["adia_T1"]), "k": g(o["adia_ratio"]), "gam": sf(gam, 3), "gm1": sf(gam - 1, 2),
            "f": sf(f, 3), "T2": g(round(o["adia_T1"] * f))}


def spec() -> dict:
    st, en, db = steeper(), engine(), doubling()
    slides = [
        slide("s01", "intro", TITLE, 2, ("pump a bicycle tyre fast and the pump gets hot; spray an aerosol and the can "
              "gets cold. Both are too quick for heat to flow.", "why does fast matter? (No time for heat to leave.)",
              "fast, insulated = adiabatic."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("adiabatic means Q = 0.", "if Q = 0 and the gas is compressed, what happens to T? (It rises.)",
               "pV^γ = constant."),
              [T("Describe an adiabatic process."),
               T("Use $pV^\\gamma$ = constant and $TV^{\\gamma - 1}$ = constant."),
               T("Find the work in an adiabatic process.")]),

        slide("k01", "concepts", "No heat in or out", 3,
              ("with Q = 0 the first law says ΔE = −W: work done on the gas heats it; work done by the gas cools it.",
               "a gas expands adiabatically: hotter or colder? (Colder.)", "ΔE = −W."),
              [T("Adiabatic: $Q = 0$, because the process is fast or insulated.", "c_adia"),
               EQ("\\Delta E_{\\mathrm{int}} = -W"),
               T("Compressed: $T$ rises. Expanded: $T$ falls.", "c_adia")]),
        slide("k02", "concepts", "The adiabatic laws", 3,
              ("combining ΔE = nC_VΔT, dW = p dV and pV = nRT gives these (the derivation is in the book).",
               "which form would you use with V and T given? (TV^(γ−1).)", "pV^γ and TV^(γ−1) stay fixed."),
              [EQ("pV^{\\gamma} = \\text{constant}"),
               EQ("TV^{\\gamma - 1} = \\text{constant}"),
               T("Quasi-static adiabatic process of an ideal gas; $\\gamma = C_p/C_V$.", "c_laws")]),
        slide("k03", "concepts", "Steeper than an isotherm", 3,
              ("on expansion the gas also cools, so its pressure falls faster than at constant T.", "which curve "
               "drops faster? (The adiabat.)", "γ > 1 → steeper."),
              [T("Isothermal: $pV$ = constant.", "c_steep"),
               T("Adiabatic: $pV^\\gamma$ = constant.", "c_steep"),
               T("$\\gamma > 1$, so through the same point the adiabat is steeper.", "c_steep")], diagram="d_steep"),
        slide("k04", "concepts", "Work in an adiabatic process", 2,
              ("W = −ΔE = −nC_VΔT; written with p and V it is this.", "compression: sign of W? (Negative.)",
               "W = (p₁V₁ − p₂V₂)/(γ − 1)."),
              [EQ("W = \\frac{p_1V_1 - p_2V_2}{\\gamma - 1}"),
               EQ("W = -nC_V\\,\\Delta T")]),
        slide("k05", "concepts", "Free expansion", 2,
              ("a gas rushes into an empty space: no heat, no work, so E_int and T of an ideal gas do not change. It is "
               "not quasi-static.", "can it be drawn on a pV diagram? (No: no equilibrium states.)", "Q = W = 0."),
              [T("A gas expands into a vacuum: nothing to push, so $W = 0$; insulated, so $Q = 0$.", "c_free"),
               T("$\\Delta E_{\\mathrm{int}} = 0$: an ideal gas keeps its temperature.", "c_free"),
               T("It is adiabatic but not quasi-static.", "c_free")]),

        slide("e1a", "example", "Example 1: an engine cylinder", 2,
              ("the book's example: compression is fast, so treat it as adiabatic.", "hundreds of degrees? (Guess.)",
               "pV^γ, TV^(γ−1), then W."),
              [T(f"Air at {en['TC']} °C and ${en['p1']}$ Pa is compressed from {en['V1']} cm³ to {en['V2']} cm³."),
               T(f"The process is adiabatic, with $\\gamma$ = {en['gam']}."),
               T("Find the final pressure and temperature, and the work done by the gas.")]),
        slide("e1b", "example", "Example 1: pressure and temperature", 3,
              (f"kelvins in TV^(γ−1). The book writes {en['T2']} K as {en['bTC']} °C; {en['T2']} − 273 = {en['T2C']} °C.",
               "why so hot? (All the work stays in the gas.)", "V₁/V₂ = " + en["r"] + "."),
              [EQ(f"T_1 = {en['TC']} + 273 = {en['T1']}\\;\\mathrm{{K}},\\qquad \\frac{{V_1}}{{V_2}} = "
                  f"\\frac{{{en['V1']}}}{{{en['V2']}}} = {en['r']}"),
               EQ(f"p_2 = p_1\\left(\\frac{{V_1}}{{V_2}}\\right)^{{\\gamma}} = ({en['p1']})({en['r']})^{{{en['gam']}}}"
                  f" = {en['p2']}\\;\\mathrm{{Pa}}", answer=True),
               EQ(f"T_2 = T_1\\left(\\frac{{V_1}}{{V_2}}\\right)^{{\\gamma - 1}} = ({en['T1']})({en['r']})^{{{en['gm1']}}}"
                  f" = {en['T2']}\\;\\mathrm{{K}}", answer=True),
               T(f"That is {en['T2C']} °C (the book prints {en['bTC']} °C).")]),
        slide("e1c", "example", "Example 1: work", 2,
              ("W is negative: the piston does work on the gas.", "where does that work go? (Into E_int: the gas "
               "heats up.)", "cm³ to m³ first."),
              [EQ(f"W = \\frac{{p_1V_1 - p_2V_2}}{{\\gamma - 1}} = \\frac{{({en['p1']})({en['v1']}) - "
                  f"({en['p2']})({en['v2']})}}{{{en['gm1']}}}"),
               EQ(f"W = {en['W']}\\;\\mathrm{{J}}", answer=True)]),

        slide("y01", "example", "Your turn: adiabatic expansion", 2,
              ("our own exercise.", "warmer or colder at the end? (Colder.)", "TV^(γ−1) = constant."),
              [T(f"A diatomic ideal gas ($\\gamma$ = {db['gam']}) at {db['T1']} K expands adiabatically to "
                 f"{db['k']} times its volume."),
               T("Find its final temperature.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("V₁/V₂ = 1/2 here.", "what would an isothermal expansion give? (The same T.)", "T₂ = T₁(V₁/V₂)^(γ−1)."),
              [EQ(f"T_2 = T_1\\left(\\frac{{V_1}}{{V_2}}\\right)^{{\\gamma - 1}} = ({db['T1']})"
                  f"\\left(\\frac{{1}}{{{db['k']}}}\\right)^{{{db['gm1']}}}"),
               EQ(f"T_2 = ({db['T1']})({db['f']}) = {db['T2']}\\;\\mathrm{{K}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next chapter: the second law and heat engines.", "what stays constant in an adiabatic process? "
               "(pV^γ.)", "Q = 0."),
              [T("Adiabatic: $Q = 0$, so $\\Delta E_{\\mathrm{int}} = -W$."),
               T("$pV^\\gamma$ and $TV^{\\gamma - 1}$ stay constant; the adiabat is steeper than an isotherm."),
               T("$W = (p_1V_1 - p_2V_2)/(\\gamma - 1)$. Free\u00a0expansion:\u00a0$Q = W = 0$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example is the book's; the "
               "exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define adiabatic expansion of an ideal gas.",
                   "Demonstrate the qualitative difference between adiabatic and isothermal expansions."],
                  slides,
                  [claim("c_adia", "In an adiabatic process Q = 0, so Delta E_int = -W: compression heats the gas and "
                                   "expansion cools it."),
                   claim("c_laws", "For a quasi-static adiabatic process of an ideal gas, pV^gamma and "
                                   "TV^(gamma - 1) are constant, with gamma = C_p/C_V."),
                   claim("c_steep", "Through the same state an adiabat is steeper than an isotherm on a pV diagram."),
                   claim("c_free", "In a free expansion into vacuum Q = 0 and W = 0, so an ideal gas keeps its "
                                   "internal energy and temperature; the process is not quasi-static.")],
                  [drawing("d_steep", "graph", "An isotherm and an adiabat through A (not to scale).",
                           curves=st["curves"], points=st["points"], texts=st["texts"], xlabel="$V$", ylabel="$p$")])
