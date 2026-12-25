"""4.3 Heat Engines (University Physics Vol. 2, 4.3). Our own words and drawings; the lawn-mower example is the
book's, the exercise is ours, with values in assets/up2/data/ch04.json, and every number on a slide is computed
below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "04.03"
TITLE = "Heat Engines"


def mower() -> dict:
    """The book's example: W = P t; Q_c = W (1/e - 1)."""
    m = data(4)["mower"]
    w = m["P_kW"] * 1000 * m["t_s"]
    return {"e": sf(m["e"], 2), "pc": g(100 * m["e"]), "P": sci(m["P_kW"] * 1000, 3), "t": g(m["t_s"]),
            "W": sci(w, 3), "Wk": g(w / 1000), "inv": g(1 / m["e"]), "Qh": sci(w / m["e"], 3), "Qc": sci(w * (1 / m["e"] - 1), 3),
            "Qck": g(w * (1 / m["e"] - 1) / 1000)}


def own() -> dict:
    """Our exercise: an engine takes in Q_h and gives out Q_c per cycle; W = Q_h - Q_c, e = W / Q_h."""
    o = data(4)["own"]
    w = o["engine_Qh"] - o["engine_Qc"]
    return {"Qh": g(o["engine_Qh"]), "Qc": g(o["engine_Qc"]), "W": g(w), "e": sf(w / o["engine_Qh"], 3),
            "pc": g(round(100 * w / o["engine_Qh"]))}


def spec() -> dict:
    mo, ow = mower(), own()
    slides = [
        slide("s01", "intro", TITLE, 2, ("car engines, power stations and steam trains all turn heat into work, and "
              "all of them throw some heat away.", "why does a car need a radiator? (To dump the heat it cannot "
              "use.)", "heat in, work out, heat out."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("an engine works in a cycle between a hot and a cold place.", "can an engine turn all its heat into "
               "work? (No: next sections explain why.)", "W = Q_h − Q_c."),
              [T("Describe the parts of a heat engine."),
               T("Define the efficiency of an engine."),
               T("Calculate the efficiency from the heat flows.")]),

        slide("k01", "concepts", "Parts of a heat engine", 3,
              ("the working substance (a gas) takes heat from the hot reservoir, does work, and gives heat to the cold "
               "reservoir, then repeats.", "in a car, what is the hot reservoir? (The burning fuel.)",
               "hot → engine → cold, with W out."),
              [T("Hot reservoir at $T_h$: gives heat $Q_h$ to the engine.", "c_parts"),
               T("Cold reservoir at $T_c$: takes heat $Q_c$ from it.", "c_parts"),
               T("The engine works in a cycle and does work $W$.", "c_parts")], diagram="d_engine"),
        slide("k02", "concepts", "Energy in one cycle", 3,
              ("after one cycle the gas is back where it started, so its internal energy has not changed.",
               "same Q_h but bigger Q_c: more or less work? (Less.)", "W = Q_h − Q_c."),
              [EQ("\\Delta E_{\\mathrm{int}} = 0 \\;\\Rightarrow\\; W = Q_h - Q_c"),
               T("Here $Q_h$, $Q_c$ and $W$ are all sizes (positive numbers).", "c_cycle")]),
        slide("k03", "concepts", "Efficiency", 3,
              ("efficiency is what you get (work) divided by what you pay for (heat in).", "can e be 1? (Not for a "
               "real engine: Q_c is never zero.)", "e = W/Q_h."),
              [EQ("e = \\frac{W}{Q_h} = 1 - \\frac{Q_c}{Q_h}"),
               T(f"$e$ is between 0 and 1; the lawn mower below has $e$ = {mo['e']}.", "c_eff")]),

        slide("e1a", "example", "Example 1: a lawn mower", 2,
              ("the book's example.", "more heat to the air, or more work? (More heat.)", "W = Pt, then Q_c."),
              [T(f"A lawn mower engine has efficiency {mo['pc']} % and average power ${mo['P']}$ W."),
               T(f"In {mo['t']} s, how much work does it do, and how much heat does it give to the air?")],
              diagram="d_engine"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("Q_h = W/e, then Q_c = Q_h − W, which is W(1/e − 1).", "where does all that heat go? (Into the air "
               "around the mower.)", f"e = {mo['e']}: Q_c is {g(1 / data(4)['mower']['e'] - 1)} times W."),
              [EQ(f"W = Pt = ({mo['P']})({mo['t']}) = {mo['W']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"Q_h = \\frac{{W}}{{e}} = \\frac{{{mo['W']}}}{{{mo['e']}}} = {mo['Qh']}\\;\\mathrm{{J}}"),
               EQ("Q_c = Q_h - W = W\\left(\\frac{1}{e} - 1\\right)"),
               EQ(f"Q_c = ({mo['W']})({mo['inv']} - 1) = {mo['Qc']}\\;\\mathrm{{J}}", answer=True)]),

        slide("y01", "example", "Your turn: engine efficiency", 2,
              ("our own exercise.", "more or less than one half? (Guess.)", "W first, then e."),
              [T(f"In each cycle an engine takes {ow['Qh']} J from the hot reservoir and gives {ow['Qc']} J to the cold "
                 "one."),
               T("Find the work per cycle and the efficiency.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("W is what is left of Q_h.", "what would raise e? (Smaller Q_c.)", "W = Q_h − Q_c."),
              [EQ(f"W = Q_h - Q_c = {ow['Qh']} - {ow['Qc']} = {ow['W']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"e = \\frac{{W}}{{Q_h}} = \\frac{{{ow['W']}}}{{{ow['Qh']}}} = {ow['e']}", answer=True),
               T(f"That is {ow['pc']} %.")]),

        slide("z01", "close", "Summary", 2,
              ("next: engines run backward, refrigerators and heat pumps.", "what is e if Q_c = 0? (1: impossible.)",
               "e = W/Q_h."),
              [T("A heat engine takes $Q_h$ from a hot reservoir, does $W$, and gives $Q_c$ to a cold one."),
               T("One cycle: $W = Q_h - Q_c$."),
               T("Efficiency $e = W/Q_h = 1 - Q_c/Q_h$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); example 1 is the book's; the "
               "exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the function and components of a heat engine.",
                   "Explain the efficiency of an engine.",
                   "Calculate the efficiency of an engine for a given cycle of an ideal gas."],
                  slides,
                  [claim("c_parts", "A heat engine takes heat Q_h from a hot reservoir, does work W, and discards heat "
                                    "Q_c to a cold reservoir, operating in a cycle."),
                   claim("c_cycle", "Over one cycle Delta E_int = 0, so W = Q_h - Q_c, with all three taken as "
                                    "magnitudes."),
                   claim("c_eff", "Efficiency e = W/Q_h = 1 - Q_c/Q_h.")],
                  [drawing("d_engine", "reservoirs", "A heat engine between a hot and a cold reservoir.")])
