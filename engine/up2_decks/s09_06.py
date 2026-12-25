"""9.6 Electrical Energy and Power (University Physics Vol. 2, 9.6). Our own words; the winch motor and LED bulb
examples are the book's, the heater exercise is ours (rate in pesos), with values in assets/up2/data/ch09.json, and
every number on a slide is computed below. The book's lifting power 1633.33 W uses v = 1/3 m/s unrounded."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, lesson, sci, sf, slide

ID = "09.06"
TITLE = "Electrical Energy and Power"


def winch() -> dict:
    """The book's winch: electrical power in, mechanical power out, and the motor's resistance."""
    p = data(9)["winch"]
    pin = p["I"] * p["V"]
    v = p["h"] / p["t"]
    pout = p["F"] * v
    return {"I": sf(p["I"], 4), "V": sf(p["V"], 3), "F": f"{p['F']:.2f}", "eta": sf(100 * pout / pin, 3), "h": sf(p["h"], 4), "t": sf(p["t"], 4),
            "Pin": sci(pin, 3), "v": sf(v, 3), "Pout": sci(pout, 3), "loss": sf(pin - pout, 3),
            "R": sf((pin - pout) / p["I"] ** 2, 3)}


def led() -> dict:
    """The book's LED example: a year of use at 3 h a day; the rate is in dollars per kWh."""
    p = data(9)["led"]
    hours = p["h_day"] * p["days"]
    e_inc, e_led = p["P_inc"] / 1000 * hours, p["P_led"] / 1000 * hours
    return {"Pi": sf(p["P_inc"], 3), "Pl": sf(p["P_led"], 3), "h": sf(p["h_day"], 3), "days": p["days"],
            "rate": f"{p['rate']:.2f}", "Ei": sf(e_inc, 4), "El": sf(e_led, 3), "Ci": f"{e_inc * p['rate']:.2f}",
            "Cl": f"{e_led * p['rate']:.2f}", "save": f"{(e_inc - e_led) * p['rate']:.2f}",
            "kwh": sci(1000 * 3600, 2)}


def turn() -> dict:
    """Our exercise: a heater on 220 V; current, resistance, energy and cost."""
    o = data(9)["own"]
    e = o["heat_P"] / 1000 * o["heat_h"]
    return {"P": sf(o["heat_P"], 3), "Pk": sf(o["heat_P"] / 1000, 3), "V": sf(o["heat_V"], 3), "h": sf(o["heat_h"], 3),
            "rate": sf(o["heat_rate"], 3), "I": sf(o["heat_P"] / o["heat_V"], 3),
            "R": sf(o["heat_V"] ** 2 / o["heat_P"], 3), "E": sf(e, 3), "cost": sf(e * o["heat_rate"], 3)}


