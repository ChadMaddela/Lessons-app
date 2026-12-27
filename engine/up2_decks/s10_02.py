"""10.2 Electromotive Force (University Physics Vol. 2, 10.2). Our own words; the 12 V battery example is the book's,
the exercise is ours, with values in assets/up2/data/ch10.json, and every number on a slide is computed below. The
book prints 11.90 V for part (a); the computed value is 11.88 V."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "10.02"
TITLE = "Electromotive Force"


def battery() -> dict:
    """The book's example: a 12.00 V battery with internal resistance, on two loads, then with a larger r."""
    p = data(10)["battery"]
    e, r = p["emf"], p["r"]
    ia, ib, idd = e / (p["R_a"] + r), e / (p["R_b"] + r), e / (p["R_b"] + p["r_old"])
    return {"e": sf(e, 4), "r": sf(r, 3), "Ra": sf(p["R_a"], 4), "Rb": sf(p["R_b"], 3), "ro": sf(p["r_old"], 3),
            "Ia": sf(ia, 4), "Va": sf(e - ia * r, 4), "Ib": sf(ib, 3), "Vb": sf(e - ib * r, 3),
            "Pb": sf(ib ** 2 * p["R_b"], 3), "Id": sf(idd, 3), "Vd": sf(e - idd * p["r_old"], 3),
            "Pd": sf(idd ** 2 * p["R_b"], 3)}


def turn() -> dict:
    """Our exercise: a 9 V battery with internal resistance on a 4 ohm load."""
    o = data(10)["own"]
    e, r, rl = o["bat_emf"], o["bat_r"], o["bat_R"]
    i = e / (rl + r)
    return {"e": sf(e, 3), "r": sf(r, 3), "R": sf(rl, 3), "I": sf(i, 3), "V": sf(e - i * r, 3),
            "P": sf(i ** 2 * rl, 3), "Pr": sf(i ** 2 * r, 3)}


def spec() -> dict:
    bt, ty = battery(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a battery is a charge pump; its push is called the emf.", "why does a "
              "car's headlight dim when the engine starts? (The battery's voltage drops.)", "the battery's push."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("a real battery has a little resistance inside it.", "is a battery's voltage always the same? (No: "
               "it drops under load.)", "emf minus Ir."),
              [T("Describe the emf and internal resistance of a battery."),
               T("Find a battery's terminal voltage under load.")]),

        slide("k01", "concepts", "Emf", 3,
              ("emf is the work done on each coulomb pushed through the battery.", "is emf a force? (No: it is "
               "energy per charge, in volts.)", "work per charge."),
              [T("Emf ε is the work the source does per unit charge:", "emf"),
               EQ("\\varepsilon = \\frac{dW}{dq}, \\qquad 1\\ \\mathrm{V} = 1\\ \\mathrm{J/C}"),
               T("An ideal battery keeps its terminal voltage equal to ε.", "emf")]),
        slide("k02", "concepts", "Internal resistance", 3,
              ("the battery's own materials resist the current, so some voltage is lost inside.", "what happens "
               "with a big current? (Bigger loss inside.)", "terminal V = emf minus Ir."),
              [T("A real battery has internal resistance $r$. With a load $R$:", "internal"),
               EQ("I = \\frac{\\varepsilon}{R + r}, \\qquad V_{\\mathrm{terminal}} = \\varepsilon - Ir"),
               T("Large current means a large drop $Ir$ inside.", "internal")], diagram="d_bat"),

        slide("e1a", "example", "Example: a 12 V battery", 1,
              ("the book's example in four parts.", "which load draws more current? (The small one.)",
               "I first, then V."),
              [T(f"ε = {bt['e']} V, $r$ = {bt['r']} Ω. Find $V_{{\\mathrm{{terminal}}}}$ for $R$ = {bt['Ra']} Ω and "
                 f"for $R$ = {bt['Rb']} Ω."),
               T(f"Find the power in the {bt['Rb']} Ω load. Then repeat that load with an older battery whose $r$ = {bt['ro']} Ω.")]),
        slide("e1b", "example", "Example: the two loads", 3,
              ("same two formulas each time.", "why is the drop so small for the big load? (Small current.)",
               "I, then emf minus Ir."),
              [EQ(f"R = {bt['Ra']}\\;\\Omega: \\quad I = \\frac{{{bt['e']}}}{{{bt['Ra']} + {bt['r']}}} = {bt['Ia']}\\;\\mathrm{{A}},"
                  f" \\quad V = {bt['Va']}\\;\\mathrm{{V}}", answer=True),
               EQ(f"R = {bt['Rb']}\\;\\Omega: \\quad I = \\frac{{{bt['e']}}}{{{bt['Rb']} + {bt['r']}}} = {bt['Ib']}\\;\\mathrm{{A}}, \\quad V = {bt['Vb']}\\;\\mathrm{{V}}",
                  answer=True),
               EQ(f"P = I^2R = {bt['Pb']}\\;\\mathrm{{W}}", answer=True)]),
        slide("e1c", "example", "Example: an older battery", 2,
              ("an old battery has a larger internal resistance.", "why do old batteries fail under heavy load? "
               "(Large Ir drop.)", "bigger r, less power out."),
              [EQ(f"I = \\frac{{{bt['e']}}}{{{bt['Rb']} + {bt['ro']}}} = {bt['Id']}\\;\\mathrm{{A}}, \\quad "
                  f"V = {bt['Vd']}\\;\\mathrm{{V}}", answer=True),
               EQ(f"P = I^2R = {bt['Pd']}\\;\\mathrm{{W}}", answer=True)]),

        slide("y01", "example", "Your turn: a 9 V battery", 2,
              ("our own exercise.", "where else is power used? (Inside the battery.)", "same steps."),
              [T(f"ε = {ty['e']} V, $r$ = {ty['r']} Ω, load $R$ = {ty['R']} Ω."),
               T("Find $I$, the terminal voltage, the power in the load, and the power lost inside.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the battery warms because of the power lost inside.", "do the two powers add to emf times I? "
               "(Yes.)", "I, V, then the powers."),
              [EQ(f"I = \\frac{{{ty['e']}}}{{{ty['R']} + {ty['r']}}} = {ty['I']}\\;\\mathrm{{A}}, \\quad V = "
                  f"{ty['V']}\\;\\mathrm{{V}}", answer=True),
               EQ(f"P_R = I^2R = {ty['P']}\\;\\mathrm{{W}}, \\quad P_r = I^2r = {ty['Pr']}\\;\\mathrm{{W}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: resistors in series and in parallel.", "what lowers the terminal voltage? (Current through "
               "r.)", "emf minus Ir."),
              [T("Emf: work per charge, in volts."),
               T("$I = \\varepsilon/(R + r)$; $V_{\\mathrm{terminal}} = \\varepsilon - Ir$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the example is the book's; the exercise is "
               "ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the electromotive force (emf) and the internal resistance of a battery.",
                   "Explain the basic operation of a battery."],
                  slides,
                  [claim("emf", "The emf of a source is the work it does per unit charge; an ideal source keeps its "
                                "terminal voltage equal to its emf."),
                   claim("internal", "A real source has internal resistance r; with load R the current is "
                                     "emf/(R + r) and the terminal voltage is emf - Ir.")],
                  [drawing("d_bat", "e_circuit", "A battery (dashed box) with emf and internal resistance r driving a load R.",
                           mode="resistor", labels=["$R$", "$I$", "$r$"], battery="ε")])
