"""2.2 Molecular Model of an Ideal Gas (University Physics Vol. 2, 2.2). Our own words and drawings. Book values
come from assets/up2/data/ch02.json; every number on a slide is computed below. Like the book we take
1 atm = 1.01 x 10^5 Pa and add 273 for kelvins. The molar masses of N2, O2 and Ar in the air example are standard
values; the book gives only their weighted sum, 29.0 g/mol."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "02.02"
TITLE = "Molecular Model of an Ideal Gas"


def tire() -> dict:
    """The book's example: a sealed tire at fixed volume warms from T0 to Tf; p_f = p0 Tf / T0 (kelvins)."""
    t, k = data(2)["tire"], data(2)["const"]["K_add"]
    t0, tf = t["T0_C"] + k, t["Tf_C"] + k
    return {"p0": sci(t["p0"], 3), "T0C": sf(t["T0_C"], 3), "TfC": sf(t["Tf_C"], 3), "T0": g(t0), "Tf": g(tf),
            "pf": sci(t["p0"] * tf / t0, 3)}


def breath() -> dict:
    """The book's example: molecules in one breath of air at STP, N = pV / (k_B T)."""
    b, c = data(2)["breath"], data(2)["const"]
    v = b["V_mL"] * 1e-6
    n = c["atm"] * v / (c["kB"] * b["T"])
    return {"V": g(b["V_mL"]), "Vm": sci(v, 1), "p": sci(c["atm"], 3), "T": g(b["T"]), "kB": sci(c["kB"], 3),
            "N": sci(n, 3), "Ncm3": sci(n / b["V_mL"], 3)}


def air() -> dict:
    """The book's example: density of dry air at STP (1 m^3: n = pV/RT, m = nM) and in a balloon at T_hot at the
    same pressure, rho_hot = rho T / T_hot."""
    a, c = data(2)["air"], data(2)["const"]
    m_mol = sum(a["frac"][k] * a["M"][k] for k in a["frac"])
    n = c["atm"] * 1 / (c["R"] * a["T"])
    rho = n * m_mol / 1000
    th = a["T_hot_C"] + c["K_add"]
    return {"fN": g(a["frac"]["N2"]), "fO": g(a["frac"]["O2"]), "fA": g(a["frac"]["Ar"]),
            "MN": sf(a["M"]["N2"], 3), "MO": sf(a["M"]["O2"], 3), "MA": sf(a["M"]["Ar"], 3), "M": sf(m_mol, 3),
            "p": sci(c["atm"], 3), "R": sf(c["R"], 3), "T": g(a["T"]), "n": sf(n, 3), "Mr": sf(m_mol, 3),
            "m": sf(n * m_mol, 3), "rho": sf(rho, 3), "ThC": g(a["T_hot_C"]), "Th": g(th),
            "rho2": sf(rho * a["T"] / th, 3)}


def niacin() -> dict:
    """The book's in-text exercise: moles and molecules in a mass of niacin, n = m/M, N = n N_A."""
    q, c = data(2)["niacin"], data(2)["const"]
    n = q["m_mg"] * 1e-3 / q["M"]
    return {"m": g(q["m_mg"]), "mg": sci(q["m_mg"] * 1e-3, 2), "M": g(q["M"]), "n": sci(n, 3), "NA": sci(c["NA"], 3),
            "N": sci(n * c["NA"], 3)}


