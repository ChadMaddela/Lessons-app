"""1.3 Thermometers and Temperature Scales (University Physics Vol. 2, 1.3). Our own words and drawings. Book values
come from assets/up2/data/ch01.json; every number on a slide is computed below. The book writes 298 K for
298.15 K and, in a caption, 255.25 K for 0 F (255.37 K)."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, minus, sf, slide
from engine.up2_decks.common import gnum as g

ID = "01.03"
TITLE = "Thermometers and Temperature Scales"


def f_of_c(tc: float) -> float:
    return 9 / 5 * tc + 32


def c_of_f(tf: float) -> float:
    return 5 / 9 * (tf - 32)


def room() -> dict:
    """The book's example: room temperature 25 C in F and in K."""
    sc = data(1)["scales"]
    tc = sc["room_C"]
    return {"C": g(tc), "F": g(round(f_of_c(tc), 6)), "K": f"{tc - sc['abs_C']:.2f}", "add": f"{-sc['abs_C']:.2f}"}


def gas() -> dict:
    """Our example: a constant-volume gas thermometer, T = (p / p_TP) T_TP, then T in C."""
    sc, o = data(1)["scales"], data(1)["own"]
    T_ = o["gas_p_kPa"] / o["gas_ptp_kPa"] * sc["triple_K"]
    return {"p": sf(o["gas_p_kPa"], 3), "ptp": sf(o["gas_ptp_kPa"], 3), "TTP": f"{sc['triple_K']:.2f}",
            "T5": sf(T_, 5), "T": sf(T_, 3), "C4": sf(T_ + sc["abs_C"], 4), "C": g(round(T_ + sc["abs_C"])),
            "tpC": g(data(1)["phase"]["triple_C"]), "add": f"{-sc['abs_C']:.2f}"}


def hot_day() -> dict:
    """Our exercise: a hot day of 104 F in C and K."""
    sc, tf = data(1)["scales"], data(1)["own"]["hot_F"]
    tc = c_of_f(tf)
    return {"F": g(tf), "d": g(tf - 32), "C": sf(tc, 3), "K": f"{tc - sc['abs_C']:.2f}", "add": f"{-sc['abs_C']:.2f}"}


def scale_rows() -> list:
    """Reference points on the three scales (the figure), K from C, F from C."""
    sc = data(1)["scales"]
    a = -sc["abs_C"]

    def row(name: str, tc: float) -> list:
        return [name, minus(g(round(f_of_c(tc), 2))), minus(g(tc)), f"{tc + a:.2f}".rstrip("0").rstrip(".")]
    return [row("water boils", sc["boil_C"]), row("body", sc["body_C"]), row("water freezes", 0),
            row("absolute zero", sc["abs_C"])]


