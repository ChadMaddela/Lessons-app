"""2.3 Pressure, Temperature, and RMS Speed (University Physics Vol. 2, 2.3). Our own words and drawings. Book
values come from assets/up2/data/ch02.json; every number on a slide is computed below. Like the book we add 273 for
kelvins and take 1 atm = 1.01 x 10^5 Pa."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g


ID = "02.03"
TITLE = "Pressure, Temperature, and RMS Speed"


def nitrogen() -> dict:
    """The book's example: mean kinetic energy (3/2) k_B T at T, and v_rms = sqrt(3 k_B T / m) for N2 with
    m = M / N_A."""
    e, c, mm = data(2)["ke"], data(2)["const"], data(2)["molar"]["N2"]
    t = e["T_C"] + c["K_add"]
    m = mm * 1e-3 / c["NA"]
    k = 1.5 * c["kB"] * t
    return {"TC": sf(e["T_C"], 3), "T": g(t), "kB": sci(c["kB"], 3), "M": sf(mm, 3), "NA": sci(c["NA"], 3),
            "m": sci(m, 3), "K": sci(k, 3), "v": sf(math.sqrt(3 * c["kB"] * t / m), 3)}


def helium() -> dict:
    """The book's example: the temperature at which helium's v_rms equals escape speed, T = m v^2 / (3 k_B)."""
    h, c, mm = data(2)["helium"], data(2)["const"], data(2)["molar"]["He"]
    m = mm * 1e-3 / c["NA"]
    v = h["v_esc_kms"] * 1e3
    return {"v": sf(h["v_esc_kms"], 3), "vm": sci(v, 3), "M": sf(mm, 3), "m": sci(m, 3), "kB": sci(c["kB"], 3),
            "v2": sci(v ** 2, 3), "T": sci(m * v ** 2 / (3 * c["kB"]), 3)}


def humidity() -> dict:
    """The book's example: relative humidity = vapour pressure at the dew point / vapour pressure at the air
    temperature, from the book's table."""
    h, vp = data(2)["humid"], data(2)["vapor"]
    a, b = vp[str(h["dew_C"])], vp[str(h["T_C"])]
    return {"T": g(h["T_C"]), "dew": g(h["dew_C"]), "pa": g(a), "pb": g(b), "rh": sf(100 * a / b, 3),
            "lo": g(h["comfort"][0]), "hi": g(h["comfort"][1])}


def argon() -> dict:
    """The book's example: argon at T and 1 atm; v_rms = sqrt(3RT/M), mean free path lambda = k_B T /
    (4 sqrt2 pi r^2 p), mean free time tau = lambda / v_rms."""
    a, c = data(2)["argon"], data(2)["const"]
    v = math.sqrt(3 * c["R"] * a["T"] / a["M"])
    lam = c["kB"] * a["T"] / (4 * math.sqrt(2) * math.pi * a["r"] ** 2 * c["atm"])
    return {"M": g(a["M"]), "T": g(a["T"]), "r": sci(a["r"], 3), "R": sf(c["R"], 3), "p": sci(c["atm"], 3),
            "kB": sci(c["kB"], 3), "v": sf(v, 3), "lam": sci(lam, 3), "tau": sci(lam / v, 3)}


def oxygen() -> dict:
    """Our exercise: v_rms of O2 at T, sqrt(3RT/M) with M in kg/mol."""
    o, c, mm = data(2)["own"], data(2)["const"], data(2)["molar"]["O2"]
    t, m = o["o2_T"], mm / 1000
    return {"T": g(t), "R": sf(c["R"], 3), "M": g(m), "v": sf(math.sqrt(3 * c["R"] * t / m), 3), "MO": sf(mm, 3)}


