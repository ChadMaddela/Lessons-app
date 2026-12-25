"""1.5 Heat Transfer, Specific Heat, and Calorimetry (University Physics Vol. 2, 1.5). Our own words and drawings.
Book values come from assets/up2/data/ch01.json; every number on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "01.05"
TITLE = "Heat Transfer, Specific Heat, and Calorimetry"


def pan() -> dict:
    """The book's example: an aluminum pan holding water, heated from T1 to T2. Q = m c dT for each; the water's
    mass is rho V."""
    p, c = data(1)["pan"], data(1)["heat"]["c"]
    dT = p["T2"] - p["T1"]
    mw = p["rho"] * p["V_L"] / 1000
    qw, qa = mw * c["water"] * dT, p["m_al"] * c["aluminum"] * dT
    q = qw + qa
    return {"mal": sf(p["m_al"], 3), "V": sf(p["V_L"], 3), "mw": sf(mw, 3), "T1": sf(p["T1"], 3),
            "T2": sf(p["T2"], 3), "dT": sf(dT, 3), "cw": g(c["water"]), "ca": g(c["aluminum"]),
            "qw": sf(qw / 1000, 3), "qa": sf(qa / 1000, 3), "q": sf(q / 1000, 3),
            "pa": sf(100 * qa / q, 3), "pw": sf(100 * qw / q, 3)}


def truck() -> dict:
    """The book's example: a truck of mass M descends a height h at steady speed; a fraction frac of Mgh heats the
    brakes (total mass m_b, specific heat c_b). dT = frac M g h / (m_b c_b)."""
    t = data(1)["truck"]
    e = t["M"] * t["g"] * t["h"]
    q = t["frac"] * e
    return {"M": g(t["M"]), "h": sf(t["h"], 3), "mb": g(t["m_b"]), "cb": g(t["c_b"]), "pct": g(round(100 * t["frac"])), "fr": sf(t["frac"], 2),
            "gg": sf(t["g"], 3), "E": sci(e, 3), "Q": sci(q, 3), "dT": sf(q / (t["m_b"] * t["c_b"]), 2)}


def cup() -> dict:
    """The book's example: water poured into a hot aluminum pan, no heat lost to the surroundings. Heat lost = heat
    gained gives
    T_f = (m_al c_al T_al + m_w c_w T_w) / (m_al c_al + m_w c_w)."""
    k, c = data(1)["calorimeter"], data(1)["heat"]["c"]
    a, w = k["m_al"] * c["aluminum"], k["m_w"] * c["water"]
    tf = (a * k["T_al"] + w * k["T_w"]) / (a + w)
    return {"mal": sf(k["m_al"], 3), "Tal": g(k["T_al"]), "mw": sf(k["m_w"], 3), "Tw": sf(k["T_w"], 3),
            "ca": g(c["aluminum"]), "cw": g(c["water"]), "a": g(round(a)), "w": g(round(w, 1)),
            "Tf": sf(tf, 3), "ql": sf(a * (k["T_al"] - tf) / 1000, 3), "qg": sf(w * (tf - k["T_w"]) / 1000, 3)}


def rock() -> dict:
    """The book's check-your-understanding: Q heats a rock from T1 to T2; how much heats it from T3 to T4? Q is
    proportional to dT, so Q2 = Q (T4 - T3) / (T2 - T1)."""
    r = data(1)["rock"]
    return {"Q": g(r["Q_kJ"]), "T1": g(r["T1"]), "T2": g(r["T2"]), "T3": g(r["T3"]), "T4": g(r["T4"]),
            "d1": g(r["T2"] - r["T1"]), "d2": g(r["T4"] - r["T3"]),
            "T5": g(r["T1"] + 2 * (r["T2"] - r["T1"])), "Q2": g(r["Q_kJ"] * (r["T4"] - r["T3"]) / (r["T2"] - r["T1"]))}


def spec() -> dict:
    pn, tr, cp, rk = pan(), truck(), cup(), rock()
    h = data(1)["heat"]
    c = h["c"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("a metal spoon and a wooden spoon in the same hot soup: the metal one heats up "
              "fast.", "why does the sand at the beach burn but the sea stays cool? (Water needs much more heat per "
              "degree.)", "heat is energy on the move."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one formula for heating, one rule for mixing.", "if you mix hot and cold water, where does the heat go? "
               "(From the hot to the cold.)", "Q = mcΔT."),
              [T("Explain heat as energy that moves because of a temperature difference."),
               T("Use $Q = mc\\Delta T$."),
               T("Find the final temperature when hot and cold things mix.")]),

        slide("k01", "concepts", "Heat is energy", 3,
              ("heat is not something an object has; it is energy passing from hot to cold. Work can do the same job: "
               "rubbing your hands warms them.", "what unit do we use for energy? (The joule.)",
               "heat = energy transferred by a temperature difference."),
              [T("Heat $Q$: energy moving from a hotter object to a colder one.", "c_heat"),
               T("Doing work on a system can raise its temperature just as heat can.", "c_heat"),
               T(f"Unit: joule (J). Older unit: 1 kcal = {g(h['kcal_J'])} J.", "c_cal")]),
        slide("k02", "concepts", "Specific heat", 3,
              ("the heat needed grows with the mass, the temperature change and the material.", "twice the water, same "
               "warming: how much heat? (Twice.)", "Q = mcΔT."),
              [EQ("Q = mc\\,\\Delta T"),
               T("$c$: specific heat (J/kg·°C), the heat to warm 1 kg by 1 °C.", "c_specific"),
               T("Valid only when there is no phase change.", "c_specific")]),
        slide("k03", "concepts", "Some specific heats", 2,
              ("from the book's table.", "which needs the most heat per degree? (Water.)",
               "water: very large c."),
              [T(f"Water: {g(c['water'])} J/kg·°C. Ice: {g(c['ice'])} J/kg·°C.", "c_table"),
               T(f"Aluminum: {g(c['aluminum'])}. Concrete: {g(c['concrete'])}.", "c_table"),
               T(f"Iron: {g(c['iron'])}. Copper: {g(c['copper'])} (all in J/kg·°C).", "c_table")]),
        slide("k04", "concepts", "Calorimetry", 3,
              ("in an insulated cup, no heat escapes, so what the hot part loses the cold part gains.", "which way does "
               "heat flow? (Hot to cold, until the temperatures are equal.)", "heat lost = heat gained."),
              [T("Insulated container: no heat in or out.", "c_calorimetry"),
               EQ("Q_{\\mathrm{hot}} + Q_{\\mathrm{cold}} = 0"),
               T("Each $Q = mc(T_f - T_i)$: negative for the one that cools.", "c_calorimetry"),
               T("Both end at the same final temperature $T_f$.", "c_calorimetry")], diagram="d_cal"),

        slide("e1a", "example", "Example 1: a pan of water", 2,
              ("the book's example: both the pan and the water must be heated.", "which needs more heat, pan or water? "
               "(The water, though the pan is heavier.)", "Q = mcΔT for each."),
              [T(f"An aluminum pan of {pn['mal']} kg holds {pn['V']} L ({pn['mw']} kg) of water."),
               T(f"Both are heated from {pn['T1']} °C to {pn['T2']} °C."),
               T("How much heat is needed?")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"about {pn['pw']} % of the heat goes into the water, {pn['pa']} % into the pan.", "why does water take "
               "more? (Its specific heat is much larger.)", "add the two heats."),
              [EQ(f"Q_w = ({pn['mw']})({pn['cw']})({pn['dT']}) = {pn['qw']}\\;\\mathrm{{kJ}}"),
               EQ(f"Q_{{Al}} = ({pn['mal']})({pn['ca']})({pn['dT']}) = {pn['qa']}\\;\\mathrm{{kJ}}"),
               EQ(f"Q = {pn['qw']} + {pn['qa']} = {pn['q']}\\;\\mathrm{{kJ}}", answer=True)]),
        slide("e2a", "example", "Example 2: truck brakes", 2,
              ("the book's example: going downhill at steady speed, the brakes turn lost height energy into heat.",
               "where does the rest of the energy go? (Into the air, tyres and so on.)", "a fraction of Mgh heats "
               "the brakes."),
              [T(f"A {tr['M']} kg truck goes down {tr['h']} m at steady speed."),
               T(f"{tr['pct']} % of the lost energy heats {tr['mb']} kg of brake material."),
               T(f"Brakes: $c = {tr['cb']}$ J/kg·°C. Find their temperature rise.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("this is why truckers use low gears on long hills: hot brakes stop working.", "a steeper or longer "
               "hill? (More heating.)", "ΔT = Q/(mc)."),
              [EQ(f"Mgh = ({tr['M']})({tr['gg']})({tr['h']}) = {tr['E']}\\;\\mathrm{{J}}"),
               EQ(f"Q = ({tr['fr']})(Mgh) = {tr['Q']}\\;\\mathrm{{J}}"),
               EQ(f"\\Delta T = \\frac{{Q}}{{mc}} = \\frac{{{tr['Q']}}}{{({tr['mb']})({tr['cb']})}} "
                  f"= {tr['dT']}\\;^\\circ\\mathrm{{C}}", answer=True)]),
        slide("e3a", "example", "Example 3: a hot pan in water", 2,
              ("the book's example: cool water is poured into a pan just taken off the stove.", "will the final "
               "temperature be nearer the pan's or the water's? (Guess first.)", "heat lost = heat gained."),
              [T(f"{cp['mw']} kg of water at {cp['Tw']} °C is poured into a {cp['mal']} kg aluminum pan at "
                 f"{cp['Tal']}\u00a0°C."),
               T("Assume no heat is lost to the surroundings."),
               T("Find the final temperature.")]),
        slide("e3b", "example", "Example 3: solution", 3,
              (f"check: the pan loses {cp['ql']} kJ and the water gains {cp['qg']} kJ.", "why is it nearer the "
               "water's temperature? (The water's mc is bigger.)", "solve for T_f."),
              [EQ("m_{Al}c_{Al}(T_{Al} - T_f) = m_w c_w (T_f - T_w)"),
               EQ(f"m_{{Al}}c_{{Al}} = ({cp['mal']})({cp['ca']}) = {cp['a']}\\;\\mathrm{{J}}/^\\circ\\mathrm{{C}}"),
               EQ(f"m_w c_w = ({cp['mw']})({cp['cw']}) = {cp['w']}\\;\\mathrm{{J}}/^\\circ\\mathrm{{C}}")]),
        slide("e3c", "example", "Example 3: final temperature", 2,
              ("solve the balance for T_f, then put in the two mc values.", "is the answer between the two starting "
               "temperatures? (It must be.)", "T_f is a weighted average."),
              [EQ("T_f = \\frac{m_{Al}c_{Al}T_{Al} + m_w c_w T_w}{m_{Al}c_{Al} + m_w c_w}"),
               EQ(f"T_f = \\frac{{({cp['a']})({cp['Tal']}) + ({cp['w']})({cp['Tw']})}}{{{cp['a']} + {cp['w']}}} "
                  f"= {cp['Tf']}\\;^\\circ\\mathrm{{C}}", answer=True)]),

        slide("y01", "example", "Your turn: a warm rock", 2,
              ("from the book's check-your-understanding.", "does the starting temperature matter? (No, only ΔT.)",
               "Q ∝ ΔT."),
              [T(f"{rk['Q']} kJ warms a rock from {rk['T1']} °C to {rk['T2']} °C."),
               T(f"How much heat warms it from {rk['T3']} °C to {rk['T4']} °C?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("same rock, same ΔT, so the same heat.", f"and from {rk['T1']} °C to {rk['T5']} °C? (Twice as much.)",
               "only ΔT counts."),
              [T(f"Both changes are {rk['d1']} °C, so the same heat is needed."),
               EQ(f"Q = {rk['Q2']}\\;\\mathrm{{kJ}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: what happens when ice melts or water boils.", "what is c for? (Heat per kg per degree.)",
               "Q = mcΔT; heat lost = heat gained."),
              [T("Heat is energy moved by a temperature difference."),
               T("$Q = mc\\Delta T$; water has a very large $c$."),
               T("Insulated mixing: $Q_{\\mathrm{hot}} + Q_{\\mathrm{cold}} = 0$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples and the exercise are "
               "the book's.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the phenomenon of heat as a form of energy flow.",
                   "Solve problems involving heat transfer."],
                  slides,
                  [claim("c_heat", "Heat is energy transferred because of a temperature difference; work done on a "
                                   "system can change its temperature in the same way."),
                   claim("c_cal", "One kilocalorie equals 4186 joules."),
                   claim("c_specific", "With no phase change, the heat needed is Q = m c Delta T, where c is the "
                                       "specific heat of the material."),
                   claim("c_table", "The book's table lists specific heats of water, ice, aluminum, concrete, iron "
                                    "and copper."),
                   claim("c_calorimetry", "In an insulated calorimeter the heat lost by the hot object equals the heat "
                                          "gained by the cold one, and both reach the same final temperature.")],
                  [drawing("d_cal", "calorimeter", "Heat flows from the hot block to the water; the insulated wall "
                           "lets none escape.", hot="hot", cold="water")])
