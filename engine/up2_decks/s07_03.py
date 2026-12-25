"""7.3 Electric Potential and Potential Difference (University Physics Vol. 2, 7.3). Our own words; the battery,
electron and air-gap examples are the book's, the exercise is ours, with values in assets/up2/data/ch07.json,
and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "07.03"
TITLE = "Electric Potential and Potential Difference"


def battery() -> dict:
    """The book's example 1: energy = q V for two 12.0 V batteries."""
    b = data(7)["battery"]
    return {"V": sf(b["V"], 3), "qm": f"{b['q_moto']:,}".replace(",", "\\,"), "qc": f"{b['q_car']:,}".replace(",", "\\,"),
            "Em": sci(b["q_moto"] * b["V"], 3), "Ec": sci(b["q_car"] * b["V"], 3)}


def electron() -> dict:
    """The book's example 3: an electron from rest through 100 V; v = sqrt(2 e V / m)."""
    c, e = data(7)["const"], data(7)["electron"]
    return {"V": f"{e['V']}", "e": sci(c["e"], 3), "m": sci(c["me"], 3),
            "v": sci(math.sqrt(2 * c["e"] * e["V"] / c["me"]), 3)}


def gap() -> dict:
    """The book's example: the largest voltage across an air gap, V = E d."""
    g = data(7)["gap"]
    return {"E": sci(g["Emax"], 2), "d": sf(g["d_cm"], 2), "dm": sf(g["d_cm"] / 100, 2),
            "V": sci(g["Emax"] * g["d_cm"] / 100, 2)}


def turn() -> dict:
    """Our exercise: an electron from rest through 2.00 kV; K in eV and J, then v."""
    c, o = data(7)["const"], data(7)["own"]
    v_ = o["y_V_kV"] * 1e3
    k = c["e"] * v_
    return {"kV": sf(o["y_V_kV"], 3), "eV": sci(v_, 3), "e": sci(c["e"], 3), "K": sci(k, 3), "m": sci(c["me"], 3),
            "v": sci(math.sqrt(2 * k / c["me"]), 3)}


