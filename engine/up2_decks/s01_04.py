"""1.4 Thermal Expansion (University Physics Vol. 2, 1.4). Our own words and drawings. Book values come from
assets/up2/data/ch01.json; every number on a slide is computed below. The book's stress example states
Y = 20 x 10^9 N/m^2 but substitutes 20 x 10^6; its answer follows from 10^9, which we use."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "01.04"
TITLE = "Thermal Expansion"


def a6(v: float) -> str:
    """A coefficient written as n x 10^-6 /C, e.g. 12 x 10^-6."""
    return f"{g(round(v * 1e6, 4))}\\times10^{{-6}}"


def bridge() -> dict:
    """The book's example: a steel bridge span L from T1 to T2; dL = alpha L dT."""
    b, al = data(1)["bridge"], data(1)["expansion"]["alpha"]["steel"]
    dT = b["T2"] - b["T1"]
    return {"L": g(b["L"]), "T1": g(b["T1"]).replace("-", "−"), "T1x": g(b["T1"]), "T2": g(b["T2"]), "dT": g(dT), "a": a6(al),
            "dL": sf(al * b["L"] * dT, 2)}


def tank() -> dict:
    """The book's example: a full steel tank of gasoline warmed by dT; the spill is (beta_gas - beta_steel) V dT."""
    t, be = data(1)["tank"], data(1)["expansion"]["beta"]
    dT = t["T2"] - t["T1"]
    db = be["gasoline"] - be["steel"]
    return {"V": sf(t["V"], 3), "T1": sf(t["T1"], 3), "T2": sf(t["T2"], 3), "dT": sf(dT, 3),
            "bg": a6(be["gasoline"]), "bs": a6(be["steel"]), "bgn": g(round(be["gasoline"] * 1e6)), "bsn": g(round(be["steel"] * 1e6)), "db": a6(db), "dV": sf(db * t["V"] * dT, 3)}


def concrete() -> dict:
    """The book's example: concrete blocks laid tight at T1, heated to T2; stress = Y alpha dT; compared with the
    crushing strength the book quotes."""
    c = data(1)["concrete"]
    dT = c["T2"] - c["T1"]
    s = c["Y"] * c["alpha"] * dT
    return {"Y": sci(c["Y"], 2), "a": a6(c["alpha"]), "T1": g(c["T1"]), "T2": g(c["T2"]), "dT": g(dT),
            "s": sci(s, 2), "str": sci(c["strength"], 2), "pct": sf(100 * s / c["strength"], 2)}


def rail() -> dict:
    """Our exercise: a steel rail of length L from T1 to T2; the gap needed is dL = alpha L dT, in mm."""
    o, al = data(1)["own"], data(1)["expansion"]["alpha"]["steel"]
    dT = o["rail_T2"] - o["rail_T1"]
    return {"L": sf(o["rail_L"], 3), "T1": sf(o["rail_T1"], 2), "T2": sf(o["rail_T2"], 3), "dT": sf(dT, 3),
            "a": a6(al), "dL": sf(al * o["rail_L"] * dT * 1000, 3),
            "dLm": sci(al * o["rail_L"] * dT, 3)}


