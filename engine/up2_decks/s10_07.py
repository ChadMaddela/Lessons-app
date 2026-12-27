"""10.7 Household Wiring and Electrical Safety (University Physics Vol. 2, 10.7). Our own words; the shock currents
and the dry/wet skin example are the book's, the 220 V exercise is ours, with values in assets/up2/data/ch10.json,
and every number on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, lesson, sci, sf, slide

ID = "10.07"
TITLE = "Household Wiring and Electrical Safety"


def shock() -> dict:
    """The book's example: 120 V through dry and through wet skin."""
    p = data(10)["shock"]
    return {"V": sf(p["V"], 3), "dry": sf(p["dry_k"], 3), "wet": sf(p["wet_k"], 3),
            "Id": sf(p["V"] / p["dry_k"], 3), "Iw": sf(p["V"] / p["wet_k"], 3),
            "IdA": sci(p["V"] / (p["dry_k"] * 1e3), 3), "IwA": sci(p["V"] / (p["wet_k"] * 1e3), 3),
            "feel": sf(p["feel_mA"], 1), "safe": sf(p["safe_mA"], 1), "fatal": sf(p["fatal_mA"], 1),
            "m_lo": sf(p["muscle_mA"][0], 1), "m_hi": sf(p["muscle_mA"][1], 1)}


def turn() -> dict:
    """Our exercise: 220 V through wet skin, and two appliances on one breaker."""
    o = data(10)["own"]
    v = o["home_V"]
    pa, pb = o["home_P"]
    ia, ib = pa / v, pb / v
    sh = data(10)["shock"]
    return {"V": sf(v, 3), "wet": sf(o["home_wet_k"], 3), "I": sf(v / o["home_wet_k"], 3), "Pa": sf(pa / 1000, 3),
            "IA": sci(v / (o["home_wet_k"] * 1e3), 3), "safe": sf(sh["safe_mA"], 1),
            "danger": v / o["home_wet_k"] > sh["safe_mA"],
            "Pb": sf(pb / 1000, 3), "Ia": sf(ia, 3), "Ib": sf(ib, 3), "It": sf(ia + ib, 3),
            "brk": sf(o["home_breaker"], 2), "trips": (ia + ib) > o["home_breaker"]}


