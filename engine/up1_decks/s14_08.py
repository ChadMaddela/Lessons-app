"""14.08 Bernoulli's Equation (OpenStax 14.6). Our own words and drawings. Book values come from
assets/up1/data/ch14.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.s14_07 import hose

ID = "14.08"
TITLE = "Bernoulli's Equation"


def hose_pressure() -> dict:
    """The book's Example 14.6: the hose of Example 14.5, nozzle open to the air at 1.01e5 Pa. Pressure in the hose
    from Bernoulli at one height. The book rounds the speeds first; both results are kept."""
    d = data(14)
    rho, p2 = d["density_kg_m3"]["water"], d["garden_hose"]["p_nozzle_pa"]
    h = hose()
    v1, v2 = h["v1_num"], h["v2_num"]
    p1 = p2 + 0.5 * rho * (v2 ** 2 - v1 ** 2)
    v1r, v2r = float(h["v1"]), float(h["v2"])
    p1_book = p2 + 0.5 * rho * (v2r ** 2 - v1r ** 2)
    assert abs(p1 + 0.5 * rho * v1 ** 2 - (p2 + 0.5 * rho * v2 ** 2)) < 1e-6 * p1
    return {"v1": h["v1"], "v2": h["v2"], "p2": sci(p2, 3), "p2_txt": sf(p2, 3), "p1": sci(p1, 3), "p1_book": sci(p1_book, 3), "p1_book_txt": sf(p1_book, 3),
            "times": sf(p1 / d["atm_pa"], 2)}


def fire_hose() -> dict:
    """The book's Example 14.7: 40.0 L/s in a hose 6.40 cm across at gauge pressure 1.62e6 Pa, up 10.0 m to a
    nozzle 3.00 cm across. The nozzle's gauge pressure comes out as zero within the data's rounding."""
    d = data(14)
    f, rho, g = d["fire_hose"], d["density_kg_m3"]["water"], d["g"]
    q = f["Q_L_s"] * 1e-3
    v1 = q / (math.pi * (f["d1_cm"] / 200) ** 2)
    v2 = q / (math.pi * (f["d2_cm"] / 200) ** 2)
    p2 = f["p1_gauge_pa"] + 0.5 * rho * (v1 ** 2 - v2 ** 2) - rho * g * f["rise_m"]
    assert abs(p2) < 0.01 * f["p1_gauge_pa"]  # zero to the accuracy of the data: the water leaves into open air
    return {"d1": f"{f['d1_cm']:.2f}", "Q": f"{f['Q_L_s']:.1f}", "p1": sci(f["p1_gauge_pa"], 3),
            "h": f"{f['rise_m']:.1f}", "d2": f"{f['d2_cm']:.2f}", "v1": sf(v1, 3), "v2": sf(v2, 3),
            "left": f"{p2:.0f}", "pct": sf(100 * abs(p2) / f["p1_gauge_pa"], 1)}


def leak() -> dict:
    """Your turn: water leaves a small hole 1.25 m below the surface of an open tank (Torricelli). Same pressure
    (air) at both points and the surface barely moves, so v = sqrt(2 g h)."""
    g, h = data(14)["g"], 1.25
    v = math.sqrt(2 * g * h)
    assert abs(0.5 * v ** 2 - g * h) < 1e-9  # Bernoulli per unit mass between the surface and the hole
    return {"h": f"{h:.2f}", "v": sf(v, 3)}


def spec() -> dict:
    hp, fh, lk = hose_pressure(), fire_hose(), leak()
    slides = [
        slide("s01", "intro", TITLE, 2, ("why do two cars passing close seem to pull toward each other? How does "
              "a sprayer pull up liquid?", "seen either? (Most have.)", "fast flow, low pressure."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("one equation links pressure, speed and height.", "what is conserved in a falling ball? (Energy.)",
               "Bernoulli is energy conservation for fluids."),
              [T("Explain each term of Bernoulli’s equation."),
               T("Link Bernoulli’s equation to energy."),
               T("Use Bernoulli’s equation on pipes and nozzles.")]),

        slide("k01", "concepts", "Bernoulli’s equation", 4,
              ("follow the same bit of water from point 1 to point 2 along the pipe.",
               "which terms change if the pipe stays level? (p and v only.)",
               "pressure + motion + height: the total stays the same."),
              [T("Steady flow, no friction, along one streamline:", "c_bern"),
               EQ("p_1 + \\tfrac{1}{2}\\rho v_1^2 + \\rho g y_1 = p_2 + \\tfrac{1}{2}\\rho v_2^2 + \\rho g y_2")],
              diagram="d_bern"),
        slide("k02", "concepts", "It is energy conservation", 3,
              ("½ρv² is kinetic energy per cubic metre; ρgy is potential energy per cubic metre.",
               "what is a pascal in energy terms? (A joule per cubic metre.)",
               "pressure does work; the work becomes speed or height."),
              [T("The pressure difference does work on the fluid.", "c_energy"),
               T("That work changes its kinetic and potential energy.", "c_energy"),
               T("Each term is energy per cubic metre: J/m³ = Pa.", "c_energy")]),
        slide("k03", "concepts", "Two special cases", 3,
              ("Bernoulli contains what we already know.", "fluid at rest: what is left? (p = p₀ + ρgh.)",
               "at rest: depth rule; level pipe: speed–pressure rule."),
              [T("Fluid at rest ($v = 0$): $p_2 = p_1 + \\rho g h$, with $h = y_1 - y_2$ (point 2 deeper).",
                 "c_special"),
               T("Level pipe: faster flow, lower pressure.", "c_special"),
               EQ("p_1 + \\tfrac{1}{2}\\rho v_1^2 = p_2 + \\tfrac{1}{2}\\rho v_2^2")]),
        slide("k04", "concepts", "Faster flow, lower pressure", 3,
              ("in the narrow throat the water is faster, so its pressure is lower: the water in that tube stands "
               "lowest.", "where is the pressure lowest? (In the throat.)", "speed up, pressure down."),
              [T("Water speeds up in the narrow part, and its pressure drops.", "c_princ"),
               T("The open tubes show it: the water stands lowest above the throat.", "c_princ")],
              diagram="d_venturi"),
        slide("k05", "concepts", "Where we see it", 3,
              ("each case: fast air, low pressure, a push toward the fast stream.",
               "why does the shower curtain move in? (Fast air and water inside: lower pressure.)",
               "fast stream pulls things in."),
              [T("Two cars passing: the air between them speeds up and its pressure drops.", "c_apps"),
               T("Sprayers and gas burners: a fast stream pulls in a second fluid.", "c_apps"),
               T("A tube facing the flow reads a higher pressure: it measures speed.", "c_apps")]),

        slide("e1a", "example", "Example 1: pressure in the hose", 1,
              (f"the book's Example 14.6, the hose from section 14.7; the book takes air pressure as {hp['p2_txt']} Pa "
               "here.", "more or less than air pressure in the hose? "
               "(More.)", "level pipe: speed–pressure rule."),
              [T(f"From section 14.7: $v_1 = {hp['v1']}$ m/s in the hose, $v_2 = {hp['v2']}$ m/s in the nozzle."),
               T(f"The nozzle opens to the air, $p_2 = {hp['p2']}$ Pa. Find the pressure $p_1$ in the hose.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"rounding the speeds first gives {hp['p1_book_txt']} Pa, as in the book.", f"how many atmospheres? (About {hp['times']}.)", "slow water, high pressure."),
              [EQ(f"p_1 = p_2 + \\tfrac{{1}}{{2}}\\rho (v_2^2 - v_1^2) = {hp['p1']}\\;\\mathrm{{Pa}}", answer=True),
               T(f"About {hp['times']} times air pressure: slow water in the hose, high pressure.")]),
        slide("e2a", "example", "Example 2: a fire hose", 1,
              ("the book's Example 14.7.", "the nozzle is higher and narrower: which way do both push the "
               "pressure? (Down.)", "speeds first, then Bernoulli."),
              [T(f"A hose {fh['d1']} cm across carries {fh['Q']} L/s at gauge pressure ${fh['p1']}$ Pa."),
               T(f"It rises {fh['h']} m to a nozzle {fh['d2']} cm across. Find the nozzle pressure.")]),
        slide("e2b", "example", "Example 2: solution", 4,
              (f"the sum comes to {fh['left']} Pa, only {fh['pct']}% of p₁: zero to the accuracy of the data.",
               "why must it be about zero? (The water leaves into open air.)", "speeds from Q = Av, then Bernoulli."),
              [T(f"$v_1 = Q/A_1 = {fh['v1']}$ m/s; $v_2 = Q/A_2 = {fh['v2']}$ m/s."),
               T(f"The nozzle is higher: $y_2 - y_1 = {fh['h']}$ m."),
               EQ("p_2 = p_1 + \\tfrac{1}{2}\\rho (v_1^2 - v_2^2) - \\rho g (y_2 - y_1) \\approx 0", answer=True),
               T("Gauge pressure zero: the water leaves at air pressure.")]),

        slide("y01", "example", "Your turn: a leaking tank", 3,
              ("both points, the surface and the hole, are open to the air.", "does the hole's size matter? "
               "(Not for the speed.)", "same p both ends; the surface hardly moves."),
              [T(f"Water leaks from a small hole {lk['h']} m below the surface of an open tank."),
               T("How fast does it come out?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("p cancels; the surface speed is about zero.", "where have we seen √(2gh)? (Free fall.)",
               "as fast as falling the same height."),
              [EQ(f"v = \\sqrt{{2 g h}} = {lk['v']}\\;\\mathrm{{m/s}}", answer=True),
               T(f"As fast as a stone dropped {lk['h']} m.")]),

        slide("z01", "close", "Summary", 2,
              ("next, section 14.9: real fluids have friction.", "in a level pipe, where is the pressure lowest? "
               "(Where it is fastest.)", "Bernoulli = energy per volume."),
              [T("$p + \\tfrac{1}{2}\\rho v^2 + \\rho g y$ stays the same along a streamline."),
               T("It is energy conservation per cubic metre."), T("Level flow: faster means lower pressure."),
               T("Leak: $v = \\sqrt{2gh}$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); examples are the book's "
               "Examples 14.6 and 14.7.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain each term of Bernoulli's equation.", "Link Bernoulli's equation to energy.",
                   "Use Bernoulli's equation on pipes and nozzles."],
                  slides,
                  [claim("c_bern", "For steady, incompressible, frictionless flow, p + 1/2 rho v^2 + rho g y is "
                                   "constant along a streamline."),
                   claim("c_energy", "Bernoulli's equation is the work-energy theorem per unit volume."),
                   claim("c_special", "With v = 0 it gives p2 = p1 + rho g h; at constant height it gives "
                                      "Bernoulli's principle."),
                   claim("c_princ", "At constant height, where a fluid moves faster its pressure is lower."),
                   claim("c_apps", "Applications include passing vehicles, entrainment devices and flow-speed "
                                   "measurement with a tube facing the flow.")],
                  [drawing("d_bern", "bernoulli_pipe", "Water flows from a wide low pipe up into a narrow high one."),
                   drawing("d_venturi", "venturi", "A narrow throat: faster flow and lower pressure.")])
