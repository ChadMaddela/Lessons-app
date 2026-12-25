"""17.3 Speed of Sound (OpenStax 17.3). Our own words and drawings. Book values come from
assets/up1/data/ch17.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "17.03"
TITLE = "Speed of Sound"


def air_check() -> dict:
    """The ideal-gas speed sqrt(gamma R T / M) at room temperature, against 331 sqrt(T / 273)."""
    a = data(17)["air"]
    TK = a["T0"] + a["T_room_C"]
    v_gas = math.sqrt(a["gamma"] * a["R"] * TK / a["M"])
    v_rule = a["v0"] * math.sqrt(TK / a["T0"])
    return {"g": g(a["gamma"]), "R": g(a["R"]), "M": g(a["M"]), "TC": g(a["T_room_C"]), "TK": g(TK),
            "v0": g(a["v0"]), "T0": g(a["T0"]), "vg": sf(v_gas, 3), "vr": sf(v_rule, 3), "v_raw": v_gas}


def hearing() -> dict:
    """The book's example: at 30.0 C, v = 331 sqrt(T / 273); the wavelengths of 20 Hz and 20 kHz are v / f."""
    a, w = data(17)["air"], data(17)["wavelengths"]
    TK = a["T0"] + w["T_C"]
    v = a["v0"] * math.sqrt(TK / a["T0"])
    return {"TC": sf(w["T_C"], 3), "TK": g(TK), "v": sf(v, 4), "flo": g(w["f_lo"]), "fhi": g(w["f_hi"]),
            "llo": sf(v / w["f_lo"], 3), "lhi": sf(v / w["f_hi"] * 100, 3)}


def thunder(v: float) -> dict:
    """Our exercise: thunder heard t seconds after the flash; light arrives at once, so d = v t."""
    t = data(17)["own"]["thunder_t"]
    return {"t": sf(t, 3), "v": sf(v, 3), "d": sf(v * t, 3), "dk": sf(v * t / 1000, 3)}


