"""4.8 Entropy on a Microscopic Scale (University Physics Vol. 2, 4.8). Our own words; the ice and steel examples are
the book's, the free-expansion numbers and the exercise are ours, with values in assets/up2/data/ch04.json, and
every number on a slide is computed below. The book's ice example says the water warms 'from 9 C' (0 C) and rounds Q
to 2.10 x 10^4 J (2.09 x 10^4), giving 76.3, -71.7 and 4.6 J/K; the data give 76.2, -71.5 and 4.7 J/K."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "04.08"
TITLE = "Entropy on a Microscopic Scale"


def universe() -> dict:
    """The book's example: ice at T_A melts and warms to T_B in contact with a reservoir at T_B."""
    u = data(4)["universe"]
    melt = u["m_g"] * u["Lf"]
    mc = u["m_g"] * u["c"]
    s_ice = melt / u["TA"] + mc * math.log(u["TB"] / u["TA"])
    q = melt + mc * (u["TB"] - u["TA"])
    s_res = -q / u["TB"]
    return {"m": g(u["m_g"]), "Lf": g(u["Lf"]), "c": sf(u["c"], 3), "TA": g(u["TA"]), "TB": g(u["TB"]),
            "TAC": g(u["TA"] - data(4)["const"]["K_add"]), "TBC": g(u["TB"] - data(4)["const"]["K_add"]), "melt": sci(melt, 4), "mc": sf(mc, 4),
            "s1": sf(melt / u["TA"], 3), "s2": sf(mc * math.log(u["TB"] / u["TA"]), 3), "sice": sf(s_ice, 3),
            "Q": sci(q, 4), "sres": sf(s_res, 3), "suni": sf(round(s_ice, 6) + round(s_res, 6), 2),
            "b1": g(u["book_ice"]), "b2": g(u["book_res"]), "b3": g(u["book_uni"])}


def steel() -> dict:
    """The book's example: two equal steel blocks reach a common temperature; Delta S = m c ln(T_f/T) each."""
    s = data(4)["steel"]
    mc = s["m"] * s["c"]
    sh, sc = mc * math.log(s["Tf"] / s["Th"]), mc * math.log(s["Tf"] / s["Tc"])
    return {"m": sf(s["m"], 3), "c": g(s["c"]), "Th": g(s["Th"]), "Tc": g(s["Tc"]), "Tf": g(s["Tf"]),
            "sh": g(round(sh)), "sc": g(round(sc)), "net": g(round(sh + sc))}


def free() -> dict:
    """Our numbers for the book's free-expansion result: Delta S = n R ln(V2/V1)."""
    o, r = data(4)["own"], data(4)["const"]["R"]
    return {"n": sf(o["free_n"], 3), "k": g(o["free_ratio"]), "R": sf(r, 3), "ln": sf(math.log(o["free_ratio"]), 3),
            "dS": sf(o["free_n"] * r * math.log(o["free_ratio"]), 3)}


def transfer() -> dict:
    """Our exercise: heat Q flows from a reservoir at T_h to one at T_c; Delta S = -Q/T_h + Q/T_c."""
    o = data(4)["own"]
    q, th, tc = o["rev_Q"], o["rev_Th"], o["rev_Tc"]
    return {"Q": sci(q, 3), "Th": g(th), "Tc": g(tc), "sh": sf(-q / th, 3), "sc": sf(q / tc, 3),
            "net": sf(q / tc - q / th, 3)}