def spec() -> dict:
    br, tk, cc, rl = bridge(), tank(), concrete(), rail()
    al = data(1)["expansion"]["alpha"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("bridges have toothed gaps in the road; railway tracks have small gaps "
              "between rails.", "why leave gaps on purpose? (Things grow when heated.)", "heat makes things expand."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one rule for length, one for volume, and what happens when expansion is blocked.", "does a hole in a "
               "metal plate get bigger or smaller when heated? (Bigger.)", "ΔL = αLΔT."),
              [T("Explain why most things expand when heated."),
               T("Find changes in length and volume."),
               T("Find the stress when expansion is blocked.")]),

        slide("k01", "concepts", "Linear expansion", 3,
              ("hotter molecules jiggle more and push each other a little farther apart.", "a rod twice as long, same "
               "heating: how much more does it grow? (Twice as much.)", "ΔL ∝ L and ΔT."),
              [EQ("\\Delta L = \\alpha L\\,\\Delta T"),
               T("α: coefficient of linear expansion (1/°C), a property of the material.", "c_linear"),
               T("Longer rod, bigger change; more heating, bigger change.", "c_linear")], diagram="d_bar"),
        slide("k02", "concepts", "Area and volume", 3,
              ("every direction grows by the same fraction, so area grows by about twice and volume by about three "
               "times that fraction.", "liquids have no fixed length; which coefficient do they use? (β.)",
               "β ≈ 3α."),
              [EQ("\\Delta A = 2\\alpha A\\,\\Delta T"),
               EQ("\\Delta V = \\beta V\\,\\Delta T,\\qquad \\beta \\approx 3\\alpha"),
               T("Liquids and gases have only β.", "c_volume")]),
        slide("k03", "concepts", "Some coefficients", 2,
              ("from the book's table, near room temperature.", "why is Pyrex used for cookware? (It barely expands, "
               "so it does not crack.)", "α is small: millionths per degree."),
              [T(f"Aluminum: $\\alpha = {a6(al['aluminum'])}$ /°C. Copper: ${a6(al['copper'])}$ /°C.", "c_table"),
               T(f"Steel: ${a6(al['steel'])}$ /°C. Ordinary glass: ${a6(al['glass'])}$ /°C.", "c_table"),
               T(f"Pyrex glass: ${a6(al['pyrex'])}$ /°C.", "c_table")]),
        slide("k04", "concepts", "Thermal stress", 3,
              ("if the ends are held, the rod cannot grow, so the supports squeeze it as if it had been stretched by "
               "ΔL and pushed back.", "does a stiffer material get more stress? (Yes: Y is in the formula.)",
               "blocked growth ⇒ stress YαΔT."),
              [T("Held between fixed supports, a heated rod cannot grow.", "c_stress"),
               T("The supports push back with the stress needed to undo $\\Delta L$:", "c_stress"),
               EQ("\\frac{F}{A} = Y\\alpha\\,\\Delta T"),
               T("$Y$: Young's modulus of the material.", "c_stress")]),

        slide("e1a", "example", "Example 1: a long bridge", 2,
              ("the book's example: a long steel suspension bridge span.", "will the change be millimetres or "
               "centimetres? (Close to a metre!)", "ΔL = αLΔT."),
              [T(f"A steel bridge span is {br['L']} m long."),
               T(f"Its temperature ranges from {br['T1']} °C to {br['T2']} °C."),
               T("How much does its length change?")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("this is why long bridges need expansion joints.", "would aluminium change more? (Yes: larger α.)",
               "ΔT first."),
              [EQ(f"\\Delta T = {br['T2']} - ({br['T1x']}) = {br['dT']}\\;^\\circ\\mathrm{{C}}"),
               EQ(f"\\Delta L = ({br['a']})({br['L']})({br['dT']}) = {br['dL']}\\;\\mathrm{{m}}", answer=True)]),
        slide("e2a", "example", "Example 2: a full gas tank", 2,
              ("the book's example: both the tank and the gasoline expand.", "which expands more? (The gasoline.)",
               "spill = difference in growth."),
              [T(f"A {tk['V']} L steel tank is filled with gasoline at {tk['T1']} °C."),
               T(f"Both warm to {tk['T2']} °C. How much gasoline spills?"),
               T(f"β: gasoline ${tk['bg']}$ /°C; steel ${tk['bs']}$ /°C.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the tank grows too, so only the difference spills.", "why not leave out the tank? (It would "
               "overestimate the spill a little.)", "ΔV = (β_gas − β_steel)VΔT."),
              [EQ("V_{\\mathrm{spill}} = (\\beta_{\\mathrm{gas}} - \\beta_{\\mathrm{steel}})\\,V\\,\\Delta T"),
               EQ(f"\\beta_{{\\mathrm{{gas}}}} - \\beta_{{\\mathrm{{steel}}}} = ({tk['bgn']} - {tk['bsn']})\\times10^{{-6}} "
                  f"= {tk['db']}\\;/^\\circ\\mathrm{{C}}"),
               EQ(f"V_{{\\mathrm{{spill}}}} = ({tk['db']})({tk['V']})({tk['dT']}) = {tk['dV']}\\;\\mathrm{{L}}",
                  answer=True)]),
        slide("e3a", "example", "Example 3: a concrete path", 2,
              ("the book's example: blocks laid tight with no gaps.", "what stops them growing? (Each other.)",
               "F/A = YαΔT."),
              [T(f"Concrete blocks are laid tight at {cc['T1']} °C and heat up to {cc['T2']} °C."),
               T(f"Concrete: $Y = {cc['Y']}$ N/m², $\\alpha = {cc['a']}$ /°C."),
               T("Find the stress in the blocks.")]),
        slide("e3b", "example", "Example 3: solution", 3,
              (f"that is about {cc['pct']} % of the stress that crushes concrete. The book substitutes the wrong power "
               "of ten for Y in one line; its answer is right.", "what do builders do about it? (Leave gaps.)",
               "stress = YαΔT."),
              [EQ(f"\\frac{{F}}{{A}} = ({cc['Y']})({cc['a']})({cc['dT']})"),
               EQ(f"\\frac{{F}}{{A}} = {cc['s']}\\;\\mathrm{{N/m^2}}", answer=True),
               T(f"Crushing strength of concrete: ${cc['str']}$ N/m².", "c_stress")]),

        slide("y01", "example", "Your turn: rail gaps", 2,
              ("our own exercise.", "millimetres or metres? (Millimetres.)", "ΔL = αLΔT."),
              [T(f"A steel rail is {rl['L']} m long at {rl['T1']} °C."),
               T(f"How big a gap must be left so it can reach {rl['T2']} °C?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("convert metres to millimetres at the end.", "and for a rail twice as long? (Twice the gap.)",
               "small but needed."),
              [EQ(f"\\Delta L = ({rl['a']})({rl['L']})({rl['dT']})"),
               EQ(f"\\Delta L = {rl['dLm']}\\;\\mathrm{{m}} = {rl['dL']}\\;\\mathrm{{mm}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: heat, specific heat and calorimetry.", "what does β ≈ 3α mean? (Three directions grow.)",
               "ΔL = αLΔT; ΔV = βVΔT."),
              [T("$\\Delta L = \\alpha L\\Delta T$; $\\Delta A = 2\\alpha A\\Delta T$; $\\Delta V = \\beta V\\Delta T$."),
               T("$\\beta \\approx 3\\alpha$; liquids and gases have only β."),
               T("Blocked expansion: stress $F/A = Y\\alpha\\Delta T$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's; "
               "the exercise is ours. The book's stress example uses the wrong power of ten in one line; we follow "
               "the given Y.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Answer qualitative questions about the effects of thermal expansion.",
                   "Solve problems involving thermal expansion, including those involving thermal stress."],
                  slides,
                  [claim("c_linear", "The change in length is Delta L = alpha L Delta T, where alpha is the "
                                     "coefficient of linear expansion of the material."),
                   claim("c_volume", "Delta A = 2 alpha A Delta T and Delta V = beta V Delta T with beta about "
                                     "3 alpha; liquids and gases are described by beta only."),
                   claim("c_table", "The book's table lists alpha for aluminum, copper, steel, ordinary glass and "
                                    "Pyrex glass."),
                   claim("c_stress", "An object kept from expanding develops a thermal stress F/A = Y alpha Delta T.")],
                  [drawing("d_bar", "bar", "A rod fixed at one end grows by ΔL when heated (change exaggerated).")])