def spec() -> dict:
    ac, hr = air_check(), hearing()
    th = thunder(float(ac["vg"]))
    sp = data(17)["speeds"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("you see lightning before you hear the thunder: light is fast, sound is "
              "slow.", "does sound go faster in air or in steel? (Steel.)", "the medium sets the speed."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one relation, v = fλ, and what sets v.", "if you shout higher, does the sound reach the wall sooner? "
               "(No: same speed.)", "v depends on the medium."),
              [T("Relate the speed, frequency and wavelength of sound."),
               T("Find the speed of sound in a fluid, a solid and a gas."),
               T("Describe how the speed in air changes with temperature.")]),

        slide("k01", "concepts", "Speed, frequency and wavelength", 3,
              ("the source sets f; the medium sets v; the wavelength follows.", "two notes in the same room: "
               "which has the longer wavelength, the high one or the low one? (The low one.)", "v = fλ."),
              [EQ("v = f\\lambda"),
               T("All sounds in one medium travel at the same speed.", "c_vfl"),
               T("So a lower note has a longer wavelength.", "c_vfl")]),
        slide("k02", "concepts", "What sets the speed", 3,
              ("same pattern as a string: stiffness over inertia.", "steel is dense; why is sound fast in it? (It is "
               "far stiffer still.)", "v = √(stiffness/density)."),
              [T("In a fluid:", "c_media"),
               EQ("v = \\sqrt{\\frac{\\beta}{\\rho}}"),
               T("In a solid rod:", "c_media"),
               EQ("v = \\sqrt{\\frac{Y}{\\rho}}"),
               T("β: bulk modulus; $Y$: Young's modulus; ρ: density.", "c_media")]),
        slide("k03", "concepts", "Speeds in some media", 2,
              ("the book's table; values in m/s.", "why is helium faster than air? (Its molecules are lighter.)",
               "stiffer and lighter: faster."),
              [T(f"Air at the freezing point: {g(sp['air'])} m/s. Helium: {g(sp['helium'])} m/s.", "c_table"),
               T(f"Water: {g(sp['water'])} m/s. Steel: {g(sp['steel'])} m/s.", "c_table"),
               T("Gases are slowest, solids fastest.", "c_table")]),
        slide("k04", "concepts", "Sound in a gas", 3,
              ("in a gas the speed depends on temperature: hotter molecules move faster.", "is sound faster on a hot "
               "day or a cold one? (Hot.)", "v grows with √T."),
              [EQ("v = \\sqrt{\\frac{\\gamma R T}{M}}"),
               T(f"γ: ratio of specific heats ({ac['g']} for air); $R$: gas constant; $T$ in kelvin; $M$: molar mass (kg/mol).", "c_gas"),
               T("For air:", "c_gas"),
               EQ(f"v = ({ac['v0']}\\;\\mathrm{{m/s}})\\sqrt{{\\frac{{T}}{{{ac['T0']}\\;\\mathrm{{K}}}}}}")]),

        slide("e1a", "example", "Example 1: room air", 2,
              ("our own check that the gas formula and the rule for air agree.", f"what is {ac['TC']} °C in kelvin? "
               f"(Add {ac['T0']}: {ac['TK']} K.)", "T in kelvin."),
              [T(f"Air: γ = {ac['g']}, $M$ = {ac['M']} kg/mol, $R$ = {ac['R']} J/(mol·K)."),
               T(f"Find the speed of sound at {ac['TC']} °C both ways.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("both routes give the same speed, to the digits shown.", "why kelvin and not °C? (The formula needs absolute "
               "temperature.)", "two routes, one answer."),
              [EQ(f"v = \\sqrt{{\\frac{{({ac['g']})({ac['R']})({ac['TK']})}}{{{ac['M']}}}}} = {ac['vg']}"
                  "\\;\\mathrm{m/s}", answer=True),
               EQ(f"v = {ac['v0']}\\sqrt{{\\frac{{{ac['TK']}}}{{{ac['T0']}}}}} = {ac['vr']}\\;\\mathrm{{m/s}}",
                  answer=True)]),
        slide("e2a", "example", "Example 2: the range of hearing", 2,
              ("the book's example: the longest and shortest wavelengths we hear.", "which wavelength is longer: "
               f"{hr['flo']} Hz or {hr['fhi']} Hz? (The {hr['flo']} Hz one.)", "speed first, then λ = v/f."),
              [T(f"The air is at {hr['TC']} °C."),
               T(f"Find the speed of sound, and the wavelengths of {hr['flo']} Hz and {hr['fhi']} Hz sounds.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("from the height of a building to the width of a fingernail.", "why can a small speaker not "
               "make deep bass well? (The wavelength is far bigger than the speaker.)", "λ = v/f."),
              [EQ(f"v = {ac['v0']}\\sqrt{{\\frac{{{hr['TK']}}}{{{ac['T0']}}}}} = {hr['v']}\\;\\mathrm{{m/s}}",
                  answer=True),
               EQ(f"\\lambda = \\frac{{{hr['v']}}}{{{hr['flo']}}} = {hr['llo']}\\;\\mathrm{{m}}", answer=True),
               EQ(f"\\lambda = \\frac{{{hr['v']}}}{{{hr['fhi']}}} = {hr['lhi']}\\;\\mathrm{{cm}}", answer=True)]),

        slide("y01", "example", "Your turn: how far is the storm?", 2,
              ("our own exercise. Light arrives almost at once; only the sound takes time.", "if the delay doubles, "
               "what happens to the distance? (It doubles.)", "d = vt."),
              [T(f"You hear thunder {th['t']} s after the flash."),
               T(f"The air is at {ac['TC']} °C. How far away is the lightning?")]),
        slide("y02", "example", "Your turn: answer", 2,
              (f"a handy rule: about {sf(1000 / float(th['v']), 2)} s of delay per kilometre.", "would the answer change in winter? (Slightly: "
               "sound is slower in cold air.)", "d = vt."),
              [EQ(f"d = vt = ({th['v']})({th['t']}) = {th['d']}\\;\\mathrm{{m}} = {th['dk']}\\;\\mathrm{{km}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: how loud a sound is.", "does a higher note travel faster? (No.)", "v = fλ; the medium sets v."),
              [T("$v = f\\lambda$; the medium sets $v$."),
               T("Fluid: $\\sqrt{\\beta/\\rho}$; solid: $\\sqrt{Y/\\rho}$; gas: $\\sqrt{\\gamma RT/M}$."),
               T(f"Air: $v = {ac['v0']}\\sqrt{{T/{ac['T0']}}}$ m/s, $T$ in kelvin.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 2 and the table are the book's; "
               "example 1 and the exercise are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the relationship between wavelength and frequency of sound.",
                   "Determine the speed of sound in different media.",
                   "Derive the equation for the speed of sound in air.",
                   "Determine the speed of sound in air for a given temperature."],
                  slides,
                  [claim("c_vfl", "The speed of sound is v = f lambda; in a given medium all frequencies travel at "
                                  "the same speed."),
                   claim("c_media", "In a fluid v = sqrt(beta / rho); in a solid rod v = sqrt(Y / rho)."),
                   claim("c_table", "The book's table lists the speed of sound in air, helium, water and steel."),
                   claim("c_gas", f"In an ideal gas v = sqrt(gamma R T / M); for air v = {ac['v0']} sqrt(T / "
                                  f"{ac['T0']} K) m/s.")],
                  [])
