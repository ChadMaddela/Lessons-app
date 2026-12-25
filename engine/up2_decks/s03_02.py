"""3.2 Thermodynamic Systems (University Physics Vol. 2, 3.2). Our own words and drawings. The section has no
worked example; the example and exercise are ours, with values in assets/up2/data/ch03.json, and every number on a
slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "03.02"
TITLE = "Thermodynamic Systems"


def pressure() -> dict:
    """Our example: the state equation pV - nRT = 0 fixes p once n, V and T are known; p = nRT/V."""
    o, r = data(3)["own"], data(3)["const"]["R"]
    p = o["state_n"] * r * o["state_T"] / o["state_V"]
    return {"n": sf(o["state_n"], 3), "T": g(o["state_T"]), "V": sf(o["state_V"], 3), "R": sf(r, 3),
            "p": sci(p, 3), "atm": sf(p / data(3)["const"]["atm"], 3)}


def volume() -> dict:
    """Our exercise: V = nRT/p for n moles at T and 1 atm (the book's 1.01 x 10^5 Pa)."""
    o, c = data(3)["own"], data(3)["const"]
    v = o["y_n"] * c["R"] * o["y_T"] / c["atm"]
    return {"n": sf(o["y_n"], 3), "T": g(o["y_T"]), "p": sci(c["atm"], 3), "R": sf(c["R"], 3), "V": sf(v, 3),
            "L": sf(v * 1000, 3)}


def spec() -> dict:
    pr, vo = pressure(), volume()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a car engine, a fridge and a pot of soup all trade heat and work with the "
              "world around them.", "what would you study if you wanted to understand an engine? (The gas inside it.)",
              "pick a system, watch what crosses its boundary."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the vocabulary for the rest of thermodynamics.", "what separates a system from the rest? (A boundary.)",
               "system, boundary, surroundings."),
              [T("Define a system, its boundary and its surroundings."),
               T("Explain thermal equilibrium and temperature."),
               T("Use an equation of state, such as the ideal gas law.")]),

        slide("k01", "concepts", "System and surroundings", 3,
              ("the system is whatever we choose to study; everything else is the surroundings. The boundary can be "
               "real, like a cylinder wall, or imaginary.", "in a car engine, what would you pick as the system? (The "
               "gas in a cylinder.)", "we choose the system."),
              [T("System: the object or region we study.", "c_system"),
               T("Surroundings: everything outside it.", "c_system"),
               T("Boundary: separates them; heat and work can cross it.", "c_system")], diagram="d_system"),
        slide("k02", "concepts", "Equilibrium and temperature", 3,
              ("when nothing changes any more, the system is in equilibrium. Systems in thermal equilibrium share one "
               "temperature: the zeroth law.", "how does a thermometer use this? (It reaches the same T as the body.)",
               "same T ⇔ equilibrium."),
              [T("Thermal equilibrium: no net heat flows between systems in contact.", "c_equil"),
               T("Zeroth law: if A and B are each in equilibrium with C, they are in equilibrium with each other.", "c_equil"),
               T("Temperature is the property they share.", "c_equil")]),
        slide("k03", "concepts", "Equation of state", 3,
              ("for a fixed amount of a simple substance, p, V and T are not independent: fix two and the third follows.",
               "if you know V and T of a gas, what else do you know? (Its p.)", "f(p, V, T) = 0."),
              [EQ("f(p, V, T) = 0"),
               T("Ideal gas:", "c_state"),
               EQ("f(p, V, T) = pV - nRT = 0"),
               T("$p$, $V$, $T$ describe the state of the system.", "c_state")]),

        slide("e1a", "example", "Example: the state of a gas", 2,
              ("our own example: two of the state variables fix the third.", "close to 1 atm? (Guess.)", "p = nRT/V."),
              [T(f"{pr['n']} mol of an ideal gas fills {pr['V']}\u00a0m³ at {pr['T']} K."),
               T("Find its pressure.")], diagram="d_system"),
        slide("e1b", "example", "Example: solution", 2,
              (f"that is about {pr['atm']} atm.", "what if T doubled at the same V? (p doubles.)",
               "solve the state equation for p."),
              [EQ(f"p = \\frac{{nRT}}{{V}} = \\frac{{({pr['n']})({pr['R']})({pr['T']})}}{{{pr['V']}}}"),
               EQ(f"p = {pr['p']}\\;\\mathrm{{Pa}}", answer=True)]),

        slide("y01", "example", "Your turn: a volume", 2,
              ("our own exercise.", "litres or cubic metres? (Give both.)", "V = nRT/p."),
              [T(f"Find the volume of {vo['n']} mol of an ideal gas at {vo['T']} K and ${vo['p']}$ Pa.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("1 m³ = 1000 L.", "and at twice the pressure? (Half the volume.)", "V = nRT/p."),
              [EQ(f"V = \\frac{{({vo['n']})({vo['R']})({vo['T']})}}{{{vo['p']}}} = {vo['V']}\\;\\mathrm{{m^3}}",
                  answer=True),
               T(f"That is {vo['L']} L.")]),

        slide("z01", "close", "Summary", 2,
              ("next: the work a gas does, the heat it takes in, and its internal energy.", "what can cross the "
               "boundary? (Heat and work.)", "system + surroundings."),
              [T("A system is what we study; the rest is the surroundings."),
               T("Systems in thermal equilibrium have the same temperature."),
               T("An equation of state links $p$, $V$ and $T$: $pV = nRT$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the section has no worked "
               "example, so the example and exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define a thermodynamic system, its boundary, and its surroundings.",
                   "Explain the roles of all the components involved in thermodynamics.",
                   "Define thermal equilibrium and thermodynamic temperature.",
                   "Link an equation of state to a system."],
                  slides,
                  [claim("c_system", "A thermodynamic system is the object or region studied; everything else is its "
                                     "surroundings, separated by a boundary."),
                   claim("c_equil", "Systems in thermal equilibrium have the same temperature; the zeroth law: if "
                                    "A and B are each in thermal equilibrium with C, they are in equilibrium with each "
                                    "other."),
                   claim("c_state", "An equation of state f(p, V, T) = 0 relates the state variables; for an ideal gas "
                                    "it is pV - nRT = 0.")],
                  [drawing("d_system", "system_box", "A gas under a piston as the system: heat Q can enter and the gas "
                           "can do work W on its surroundings.")])
