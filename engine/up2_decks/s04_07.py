"""4.7 Entropy (University Physics Vol. 2, 4.7). Our own words; the melting-ice example and the in-text values are the
book's, the water example is ours, with values in assets/up2/data/ch04.json, and every number on a slide is
computed below. The book's ice answer 61.5 J/K uses Q rounded to 16.8 kJ (61.4 unrounded). Its isobaric example says
Delta S < 0 "because T_c > T_h" (it is T_c < T_h). We do not use its Stirling-engine example, whose steps, signs
and efficiency do not agree."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "04.07"
TITLE = "Entropy"


def melt() -> dict:
    """The book's example: ice melting at 0 C; Delta S = m L_f / T."""
    m = data(4)["melt"]
    q = m["m_g"] * m["Lf"]
    return {"m": g(m["m_g"]), "Lf": g(m["Lf"]), "T": g(m["T"]), "Q": sci(q, 4), "dS": sf(q / m["T"], 3),
            "book": g(m["book"])}


def water() -> dict:
    """Our example: heating water at constant pressure; Delta S = m c ln(T2/T1)."""
    o, k = data(4)["own"], data(4)["const"]["K_add"]
    r = o["water_T2"] / o["water_T1"]
    return {"m": sf(o["water_m"], 3), "c": g(o["water_c"]), "T1": g(o["water_T1"]), "T2": g(o["water_T2"]),
            "T1C": g(o["water_T1"] - k), "T2C": g(o["water_T2"] - k), "ln": sf(math.log(r), 3),
            "dS": sf(o["water_m"] * o["water_c"] * math.log(r), 3)}


def small() -> dict:
    """The book's in-text values: Delta S = Q/T for heat in and heat out at constant temperature."""
    t = data(4)["text_dS"]
    return {"Q1": g(t["Q1"]), "T1": g(t["T1"]), "S1": sf(t["Q1"] / t["T1"], 3), "Q2": sf(t["Q2"], 2),
            "T2": g(t["T2"]), "S2": sf(t["Q2"] / t["T2"], 2)}