def spec() -> dict:
    wn, ld, ty = winch(), led(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("devices turn electrical energy into light, heat and motion.", "what does "
              "the power rating on a kettle tell you? (Energy used per second.)", "energy per second."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("power from V and I; the bill counts energy in kilowatt-hours.", "what do you pay for? (Energy.)",
               "P = IV."),
              [T("Find electrical power from voltage and current."),
               T("Find the power used by a resistor."),
               T("Find the energy used and its cost.")]),

        slide("k01", "concepts", "Electric power", 3,
              ("each coulomb dropping through V gives up V joules; I coulombs pass each second.", "double I at the "
               "same V? (Double P.)", "P = IV."),
              [T("Charge moving through a potential difference $V$ gives up energy; per second:", "power"),
               EQ("P = IV"),
               T("Unit: watt, $1\\ \\mathrm{W} = 1\\ \\mathrm{J/s}$.", "power")]),
        slide("k02", "concepts", "Power in a resistor", 3,
              ("put V = IR into P = IV; the energy becomes heat.", "same V, smaller R: more or less power? (More.)",
               "I squared R."),
              [T("With $V = IR$, a resistor turns electrical energy into heat at the rate", "pres"),
               EQ("P = I^2R = \\frac{V^2}{R}")]),
        slide("k03", "concepts", "Energy and the kilowatt-hour", 2,
              ("energy is power times time; the bill uses kilowatt-hours.", "a one-kilowatt heater for one hour? "
               "(One kilowatt-hour.)", "E = P t."),
              [T("Energy used at constant power:", "kwh"),
               EQ(f"E = Pt, \\qquad 1\\ \\mathrm{{kW}}\\cdot\\mathrm{{h}} = {ld['kwh']}\\;\\mathrm{{J}}")]),

        slide("e1a", "example", "Example 1: a winch motor", 1,
              ("the book's example: not all the power lifts the load.", "where does the rest go? (Heat in the "
               "motor.)", "power in, power out."),
              [T(f"A motor draws {wn['I']} A at {wn['V']} V."),
               T(f"It lifts {wn['F']} N by {wn['h']} m in {wn['t']} s at steady speed."),
               T("Find the power in, the lifting power, the efficiency, and the motor's resistance (the lost "
                 "power heats its wires).")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("P in from IV; P out from force times speed; the difference heats the motor's wires.", "is all the "
               "power used for lifting? (No: some is lost as heat.)", "difference is I squared R."),
              [EQ(f"P_{{\\mathrm{{in}}}} = IV = ({wn['I']})({wn['V']}) = {wn['Pin']}\\;\\mathrm{{W}}", answer=True),
               EQ(f"P_{{\\mathrm{{out}}}} = Fv = ({wn['F']})\\left(\\frac{{{wn['h']}}}{{{wn['t']}}}\\right) = "
                  f"{wn['Pout']}\\;\\mathrm{{W}}", answer=True),
               EQ(f"R = \\frac{{P_{{\\mathrm{{in}}}} - P_{{\\mathrm{{out}}}}}}{{I^2}} = \\frac{{{wn['loss']}}}"
                  f"{{({wn['I']})^2}} = {wn['R']}\\;\\Omega", answer=True),
               EQ(f"\\eta = \\frac{{P_{{\\mathrm{{out}}}}}}{{P_{{\\mathrm{{in}}}}}} = {wn['eta']}\\,\\%", answer=True)]),
        slide("e2a", "example", "Example 2: LED or incandescent", 1,
              ("the book's example: same light, less power.", "guess the yearly saving.", "E = P t for each."),
              [T(f"A {ld['Pl']} W LED replaces a {ld['Pi']} W bulb; each is on {ld['h']} h a day for {ld['days']} "
                 "days."),
               T(f"Energy costs {ld['rate']} dollars per kW·h. Find the yearly saving.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("watts to kilowatts, times hours, times the rate.", "what else matters when buying a bulb? (Price "
               "and lifetime.)", "kW times hours."),
              [EQ(f"E_{{\\mathrm{{bulb}}}} = ({ld['Pi']}\\times 10^{{-3}})({ld['h']})({ld['days']}) = {ld['Ei']}"
                  "\\;\\mathrm{kW}\\cdot\\mathrm{h}"),
               EQ(f"E_{{\\mathrm{{LED}}}} = ({ld['Pl']}\\times 10^{{-3}})({ld['h']})({ld['days']}) = {ld['El']}"
                  "\\;\\mathrm{kW}\\cdot\\mathrm{h}"),
               T(f"Costs: {ld['Ci']} and {ld['Cl']} dollars; saving {ld['save']} dollars a year.", "kwh")]),

        slide("y01", "example", "Your turn: a heater", 2,
              ("our own exercise, with the rate in pesos.", "which formula gives R from P and V? (V squared over "
               "P.)", "I, R, energy, cost."),
              [T(f"A {ty['Pk']} kW heater runs on {ty['V']} V for {ty['h']} h."),
               T(f"Find $I$, $R$, the energy in kW·h, and the cost at {ty['rate']} pesos per kW·h.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("four short steps.", "check: does I squared R give the power back? (Yes.)", "P over V, V squared "
               "over P."),
              [EQ(f"I = \\frac{{P}}{{V}} = {ty['I']}\\;\\mathrm{{A}}, \\qquad R = \\frac{{V^2}}{{P}} = {ty['R']}"
                  "\\;\\Omega", answer=True),
               EQ(f"E = Pt = ({ty['Pk']})({ty['h']}) = {ty['E']}\\;\\mathrm{{kW}}\\cdot\\mathrm{{h}}", answer=True),
               T(f"Cost: {ty['E']} × {ty['rate']} = {ty['cost']} pesos.", "kwh")]),

        slide("z01", "close", "Summary", 2,
              ("next: superconductors, with no resistance at all.", "three forms of power in a resistor? (IV, I "
               "squared R, V squared over R.)", "P = IV."),
              [T("$P = IV$; for a resistor $P = I^2R = V^2/R$."),
               T("Energy $E = Pt$; bills count kW·h.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 and 2 are the book's; the "
               "exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Express electrical power in terms of the voltage and the current.",
                   "Describe the power dissipated by a resistor in an electric circuit.",
                   "Calculate the energy efficiency and cost effectiveness of appliances and equipment."],
                  slides,
                  [claim("power", "The electric power delivered to a device is P = IV; one watt is one joule per "
                                  "second."),
                   claim("pres", "A resistor dissipates power P = I^2 R = V^2 / R as heat."),
                   claim("kwh", "Energy used at constant power is E = P t; electric bills count kilowatt-hours."),
                   claim("eff", "Efficiency is useful output power over input power; the rest is lost, mostly as "
                                "heat.")],
                  [])
