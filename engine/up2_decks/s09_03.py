"""9.3 Model of Conduction in Metals (University Physics Vol. 2, 9.3). Our own words; the drift velocity and current
density examples are the book's, the exercise is ours, with values in assets/up2/data/ch09.json, and every number on a
slide is computed below. The book rounds the 2.053 mm diameter to 2.05 mm; we keep 2.053 mm."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "09.03"
TITLE = "Model of Conduction in Metals"


def density() -> dict:
    """Free electrons per cubic metre in copper: n = (rho / M) N_A x electrons per atom."""
    cu, c = data(9)["copper"], data(9)["const"]
    n = cu["rho_kg"] / (cu["M_g"] / 1000) * c["NA"] * cu["per_atom"]
    return {"rho": sci(cu["rho_kg"], 3), "M": sf(cu["M_g"], 4), "NA": sci(c["NA"], 3), "n": sci(n, 3), "nv": n}


def area(d_mm: float) -> float:
    return math.pi * (d_mm / 2000) ** 2


def drift() -> dict:
    """The book's example: 12-gauge copper carrying 20.0 A."""
    p, e, n = data(9)["drift"], data(9)["const"]["e"], density()["nv"]
    a = area(p["d_mm"])
    return {"d": sf(p["d_mm"], 4), "I": sf(p["I"], 3), "A": sci(a, 3), "e": sci(e, 3), "v": sci(p["I"] / (n * e * a), 3)}


def lamp() -> dict:
    """The book's example: current density in 10-gauge wire carrying 0.87 A."""
    p = data(9)["lamp"]
    a = area(p["d_mm"])
    return {"I": sf(p["I"], 2), "d": sf(p["d_mm"], 4), "A": sci(a, 3), "J": sci(p["I"] / a, 2)}


def turn() -> dict:
    """Our exercise: the same copper, a thinner 14-gauge wire at 10.0 A."""
    o, g, e, n = data(9)["own"], data(9)["gauges_mm"], data(9)["const"]["e"], density()["nv"]
    dmm = g[o["dr_gauge"]]
    a = area(dmm)
    return {"g": o["dr_gauge"], "d": sf(dmm, 4), "I": sf(o["dr_I"], 3), "A": sci(a, 3), "e": sci(e, 3),
            "v": sci(o["dr_I"] / (n * e * a), 3)}