def spec() -> dict:
    n2, he, hu, ar, ox = nitrogen(), helium(), humidity(), argon(), oxygen()
    slides = [
        slide("s01", "intro", TITLE, 2, ("air molecules in this room hit your skin trillions of trillions of times a second; together "
              "those hits are air pressure.", "how fast do you think an air molecule moves? (Faster than a jet.)",
              "pressure = molecular hits."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("we connect what one molecule does to what a gauge or thermometer reads.", "what does temperature "
               "measure, molecule by molecule? (Average kinetic energy.)", "T ↔ ½mv²."),
              [T("Relate pressure and temperature to molecular motion."),
               T("Find mean kinetic energy and rms speed."),
               T("Work with gas mixtures, humidity and mean free path.")]),

        slide("k01", "concepts", "Pressure from collisions", 3,
              ("each bounce reverses the molecule's x-velocity, so it pushes on the wall with momentum 2mv_x. Many "
               "bounces per second make a steady force.", "a faster molecule: more or less push? (More, and more "
               "often.)", "bounces → force → pressure."),
              [T("A molecule bouncing off a wall gives the wall momentum $2mv_x$.", "c_pressure"),
               T("$\\langle v^2\\rangle$: the average of $v^2$ over all molecules.", "c_pressure"),
               T("Adding up all molecules in a box of volume $V$:", "c_pressure"),
               EQ("pV = \\tfrac{1}{3}Nm\\langle v^2\\rangle")], diagram="d_wall"),
        slide("k02", "concepts", "Temperature measures kinetic energy", 3,
              ("compare with pV = Nk_BT: temperature measures the average kinetic energy of the molecules.", "at the "
               "same T, do light and heavy molecules have the same average KE? (Yes.)", "K̄ = (3/2)k_BT."),
              [EQ("\\bar K = \\tfrac{1}{2}m\\langle v^2\\rangle = \\tfrac{3}{2}k_BT"),
               T("Monatomic gas, internal energy:", "c_ke"),
               EQ("E_{\\mathrm{int}} = \\tfrac{3}{2}Nk_BT = \\tfrac{3}{2}nRT")]),
        slide("k03", "concepts", "RMS speed", 3,
              ("rms = square root of the mean of the squares, a typical molecular speed.", "lighter molecules at the "
               "same T: faster or slower? (Faster.)", "v_rms = √(3RT/M)."),
              [EQ("v_{\\mathrm{rms}} = \\sqrt{\\langle v^2\\rangle} = \\sqrt{\\frac{3k_BT}{m}} = \\sqrt{\\frac{3RT}{M}}"),
               T("$m$: mass of one molecule; $M$: molar mass in kg/mol.", "c_rms")]),
        slide("k04", "concepts", "Mixtures and humidity", 3,
              ("each gas in a mix pushes as if it were alone; humidity compares water vapour with the most water vapour "
               "that can exist at that temperature.", "at the dew point, what is the humidity? (100 %.)", "partial pressures add."),
              [T("Dalton's law: total pressure = sum of partial pressures.", "c_dalton"),
               T("Relative humidity:", "c_humid"),
               EQ("\\mathrm{RH} = \\frac{p_{\\mathrm{water}}}{p_{\\mathrm{vapour}}(T)}\\times100\\%"),
               T(f"Vapour pressure of water: {hu['pa']} Pa at {hu['dew']} °C, {hu['pb']} Pa at {hu['T']} °C.", "c_humid")]),
        slide("k05", "concepts", "Mean free path", 3,
              ("molecules are fast but keep bumping into each other, so they wander slowly. λ is the average distance "
               "between bumps.", "higher pressure: longer or shorter λ? (Shorter.)", "λ ∝ T/p."),
              [EQ("\\lambda = \\frac{k_BT}{4\\sqrt{2}\\,\\pi r^2 p}"),
               EQ("\\tau = \\frac{\\lambda}{v_{\\mathrm{rms}}}"),
               T("$r$: radius of a molecule; τ: mean free time.", "c_free")]),

        slide("e1a", "example", "Example 1: nitrogen at room temperature", 2,
              ("the book's example.", "faster or slower than sound in air? (About one and a half times faster.)", "K̄ first, then v_rms."),
              [T(f"Find the average kinetic energy of a gas molecule at {n2['TC']} °C,"),
               T(f"and the rms speed of a nitrogen molecule (N₂, $M$ = {n2['M']} g/mol).")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("the kinetic energy is the same for any gas at this T; the speed depends on the mass.", "would oxygen "
               "be faster? (Slower: heavier.)", "m = M/N_A."),
              [EQ(f"\\bar K = \\tfrac{{3}}{{2}}({n2['kB']})({n2['T']}) = {n2['K']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"m = \\frac{{M}}{{N_A}} = \\frac{{{n2['M']}\\times10^{{-3}}}}{{{n2['NA']}}} = {n2['m']}"
                  "\\;\\mathrm{kg}"),
               EQ(f"v_{{\\mathrm{{rms}}}} = \\sqrt{{\\frac{{3({n2['kB']})({n2['T']})}}{{{n2['m']}}}}} = {n2['v']}"
                  "\\;\\mathrm{m/s}", answer=True)]),
        slide("e2a", "example", "Example 2: helium escaping", 2,
              ("the book's example: why Earth has almost no helium in its air.", "will the temperature be hundreds or "
               "thousands of kelvins? (Guess.)", "set v_rms = v_esc."),
              [T(f"Escape speed from Earth, high in the atmosphere, is {he['v']} km/s."),
               T("At what temperature would helium atoms have this rms speed?")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the real upper air is far colder, but some atoms are much faster than v_rms, so helium slowly leaks "
               "away.", "why not oxygen too? (Heavier, slower.)", "T = mv²/(3k_B)."),
              [EQ(f"m = \\frac{{{he['M']}\\times10^{{-3}}}}{{{n2['NA']}}} = {he['m']}\\;\\mathrm{{kg}}"),
               EQ(f"v^2 = ({he['vm']})^2 = {he['v2']}\\;\\mathrm{{m}}^2/\\mathrm{{s}}^2"),
               EQ(f"T = \\frac{{mv^2}}{{3k_B}} = \\frac{{({he['m']})({he['v2']})}}{{3({he['kB']})}}"),
               EQ(f"T = {he['T']}\\;\\mathrm{{K}}", answer=True)]),
        slide("e3a", "example", "Example 3: relative humidity", 2,
              ("the book's example: at the dew point the water vapour in the air is just saturated.", "is the air "
               "dry or humid? (Guess.)", "use the vapour-pressure table."),
              [T(f"Air is at {hu['T']} °C and its dew point is {hu['dew']} °C."),
               T("Find the relative humidity.")]),
        slide("e3b", "example", "Example 3: solution", 2,
              ("the actual water pressure is the vapour pressure at the dew point.", f"comfortable indoors? (Yes, "
               f"between {hu['lo']} % and {hu['hi']} %.)", "ratio of two table values."),
              [EQ(f"\\mathrm{{RH}} = \\frac{{{hu['pa']}}}{{{hu['pb']}}}\\times100\\% = {hu['rh']}\\%", answer=True)]),
        slide("e4a", "example", "Example 4: argon collisions", 2,
              ("the book's example.", "nanoseconds or less? (Much less.)", "v_rms, then λ, then τ."),
              [T(f"Argon ($M$ = {ar['M']} kg/mol, $r = {ar['r']}$ m) is at {ar['T']} K and ${ar['p']}$ Pa."),
               T("Find the mean free path and the mean free time.")]),
        slide("e4b", "example", "Example 4: solution", 3,
              ("each argon atom collides billions of times a second.", "what would happen at half the pressure? "
               "(λ and τ double.)", "τ = λ/v_rms."),
              [EQ(f"v_{{\\mathrm{{rms}}}} = \\sqrt{{\\frac{{3({ar['R']})({ar['T']})}}{{{ar['M']}}}}} = {ar['v']}"
                  "\\;\\mathrm{m/s}"),
               EQ(f"\\lambda = \\frac{{({ar['kB']})({ar['T']})}}{{4\\sqrt{{2}}\\,\\pi({ar['r']})^2({ar['p']})}} "
                  f"= {ar['lam']}\\;\\mathrm{{m}}"),
               EQ(f"\\tau = \\frac{{{ar['lam']}}}{{{ar['v']}}} = {ar['tau']}\\;\\mathrm{{s}}", answer=True)]),

        slide("y01", "example", "Your turn: oxygen", 2,
              ("our own exercise.", "faster or slower than nitrogen at the same T? (Slower.)", "v_rms = √(3RT/M)."),
              [T(f"Find the rms speed of oxygen molecules (O₂, $M$ = {ox['MO']} g/mol) at {ox['T']} K.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("remember M in kg/mol.", "what if T were four times larger? (v_rms doubles.)", "kg/mol!"),
              [EQ(f"v_{{\\mathrm{{rms}}}} = \\sqrt{{\\frac{{3({ox['R']})({ox['T']})}}{{{ox['M']}}}}} = {ox['v']}"
                  "\\;\\mathrm{m/s}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: how much heat a gas needs to warm up, and why.", "what does T measure? (Average KE.)",
               "K̄ = (3/2)k_BT; v_rms = √(3RT/M)."),
              [T("$pV = \\frac{1}{3}Nm\\langle v^2\\rangle$; $\\bar K = \\frac{3}{2}k_BT$."),
               T("$v_{\\mathrm{rms}} = \\sqrt{3RT/M}$; partial pressures add."),
               T("Mean free path $\\lambda = k_BT/(4\\sqrt{2}\\pi r^2p)$; $\\tau = \\lambda/v_{\\mathrm{rms}}$.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's; the "
               "exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the relations between microscopic and macroscopic quantities in a gas.",
                   "Solve problems involving mixtures of gases.",
                   "Solve problems involving the distance and time between a gas molecule's collisions."],
                  slides,
                  [claim("c_pressure", "A molecule bouncing elastically off a wall transfers momentum 2 m v_x; summing "
                                       "over N molecules gives pV = (1/3) N m <v^2>."),
                   claim("c_ke", "The average translational kinetic energy is (3/2) k_B T; a monatomic ideal gas has "
                                 "E_int = (3/2) N k_B T = (3/2) nRT."),
                   claim("c_rms", "v_rms = sqrt(3 k_B T / m) = sqrt(3RT/M)."),
                   claim("c_dalton", "Dalton's law: the total pressure of a mixture is the sum of the partial "
                                     "pressures."),
                   claim("c_humid", "Relative humidity is the partial pressure of water vapour divided by the vapour "
                                    "pressure at that temperature; the book tabulates the vapour pressure of water."),
                   claim("c_free", "Mean free path lambda = k_B T / (4 sqrt2 pi r^2 p); mean free time tau = lambda / "
                                   "v_rms.")],
                  [drawing("d_wall", "wall_hit", "A molecule bounces off a wall: its x-velocity reverses, so the wall "
                           "receives momentum 2mvₓ.")])
