"""14.07 Fluid Dynamics (OpenStax 14.5). Our own words and drawings. Book values come from
assets/up1/data/ch14.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "14.07"
TITLE = "Fluid Dynamics"


def hose() -> dict:
    """The book's Example 14.5: 0.500 L/s through a hose of radius 0.900 cm and a nozzle 0.500 cm across.
    Speeds from Q = A v; continuity checks them. Also used by section 14.08."""
    h = data(14)["garden_hose"]
    q = h["Q_L_s"] * 1e-3
    r1, r2 = h["r_hose_cm"] / 100, h["d_nozzle_cm"] / 2 / 100
    v1, v2 = q / (math.pi * r1 ** 2), q / (math.pi * r2 ** 2)
    assert abs(v1 * math.pi * r1 ** 2 - v2 * math.pi * r2 ** 2) < 1e-12
    return {"Q_L": f"{h['Q_L_s']:.3f}", "Q": sci(q, 3), "r1": f"{100 * r1:.3f}", "d2": f"{h['d_nozzle_cm']:.3f}",
            "r2": f"{100 * r2:.3f}", "v1": sf(v1, 3), "v2": sf(v2, 3), "ratio": f"{v2 / v1:.0f}",
            "v1_num": v1, "v2_num": v2}


def drum() -> dict:
    """Our Example 2: how long the same hose takes to fill a 200 L drum."""
    q = data(14)["garden_hose"]["Q_L_s"]
    v = 200.0
    t = v / q
    return {"V": f"{v:.0f}", "t": f"{t:.0f}", "min": sf(t / 60, 3)}


def narrowing() -> dict:
    """Your turn: water at 1.50 m/s in a pipe of radius 2.00 cm that narrows to 1.00 cm."""
    r1, r2, v1 = 2.00, 1.00, 1.50
    v2 = v1 * (r1 / r2) ** 2
    q = math.pi * (r1 / 100) ** 2 * v1
    m_dot = data(14)["density_kg_m3"]["water"] * q
    return {"r1": f"{r1:.2f}", "r2": f"{r2:.2f}", "v1": f"{v1:.2f}", "v2": sf(v2, 3), "Q": sci(q, 3),
            "Q_L": sf(1000 * q, 3), "m": sf(m_dot, 3)}


def spec() -> dict:
    h, dr, n = hose(), drum(), narrowing()
    litre = sci(1e-3, 1)
    slides = [
        slide("s01", "intro", TITLE, 2, ("now the fluid moves: rivers, pipes, blood, wind.",
              "why does water squirt faster when you cover the end of a hose? (We will see.)",
              "flowing fluids."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("two kinds of flow, one rate, one rule.", "how is flow measured at a tap? (Litres per second.)",
               "how fast and how much."),
              [T("Describe laminar and turbulent flow."), T("Find the flow rate of a fluid."),
               T("Use the continuity equation.")]),

        slide("k01", "concepts", "Two kinds of flow", 4,
              ("smooth flow slides in layers; rough flow swirls and mixes.",
               "which is smoke from a candle just above the flame? (Laminar.) Higher up? (Turbulent.)",
               "smooth layers, or swirls."),
              [T("Laminar: smooth layers that slide past each other.", "c_flow"),
               T("Turbulent: swirls and eddies that mix the fluid.", "c_flow"),
               T("An ideal fluid has no internal friction (no viscosity).", "c_flow")], diagram="d_flow"),
        slide("k02", "concepts", "Flow rate", 4,
              ("in one second, a slab of fluid of area A and length v passes the point.",
               "what are the units of A × v? (m² × m/s = m³/s.)", "volume per second."),
              [T("Flow rate $Q$: the volume passing a point each second.", "c_Q"),
               EQ("Q = \\frac{dV}{dt} = A v"),
               T(f"Unit: m³/s; also L/s, with 1 L $= {litre}$ m³.", "c_Q")]),
        slide("k03", "concepts", "The continuity equation", 4,
              ("water cannot pile up or vanish in a full pipe, so the flow rate is the same everywhere.",
               "cover half a hose's end: faster or slower? (Faster.)", "narrow pipe, fast flow."),
              [T("What goes in each second must come out:", "c_cont"),
               EQ("A_1 v_1 = A_2 v_2"),
               T("A narrower pipe means faster flow.", "c_cont")], diagram="d_cont"),
        slide("k04", "concepts", "Mass flow", 2,
              ("for gases the density can change, so track mass instead.",
               "is the mass per second the same at both ends? (Yes.)", "kilograms per second."),
              [T("The mass passing each second is the same everywhere:", "c_mass"),
               EQ("\\rho_1 A_1 v_1 = \\rho_2 A_2 v_2"),
               T("For a liquid $\\rho$ stays the same, so $A_1 v_1 = A_2 v_2$.", "c_mass")]),

        slide("e1a", "example", "Example 1: a garden hose", 1,
              ("the book's Example 14.5.", "guess the nozzle speed: walking pace or faster?",
               "Q = Av, twice."),
              [T(f"Water flows at {h['Q_L']} L/s through a hose of radius {h['r1']} cm."),
               T(f"It leaves through a nozzle {h['d2']} cm across. Find the speed in the hose and in the nozzle.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"Q = {h['Q']} m³/s; the nozzle radius is {h['r2']} cm.",
               f"how many times faster in the nozzle? (About {h['ratio']}.)", "same Q, smaller A, bigger v."),
              [EQ(f"v_1 = \\frac{{Q}}{{\\pi r_1^2}} = {h['v1']}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"v_2 = \\frac{{Q}}{{\\pi r_2^2}} = {h['v2']}\\;\\mathrm{{m/s}}", answer=True),
               T(f"About {h['ratio']} times faster in the nozzle.")]),
        slide("e2a", "example", "Example 2: filling a drum", 1,
              ("our own example.", "guess: seconds, minutes or hours?", "time = volume ÷ flow rate."),
              [T(f"How long does the same hose take to fill a {dr['V']} L drum?")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("the nozzle changes the speed, not the flow rate.", "would a wider nozzle fill it faster? "
               "(Not if the tap gives the same Q.)", "V ÷ Q."),
              [EQ(f"t = \\frac{{V}}{{Q}} = {dr['t']}\\;\\mathrm{{s}}", answer=True),
               T(f"About {dr['min']} minutes.")]),

        slide("y01", "example", "Your turn: a narrowing pipe", 3,
              ("area goes with radius squared.", f"how much faster at half the radius? ({2 ** 2} times.)",
               "continuity, then Q = Av."),
              [T(f"Water moves at {n['v1']} m/s in a pipe of radius {n['r1']} cm. The pipe narrows to "
                 f"{n['r2']} cm."),
               T("Find the speed in the narrow part, the flow rate, and the mass of water per second."),
               T(f"Water: ${sci(data(14)['density_kg_m3']['water'], 3)}$ kg/m³.")]),
        slide("y02", "example", "Your turn: answer", 2,
              (f"water has {sf(data(14)['density_kg_m3']['water'], 4)} kg per cubic metre.", "does the mass flow change in the narrow part? (No.)",
               f"half the radius, {2 ** 2} times the speed."),
              [EQ(f"v_2 = \\left(\\frac{{r_1}}{{r_2}}\\right)^2 v_1 = {n['v2']}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"Q = A_1 v_1 = {n['Q']}\\;\\mathrm{{m^3/s}}", answer=True),
               T(f"That is {n['Q_L']} L/s, or {n['m']} kg of water each second.")]),

        slide("z01", "close", "Summary", 2,
              ("next, section 14.8: pressure in a moving fluid.", "what stays the same along a pipe? (Q.)",
               "Q = Av, the same all along."),
              [T("Laminar flow is smooth; turbulent flow swirls."), T("$Q = Av$, in m³/s."),
               T("$A_1 v_1 = A_2 v_2$: narrow means fast."), T("For gases, use $\\rho A v$.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); Example 1 is the book's "
               "Example 14.5.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe laminar and turbulent flow.", "Find the flow rate of a fluid.",
                   "Use the continuity equation."],
                  slides,
                  [claim("c_flow", "Laminar flow is smooth and layered; turbulent flow has eddies; an ideal fluid "
                                   "has negligible viscosity."),
                   claim("c_Q", "Flow rate Q = dV/dt = A v, SI unit m^3/s."),
                   claim("c_cont", "For an incompressible fluid, A1 v1 = A2 v2."),
                   claim("c_mass", "In general rho1 A1 v1 = rho2 A2 v2 (conservation of mass).")],
                  [drawing("d_flow", "flow_types", "Laminar and turbulent flow."),
                   drawing("d_cont", "continuity", "A pipe narrowing from A1 to A2: the water speeds up.")])