def spec() -> dict:
    nd, dr, lp, ty = density(), drift(), lamp(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("inside a metal, free electrons drift slowly along the wire.", "if the "
              "electrons are slow, why does the lamp light at once? (The push travels fast.)", "slow drift, fast "
              "signal."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("two new quantities: drift velocity and current density.", "what makes some materials conduct? "
               "(Free electrons.)", "how electrons carry current."),
              [T("Define the drift velocity of charges in a metal."),
               T("Define the current density."),
               T("Describe how an incandescent lamp works.")]),

        slide("k01", "concepts", "Drift velocity", 3,
              ("electrons bounce around fast at random; the field adds a slow average drift.", "is the drift fast "
               "or slow? (Very slow: fractions of a millimetre per second.)", "slow average motion."),
              [T("Free electrons move at random; a field gives them a small average velocity $v_d$.", "drift"),
               EQ("I = nqAv_d"),
               T("$n$: free charges per m³; $q$: charge of each; $A$: cross-sectional area.", "drift"),
               T("Electrons have $q = -e$, so they drift opposite to $I$.", "drift")],
              diagram="d_wire"),
        slide("k02", "concepts", "Free electrons in copper", 2,
              ("count the atoms in a cubic metre; copper gives one free electron each.", "what do you need? "
               "(Density, molar mass, Avogadro's number.)", "atoms per volume."),
              [T("One free electron per copper atom, so $n$ = atoms per m³:", "ncu"),
               EQ(f"n = \\frac{{\\rho_m}}{{M}}N_A = \\frac{{{nd['rho']}}}{{{nd['M']}\\times 10^{{-3}}}}({nd['NA']})"
                  f" = {nd['n']}\\;\\mathrm{{m^{{-3}}}}"),
               T("$\\rho_m$ is the mass density; $M$ is the molar mass.", "ncu")]),
        slide("k03", "concepts", "Current density", 2,
              ("current per square metre of cross-section.", "same current in a thinner wire: J bigger or "
               "smaller? (Bigger.)", "current per area."),
              [T("Current density $J$ is current per unit area:", "jdens"),
               EQ("J = \\frac{I}{A} = n|q|v_d"),
               T("As a vector, $\\vec{J} = nq\\vec{v}_d$: it points the way positive charge flows.", "jdens")]),
        slide("k04", "concepts", "Incandescent lamp", 2,
              ("a thin, long filament has high resistance; the current heats it until it glows.", "where does most "
               "of the energy go? (Heat, not light.)", "hot wire glows."),
              [T("Current through a thin tungsten filament heats it white hot, so it glows.", "lamp"),
               T("Most of the energy comes out as heat, not light.", "lamp")]),

        slide("e1a", "example", "Example 1: drift velocity", 1,
              ("the book's example: ordinary house wire.", "guess the drift speed: fast or slow? (Slow.)",
               "v_d is I over nqA."),
              [T(f"A copper wire of diameter {dr['d']} mm carries {dr['I']} A."),
               T("Use the copper $n$ from before. Find the drift speed.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("find the area from the radius, then divide.", "why do electrons move opposite to I? (They are "
               "negative.)", "area, then divide."),
              [EQ(f"A = \\pi r^2 = {dr['A']}\\;\\mathrm{{m^2}}"),
               EQ(f"v_d = \\frac{{I}}{{n|q|A}} = \\frac{{{dr['I']}}}{{({nd['n']})({dr['e']})({dr['A']})}} = "
                  f"{dr['v']}\\;\\mathrm{{m/s}}", answer=True),
               T("The electrons drift opposite to the current.", "drift")]),
        slide("e2a", "example", "Example 2: current density", 1,
              ("the book's example: a lamp on thicker wire.", "what do you need besides I? (The area.)",
               "J is I over A."),
              [T(f"A lamp draws {lp['I']} A through copper wire of diameter {lp['d']} mm."),
               T("Find the current density.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("area first, then divide.", "thicker wire, same current: J up or down? (Down.)", "I over A."),
              [EQ(f"A = \\pi r^2 = {lp['A']}\\;\\mathrm{{m^2}}"),
               EQ(f"J = \\frac{{I}}{{A}} = {lp['J']}\\;\\mathrm{{A/m^2}}", answer=True)]),

        slide("y01", "example", "Your turn: thinner wire", 2,
              ("our own exercise.", "does v_d depend only on the wire's thickness? (No: on I over A.)",
               "same steps."),
              [T(f"A {ty['g']}-gauge copper wire (diameter {ty['d']} mm) carries {ty['I']} A."),
               T("Find its area and the drift speed.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("still very slow.", "compare with Example 1: why is v_d smaller? (The current halved, but the "
               "area shrank less.)", "area, then v_d."),
              [EQ(f"A = {ty['A']}\\;\\mathrm{{m^2}}", answer=True),
               EQ(f"v_d = \\frac{{{ty['I']}}}{{({nd['n']})({ty['e']})({ty['A']})}} = {ty['v']}\\;\\mathrm{{m/s}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: why some materials resist current more than others.", "what is v_d? (The slow average "
               "drift.)", "I = nqAv_d."),
              [T("$I = nqAv_d$: drift velocity is slow, the signal is fast."),
               T("Copper: one free electron per atom."),
               T("Current density $J = I/A = n|q|v_d$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 and 2 are the book's; the "
               "exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define the drift velocity of charges moving through a metal.",
                   "Define the vector current density.",
                   "Describe the operation of an incandescent lamp."],
                  slides,
                  [claim("drift", "Free charges in a conductor drift with average velocity v_d; the current is "
                                  "I = nqAv_d, and electrons drift opposite to the conventional current."),
                   claim("ncu", "Copper has one free electron per atom, so n equals the number of atoms per cubic "
                                "metre, (mass density / molar mass) N_A."),
                   claim("jdens", "Current density is the current per unit area, J = I/A = n|q|v_d; as a vector "
                                  "J = nq v_d, along the flow of positive charge."),
                   claim("lamp", "An incandescent lamp passes current through a thin tungsten filament that heats "
                                 "until it glows; most of the energy is given off as heat.")],
                  [drawing("d_wire", "e_circuit", "A wire carrying current I; electrons drift the other way.",
                           mode="wire", labels=["", "$A$", "$I$", "$v_d$"])])
