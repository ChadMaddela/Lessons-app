"""9.4 Resistivity and Resistance (University Physics Vol. 2, 9.4). Our own words; the copper wire and tungsten filament
examples and the resistivity table are the book's, the exercise is ours, with values in assets/up2/data/ch09.json, and
every number on a slide is computed below. The book's E = 5.07e-5 V/m comes from its rounded J; unrounded it is
5.08e-5 V/m."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "09.04"
TITLE = "Resistivity and Resistance"


def table() -> dict:
    """A few rows of the book's resistivity table at 20 degrees C."""
    t = data(9)["table"]
    return {k: {"rho": sci(t[k][0], 2 if k == "carbon" else 3),
                "a": sf(t[k][1], 1 if k == "carbon" else 2).replace("-", "−")} for k in ("silver", "copper", "aluminum", "nichrome",
                                                                      "carbon")}


def cuwire() -> dict:
    """The book's example: 5.00 m of 12-gauge copper carrying 10 mA."""
    p, rho = data(9)["cuwire"], data(9)["table"]["copper"][0]
    a = math.pi * (p["d_mm"] / 2000) ** 2
    i = p["I_mA"] / 1000
    j = i / a
    r = rho * p["L"] / a
    return {"L": sf(p["L"], 3), "d": sf(p["d_mm"], 4), "I": sf(p["I_mA"], 3), "rho": sci(rho, 3), "A": sci(a, 3),
            "J": sci(j, 3), "R": sf(r, 3), "E": sci(rho * j, 3)}


def filament() -> dict:
    """The book's example: a tungsten filament heated from 20 to 2850 degrees C."""
    p, a = data(9)["filament"], data(9)["table"]["tungsten"][1]
    dt = p["T"] - p["T0"]
    return {"R0": sf(p["R0"], 3), "T0": sf(p["T0"], 2), "T": sf(p["T"], 3), "dT": sf(dt, 3), "a": sci(a, 2),
            "R": sf(p["R0"] * (1 + a * dt), 2)}


def turn() -> dict:
    """Our exercise: a long aluminum wire, then warmed."""
    o, (rho, a) = data(9)["own"], data(9)["table"]["aluminum"]
    area = math.pi * (o["al_d_mm"] / 2000) ** 2
    r0 = rho * o["al_L"] / area
    dt = o["al_T"] - 20.0
    return {"L": sf(o["al_L"], 3), "d": sf(o["al_d_mm"], 3), "rho": sci(rho, 3), "A": sci(area, 3), "R0": sf(r0, 3),
            "T": sf(o["al_T"], 3), "dT": sf(dt, 3), "a": sf(a, 2), "R": sf(r0 * (1 + a * dt), 3)}