def spec() -> dict:
    tr, br, ar, ni = tire(), breath(), air(), niacin()
    c, cr = data(2)["const"], data(2)["critical"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("a bicycle tyre gets harder on a hot day, and a balloon shrinks in a freezer.",
              "what is inside the tyre pushing out? (Air molecules hitting the walls.)",
              "a gas is many tiny molecules flying around."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one law ties together pressure, volume, temperature and amount of gas.", "name the four quantities. "
               "(p, V, T and N or n.)", "pV = Nk_BT."),
              [T("Use the ideal gas law with numbers of molecules or with moles."),
               T("Convert between moles, molecules and mass."),
               T("Say when a real gas is not ideal.")]),

        slide("k01", "concepts", "The ideal gas law", 3,
              ("in an ideal gas the molecules are tiny and only bump; pressure comes from their hits on the walls.",
               "double the molecules, same V and T: what happens to p? (It doubles.)", "pV = Nk_BT."),
              [EQ("pV = N k_B T"),
               T("$p$: absolute pressure; $V$: volume; $N$: number of molecules; $T$ in kelvins.", "c_ideal"),
               T(f"Boltzmann's constant: $k_B = {sci(c['kB'], 3)}$ J/K.", "c_ideal")], diagram="d_gas"),
        slide("k02", "concepts", "Moles", 3,
              ("molecules are so many that we count them in moles, like counting eggs in dozens.", "how many molecules "
               "in 2 mol? (Twice Avogadro's number.)", "N = nN_A."),
              [T(f"One mole holds $N_A = {sci(c['NA'], 3)}$ molecules (Avogadro's number).", "c_mole"),
               EQ("N = nN_A,\\qquad n = \\frac{m}{M}"),
               T("$m$: mass of the sample, in g; $M$: molar mass, in g/mol.", "c_mole")]),
        slide("k03", "concepts", "The law in moles", 3,
              ("put N = nN_A into pV = Nk_BT; the product N_A k_B is a new constant R.", "which form uses R? (The "
               "moles form.)", "pV = nRT."),
              [EQ("pV = nRT"),
               EQ(f"R = N_A k_B = {sf(c['R'], 3)}\\;\\mathrm{{J/(mol}}\\cdot\\mathrm{{K)}}"),
               T(f"Also $R$ = {sf(c['R_cal'], 3)} cal/(mol·K) = {g(c['R_Latm'])} L·atm/(mol·K).", "c_mole")]),
        slide("k04", "concepts", "Two states of one gas", 2,
              ("if no gas leaks, N is fixed, so pV/T stays the same from one state to another.", "warm a sealed rigid "
               "can: what happens to p? (It rises.)", "pV/T = constant."),
              [EQ("\\frac{p_1V_1}{T_1} = \\frac{p_2V_2}{T_2}"),
               T("Use absolute pressure and kelvins.", "c_ideal")]),
        slide("k05", "concepts", "Real gases", 3,
              ("at high pressure or low temperature molecules are close, so their size and attraction matter.",
               "can you liquefy a gas just by squeezing? (Only below its critical temperature.)",
               "ideal works when molecules are far apart."),
              [EQ("\\left[p + a\\left(\\frac{n}{V}\\right)^2\\right](V - nb) = nRT"),
               T("Van der Waals: $a$ for attraction, $b$ for molecular volume.", "c_vdw"),
               T(f"Above its critical temperature a gas cannot be liquefied: water {g(cr['water'][0])} K, "
                 f"CO₂ {g(cr['carbon dioxide'][0])} K, N₂ {g(cr['nitrogen'][0])} K.", "c_critical")]),

        slide("e1a", "example", "Example 1: a warm tyre", 2,
              ("the book's example: the tyre volume and the air inside stay the same.", "will the pressure go up or "
               "down? (Up.)", "p/T stays constant."),
              [T(f"A tyre at absolute pressure ${tr['p0']}$ Pa warms from {tr['T0C']} °C to {tr['TfC']} °C."),
               T("No air leaks and the volume does not change. Find the new pressure.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("convert to kelvins first; Celsius ratios give nonsense.", "what if we used °C? (Nearly double the "
               "pressure: wrong.)", "kelvins!"),
              [EQ(f"T_0 = {tr['T0']}\\;\\mathrm{{K}},\\qquad T_f = {tr['Tf']}\\;\\mathrm{{K}}"),
               EQ(f"p_f = p_0\\frac{{T_f}}{{T_0}} = ({tr['p0']})\\frac{{{tr['Tf']}}}{{{tr['T0']}}} = {tr['pf']}"
                  "\\;\\mathrm{Pa}", answer=True)]),
        slide("e2a", "example", "Example 2: one breath", 2,
              ("the book's example: a breath of air at 0 °C and 1 atm (standard conditions).", "thousands, millions, "
               "or more? (Far more.)", "N = pV/(k_BT)."),
              [T(f"How many molecules are in a {br['V']} mL breath of air at {br['T']} K and ${br['p']}$ Pa?")]),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"that is about ${br['Ncm3']}$ molecules in every cubic centimetre.", "why so many? (Molecules are "
               "tiny.)", "convert mL to m³ first."),
              [EQ(f"V = {br['V']}\\;\\mathrm{{mL}} = {br['Vm']}\\;\\mathrm{{m^3}}"),
               EQ(f"N = \\frac{{pV}}{{k_BT}} = \\frac{{({br['p']})({br['Vm']})}}{{({br['kB']})({br['T']})}}"),
               EQ(f"N = {br['N']}", answer=True)]),
        slide("e3a", "example", "Example 3: density of air", 2,
              ("the book's example: dry air is a mix, so use a weighted molar mass.", "is hot air lighter or heavier "
               "than cold air? (Lighter.)", "ρ = nM/V."),
              [T(f"Dry air: {g(100 * data(2)['air']['frac']['N2'])} % N₂, {g(100 * data(2)['air']['frac']['O2'])} % O₂, "
                 f"{g(100 * data(2)['air']['frac']['Ar'])} % Ar."),
               T(f"Find its density at {ar['T']} K and ${ar['p']}$ Pa,"),
               T(f"and inside a hot air balloon at {ar['ThC']} °C.")]),
        slide("e3b", "example", "Example 3: cold air", 3,
              ("take 1 m³ of air: the mass in it is the density.", f"where does {ar['M']} g/mol come from? "
               f"(Mostly nitrogen at {ar['MN']}.)", "M → n → m."),
              [EQ(f"M = ({ar['fN']})({ar['MN']}) + ({ar['fO']})({ar['MO']}) + ({ar['fA']})({ar['MA']}) = {ar['M']}"
                  "\\;\\mathrm{g/mol}"),
               EQ(f"n = \\frac{{pV}}{{RT}} = \\frac{{({ar['p']})(1\\;\\mathrm{{m^3}})}}{{({ar['R']})({ar['T']})}} = {ar['n']}"
                  "\\;\\mathrm{mol}"),
               EQ(f"m = nM = ({ar['n']})({ar['Mr']}) = {ar['m']}\\;\\mathrm{{g}}"),
               T(f"{ar['m']} g = {ar['rho']} kg in 1 m³:"),
               EQ(f"\\rho = {ar['rho']}\\;\\mathrm{{kg/m^3}}", answer=True)]),
        slide("e3c", "example", "Example 3: hot air", 2,
              ("same pressure, so density goes as 1/T.", "why does the balloon rise? (Its air is less dense than the "
               "air outside.)", "ρ ∝ 1/T at fixed p."),
              [EQ(f"T_{{hot}} = {ar['ThC']} + {data(2)['const']['K_add']} = {ar['Th']}\\;\\mathrm{{K}}"),
               EQ(f"\\rho_{{hot}} = \\rho\\,\\frac{{T}}{{T_{{hot}}}} = ({ar['rho']})\\frac{{{ar['T']}}}{{{ar['Th']}}} "
                  f"= {ar['rho2']}\\;\\mathrm{{kg/m^3}}", answer=True)]),

        slide("y01", "example", "Your turn: a vitamin tablet", 2,
              ("from the book's in-text exercise.", "milligrams to kilograms or grams? (Grams: M is in g/mol.)",
               "n = m/M, then N = nN_A."),
              [T(f"A tablet holds {ni['m']} mg of niacin (molar mass {ni['M']} g/mol)."),
               T("How many moles and how many molecules is that?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("even a tiny tablet holds an enormous number of molecules.", "is that more than the people on Earth? "
               "(By far.)", "moles first."),
              [EQ(f"n = \\frac{{m}}{{M}} = \\frac{{{ni['mg']}\\;\\mathrm{{g}}}}{{{ni['M']}\\;\\mathrm{{g/mol}}}} = {ni['n']}\\;\\mathrm{{mol}}"),
               EQ(f"N = nN_A = ({ni['n']})({ni['NA']}) = {ni['N']}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: where pressure and temperature come from, molecule by molecule.", "what is R? (N_A k_B.)",
               "pV = Nk_BT = nRT."),
              [T("$pV = Nk_BT = nRT$, with absolute $p$ and $T$ in kelvins."),
               T("$N = nN_A$; $n = m/M$; $R = N_Ak_B$."),
               T("Real gases depart from ideal when molecules are close.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples and the exercise are "
               "the book's. The book once prints Avogadro's number with the wrong sign of the exponent.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Apply the ideal gas law to situations involving the pressure, volume, temperature, and the number "
                   "of molecules of a gas.",
                   "Use the unit of moles in relation to numbers of molecules, and molecular and macroscopic masses.",
                   "Explain the ideal gas law in terms of moles rather than numbers of molecules.",
                   "Apply the van der Waals gas law to situations where the ideal gas law is inadequate."],
                  slides,
                  [claim("c_ideal", "An ideal gas obeys pV = N k_B T with absolute pressure and kelvin temperature; for "
                                    "a fixed amount p1V1/T1 = p2V2/T2."),
                   claim("c_mole", "N = n N_A; pV = nRT with R = N_A k_B; molar mass M is the mass of one mole."),
                   claim("c_vdw", "The van der Waals equation corrects the ideal gas law for molecular attraction (a) "
                                  "and molecular volume (b)."),
                   claim("c_critical", "A gas above its critical temperature cannot be liquefied by pressure; the book "
                                       "tabulates critical temperatures.")],
                  [drawing("d_gas", "gas_box", "A gas: many molecules moving at random inside a container.")])