def spec() -> dict:
    sh, ty = shock(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("household electricity can start fires and stop hearts; simple devices "
              "protect us.", "what does a breaker do? (Cuts the current when it is too big.)", "stay safe."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("two hazards: heat and shock.", "which one can a fuse prevent? (Overheating.)", "heat and shock."),
              [T("Define thermal hazards and shock hazards."),
               T("Describe how current affects the body."),
               T("Explain fuses, circuit breakers and grounding.")]),

        slide("k01", "concepts", "Thermal hazard", 3,
              ("too much current heats the wires; a fuse or breaker opens first.", "why is the fuse on the live "
               "wire? (So it cuts off the dangerous side.)", "too much current, too much heat."),
              [T("Excess current heats wires and can start a fire.", "thermal"),
               T("A fuse or circuit breaker, in series on the live wire, opens when the current is too large.",
                 "thermal")]),
        slide("k02", "concepts", "Shock hazard", 3,
              ("the danger is the current through the body, set by voltage and skin resistance.", "why is wet "
               "skin dangerous? (Lower resistance, more current.)", "current through you."),
              [T(f"About {sh['feel']} mA: you just feel it. Below {sh['safe']} mA: usually harmless.", "shock"),
               T(f"About {sh['m_lo']} to {sh['m_hi']} mA and above: muscles stay contracted; you may not let go.",
                 "shock"),
               T(f"Above {sh['fatal']} mA: the heart and breathing stop during the shock.", "shock")]),
        slide("k03", "concepts", "Protection", 3,
              ("the ground wire gives fault current an easy path away from you.", "what does a GFCI compare? "
               "(Current out on live and back on neutral.)", "ground and GFCI."),
              [T("Three wires: live (hot), neutral, and ground.", "protect"),
               T("Grounding holds a metal case at zero volts, so a fault trips the breaker.", "protect"),
               T(f"A GFCI cuts the power if live and neutral currents differ by about {sh['safe']} mA.", "protect")]),

        slide("e1a", "example", "Example: dry and wet skin", 1,
              ("the book's example.", "which is more dangerous? (Wet.)", "I = V over R."),
              [T(f"A person touches {sh['V']} V."),
               T(f"Find the current through dry skin ({sh['dry']} kΩ) and through wet skin ({sh['wet']} kΩ).")]),
        slide("e1b", "example", "Example: solution", 2,
              ("Ohm's law; volts over kilo-ohms gives milliamperes.", "is the wet case safe? (No: above the "
               "can't-let-go level.)", "V over R."),
              [EQ(f"I_{{\\mathrm{{dry}}}} = \\frac{{{sh['V']}}}{{{sh['dry']}\\times 10^{{3}}}} = {sh['IdA']}\\;\\mathrm{{A}}"
                  f" = {sh['Id']}\\;\\mathrm{{mA}}", answer=True),
               EQ(f"I_{{\\mathrm{{wet}}}} = \\frac{{{sh['V']}}}{{{sh['wet']}\\times 10^{{3}}}} = {sh['IwA']}\\;\\mathrm{{A}}"
                  f" = {sh['Iw']}\\;\\mathrm{{mA}}", answer=True)]),

        slide("y01", "example", "Your turn: at home", 2,
              ("our own exercise, at Philippine household voltage.", "what decides whether the breaker trips? "
               "(The total current.)", "I = V/R; I = P/V."),
              [T(f"(a) {ty['V']} V through wet skin ({ty['wet']} kΩ): find the current."),
               T(f"(b) A {ty['Pa']} kW kettle and a {ty['Pb']} kW heater share a {ty['brk']} A breaker at {ty['V']} V. "
                 "Does it trip?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("parallel appliances: their currents add.", "what should you do instead? (Use another circuit.)",
               "add the currents."),
              [EQ(f"I = \\frac{{{ty['V']}}}{{{ty['wet']}\\times 10^{{3}}}} = {ty['IA']}\\;\\mathrm{{A}} = {ty['I']}\\;\\mathrm{{mA}}",
                  answer=True),
               T(f"{ty['I']} mA is " + ("above" if ty["danger"] else "below") + f" the {ty['safe']} mA safe limit: "
                 + ("dangerous." if ty["danger"] else "harmless."), "shock"),
               EQ(f"I = \\frac{{P}}{{V}}: \\quad {ty['Ia']} + {ty['Ib']} = {ty['It']}\\;\\mathrm{{A}}", answer=True),
               T((f"More than the {ty['brk']} A rating: the circuit is overloaded and the breaker trips."
                  if ty["trips"] else f"Within the {ty['brk']} A rating: the breaker holds."), "thermal")]),

        slide("z01", "close", "Summary", 2,
              ("end of chapter 10; next: magnetic forces and fields.", "fuse protects against what? (Overheating.)",
               "heat and shock hazards."),
              [T("Thermal hazard: fuses and breakers limit the current."),
               T("Shock hazard: the current through the body matters."),
               T("Grounding and GFCIs protect against faults.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the shock example is the book's; the "
               "exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["List the basic concepts involved in house wiring.",
                   "Define the terms thermal hazard and shock hazard.",
                   "Describe the effects of electrical shock on human physiology and their relationship to the amount "
                   "of current through the body.",
                   "Explain the function of fuses and circuit breakers."],
                  slides,
                  [claim("thermal", "Excess current overheats wiring; fuses and circuit breakers in series on the live "
                                    "wire open when the current is too large."),
                   claim("shock", "The effect of a shock depends on the current through the body: about a milliampere "
                                  "is felt, a few milliamperes is the accepted harmless limit, larger currents cause "
                                  "sustained muscle contraction, and hundreds of milliamperes stop the heart and "
                                  "breathing."),
                   claim("protect", "Household wiring uses live, neutral and ground wires; grounding and ground-fault "
                                    "interrupters protect against shocks from faults.")],
                  [])
