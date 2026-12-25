"""9.5 Ohm's Law (University Physics Vol. 2, 9.5). Our own words; the carbon resistor example is the book's, the
exercise is ours, with values in assets/up2/data/ch09.json, and every number on a slide is computed below. The I-V
graphs are schematic."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "09.05"
TITLE = "Ohm's Law"


def carbon() -> dict:
    """The book's example: a carbon resistor on 9.00 V, then warmed from 20 to 60 degrees C."""
    p, a = data(9)["carbon_res"], data(9)["table"]["carbon"][1]
    r = p["V"] / (p["I_mA"] / 1000)
    dt = p["T"] - p["T0"]
    r2 = r * (1 + a * dt)
    return {"V": sf(p["V"], 3), "I": sf(p["I_mA"], 3), "Rk": sf(r / 1000, 3), "T0": sf(p["T0"], 2),
            "T": sf(p["T"], 2), "dT": sf(dt, 2), "a": sf(a, 1).replace("-", "−"), "R2k": sf(r2 / 1000, 3),
            "I2": sf(p["V"] / r2 * 1000, 3)}


def curves() -> dict:
    """Schematic I-V curves: a straight line for a resistor, and a diode that conducts beyond about 0.7 V."""
    vd = data(9)["diode_V"]
    dx = [0.025 * i for i in range(41)]
    dy = [0.0 if v < 0.45 else min(1.0, 0.002 * (math.exp(12 * (v - 0.45)) - 1)) for v in dx]
    return {"ohm": [["", [0.0, 1.0], [0.0, 0.8], "red"]], "diode": [["", dx, dy, "red"]],
            "vt": [[vd, f"{sf(vd, 1)} V"]]}


def turn() -> dict:
    """Our exercise: current through a resistor, and resistance of a lamp."""
    o = data(9)["own"]
    return {"V": sf(o["ohm_V"], 3), "R": sf(o["ohm_R"], 3), "I": sf(o["ohm_V"] / o["ohm_R"], 3),
            "V2": sf(o["ohm_V2"], 3), "I2": sf(o["ohm_I2"], 3), "R2": sf(o["ohm_V2"] / o["ohm_I2"], 3)}


def spec() -> dict:
    cb, cu, ty = carbon(), curves(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("push harder (more voltage) and more current flows.", "double the "
              "voltage across a resistor: what happens to I? (Doubles.)", "V = IR."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one simple rule, and where it fails.", "does every device obey it? (No: diodes do not.)",
               "V = IR, and its limits."),
              [T("Use Ohm's law, $V = IR$."),
               T("Recognize when Ohm's law applies and when it does not.")]),

        slide("k01", "concepts", "Ohm's law", 3,
              ("for many materials the current is proportional to the voltage; the constant is R.", "what does "
               "the graph look like? (A straight line through zero.)", "straight-line I against V."),
              [T("For an ohmic device, $I$ is proportional to $V$:", "ohm"),
               EQ("V = IR"),
               T("Its $I$–$V$ graph is a straight line through the origin.", "ohm")], diagram="d_ohmic"),
        slide("k02", "concepts", "Non-ohmic devices", 3,
              ("a diode lets current through one way only, and only beyond a small voltage.", "is R constant for "
               "a diode? (No.)", "not a straight line."),
              [T("A diode conducts only one way: forward bias (+ to its anode).", "diode"),
               T(f"Forward current rises steeply past about {cu['vt'][0][1]}.", "diode"),
               T("Its $I$–$V$ graph is curved: Ohm's law does not apply.", "diode")], diagram="d_diode"),

        slide("e1a", "example", "Example 1: a carbon resistor", 1,
              ("the book's example.", "carbon's alpha is negative: current up or down when warm? (Up.)",
               "R = V over I."),
              [T(f"A carbon resistor at {cb['T0']} °C on a {cb['V']} V battery carries {cb['I']} mA."),
               T(f"Find $R$; then the current at {cb['T']} °C ($\\alpha = {cb['a']}$ /°C).")], diagram="d_loop"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("Ohm's law, then the temperature rule, then Ohm's law again.", "is the change big? (Small.)",
               "R, new R, new I."),
              [EQ(f"R = \\frac{{V}}{{I}} = \\frac{{{cb['V']}}}{{{cb['I']}\\times 10^{{-3}}}} = {cb['Rk']}"
                  "\\;\\mathrm{k}\\Omega", answer=True),
               EQ(f"R' = {cb['Rk']}\\,[1 + ({cb['a']})({cb['dT']})] = {cb['R2k']}\\;\\mathrm{{k}}\\Omega"),
               EQ(f"I' = \\frac{{V}}{{R'}} = {cb['I2']}\\;\\mathrm{{mA}}", answer=True)]),

        slide("y01", "example", "Your turn: V = IR", 2,
              ("our own exercise.", "which form do you need each time? (I = V/R; R = V/I.)", "rearrange V = IR."),
              [T(f"(a) {ty['V']} V across {ty['R']} Ω: find $I$."),
               T(f"(b) A lamp draws {ty['I2']} A at {ty['V2']} V: find $R$.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("same law, rearranged.", "units check: volts over ohms? (Amperes.)", "I = V/R; R = V/I."),
              [EQ(f"I = \\frac{{V}}{{R}} = \\frac{{{ty['V']}}}{{{ty['R']}}} = {ty['I']}\\;\\mathrm{{A}}", answer=True),
               EQ(f"R = \\frac{{V}}{{I}} = \\frac{{{ty['V2']}}}{{{ty['I2']}}} = {ty['R2']}\\;\\Omega", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the power used in a resistor.", "what makes a device ohmic? (I proportional to V.)",
               "V = IR."),
              [T("Ohm's law: $V = IR$ for ohmic devices."),
               T("Ohmic: straight-line $I$–$V$ graph; a diode is non-ohmic.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 is the book's; the exercise is "
               "ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe Ohm's law.", "Recognize when Ohm's law applies and when it does not."],
                  slides,
                  [claim("ohm", "For an ohmic material the current is proportional to the voltage, V = IR, and the "
                                "I-V graph is a straight line through the origin."),
                   claim("diode", "A diode conducts in one direction only, with current rising steeply beyond a small "
                                  "forward voltage; it does not obey Ohm's law.")],
                  [drawing("d_ohmic", "graph", "Current against voltage for an ohmic resistor (schematic).",
                           curves=cu["ohm"], xlabel="$V$", ylabel="$I$", xticks=[], yticks=[]),
                   drawing("d_diode", "graph", "Current against voltage for a diode (schematic).",
                           curves=cu["diode"], xlabel="$V$", ylabel="$I$", xticks=cu["vt"], yticks=[]),
                   drawing("d_loop", "e_circuit", "A battery and one resistor.", mode="resistor",
                           labels=["$R$", "$I$"], battery="$V$")])