def spec() -> dict:
    tb, cw, fl, ty = table(), cuwire(), filament(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("some materials let current through easily; others fight it.", "why are "
              "wires made of copper? (Low resistivity.)", "how hard current is pushed."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("resistivity belongs to the material; resistance belongs to the object.", "a long thin wire: more "
               "or less resistance? (More.)", "material vs object."),
              [T("Tell resistivity from resistance."),
               T("Find the resistance of a wire from its length, area and material."),
               T("Find how resistance changes with temperature.")]),

        slide("k01", "concepts", "Resistivity", 3,
              ("a field drives a current density; the material decides how much.", "good conductor: big or small "
               "rho? (Small.)", "rho: the material's opposition."),
              [T("In a conductor the current density follows the field:", "resist"),
               EQ("E = \\rho J, \\qquad \\sigma = \\frac{1}{\\rho}"),
               T("$E$: electric field (V/m); $\\rho$: resistivity (Ω·m); $\\sigma$: conductivity.", "resist")]),
        slide("k02", "concepts", "Resistance", 3,
              ("longer wire: more opposition; thicker wire: less.", "double the length? (Double R.)",
               "R = rho L over A."),
              [T("Resistance of a wire of length $L$ and area $A$:", "res"),
               EQ("R = \\frac{\\rho L}{A}, \\qquad R = \\frac{V}{I}"),
               T("Unit: ohm, $1\\ \\Omega = 1\\ \\mathrm{V/A}$.", "res")], diagram="d_wire"),
        slide("k03", "concepts", "Some resistivities", 2,
              ("the book's table at room temperature; metals are tiny, carbon far larger.", "which is the best "
               "conductor here? (Silver.)", "small rho conducts well."),
              [T(f"Silver ${tb['silver']['rho']}$, copper ${tb['copper']['rho']}$, aluminum "
                 f"${tb['aluminum']['rho']}$ Ω·m.", "table"),
               T(f"Nichrome ${tb['nichrome']['rho']}$, carbon ${tb['carbon']['rho']}$ Ω·m.", "table")]),
        slide("k04", "concepts", "Temperature", 3,
              ("hot metal atoms shake more and get in the electrons' way.", "carbon's alpha is negative: what does "
               "that mean? (R drops as it warms.)", "hotter metal, more R."),
              [T("Resistance changes with temperature (α: temperature coefficient):", "temp"),
               EQ("R = R_0(1 + \\alpha\\,\\Delta T)"),
               T(f"Copper α = {tb['copper']['a']} /°C; carbon α = {tb['carbon']['a']} /°C.", "temp")]),

        slide("e1a", "example", "Example 1: a copper wire", 1,
              ("the book's example.", "guess: is the resistance big or small? (Small.)", "J, R, then E."),
              [T(f"A copper wire is {cw['L']} m long, diameter {cw['d']} mm, and carries {cw['I']} mA."),
               T(f"$\\rho = {cw['rho']}$ Ω·m. Find $J$, $R$ and $E$.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("area first; then three short formulas.", "why is E so small? (Copper conducts very well.)",
               "area first."),
              [EQ(f"A = \\pi r^2 = {cw['A']}\\;\\mathrm{{m^2}}, \\qquad J = \\frac{{I}}{{A}} = {cw['J']}"
                  "\\;\\mathrm{A/m^2}", answer=True),
               EQ(f"R = \\frac{{\\rho L}}{{A}} = \\frac{{({cw['rho']})({cw['L']})}}{{{cw['A']}}} = {cw['R']}"
                  "\\;\\Omega", answer=True),
               EQ(f"E = \\rho J = {cw['E']}\\;\\mathrm{{V/m}}", answer=True)]),
        slide("e2a", "example", "Example 2: a hot filament", 1,
              ("the book's example: a lamp filament glows white hot.", "will R go up or down? (Up, a lot.)",
               "R0 times one plus alpha delta T."),
              [T(f"A tungsten filament has $R_0$ = {fl['R0']} Ω at {fl['T0']} °C."),
               T(f"It is heated to {fl['T']} °C; $\\alpha = {fl['a']}$ /°C. Find $R$.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("temperature change first.", "why does a bulb draw more current when first switched on? (Cold "
               "filament, low R.)", "delta T first."),
              [EQ(f"\\Delta T = {fl['T']} - {fl['T0']} = {fl['dT']}\\;^\\circ\\mathrm{{C}}"),
               EQ(f"R = {fl['R0']}\\,[1 + ({fl['a']})({fl['dT']})] = {fl['R']}\\;\\Omega", answer=True)]),

        slide("y01", "example", "Your turn: aluminum wire", 2,
              ("our own exercise; table values for aluminum.", "what do you find first? (The area.)",
               "same two formulas."),
              [T(f"An aluminum wire is {ty['L']} m long, diameter {ty['d']} mm."),
               T(f"$\\rho = {ty['rho']}$ Ω·m, $\\alpha = {ty['a']}$ /°C."),
               T(f"Find $R$ at 20 °C, then at {ty['T']} °C.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("warmer wire, more resistance.", "is the rise big? (Noticeable.)", "area, R, then heat it."),
              [EQ(f"A = {ty['A']}\\;\\mathrm{{m^2}}, \\qquad R_0 = \\frac{{\\rho L}}{{A}} = {ty['R0']}\\;\\Omega",
                  answer=True),
               EQ(f"R = {ty['R0']}\\,[1 + ({ty['a']})({ty['dT']})] = {ty['R']}\\;\\Omega", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: Ohm's law, the link between V, I and R.", "material or object: which is rho? (Material.)",
               "R = rho L over A."),
              [T("$E = \\rho J$; $\\sigma = 1/\\rho$."),
               T("$R = \\rho L/A$; $1\\ \\Omega = 1\\ \\mathrm{V/A}$."),
               T("$R = R_0(1 + \\alpha\\,\\Delta T)$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 and 2 and the table are the "
               "book's; the exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Differentiate between resistance and resistivity.", "Define the term conductivity.",
                   "State the relationship between resistance of a resistor and its length, cross-sectional area, "
                   "and resistivity.",
                   "State the relationship between resistivity and temperature."],
                  slides,
                  [claim("resist", "In a conductor E = rho J; the resistivity rho is a property of the material and the "
                                   "conductivity is sigma = 1/rho."),
                   claim("res", "The resistance of a uniform wire is R = rho L / A, and R = V/I; one ohm is one volt "
                                "per ampere."),
                   claim("table", "At 20 degrees C silver, copper and aluminum have resistivities near 1e-8 ohm m; "
                                  "nichrome and carbon are much higher."),
                   claim("temp", "Resistance varies with temperature as R = R0(1 + alpha delta T); carbon has a "
                                 "negative alpha.")],
                  [drawing("d_wire", "e_circuit", "A wire of length L and cross-sectional area A carrying current I.",
                           mode="wire", labels=["$L$", "$A$", "$I$", ""])])
