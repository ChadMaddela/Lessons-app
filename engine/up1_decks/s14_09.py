"""14.09 Viscosity and Turbulence (OpenStax 14.7). Our own words and drawings. Book values come from
assets/up1/data/ch14.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "14.09"
TITLE = "Viscosity and Turbulence"


def duct() -> dict:
    """The book's Example 14.8: air at 20 C, 0.054 Pa across a duct 18.00 cm across and 20 m long. Flow rate from
    Poiseuille's law, time to replace the air of a 12 m x 6 m x 3 m room, and the flow with half the diameter."""
    d = data(14)
    a = d["air_duct"]
    eta, r, length, dp = d["viscosity_pa_s"]["air_20C"], a["d_cm"] / 200, a["length_m"], a["dp_pa"]
    res = 8 * eta * length / (math.pi * r ** 4)
    q = dp / res
    room = a["room_m"][0] * a["room_m"][1] * a["room_m"][2]
    t = room / q
    q_half = dp * math.pi * (r / 2) ** 4 / (8 * eta * length)
    assert abs(q / q_half - 16) < 1e-9
    return {"eta": sci(eta, 3), "d": f"{a['d_cm']:.2f}", "l": f"{length:.0f}", "dp": f"{dp:.3f}",
            "room": f"{a['room_m'][0]} m × {a['room_m'][1]} m × {a['room_m'][2]} m", "V": f"{room:.0f}",
            "R": sci(res, 3), "Q": sci(q, 3), "t": sci(t, 3), "hours": sf(t / 3600, 3), "Q_half": sci(q_half, 3),
            "q": q, "r": r}


def reynolds() -> dict:
    """The book's Example 14.9: is the duct flow laminar? N_R = 2 rho v r / eta with air at 1.23 kg/m^3, and the
    speed at which N_R reaches 2000."""
    d = data(14)
    du = duct()
    rho, eta, r = d["air_duct"]["air_density"], d["viscosity_pa_s"]["air_20C"], du["r"]
    v = du["q"] / (math.pi * r ** 2)
    nr = 2 * rho * v * r / eta
    lim = d["air_duct"]["laminar_below"]
    v_lim = lim * eta / (2 * rho * r)
    assert nr < lim
    return {"rho": f"{rho:.2f}", "v": sf(v, 3), "NR": sci(nr, 3), "lim": f"{lim}", "v_lim": sf(v_lim, 2),
            "r": f"{100 * r:.2f}"}


def water_pipe() -> dict:
    """Your turn: water at 20 C moving at 0.500 m/s in a pipe of radius 1.00 cm. Laminar or turbulent?"""
    d = data(14)
    rho, eta, v, r = d["density_kg_m3"]["water"], d["viscosity_pa_s"]["water_20C"], 0.500, 1.00e-2
    nr = 2 * rho * v * r / eta
    assert nr > d["air_duct"]["turbulent_above"]
    return {"v": f"{v:.3f}", "r": f"{100 * r:.2f}", "eta": sci(eta, 4), "NR": sci(nr, 3),
            "top": f"{d['air_duct']['turbulent_above']}"}


