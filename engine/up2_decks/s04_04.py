"""4.4 Refrigerators and Heat Pumps (University Physics Vol. 2, 4.4). Our own words and drawings; the section has
no worked example, so the example and exercise are ours, with values in assets/up2/data/ch04.json, and every number
on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up2_decks.common import gnum as g

ID = "04.04"
TITLE = "Refrigerators and Heat Pumps"


def fridge() -> dict:
    """Our example: a refrigerator removes Q_c using W; K_R = Q_c / W and Q_h = Q_c + W."""
    o = data(4)["own"]
    return {"Qc": g(o["fridge_Qc"]), "W": g(o["fridge_W"]), "K": sf(o["fridge_Qc"] / o["fridge_W"], 3),
            "Qh": g(o["fridge_Qc"] + o["fridge_W"])}


def pump() -> dict:
    """Our exercise: a heat pump delivers Q_h using W; K_P = Q_h / W and Q_c = Q_h - W."""
    o = data(4)["own"]
    return {"Qh": g(o["pump_Qh"]), "W": g(o["pump_W"]), "K": sf(o["pump_Qh"] / o["pump_W"], 3),
            "Qc": g(o["pump_Qh"] - o["pump_W"])}


def spec() -> dict:
    fr, pu = fridge(), pump()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a fridge moves heat out of cold food into the warmer kitchen; the back of "
              "a fridge feels warm.", "does heat flow from cold to hot here on its own? (No: the motor does work.)",
              "an engine run backward."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("same device, two uses: keep something cold, or keep something warm.", "which one heats a house? "
               "(A heat pump.)", "K_R and K_P."),
              [T("Describe a refrigerator and a heat pump, and how they differ."),
               T("Calculate their coefficients of performance.")]),

        slide("k01", "concepts", "An engine run backward", 3,
              ("work goes in, heat is taken from the cold side and more heat is given to the hot side.", "which is "
               "bigger, Q_h or Q_c? (Q_h: it includes W.)", "Q_h = Q_c + W."),
              [T("Work $W$ goes in; heat $Q_c$ is taken from the cold reservoir.", "c_back"),
               T("Heat $Q_h$ is given to the hot reservoir:", "c_back"),
               EQ("Q_h = Q_c + W")], diagram="d_fridge"),
        slide("k02", "concepts", "Refrigerator", 3,
              ("for a fridge, what we want is Q_c, the heat taken from inside.", "is K_R bigger or smaller than 1 "
               "for a good fridge? (Bigger.)", "K_R = Q_c/W."),
              [T("Goal: remove heat $Q_c$ from the cold space.", "c_kr"),
               EQ("K_R = \\frac{Q_c}{W} = \\frac{Q_c}{Q_h - Q_c}"),
               T("$K_R$ can be larger than 1.", "c_kr")], diagram="d_fridge"),
        slide("k03", "concepts", "Heat pump", 3,
              ("for a heat pump, what we want is Q_h, the heat delivered to the warm room.", "why is K_P always "
               "more than 1? (Q_h > W.)", "K_P = Q_h/W."),
              [T("Goal: deliver heat $Q_h$ to the warm space.", "c_kp"),
               EQ("K_P = \\frac{Q_h}{W} = \\frac{Q_h}{Q_h - Q_c}"),
               EQ("K_P = K_R + 1")], diagram="d_pump"),

        slide("e1a", "example", "Example 1: a refrigerator", 2,
              ("our own example.", "will more heat go out the back than comes from inside? (Yes.)",
               "K_R, then Q_h."),
              [T(f"Each cycle, a refrigerator uses {fr['W']} J of work to remove {fr['Qc']} J from inside."),
               T("Find $K_R$ and the heat given to the kitchen.")], diagram="d_fridge"),
        slide("e1b", "example", "Example 1: solution", 2,
              ("the kitchen gets both the heat from the food and the motor's work.", "what if you leave the fridge "
               "door open? (The kitchen warms: Q_h > Q_c.)", "Q_h = Q_c + W."),
              [EQ(f"K_R = \\frac{{Q_c}}{{W}} = \\frac{{{fr['Qc']}}}{{{fr['W']}}} = {fr['K']}", answer=True),
               EQ(f"Q_h = Q_c + W = {fr['Qc']} + {fr['W']} = {fr['Qh']}\\;\\mathrm{{J}}", answer=True)]),

        slide("y01", "example", "Your turn: a heat pump", 2,
              ("our own exercise.", "where does Q_c come from? (The cold outdoors.)", "K_P = Q_h/W."),
              [T(f"Each cycle, a heat pump delivers {pu['Qh']} J to a house using {pu['W']} J of work."),
               T("Find $K_P$ and the heat taken from outside.")], diagram="d_pump"),
        slide("y02", "example", "Your turn: answer", 2,
              ("most of the heat comes from outside for free; you pay only for W.", "why is this better than an "
               "electric heater? (A heater gives only W as heat.)", "Q_c = Q_h − W."),
              [EQ(f"K_P = \\frac{{Q_h}}{{W}} = \\frac{{{pu['Qh']}}}{{{pu['W']}}} = {pu['K']}", answer=True),
               EQ(f"Q_c = Q_h - W = {pu['Qh']} - {pu['W']} = {pu['Qc']}\\;\\mathrm{{J}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the second law stated two ways, and why they say the same thing.", "which K is always more "
               "than 1? (K_P.)", "K_R = Q_c/W; K_P = Q_h/W."),
              [T("Refrigerators and heat pumps use work to move heat from cold to hot."),
               T("$Q_h = Q_c + W$."),
               T("$K_R = Q_c/W$; $K_P = Q_h/W = K_R + 1$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example and the exercise are "
               "ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe a refrigerator and a heat pump and list their differences.",
                   "Calculate the performance coefficients of simple refrigerators and heat pumps."],
                  slides,
                  [claim("c_back", "A refrigerator or heat pump is a heat engine run in reverse: work W moves heat Q_c "
                                   "from the cold reservoir and delivers Q_h = Q_c + W to the hot one."),
                   claim("c_kr", "Refrigerator coefficient of performance K_R = Q_c/W = Q_c/(Q_h - Q_c)."),
                   claim("c_kp", "Heat pump coefficient of performance K_P = Q_h/W = Q_h/(Q_h - Q_c).")],
                  [drawing("d_fridge", "reservoirs", "A refrigerator: work moves heat from cold to hot.",
                           mode="fridge", device="fridge"),
                   drawing("d_pump", "reservoirs", "A heat pump: the same device, used to heat the warm side.",
                           mode="fridge", device="heat pump", hot="house $T_h$", cold="outside $T_c$")])
