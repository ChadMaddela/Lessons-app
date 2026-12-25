"""1.7 Mechanisms of Heat Transfer (University Physics Vol. 2, 1.7). Our own words and drawings. Book values come
from assets/up2/data/ch01.json; every number on a slide is computed below. The book's radiation example converts
with 273 instead of 273.15; we use 273.15, which still gives about -99 W."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, minus, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "01.07"
TITLE = "Mechanisms of Heat Transfer"


def icebox() -> dict:
    """The book's example: a foam ice box of area A and wall thickness d, inside Tc, outside Th. P = k A dT / d; the
    heat in `hours` melts Q / L_f of ice."""
    b, lf = data(1)["icebox"], data(1)["phase"]["Lf"]
    d, dT = b["d_cm"] / 100, b["Th"] - b["Tc"]
    p = b["k"] * b["A"] * dT / d
    t = b["hours"] * 3600
    return {"A": sf(b["A"], 3), "dcm": sf(b["d_cm"], 3), "d": sf(d, 3), "k": sf(b["k"], 2), "Tc": g(b["Tc"]),
            "Th": sf(b["Th"], 3), "dT": sf(dT, 3), "h": g(b["hours"]), "P": sf(p, 3), "t": g(t),
            "ts": g(3600),
            "Q": sci(p * t, 3), "Lf": sci(lf, 3), "m": sf(p * t / lf, 3)}


def rods() -> dict:
    """The book's example: equal steel and aluminum rods (diameter d, length L each) end to end, insulated sides,
    ends at Th and Tc. The same P flows through both: k_s (Th - T) = k_al (T - Tc), so
    T = (k_s Th + k_al Tc) / (k_s + k_al); then P = k_s A (Th - T) / L."""
    r = data(1)["rods"]
    d, L = r["d_cm"] / 100, r["L_cm"] / 100
    a = math.pi * d ** 2 / 4
    t = (r["k_s"] * r["Th"] + r["k_al"] * r["Tc"]) / (r["k_s"] + r["k_al"])
    p = r["k_s"] * a * (r["Th"] - t) / L
    return {"dcm": sf(r["d_cm"], 3), "Lcm": sf(r["L_cm"], 3), "L": sf(L, 3), "ks": g(r["k_s"]), "kal": g(r["k_al"]),
            "Th": g(r["Th"]), "Tc": g(r["Tc"]), "A": sci(a, 3), "num": g(r["k_s"] * r["Th"] + r["k_al"] * r["Tc"]),
            "den": g(r["k_s"] + r["k_al"]), "T": sf(t, 3), "dTs": sf(r["Th"] - t, 3), "D": sf(d, 3), "P": sf(p, 3),
            "check": sf(r["k_al"] * a * (t - r["Tc"]) / L, 3)}


def person() -> dict:
    """The book's example: net radiation from skin at T1 to a room at T2: P = sigma e A (T2^4 - T1^4). We convert with
    273.15 (the book uses 273)."""
    q, s = data(1)["person"], data(1)["conduct"]["sigma"]
    k = -data(1)["scales"]["abs_C"]
    t1, t2 = q["T1_C"] + k, q["T2_C"] + k
    p = s * q["e"] * q["A"] * (t2 ** 4 - t1 ** 4)
    return {"T1C": sf(q["T1_C"], 3), "T2C": sf(q["T2_C"], 3), "A": sf(q["A"], 3), "e": g(q["e"]), "s": sci(s, 3),
            "T1": g(round(t1, 2)), "T2": g(round(t2, 2)), "P": minus(sf(p, 2)), "Px": sf(p, 2),
            "book": minus(g(q["book"]))}


def sweat() -> dict:
    """Our exercise: losing heat P by evaporating sweat with L_v at body temperature: mass rate
    P / L_v, in g/s and g/min."""
    w = data(1)["sweat"]
    r = w["P"] / w["Lv"] * 1000
    return {"P": g(w["P"]), "Lv": sci(w["Lv"], 3), "gs": sf(r, 3), "gm": sf(r * 60, 3)}


def spec() -> dict:
    ib, rd, pr, sw = icebox(), rods(), person(), sweat()
    k, sig = data(1)["conduct"]["k"], data(1)["conduct"]["sigma"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("a campfire: your hands feel its warmth from a distance, the smoke rises, and "
              "a metal poker left in it gets hot at the handle.", "name three ways the heat reached you. (Through the "
              "poker, by moving air, by glow.)", "three ways heat moves."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("conduction, convection and radiation, with a formula for two of them.", "which one works through empty "
               "space? (Radiation.)", "touch, flow, glow."),
              [T("Name and explain the three ways heat moves."),
               T("Find the rate of heat flow by conduction."),
               T("Find the power radiated by a warm object.")]),

        slide("k01", "concepts", "Three ways heat moves", 3,
              ("conduction needs contact, convection needs a moving fluid, radiation needs nothing at all.", "how does "
               "the Sun heat the Earth? (Radiation.)", "contact, flow, waves."),
              [T("Conduction: through a material, molecule to molecule.", "c_three"),
               T("Convection: a warm fluid moves and carries the heat with it.", "c_three"),
               T("Radiation: electromagnetic waves, even through a vacuum.", "c_three")]),
        slide("k02", "concepts", "Conduction", 3,
              ("more area, a bigger temperature difference or a thinner wall all let heat through faster.",
               "why are winter coats thick? (Larger d, less heat lost.)", "P = kAΔT/d."),
              [EQ("P = \\frac{kA\\,\\Delta T}{d}"),
               T("$P$: rate of heat flow (W); $k$: thermal conductivity (W/m·°C).", "c_conduction"),
               T("$d$: thickness of the layer.", "c_conduction")], diagram="d_slab"),
        slide("k03", "concepts", "Some conductivities", 2,
              ("from the book's table, in W/m·°C.", "why does a metal bench feel colder than a wooden one at the same "
               "temperature? (Metal conducts heat away from you faster.)", "metals conduct; air and foam insulate."),
              [T(f"Copper: {g(k['copper'])}. Aluminum: {g(k['aluminum'])}. Steel: {g(k['steel'])}.", "c_ktable"),
               T(f"Glass: {g(k['glass'])}. Air: {g(k['air'])}.", "c_ktable"),
               T(f"Styrofoam: {g(k['foam'])} (all in W/m·°C).", "c_ktable")]),
        slide("k04", "concepts", "Convection", 2,
              ("warm fluid is less dense, so it rises and cold fluid sinks in its place: a loop that carries heat. Fans "
               "and wind force it to go faster.", "why are heaters put low and air conditioners high? (Warm air rises; "
               "cold air sinks.)", "moving fluid carries heat."),
              [T("A warmed fluid expands, rises, and cooler fluid takes its place.", "c_convection"),
               T("Natural convection: driven by these density differences.", "c_convection"),
               T("Forced convection: a fan or pump moves the fluid.", "c_convection")]),
        slide("k05", "concepts", "Radiation", 3,
              ("every warm object glows, mostly in infrared we cannot see. The power rises very fast with temperature.",
               "double the kelvin temperature: how much more power? (Sixteen times.)", "P = σeAT⁴."),
              [EQ("P = \\sigma e A T^4"),
               T(f"$\\sigma = {sci(sig, 3)}$ W/m²·K⁴; $T$ in kelvins.", "c_radiation"),
               T("Emissivity $e$: 1 for a perfect black body, near 0 for shiny metal.", "c_radiation")]),
        slide("k06", "concepts", "Net radiation", 2,
              ("you also absorb radiation from the walls around you. The net power depends on both temperatures.",
               "what if the room is warmer than you? (You gain heat.)", "net = in − out."),
              [EQ("P_{\\mathrm{net}} = \\sigma e A\\,(T_2^4 - T_1^4)"),
               T("$T_1$: the object; $T_2$: its surroundings.", "c_radiation"),
               T("Negative $P_{\\mathrm{net}}$: the object loses heat.", "c_radiation")]),

        slide("e1a", "example", "Example 1: a foam ice box", 2,
              ("the book's example: heat leaks through the foam walls and melts the ice.", "will a whole day melt grams "
               "or kilograms? (Guess.)", "P first, then Q, then mass."),
              [T(f"A foam ice box ($k$ = {ib['k']} W/m·°C) has area {ib['A']} m² and walls {ib['dcm']} cm thick."),
               T(f"Inside {ib['Tc']} °C, outside {ib['Th']} °C."),
               T(f"How much ice melts in {ib['h']} h?")], diagram="d_slab"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("the heat that leaks in all goes to melting ice at 0 °C.", "how would thicker walls help? (P falls in "
               "proportion.)", "P → Q = Pt → m = Q/L_f."),
              [EQ(f"P = \\frac{{({ib['k']})({ib['A']})({ib['dT']})}}{{{ib['d']}}} = {ib['P']}\\;\\mathrm{{W}}"),
               EQ(f"t = {ib['h']}\\;\\mathrm{{h}} \\times {ib['ts']}\\;\\mathrm{{s/h}} = {ib['t']}\\;\\mathrm{{s}}"),
               EQ(f"Q = Pt = ({ib['P']})({ib['t']}) = {ib['Q']}\\;\\mathrm{{J}}"),
               EQ(f"m = \\frac{{Q}}{{L_f}} = \\frac{{{ib['Q']}}}{{{ib['Lf']}}} = {ib['m']}\\;\\mathrm{{kg}}",
                  answer=True)]),
        slide("e2a", "example", "Example 2: two rods", 2,
              ("the book's example: the same heat flow must pass through both rods.", "is the joint nearer the hot or "
               "the cold end temperature? (Cold: steel resists more.)", "same P in both."),
              [T(f"A steel rod and an aluminum rod, each {rd['Lcm']} cm long and {rd['dcm']} cm across, are joined end "
                 "to end."),
               T(f"The ends are at {rd['Th']} °C and {rd['Tc']} °C; the sides are insulated."),
               T("Find the joint temperature and the heat flow.")], diagram="d_rods"),
        slide("e2b", "example", "Example 2: joint temperature", 3,
              ("equal lengths and areas cancel, leaving only the k's.", "check: is it between the end temperatures? "
               "(Yes.)", "same P ⇒ k_s(T_h − T) = k_al(T − T_c)."),
              [EQ("k_s(T_h - T) = k_{al}(T - T_c)"),
               EQ("T = \\frac{k_s T_h + k_{al} T_c}{k_s + k_{al}}"),
               EQ(f"T = \\frac{{({rd['ks']})({rd['Th']}) + ({rd['kal']})({rd['Tc']})}}{{{rd['ks']} + {rd['kal']}}} "
                  f"= \\frac{{{rd['num']}}}{{{rd['den']}}} = {rd['T']}\\;^\\circ\\mathrm{{C}}", answer=True)]),
        slide("e2c", "example", "Example 2: heat flow", 2,
              (f"using the aluminum rod instead gives the same {rd['check']} W, a good check.", "why so small? (A thin "
               "rod has a tiny area.)", "P = kAΔT/L for either rod."),
              [EQ(f"A = \\frac{{\\pi D^2}}{{4}} = \\frac{{\\pi ({rd['D']})^2}}{{4}} = {rd['A']}\\;\\mathrm{{m^2}}"),
               EQ(f"T_h - T = {rd['Th']} - {rd['T']} = {rd['dTs']}\\;^\\circ\\mathrm{{C}}"),
               EQ(f"P = \\frac{{k_s A (T_h - T)}}{{L}} = \\frac{{({rd['ks']})({rd['A']})({rd['dTs']})}}{{{rd['L']}}} "
                  f"= {rd['P']}\\;\\mathrm{{W}}", answer=True)]),
        slide("e3a", "example", "Example 3: radiation from a person", 2,
              ("the book's example: bare skin in a cooler room.", "will the person gain or lose heat? (Lose: the room "
               "is cooler.)", "use kelvins."),
              [T(f"Skin at {pr['T1C']} °C, area {pr['A']} m², $e$ = {pr['e']}."),
               T(f"The room is at {pr['T2C']} °C."),
               T("Find the net rate of heat transfer by radiation.")]),
        slide("e3b", "example", "Example 3: solution", 3,
              (f"the book converts with 273 and prints {pr['book']} W; the result is the same to two figures.",
               "is that a lot? (About a bright light bulb's worth.)", "kelvins, then T⁴."),
              [EQ(f"T_1 = {pr['T1']}\\;\\mathrm{{K}},\\qquad T_2 = {pr['T2']}\\;\\mathrm{{K}}"),
               EQ(f"P_{{\\mathrm{{net}}}} = ({pr['s']})({pr['e']})({pr['A']})\\,({pr['T2']}^4 - {pr['T1']}^4)"),
               EQ(f"P_{{\\mathrm{{net}}}} = {pr['Px']}\\;\\mathrm{{W}}", answer=True)]),

        slide("y01", "example", "Your turn: sweating", 2,
              ("our own exercise, using the book's latent heat at body temperature.", "why does sweat cool you less in "
               "humid air? (It evaporates slowly.)", "mass rate = P/L_v."),
              [T(f"A person loses {sw['P']} W by evaporating sweat."),
               T(f"$L_v$ at body temperature = ${sw['Lv']}$ J/kg."),
               T("How many grams of sweat evaporate per minute?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("divide power by latent heat, then turn seconds into minutes.", "how much in an hour? (Sixty times "
               "more.)", "g/s × 60 = g/min."),
              [EQ(f"\\frac{{m}}{{t}} = \\frac{{P}}{{L_v}} = \\frac{{{sw['P']}}}{{{sw['Lv']}}} "
                  f"= {sw['gs']}\\;\\mathrm{{g/s}}"),
               EQ(f"\\frac{{m}}{{t}} = {sw['gm']}\\;\\mathrm{{g/min}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("this ends the chapter: temperature, expansion, heat, phase changes and heat transfer.", "which "
               "mechanism needs no material? (Radiation.)", "P = kAΔT/d; P = σeAT⁴."),
              [T("Conduction: $P = kA\\Delta T/d$."),
               T("Convection: a moving fluid carries heat."),
               T("Radiation: $P = \\sigma e A T^4$; net uses $T_2^4 - T_1^4$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's; the "
               "exercise is ours. We convert to kelvins with 273.15.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain some phenomena that involve conductive, convective, and radiative heat transfer.",
                   "Solve problems on the relationships between heat transfer, time, and rate of heat transfer.",
                   "Solve problems using the formulas for conduction and radiation."],
                  slides,
                  [claim("c_three", "Heat moves by conduction, convection and radiation; radiation needs no medium."),
                   claim("c_conduction", "The rate of heat conduction through a slab is P = k A Delta T / d."),
                   claim("c_ktable", "The book's table lists thermal conductivities of copper, aluminum, steel, glass, "
                                     "air and styrofoam."),
                   claim("c_convection", "Convection is heat carried by the bulk motion of a fluid, natural when driven "
                                         "by density differences and forced when driven by a fan or pump."),
                   claim("c_radiation", "A body radiates P = sigma e A T^4; the net rate with surroundings at T2 is "
                                        "sigma e A (T2^4 - T1^4).")],
                  [drawing("d_slab", "slab", "Heat flows through a slab from the hot face to the cold face."),
                   drawing("d_rods", "rods", "Steel and aluminum rods joined end to end; the same heat flow passes "
                           "through both.")])