def spec() -> dict:
    d = data(14)
    eta, lam, turb = d["viscosity_pa_s"], d["air_duct"]["laminar_below"], d["air_duct"]["turbulent_above"]
    du, re, wp = duct(), reynolds(), water_pipe()
    slides = [
        slide("s01", "intro", TITLE, 2, ("honey pours slowly, water quickly: real fluids have internal friction.",
              "which is thicker: honey or water? (Honey.)", "friction inside a fluid."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("viscosity, flow in a tube, and when flow turns rough.",
               "why are blood vessels so sensitive to narrowing? (We will see: r⁴.)",
               "friction, tubes, turbulence."),
              [T("Explain what viscosity is."), T("Use Poiseuille’s law for flow in a tube."),
               T("Use the Reynolds number to predict turbulence.")]),

        slide("k01", "concepts", "Viscosity", 4,
              ("the fluid sticks to both plates; the layers between slide over each other and resist.",
               "is more force needed for a thicker fluid? (Yes: bigger η.)", "viscosity = fluid friction."),
              [T("Viscosity $\\eta$ is a fluid’s internal friction.", "c_eta"),
               T("To drag a plate over a fluid layer takes a force:", "c_eta"),
               EQ("F = \\eta \\frac{v A}{L}"), T("Unit: Pa·s.", level=1)], diagram="d_plates"),
        slide("k02", "concepts", "Some viscosities", 2,
              ("values from the book's viscosity table.", "which has the lowest η? (Air.)",
               "warm liquids flow more easily."),
              [T(f"Water at 20 °C: ${sci(eta['water_20C'], 4)}$ Pa·s; at 37 °C: ${sci(eta['water_37C'], 4)}$ Pa·s.",
                 "c_table"),
               T(f"Blood at 37 °C: ${sci(eta['blood_37C'], 4)}$ Pa·s.", "c_table"),
               T(f"Olive oil: ${sf(eta['olive_oil_20C'], 3)}$ Pa·s. Air: ${sci(eta['air_20C'], 3)}$ Pa·s.", "c_table"),
               T("A liquid flows more easily when it is warm.", "c_table")]),
        slide("k03", "concepts", "Flow in a tube", 3,
              ("the fluid at the wall does not move; the middle moves fastest.",
               "what drives the flow? (A pressure difference.)", "pressure pushes; resistance holds back."),
              [T("The fluid sticks to the wall and is fastest in the middle.", "c_tube"),
               T("A pressure difference drives it against a resistance $R$:", "c_tube"),
               EQ("Q = \\frac{p_1 - p_2}{R}")], diagram="d_pois"),
        slide("k04", "concepts", "Poiseuille’s law", 4,
              ("the radius enters to the fourth power: small changes matter a lot.",
               f"halve the radius: how much less flow? ({2 ** 4} times.)", "radius is everything."),
              [EQ("R = \\frac{8 \\eta l}{\\pi r^4}"),
               EQ("Q = \\frac{(p_1 - p_2)\\, \\pi r^4}{8 \\eta l}"),
               T(f"Half the radius: {2 ** 4} times less flow.", "c_pois")]),
        slide("k05", "concepts", "Laminar or turbulent?", 4,
              ("the Reynolds number compares the fluid's motion with its stickiness.",
               "fast, wide, thin fluid: laminar or turbulent? (Turbulent.)", "big N_R, rough flow."),
              [T("The Reynolds number for flow in a tube:", "c_re"),
               EQ("N_R = \\frac{2 \\rho v r}{\\eta}"),
               T(f"Below about {lam}: laminar. Above about {turb}: turbulent.", "c_re"),
               T("In between, the flow can switch back and forth.", "c_re")]),

        slide("e1a", "example", "Example 1: air conditioning", 1,
              ("the book's Example 14.8.", "guess: minutes or hours to replace the room's air?",
               "Poiseuille, then time = volume ÷ Q."),
              [T(f"Air (${du['eta']}$ Pa·s) flows through a duct {du['d']} cm across and {du['l']} m long."),
               T(f"The pressure difference is {du['dp']} Pa. Find the flow rate, and the time to replace the air "
                 f"in a {du['room']} room. Assume laminar flow.")]),
        slide("e1b", "example", "Example 1: solution", 4,
              (f"the radius is {du['d']}/2 cm, and R = {du['R']} Pa·s/m³.", "what if the duct were half as wide? "
               "(1/16 of the flow.)", "small push, slow flow."),
              [EQ(f"Q = \\frac{{\\Delta p\\, \\pi r^4}}{{8 \\eta l}} = {du['Q']}\\;\\mathrm{{m^3/s}}", answer=True),
               EQ(f"t = \\frac{{V}}{{Q}} = \\frac{{{du['V']}}}{{Q}} = {du['t']}\\;\\mathrm{{s}}", answer=True),
               T(f"About {du['hours']} hours. Half the diameter: ${du['Q_half']}$ m³/s.")]),
        slide("e2a", "example", "Example 2: was it laminar?", 1,
              ("the book's Example 14.9: check the assumption.", "how would we know? (Find N_R.)",
               "speed from Q, then N_R."),
              [T(f"For the duct of Example 1, with air at {re['rho']} kg/m³:"),
               T("Is the flow laminar? At what speed would it stop being laminar?")]),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"the radius is {re['r']} cm.", "is it close to the limit? (Yes: a little faster and it enters "
               "the in-between zone.)", "N_R below the limit: laminar."),
              [EQ(f"v = \\frac{{Q}}{{\\pi r^2}} = {re['v']}\\;\\mathrm{{m/s}}"),
               EQ(f"N_R = \\frac{{2 \\rho v r}}{{\\eta}} = {re['NR']}", answer=True),
               T(f"Below {re['lim']}: laminar, as assumed. It reaches {re['lim']} at about {re['v_lim']} m/s.")]),

        slide("y01", "example", "Your turn: water in a pipe", 3,
              ("water is far denser than air, with a small η.", "laminar or turbulent? (Guess first.)",
               "find N_R and compare."),
              [T(f"Water at 20 °C (${wp['eta']}$ Pa·s) moves at {wp['v']} m/s in a pipe of radius {wp['r']} cm."),
               T(f"Water: ${sci(data(14)['density_kg_m3']['water'], 3)}$ kg/m³. Is the flow laminar or "
                 "turbulent?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("everyday water pipes are usually turbulent.", "what would make it laminar? (Slower flow.)",
               "big N_R: turbulent."),
              [EQ(f"N_R = \\frac{{2 \\rho v r}}{{\\eta}} = {wp['NR']}", answer=True),
               T(f"Above {wp['top']}: turbulent.")]),

        slide("z01", "close", "Summary", 2,
              ("this ends chapter 14.", "what controls flow in a tube most? (The radius.)",
               "friction, r⁴, and N_R."),
              [T("Viscosity $\\eta$ is internal friction, in Pa·s."),
               T("Poiseuille: $Q = (p_1 - p_2)\\,\\pi r^4 / (8 \\eta l)$."),
               T(f"$N_R = 2\\rho v r/\\eta$: laminar below about {lam}."),
               T(f"Turbulent above about {turb}.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); examples are the book's "
               "Examples 14.8 and 14.9; viscosities from its Table 14.9.1.", "where can you read more? (The section "
               "page.)", "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain what viscosity is.", "Use Poiseuille's law for flow in a tube.",
                   "Use the Reynolds number to predict turbulence."],
                  slides,
                  [claim("c_eta", "Viscosity is internal friction: F = eta v A / L, SI unit Pa s."),
                   claim("c_table", "Viscosities from the book's table; liquid viscosity falls as temperature "
                                    "rises."),
                   claim("c_tube", "In a tube, flow is driven by a pressure difference against a resistance: "
                                   "Q = (p1 - p2)/R."),
                   claim("c_pois", "Poiseuille's law: R = 8 eta l / (pi r^4)."),
                   claim("c_re", f"Reynolds number for a tube N_R = 2 rho v r / eta: laminar below about {lam}, "
                                 f"turbulent above about {turb}.")],
                  [drawing("d_plates", "viscous_plates", "Fluid between a fixed plate and a moving plate."),
                   drawing("d_pois", "poiseuille", "Viscous flow in a tube: fastest on the axis.")])