def spec() -> dict:
    bt, el, gp, ty = battery(), electron(), gap(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a car battery is marked in volts: what does that number mean?", "have you "
              "seen volts on a charger or battery? (Yes: phone, car.)", "volts = energy per charge."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("potential is potential energy divided by charge, so it belongs to the place, not the charge.",
               "why divide by q? (So the answer does not depend on the test charge.)", "energy per coulomb."),
              [T("Define electric potential and potential difference (voltage)."),
               T("Use the electron-volt."),
               T("Find speeds and energies with energy conservation.")]),

        slide("k01", "concepts", "Electric potential", 3,
              ("like height for gravity: a place has a potential whether or not a charge is there.", "what are "
               "the units of V? (Joules per coulomb: volts.)", "V = U/q."),
              [EQ("V = \\frac{U}{q}, \\qquad 1\\;\\mathrm{V} = 1\\;\\mathrm{J/C}"),
               T("$V$: electric potential, potential energy per unit charge.", "c_v"),
               T("Only differences in $V$ matter; we choose where $V = 0$.", "c_v")]),
        slide("k02", "concepts", "Potential difference (voltage)", 3,
              ("a battery's voltage is the energy it gives each coulomb that goes through.", "a + charge moving to lower V: "
               "does it gain or lose U? (Lose.)", "ΔU = qΔV."),
              [EQ("\\Delta V = V_B - V_A = \\frac{\\Delta U}{q} \\;\\Rightarrow\\; \\Delta U = q\\,\\Delta V"),
               T("Voltage means potential difference.", "c_dv"),
               T("Positive charges fall to lower $V$; negative charges climb to higher $V$.", "c_dv")]),
        slide("k03", "concepts", "The electron-volt", 2,
              ("a handy small energy unit for atoms and electrons.", "an electron through some voltage gains how many "
               "eV? (The same number as the volts.)", "1 V gives an electron 1 eV."),
              [EQ("1\\;\\mathrm{eV} = 1.60\\times 10^{-19}\\;\\mathrm{J}"),
               T("The energy one electron gains moving through 1 V.", "c_ev")]),
        slide("k04", "concepts", "Energy is conserved", 3,
              ("potential energy lost becomes kinetic energy gained.", "starting from rest, what is K at the end? "
               "(The U it lost: |q|ΔV.)", "lost U = gained K."),
              [EQ("K_i + U_i = K_f + U_f"),
               T("From rest through a voltage $\\Delta V$: $\\tfrac{1}{2}mv^2 = |q|\\Delta V$.", "c_cons")]),
        slide("k05", "concepts", "Uniform field between plates", 3,
              ("the field between two plates is uniform, so V drops steadily from one plate to the other.", "what "
               "are the units of E now? (V/m, the same as N/C.)", "V = Ed."),
              [EQ("V_{AB} = Ed"),
               T("$d$: distance along the field; $V_{AB}$: voltage between the plates.", "c_unif"),
               T("$E$ points from high $V$ to low $V$; units V/m = N/C.", "c_unif")], diagram="d_plates"),

        slide("e1a", "example", "Example 1: two batteries", 1,
              ("the book's example.", "which battery stores more energy? (The car's: more charge.)", "energy = qΔV."),
              [T(f"A motorcycle battery moves ${bt['qm']}$ C; a car battery moves ${bt['qc']}$ C."),
               T(f"Both are {bt['V']} V. How much energy does each give?")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("same voltage, so energy is in proportion to charge.", "how many times more? (Twelve.)",
               "multiply q by V."),
              [EQ(f"\\text{{energy}} = q\\,\\Delta V = ({bt['qm']})({bt['V']}) = {bt['Em']}\\;\\mathrm{{J}}",
                  answer=True),
               EQ(f"\\text{{energy}} = ({bt['qc']})({bt['V']}) = {bt['Ec']}\\;\\mathrm{{J}}", answer=True)]),
        slide("e2a", "example", "Example 2: an electron through 100 V", 1,
              ("the book's example.", "does a heavier particle end up slower? (Yes.)", "½mv² = eΔV."),
              [T(f"An electron starts at rest and moves through {el['V']} V."),
               T("How fast is it going at the end?")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("the electron climbs to higher V and gains kinetic energy.", "how many eV did it gain? (A hundred.)",
               "√(2eΔV/m)."),
              [EQ(f"v = \\sqrt{{\\frac{{2e\\,\\Delta V}}{{m}}}} = \\sqrt{{\\frac{{2({el['e']})({el['V']})}}{{{el['m']}}}}}"),
               EQ(f"v = {el['v']}\\;\\mathrm{{m/s}}", answer=True)]),
        slide("e3a", "example", "Example 3: an air gap", 1,
              ("the book's example: air sparks when the field gets too strong.", "a wider gap: more or less voltage? "
               "(More.)", "V = Ed."),
              [T(f"Air breaks down at $E = {gp['E']}$ V/m."),
               T(f"What is the largest voltage across a {gp['d']} cm air gap between two plates?")]),
        slide("e3b", "example", "Example 3: solution", 2,
              ("convert cm to m first.", "what happens above this voltage? (A spark.)", "E times d."),
              [EQ(f"V = Ed = ({gp['E']})({gp['dm']})"),
               EQ(f"V = {gp['V']}\\;\\mathrm{{V}}", answer=True)]),

        slide("y01", "example", "Your turn: an electron through 2 kV", 2,
              ("our own exercise.", "the energy in eV first: how many? (Same number as the volts.)",
               "eV first, then joules, then speed."),
              [T(f"An electron starts at rest and moves through {ty['kV']} kV."),
               T("Find its kinetic energy in eV and in J, then its speed.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("1 V gives an electron 1 eV.", "is the speed below light speed? (Yes, about a tenth.)",
               "eV → J → v."),
              [EQ(f"K = {ty['eV']}\\;\\mathrm{{eV}} = ({ty['eV']})({ty['e']}) = {ty['K']}\\;\\mathrm{{J}}",
                  answer=True),
               EQ(f"v = \\sqrt{{\\frac{{2K}}{{m}}}} = \\sqrt{{\\frac{{2({ty['K']})}}{{{ty['m']}}}}} = {ty['v']}"
                  "\\;\\mathrm{m/s}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the potential of point charges and charge spreads.", "what does a battery's voltage mean? (Joules per "
               "coulomb.)", "V = U/q; ΔU = qΔV."),
              [T("$V = U/q$ in volts (J/C); voltage = potential difference."),
               T("$\\Delta U = q\\,\\Delta V$; 1 eV = $1.60\\times 10^{-19}$ J."),
               T("Uniform field: $V_{AB} = Ed$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 to 3 are the book's; the "
               "exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define electric potential, voltage, and potential difference.",
                   "Define the electron-volt.",
                   "Calculate electric potential and potential difference from potential energy and electric field.",
                   "Describe systems in which the electron-volt is a useful unit.",
                   "Apply conservation of energy to electric systems."],
                  slides,
                  [claim("c_v", "Electric potential is potential energy per unit charge, V = U/q, in volts "
                                "(1 V = 1 J/C); only differences are physical."),
                   claim("c_dv", "Potential difference (voltage) is Delta V = Delta U / q, so Delta U = q Delta V."),
                   claim("c_ev", "One electron-volt is the energy gained by an electron through 1 V: "
                                 "1.60e-19 J."),
                   claim("c_cons", "Energy is conserved: K + U is constant, so a charge from rest through V gains "
                                   "kinetic energy |q|V."),
                   claim("c_unif", "In a uniform field V_AB = E d, with E pointing from higher to lower potential; "
                                   "V/m equals N/C.")],
                  [drawing("d_plates", "e_plates", "Two plates: a uniform field from A (high V) to B (low V).",
                           left="$A$ (high $V$)", right="$B$ (low $V$)", inside="$E$", outside="")])
