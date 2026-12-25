"""2.4 Heat Capacity and Equipartition of Energy (University Physics Vol. 2, 2.4). Our own words and drawings. Book
values come from assets/up2/data/ch02.json; every number on a slide is computed below. The hydrogen heat-capacity
graph is schematic: the steps 3/2, 5/2 and 7/2 are the book's, the temperature axis is not to scale."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "02.04"
TITLE = "Heat Capacity and Equipartition of Energy"


def xenon() -> dict:
    """The book's example: xenon (monatomic, C_V = 3R/2) in a rigid cylinder gains heat Q; dT = 2Q / (3nR)."""
    x, c = data(2)["xenon"], data(2)["const"]
    n = x["m_g"] / data(2)["molar"]["Xe"]
    dT = 2 * x["Q"] / (3 * n * c["R"])
    return {"m": g(x["m_g"]), "M": g(data(2)["molar"]["Xe"]), "n": sf(n, 3), "Q": g(x["Q"]), "R": sf(c["R"], 3),
            "T0": sf(x["T0_C"], 3), "dT": sf(dT, 3), "T": sf(x["T0_C"] + dT, 3)}


def gallium() -> dict:
    """The book's example: air (diatomic, C_V = 5R/2) at constant volume melts part of a block of gallium at its
    melting point; n C_V (T_melt - T_air) + m L_f = 0."""
    q, c = data(2)["gallium"], data(2)["const"]
    qa = q["n_air"] * 2.5 * c["R"] * (q["T_melt"] - q["T_air"])
    m = q["melted_g"] / 1000
    return {"mg": g(q["m_g"]), "Tm": sf(q["T_melt"], 3), "n": sf(q["n_air"], 3), "Ta": sf(q["T_air"], 3),
            "melt": g(q["melted_g"]), "mkg": sf(m, 3), "R": sf(c["R"], 3), "dT": sf(q["T_melt"] - q["T_air"], 3),
            "qa": sci(qa, 3), "qpos": sci(-qa, 3), "Lj": sci(-qa / m, 3), "L": sf(-qa / m / 1000, 3)}


def mixing() -> dict:
    """The book's in-text exercise: equal moles of two monatomic gases (same C_V) mixed in a calorimeter end at
    the average of their temperatures."""
    x = data(2)["mixing"]
    return {"n": g(x["n"]), "T1": g(x["T_He"]), "T2": g(x["T_Kr"]), "T": g((x["T_He"] + x["T_Kr"]) / 2)}


def steps() -> dict:
    """The schematic hydrogen C_V/R curve: plateaus at 3/2, 5/2, 7/2 on an arbitrary temperature axis."""
    xs = [0, 3.6, 4.4, 7.1, 7.9, 10.5]
    ys = [1.5, 1.5, 2.5, 2.5, 3.5, 3.5]
    return {"curve": [["", xs, ys, "red"]],
            "texts": [[1.8, 1.5, "translation", "ink"], [5.75, 2.5, "+ rotation", "ink"],
                      [9.2, 3.5, "+ vibration", "ink"]],
            "yt": [[1.5, "3/2"], [2.5, "5/2"], [3.5, "7/2"]], "xt": []}