def spec() -> dict:
    me, wa, sm = melt(), water(), small()
    slides = [
        slide("s01", "intro", TITLE, 2, ("energy is conserved, yet something is used up when heat flows from hot to "
              "cold: that something is measured by entropy.", "a cup of coffee cools; does the universe lose energy? "
              "(No.)", "entropy measures spreading."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("a new state quantity with units J/K.", "do you know another quantity in J/K? (Heat capacity.)",
               "ΔS = Q/T."),
              [T("Describe what entropy is."),
               T("Calculate the entropy change in simple processes.")]),

        slide("k01", "concepts", "Entropy change", 3,
              ("for heat added reversibly at a steady temperature, divide Q by the kelvin temperature.", "same Q at a "
               "lower T: bigger or smaller ΔS? (Bigger.)", "ΔS = Q/T."),
              [EQ("\\Delta S = \\frac{Q}{T}"),
               T("Reversible heat flow at constant $T$ (in kelvins). Unit: J/K.", "c_def"),
               T("Here $Q$ has a sign: + for heat in, − for heat out (engines used sizes).", "c_def")]),
        slide("k02", "concepts", "When T changes", 3,
              ("add up small pieces dQ/T along a reversible path.", "what is dQ for heating a mass m? (mc dT.)",
               "integrate dQ/T."),
              [EQ("\\Delta S = \\int_A^B \\frac{dQ}{T}"),
               T("Heating mass $m$ with $dQ = mc\\,dT$:", "c_int"),
               EQ("\\Delta S = mc\\ln\\frac{T_2}{T_1}")]),
        slide("k03", "concepts", "Entropy is a state quantity", 3,
              ("around any reversible cycle the total ΔS is zero, so S depends only on the state. For an irreversible "
               "process, find ΔS along any reversible path with the same ends.", "a full cycle: ΔS of the gas? "
               "(Zero.)", "like E_int, not like Q."),
              [EQ("\\oint \\frac{dQ}{T} = 0"),
               T("$S$ depends only on the state, like $E_{\\mathrm{int}}$.", "c_state"),
               T("For any process, use a reversible path between the same states.", "c_state")]),
        slide("k04", "concepts", "The second law: entropy", 3,
              ("this is the most general form of the second law.", "the ice in your drink melts: does the universe's "
               "entropy go up? (Yes.)", "ΔS of the universe ≥ 0."),
              [T("The entropy of an isolated system, and of the universe, never decreases.", "c_law"),
               EQ("\\Delta S_{\\mathrm{universe}} \\geq 0"),
               T("Equal to zero only for reversible processes.", "c_law")]),

        slide("e1a", "example", "Example 1: melting ice", 2,
              ("the book's example.", "positive or negative ΔS? (Positive: heat goes in.)", "Q = mL_f, then Q/T."),
              [T(f"{me['m']} g of ice at 0 °C melts slowly at constant temperature."),
               T(f"$L_f$ = {me['Lf']} J/g. Find the entropy change of the ice.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              (f"the book gets {me['book']} J/K because it rounds Q first.", "what if the water froze again? "
               "(Same size, negative.)", "kelvins in Q/T."),
              [EQ(f"Q = mL_f = ({me['m']})({me['Lf']}) = {me['Q']}\\;\\mathrm{{J}}"),
               EQ(f"\\Delta S = \\frac{{Q}}{{T}} = \\frac{{{me['Q']}}}{{{me['T']}}} = {me['dS']}\\;\\mathrm{{J/K}}",
                  answer=True),
               T(f"The book gets {me['book']} J/K: it rounds $Q$ to 3 figures first.")]),
        slide("e2a", "example", "Example 2: heating water", 2,
              ("our own example; the temperature changes, so use the integral.", "bigger or smaller than Q/T₁? "
               "(Smaller.)", "mc ln(T₂/T₁)."),
              [T(f"{wa['m']} kg of water ($c$ = {wa['c']} J/(kg·K)) is heated from {wa['T1C']} °C to {wa['T2C']} °C."),
               T("Find its entropy change.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("kelvins inside the log.", "and cooling back down? (Same size, negative.)", "ΔS = mc ln(T₂/T₁)."),
              [EQ(f"\\Delta S = mc\\ln\\frac{{T_2}}{{T_1}} = ({wa['m']})({wa['c']})\\ln\\frac{{{wa['T2']}}}{{{wa['T1']}}}"),
               EQ(f"\\Delta S = ({wa['m']})({wa['c']})({wa['ln']}) = {wa['dS']}\\;\\mathrm{{J/K}}", answer=True)]),

        slide("y01", "example", "Your turn: heat in, heat out", 2,
              ("from the book's text.", "which sign for heat leaving? (Negative.)", "ΔS = Q/T."),
              [T(f"(a) {sm['Q1']} J of heat flows into a system at {sm['T1']} K."),
               T(f"(b) {sm['Q2'].lstrip('-')} J of heat flows out of a system at {sm['T2']} K."),
               T("Find $\\Delta S$ in each case (reversible, constant $T$).")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("heat out means Q is negative.", "which is bigger in size? (a.)", "sign of Q = sign of ΔS."),
              [EQ(f"\\Delta S_a = \\frac{{{sm['Q1']}\\;\\mathrm{{J}}}}{{{sm['T1']}\\;\\mathrm{{K}}}} = {sm['S1']}\\;\\mathrm{{J/K}}", answer=True),
               EQ(f"\\Delta S_b = \\frac{{{sm['Q2']}\\;\\mathrm{{J}}}}{{{sm['T2']}\\;\\mathrm{{K}}}} = {sm['S2']}\\;\\mathrm{{J/K}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: what entropy means for molecules.", "what does the second law say about S? (It never decreases "
               "for the universe.)", "ΔS = ∫dQ/T."),
              [T("$\\Delta S = Q/T$ at constant $T$; $\\Delta S = \\int dQ/T$ in general (reversible path)."),
               T("$S$ is a state quantity; heating a mass gives $mc\\ln(T_2/T_1)$."),
               T("$\\Delta S_{\\mathrm{universe}} \\geq 0$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 and the exercise values are the "
               "book's; example 2 is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the meaning of entropy.",
                   "Calculate the change of entropy for some simple processes."],
                  slides,
                  [claim("c_def", "For reversible heat flow Q at constant temperature T, Delta S = Q/T, in J/K."),
                   claim("c_int", "In general Delta S = integral of dQ/T along a reversible path; heating a mass m "
                                  "gives m c ln(T2/T1)."),
                   claim("c_state", "The integral of dQ/T around a reversible cycle is zero, so entropy is a state "
                                    "function."),
                   claim("c_law", "The entropy of an isolated system and of the universe never decreases; it stays "
                                  "constant only for reversible processes.")],
                  [])