def spec() -> dict:
    un, st, fr, tr = universe(), steel(), free(), transfer()
    slides = [
        slide("s01", "intro", TITLE, 2, ("shuffle a sorted deck of cards and it gets mixed up; shuffle a mixed deck "
              "and it almost never comes out sorted.", "why? (Far more mixed orders than sorted ones.)",
              "disorder is more likely."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("entropy is a measure of disorder: the number of ways molecules can be arranged.", "which has more "
               "entropy, ice or water? (Water.)", "ΔS of the universe > 0."),
              [T("Explain entropy as disorder at the molecular scale."),
               T("Find the entropy change of a system and of the universe."),
               T("State the third law of thermodynamics.")]),

        slide("k01", "concepts", "Entropy as disorder", 3,
              ("a gas spread through a room has far more possible arrangements than a gas packed into a corner.",
               "melting ice: more order or less? (Less.)", "more ways = more entropy."),
              [T("Entropy measures disorder: how many ways the molecules can be arranged.", "c_disorder"),
               T("In any irreversible process the universe becomes more disordered.", "c_disorder")]),
        slide("k02", "concepts", "Free expansion", 3,
              ("Q = 0, but ΔS is not Q/T: the expansion is irreversible. Use a reversible isothermal path between the "
               "same states.", "why does the gas never go back? (Too unlikely.)", "ΔS = nR ln(V₂/V₁)."),
              [T("A gas expands into a vacuum: $Q = W = 0$, same $T$.", "c_free"),
               T("Use a reversible isothermal path with the same ends:", "c_free"),
               EQ("\\Delta S = nR\\ln\\frac{V_2}{V_1} > 0")]),
        slide("k03", "concepts", "Third law", 2,
              ("the entropy of a perfect crystal goes to zero at absolute zero; each cooling step gets harder.",
               "can a fridge reach 0 K? (No.)", "0 K is out of reach."),
              [T("Absolute zero cannot be reached in a finite number of steps.", "c_third"),
               T("As $T \\to 0$, entropy changes go to zero.", "c_third")]),

        slide("e1a", "example", "Example 1: ice in a warm room", 2,
              ("the book's example. The ice melts, then the water warms to the room's temperature.", "whose entropy "
               "changes more in size, the ice or the room? (The ice.)", "two steps for the ice."),
              [T(f"{un['m']} g of ice at {un['TAC']} °C sits in a large room (a reservoir) at {un['TBC']} °C."),
               T(f"$L_f$ = {un['Lf']} J/g, $c$ = {un['c']} J/(g·K)."),
               T("Find the entropy change of the ice and of the universe.")]),
        slide("e1b", "example", "Example 1: the ice", 3,
              ("melting at T_A, then warming from T_A to T_B.", "why is the log term smaller? (Smaller heat.)",
               "mL_f/T + mc ln."),
              [EQ("\\Delta S_{\\mathrm{ice}} = \\frac{mL_f}{T_A} + mc\\ln\\frac{T_B}{T_A}"),
               EQ(f"= \\frac{{{un['melt']}}}{{{un['TA']}}} + ({un['mc']})\\ln\\frac{{{un['TB']}}}{{{un['TA']}}} "
                  f"= {un['s1']} + {un['s2']}"),
               EQ(f"\\Delta S_{{\\mathrm{{ice}}}} = {un['sice']}\\;\\mathrm{{J/K}}", answer=True)]),
        slide("e1c", "example", "Example 1: the universe", 3,
              (f"the book rounds Q and gets {un['b1']}, {un['b2']} and {un['b3']} J/K.", "is the total positive? "
               "(Yes: irreversible.)", "the room loses less than the ice gains."),
              [EQ(f"Q = mL_f + mc(T_B - T_A) = {un['Q']}\\;\\mathrm{{J}}"),
               EQ(f"\\Delta S_{{\\mathrm{{room}}}} = -\\frac{{Q}}{{T_B}} = {un['sres']}\\;\\mathrm{{J/K}}"),
               EQ(f"\\Delta S_{{\\mathrm{{universe}}}} = {un['sice']} + ({un['sres']}) = {un['suni']}\\;\\mathrm{{J/K}}",
                  answer=True),
               T(f"The book rounds $Q$ first and gets {un['b1']}, {un['b2']} and {un['b3']} J/K.")]),
        slide("e2a", "example", "Example 2: two steel blocks", 2,
              ("the book's example.", "which block's entropy goes down? (The hot one.)", "mc ln(T_f/T) for each."),
              [T(f"Two {st['m']} kg steel blocks ($c$ = {st['c']} J/(kg·K)), at {st['Th']} K and {st['Tc']} K,"),
               T(f"touch and reach {st['Tf']} K. Find the net entropy change.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the cold block gains more entropy than the hot one loses.", f"could the blocks go back to {st['Th']} K and "
               f"{st['Tc']} K by themselves? (No.)", "net > 0."),
              [EQ(f"\\Delta S_h = ({st['m']})({st['c']})\\ln\\frac{{{st['Tf']}}}{{{st['Th']}}} = {st['sh']}"
                  "\\;\\mathrm{J/K}"),
               EQ(f"\\Delta S_c = ({st['m']})({st['c']})\\ln\\frac{{{st['Tf']}}}{{{st['Tc']}}} = {st['sc']}"
                  "\\;\\mathrm{J/K}"),
               EQ(f"\\Delta S = {st['sh']} + {st['sc']} = {st['net']}\\;\\mathrm{{J/K}}", answer=True)]),
        slide("e3a", "example", "Example 3: free expansion", 1,
              ("our numbers for the book's result.", "positive or negative? (Positive.)", "nR ln(V₂/V₁)."),
              [T(f"{fr['n']} mol of an ideal gas expands freely to {fr['k']} times its volume."),
               T("Find its entropy change.")]),
        slide("e3b", "example", "Example 3: solution", 1,
              ("same as a slow isothermal expansion between the same states.", "does it depend on the temperature? "
               "(No.)", "nR ln 2."),
              [EQ(f"\\Delta S = nR\\ln{fr['k']} = ({fr['n']})({fr['R']})({fr['ln']}) = {fr['dS']}\\;\\mathrm{{J/K}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: heat between reservoirs", 2,
              ("our own exercise.", "which reservoir's entropy goes up? (The cold one.)", "−Q/T_h + Q/T_c."),
              [T(f"${tr['Q']}$ J of heat flows from a reservoir at {tr['Th']} K to one at {tr['Tc']} K."),
               T("Find the entropy change of each reservoir and of the universe.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the cold reservoir gains more entropy because its T is lower.", "what if T_h = T_c? (Zero: "
               "reversible.)", "ΔS_universe > 0."),
              [EQ(f"\\Delta S_h = -\\frac{{{tr['Q']}}}{{{tr['Th']}}} = {tr['sh']}\\;\\mathrm{{J/K}}"),
               EQ(f"\\Delta S_c = \\frac{{{tr['Q']}}}{{{tr['Tc']}}} = {tr['sc']}\\;\\mathrm{{J/K}}"),
               EQ(f"\\Delta S_{{\\mathrm{{universe}}}} = {tr['net']}\\;\\mathrm{{J/K}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("end of chapter 4.", "what does entropy measure? (Disorder.)", "irreversible: ΔS_universe > 0."),
              [T("Entropy measures molecular disorder; irreversible processes increase it."),
               T("Free expansion: $\\Delta S = nR\\ln(V_2/V_1)$."),
               T("Third law: absolute zero cannot be reached in finitely many steps.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 and 2 are the book's; example 3's "
               "numbers and the exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Interpret the meaning of entropy at a microscopic scale.",
                   "Calculate a change in entropy for an irreversible process of a system and contrast with the "
                   "change in entropy of the universe.",
                   "Explain the third law of thermodynamics."],
                  slides,
                  [claim("c_disorder", "Entropy is a measure of disorder; in any irreversible process the universe "
                                       "becomes more disordered."),
                   claim("c_free", "For the free expansion of an ideal gas Delta S = nR ln(V2/V1), found along a "
                                   "reversible isothermal path between the same states."),
                   claim("c_third", "Third law: absolute zero cannot be reached through any finite number of cooling "
                                    "steps; entropy changes go to zero as T goes to zero.")],
                  [])