def spec() -> dict:
    xe, ga, mx, st = xenon(), gallium(), mixing(), steps()
    c, cv = data(2)["const"], data(2)["cv_ratio"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("the same heat warms a mole of helium more than a mole of nitrogen.",
              "where could the extra heat go in nitrogen? (Into spinning the molecule.)",
              "energy shares out among the ways a molecule can move."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("molar heat capacity, and a counting rule that predicts it.", "how can a molecule store energy? "
               "(Moving, spinning, vibrating.)", "C_V = (d/2)R."),
              [T("Use $Q = nC_V\\Delta T$ for a gas at constant volume."),
               T("Predict $C_V$ from the degrees of freedom."),
               T("Estimate the heat capacity of a solid metal.")]),

        slide("k01", "concepts", "Molar heat capacity", 3,
              ("like specific heat, but per mole. At constant volume the gas does no work, so all the heat raises its "
               "internal energy.", "why per mole? (Every mole has the same number of molecules.)", "Q = nC_VΔT."),
              [EQ("Q = nC_V\\,\\Delta T"),
               T("$C_V$: molar heat capacity at constant volume, J/(mol·K).", "c_cv"),
               T("Constant volume: no work, so $\\Delta E_{\\mathrm{int}} = Q$.", "c_cv")]),
        slide("k02", "concepts", "A monatomic gas", 3,
              ("for single atoms all the energy is translational kinetic energy, (3/2)nRT.", "does C_V depend on "
               "temperature here? (No.)", "C_V = (3/2)R."),
              [EQ("E_{\\mathrm{int}} = \\tfrac{3}{2}nRT \\;\\Rightarrow\\; C_V = \\tfrac{3}{2}R"),
               T(f"Measured $C_V/R$: Ar, He, Ne all {sf(cv['Ar'], 3)}.", "c_table")]),
        slide("k03", "concepts", "Equipartition of energy", 3,
              ("each independent way to store energy (a degree of freedom) gets the same share, ½k_BT per molecule.",
               "a dumbbell molecule: how many ways? (3 moving + 2 spinning = 5.)", "C_V = (d/2)R."),
              [T("Each degree of freedom holds $\\frac{1}{2}k_BT$ per molecule.", "c_equip"),
               EQ("C_V = \\tfrac{d}{2}R"),
               T("$d$ = 3 for atoms, 5 for two-atom molecules, about 6 for larger non-linear ones.", "c_equip")]),
        slide("k04", "concepts", "Checking with real gases", 2,
              ("the book's table at room temperature: d = 3 and d = 5 fit well.", "why is CO₂ above 2.5? (It is a straight "
               "molecule, so it spins like N₂; bending vibrations start to count.)", "theory matches."),
              [T(f"$C_V/R$: N₂ {sf(cv['N2'], 3)}, O₂ {sf(cv['O2'], 3)}, CO {sf(cv['CO'], 3)}, "
                 f"H₂ {sf(cv['H2'], 3)}.", "c_table"),
               T(f"CO₂ {sf(cv['CO2'], 3)}, H₂S {sf(cv['H2S'], 3)}, N₂O {sf(cv['N2O'], 3)}.", "c_table")]),
        slide("k05", "concepts", "Freezing out", 3,
              ("quantum mechanics: spinning and vibrating need a minimum energy, so at low T they do not take part.",
               "which joins last as T rises? (Vibration.)", "steps in C_V."),
              [T("Hydrogen's $C_V/R$ climbs in steps as $T$ rises.", "c_freeze"),
               T("Low $T$: only translation. Then rotation. Then vibration.", "c_freeze")], diagram="d_steps"),
        slide("k06", "concepts", "Solids", 2,
              ("an atom in a solid moves in 3 directions and also has spring energy in 3 directions: d = 6.",
               "copper or lead: different molar heat capacity? (About the same.)", "3R."),
              [T("Each atom: 3 kinetic + 3 potential degrees of freedom, $d$ = 6.", "c_dulong"),
               EQ(f"C = 3R = {sf(3 * c['R'], 3)}\\;\\mathrm{{J/(mol}}\\cdot\\mathrm{{K)}}"),
               T("Law of Dulong and Petit.", "c_dulong")]),

        slide("e1a", "example", "Example 1: warming xenon", 2,
              ("the book's example: xenon is monatomic and the cylinder is rigid.", "a few degrees or tens? (Guess.)",
               "Q = n(3/2)RΔT."),
              [T(f"{xe['m']} g of xenon ($M$ = {xe['M']} g/mol) is in a rigid cylinder at {xe['T0']} °C."),
               T(f"It absorbs {xe['Q']} J of heat. Find its final temperature.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("a change of one kelvin is a change of one degree Celsius.", "why 3/2? (Monatomic.)",
               "ΔT = 2Q/(3nR)."),
              [EQ(f"n = \\frac{{{xe['m']}}}{{{xe['M']}}} = {xe['n']}\\;\\mathrm{{mol}}"),
               EQ(f"\\Delta T = \\frac{{2Q}}{{3nR}} = \\frac{{2({xe['Q']})}}{{3({xe['n']})({xe['R']})}} = {xe['dT']}"
                  "\\;\\mathrm{K}"),
               EQ(f"T = {xe['T0']} + {xe['dT']} = {xe['T']}\\;^\\circ\\mathrm{{C}}", answer=True)]),
        slide("e2a", "example", "Example 2: melting gallium with air", 2,
              ("the book's example: the air cools to gallium's melting point, and its heat melts part of the "
               "gallium.", "does the gallium warm up? (No: it is melting.)", "heat lost by air = mL_f."),
              [T(f"{ga['n']} mol of air at {ga['Ta']} °C is sealed in a rigid container with {ga['mg']} g of gallium at its melting point, "
                 f"{ga['Tm']} °C."),
               T(f"At equilibrium {ga['melt']} g of gallium has melted. Air: $C_V = \\frac{{5}}{{2}}R$."),
               T("Find the heat of fusion of gallium.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the air ends at the melting point because some gallium is still solid.", "why 5/2? (Air is mostly "
               "two-atom molecules.)", "n C_V ΔT + mL_f = 0."),
              [EQ("n\\tfrac{5}{2}R\\,(T_m - T_{air}) + mL_f = 0"),
               EQ(f"nC_V\\Delta T = ({ga['n']})(2.5)({ga['R']})({ga['dT']}) = {ga['qa']}\\;\\mathrm{{J}}"),
               EQ(f"mL_f = -nC_V\\Delta T = +{ga['qpos']}\\;\\mathrm{{J}}"),
               EQ(f"L_f = \\frac{{{ga['qpos']}\\;\\mathrm{{J}}}}{{{ga['mkg']}\\;\\mathrm{{kg}}}} = {ga['Lj']}"
                  f"\\;\\mathrm{{J/kg}} = {ga['L']}\\;\\mathrm{{kJ/kg}}", answer=True)]),

        slide("y01", "example", "Your turn: mixing two gases", 2,
              ("from the book's in-text exercise.", "nearer which temperature? (Neither: equal amounts.)",
               "same n and same C_V."),
              [T(f"{mx['n']} mol of helium at {mx['T1']} K is mixed with {mx['n']} mol of krypton at {mx['T2']} K "
                 "in a calorimeter."),
               T("Find the final temperature.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("both are monatomic, so the same C_V; equal moles, so the heat lost equals the heat gained for equal "
               "changes.", "what if there were twice as much krypton? (Closer to the krypton.)", "the average."),
              [EQ("n\\tfrac{3}{2}R(T - T_1) + n\\tfrac{3}{2}R(T - T_2) = 0"),
               EQ(f"T = \\frac{{T_1 + T_2}}{{2}} = \\frac{{{mx['T1']} + {mx['T2']}}}{{2}} = {mx['T']}\\;\\mathrm{{K}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the spread of molecular speeds.", "what is d for a two-atom molecule? (5.)",
               "C_V = (d/2)R."),
              [T("$Q = nC_V\\Delta T$; monatomic $C_V = \\frac{3}{2}R$."),
               T("Equipartition: $C_V = \\frac{d}{2}R$; some motions freeze out at low $T$."),
               T("Solids: $C \\approx 3R$ (Dulong and Petit).")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples and the exercise are "
               "the book's; the step graph is schematic.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Solve problems involving heat transfer to and from ideal monatomic gases whose volumes are held "
                   "constant.",
                   "Solve similar problems for non-monatomic ideal gases based on the number of degrees of freedom of "
                   "a molecule.",
                   "Estimate the heat capacities of metals using a model based on degrees of freedom."],
                  slides,
                  [claim("c_cv", "The molar heat capacity at constant volume is defined by Q = n C_V Delta T; at "
                                 "constant volume no work is done, so Delta E_int = Q."),
                   claim("c_table", "The book tabulates C_V/R for monatomic, diatomic and triatomic gases."),
                   claim("c_equip", "Equipartition: each degree of freedom contributes (1/2) k_B T per molecule, so "
                                    "C_V = (d/2) R, with d = 3 monatomic, 5 diatomic, about 6 polyatomic."),
                   claim("c_freeze", "At low temperatures rotational and vibrational degrees of freedom do not "
                                     "contribute; hydrogen's C_V rises in steps."),
                   claim("c_dulong", "A solid element has d = 6 and molar heat capacity 3R (law of Dulong and "
                                     "Petit).")],
                  [drawing("d_steps", "graph", "Hydrogen's C_V/R against temperature (schematic, not to scale).",
                           curves=st["curve"], texts=st["texts"], xlabel="$T$", ylabel="$C_V/R$",
                           xticks=st["xt"], yticks=st["yt"])])