def spec() -> dict:
    rm, gs, hd = room(), gas(), hot_day()
    sc = data(1)["scales"]
    zf = c_of_f(0)
    fz = g(round(sc["freeze_K"] + sc["abs_C"], 6))
    slides = [
        slide("s01", "intro", TITLE, 2, ("a weather app may say 30 degrees or 86 degrees for the same afternoon.",
              "which scale do scientists use? (Kelvin.)", "same temperature, different numbers."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("how thermometers work, then converting between scales.", "what is special about 0 K? (Nothing can be "
               "colder.)", "°F, °C, K."),
              [T("Describe several kinds of thermometers."),
               T("Convert temperatures between the Celsius, Fahrenheit and Kelvin scales.")]),

        slide("k01", "concepts", "Thermometers", 3,
              ("every thermometer uses something that changes with temperature.", "what changes in a glass "
               "thermometer? (The liquid expands.)", "measure something that changes with T."),
              [T("Liquid in glass: the liquid expands as it warms.", "c_thermo"),
               T("Bimetallic strip: two metals expand differently, so the strip bends.", "c_thermo"),
               T("Electrical: resistance or voltage changes with temperature.", "c_thermo"),
               T("Infrared: measures the radiation an object gives off.", "c_thermo")]),
        slide("k02", "concepts", "Three scales", 3,
              (f"zero °F is {sf(zf, 3)} °C, which is {sf(zf - sc['abs_C'], 5)} K; the book's caption has a small "
               "slip here.", "where do the Celsius and Kelvin scales differ? (Only in where zero is.)",
               "same steps for °C and K."),
              [T(f"Celsius: water freezes at {fz} °C and boils at {g(sc['boil_C'])} °C.", "c_scales"),
               T("Kelvin: starts at absolute zero; same size steps as Celsius.", "c_scales"),
               T(f"Fahrenheit: smaller steps; water freezes at {g(sc['freeze_F'])} °F.", "c_scales")],
              diagram="d_scales"),
        slide("k03", "concepts", "Converting", 3,
              ("a Fahrenheit degree is 5/9 of a Celsius degree, and the zeros differ by 32.", "is a change of one degree "
               "Celsius the same as a change of one kelvin? (Yes.)", "×9/5, then +32."),
              [EQ("T_F = \\tfrac{9}{5}T_C + 32,\\qquad T_C = \\tfrac{5}{9}(T_F - 32)"),
               EQ(f"T_K = T_C + {rm['add']}"),
               EQ("\\Delta T_F = \\tfrac{9}{5}\\Delta T_C,\\qquad \\Delta T_K = \\Delta T_C")]),
        slide("k04", "concepts", "Absolute zero and the gas thermometer", 3,
              ("a gas at fixed volume has a pressure that falls in step with temperature; at absolute zero it would "
               "reach zero.", "can anything be colder than 0 K? (No.)", "T ∝ p at fixed volume."),
              [T(f"Absolute zero: 0 K = {minus(g(sc['abs_C']))} °C, the lowest possible temperature.", "c_abs"),
               T(f"Triple point of water: ice, water and vapour together, at {gs['TTP']} K ({gs['tpC']} °C).", "c_abs"),
               T("Constant-volume gas thermometer:", "c_gas"),
               EQ("T = \\frac{p}{p_{TP}}\\,T_{TP}")]),

        slide("e1a", "example", "Example 1: room temperature", 2,
              ("the book's example: physicists often call this room temperature.", "which conversion first for "
               "kelvin? (Add, no factor.)", "use the formulas."),
              [T(f"Room temperature is {rm['C']} °C."),
               T("Find it in °F and in K.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("the book rounds the kelvin value to three figures.", "why no ×9/5 for kelvin? (Same step size as "
               "Celsius.)", "°F: ×9/5 + 32; K: + 273.15.".replace("273.15", rm["add"])),
              [EQ(f"T_F = \\tfrac{{9}}{{5}}({rm['C']}) + 32 = {rm['F']}\\;^\\circ\\mathrm{{F}}", answer=True),
               EQ(f"T_K = {rm['C']} + {rm['add']} = {rm['K']}\\;\\mathrm{{K}}", answer=True)]),
        slide("e2a", "example", "Example 2: a gas thermometer", 2,
              ("our own example of the gas thermometer.", "is the gas hotter or colder than the triple point? "
               "(Hotter: higher pressure.)", "T = (p/p_TP)T_TP."),
              [T(f"A gas thermometer reads {gs['ptp']} kPa at the triple point of water."),
               T(f"Put in a pot of water, it reads {gs['p']} kPa."),
               T("Find the water's temperature in K and in °C.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              (f"this water is boiling. {gs['p']} kPa has three figures, so round to three.", "if the pressure "
               "doubled, what would T do? (Double, in kelvin.)", "ratio of pressures = ratio of kelvin temperatures."),
              [EQ(f"T = \\frac{{{gs['p']}}}{{{gs['ptp']}}}({gs['TTP']}) = {gs['T5']} \\approx {gs['T']}\\;\\mathrm{{K}}",
                  answer=True),
               EQ(f"T_C = {gs['T5']} - {gs['add']} = {gs['C4']} \\approx {gs['C']}\\;^\\circ\\mathrm{{C}}", answer=True)]),

        slide("y01", "example", "Your turn: a hot day", 2,
              ("our own exercise.", "is it hotter than body temperature? (Yes.)", "°F to °C, then K."),
              [T(f"A forecast says {hd['F']} °F."),
               T("Convert it to °C and to K.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("subtract 32 first, then scale.", "what is the common mistake? (Scaling before subtracting 32.)",
               "−32, ×5/9, + 273.15.".replace("273.15", hd["add"])),
              [EQ(f"T_C = \\tfrac{{5}}{{9}}({hd['F']} - 32) = \\tfrac{{5}}{{9}}({hd['d']}) = {hd['C']}"
                  "\\;^\\circ\\mathrm{C}", answer=True),
               EQ(f"T_K = {hd['C']} + {hd['add']} = {hd['K']}\\;\\mathrm{{K}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: why things expand when heated.", "which scale has no negative values? (Kelvin.)",
               "know the three conversions."),
              [T("$T_F = \\tfrac{9}{5}T_C + 32$; " f"$T_K = T_C + {rm['add']}$."),
               T("Kelvin starts at absolute zero; its steps equal Celsius steps."),
               T("Gas thermometer: $T = (p/p_{TP})\\,T_{TP}$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); example 1 is the book's; "
               "example 2 and the exercise are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe several different types of thermometers.",
                   "Convert temperatures between the Celsius, Fahrenheit, and Kelvin scales."],
                  slides,
                  [claim("c_thermo", "Thermometers use a physical property that changes with temperature: expansion "
                                     "of a liquid, bending of a bimetallic strip, electrical resistance, or emitted "
                                     "infrared radiation."),
                   claim("c_scales", f"The Celsius scale puts the freezing and boiling points of water at {fz} and "
                                     f"{g(sc['boil_C'])}; the Fahrenheit scale at {g(sc['freeze_F'])} and "
                                     f"{g(sc['boil_F'])}; the kelvin has the same size as the "
                                     "Celsius degree."),
                   claim("c_abs", "Absolute zero is the lowest possible temperature, 0 K; the triple point of water "
                                  f"is defined as {gs['TTP']} K."),
                   claim("c_gas", "In a constant-volume gas thermometer the temperature is proportional to the "
                                  "pressure: T = (p / p_TP) T_TP.")],
                  [drawing("d_scales", "scales", "Not to scale: reference temperatures on the Fahrenheit, Celsius and Kelvin "
                                                 "scales.", heads=["°F", "°C", "K"], rows=scale_rows())])
