"""14.03 Fluids, Density, and Pressure (Part 2) (OpenStax 14.1, second part). Our own words and drawings. Book
values come from assets/up1/data/ch14.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "14.03"
TITLE = "Fluids, Density, and Pressure (Part 2)"


def dam() -> dict:
    """The book's dam example (Example 14.1): 500 m wide, water 80.0 m deep. Average pressure and total force."""
    d = data(14)
    rho, g, w, h = d["density_kg_m3"]["water"], d["g"], d["dam"]["width_m"], d["dam"]["depth_m"]
    p_avg = rho * g * h / 2
    area = w * h
    f = p_avg * area
    assert abs(f - rho * g * w * h ** 2 / 2) < 1e-6 * f  # the same as adding up rho g y over the face
    return {"w": f"{w:.0f}", "h": f"{h:.1f}", "half": f"{h / 2:.1f}", "p": sci(p_avg, 3), "A": sci(area, 3),
            "F": sci(f, 3)}


def scale_height() -> dict:
    """The book's estimate for the atmosphere: nitrogen (m = 4.8e-26 kg) at 300 K. 1/alpha = k_B T / (m g), and the
    pressure there is p0/e."""
    a = data(14)["atmosphere"]
    inv_alpha = a["boltzmann_J_K"] * a["T_K"] / (a["n2_mass_kg"] * a["g"])
    p0 = data(14)["atm_pa"]
    p_there = p0 * math.exp(-1)
    return {"m": sci(a["n2_mass_kg"], 2), "T": f"{a['T_K']:.0f}", "k": sci(a["boltzmann_J_K"], 3), "k_txt": f"{a['boltzmann_J_K']:.2e}",
            "g": f"{a['g']:.2f}", "H": sci(inv_alpha, 2), "H_km": f"{inv_alpha / 1000:.1f}",
            "p": sci(p_there, 3), "pct": f"{100 * math.exp(-1):.0f}"}


def sea_10m() -> dict:
    """Our check of a rule of thumb: 10.0 m of sea water adds about one atmosphere."""
    d = data(14)
    extra = d["density_kg_m3"]["sea_water"] * d["g"] * 10.0
    return {"extra": sci(extra, 3), "ratio": f"{extra / d['atm_pa']:.1f}"}


def pool() -> dict:
    """Your turn: gauge and absolute pressure at the bottom of a 2.00 m deep pool."""
    d = data(14)
    h = 2.00
    pg = d["density_kg_m3"]["water"] * d["g"] * h
    one_atm = d["atm_pa"] / (d["density_kg_m3"]["water"] * d["g"])
    return {"h": f"{h:.2f}", "pg": sci(pg, 3), "pabs": sci(pg + d["atm_pa"], 3), "atm": sci(d["atm_pa"], 4),
            "one_atm": f"{one_atm:.1f}"}


def spec() -> dict:
    dm, sh, sea, pl = dam(), scale_height(), sea_10m(), pool()
    d = data(14)
    water = T(f"Use $\\rho = {sci(d['density_kg_m3']['water'], 3)}$ kg/m³ and $g = {d['g']:.2f}$ m/s².")
    slides = [
        slide("s01", "intro", TITLE, 2, ("why do your ears hurt at the bottom of a pool?",
              "have you felt that? (Most have.)", "pressure grows as you go deeper."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("one formula, p = p₀ + ρgh, does most of the work today.",
               "why is a dam thicker at the bottom? (More pressure down there.)",
               "depth, shape, and air."),
              [T("Find the pressure at a depth in a liquid."),
               T("Explain why the shape of the container does not matter."),
               T("Describe how air pressure falls with height.")]),

        slide("k01", "concepts", "Pressure grows with depth", 4,
              ("the liquid above a point has weight, and it rests on that point.",
               "is the pressure at the bottom of a glass bigger than at the top? (Yes.)",
               "deeper: more liquid on top, more pressure."),
              [T("The liquid above presses down with its weight:", "c_depth"),
               EQ("p = p_0 + \\rho g h"),
               T("$p_0$: air pressure at the surface; $h$: depth.", level=1),
               T(f"10.0 m of sea water adds ${sea['extra']}$ Pa: about {sea['ratio']} atm.", "c_depth")],
              diagram="d_depth"),
        slide("k02", "concepts", "Why pressure grows with depth", 3,
              ("a column of area A and height h has volume Ah, mass ρAh and weight ρAhg.",
               "does the area matter in the end? (No: it cancels.)",
               "weight of the column ÷ its area."),
              [T("A column of liquid, area $A$, height $h$, weighs $\\rho (A h) g$.", "c_column"),
               T("Spread over the area $A$, the extra pressure is:", "c_column"),
               EQ("p - p_0 = \\frac{\\rho (A h) g}{A} = \\rho g h")]),
        slide("k03", "concepts", "Shape does not matter", 3,
              ("only the depth below the surface counts, not how wide the container is.",
               "will the water stand higher in the wide part? (No: same level everywhere.)",
               "same depth, same pressure."),
              [T("Pressure depends only on depth, not on the container’s shape.", "c_shape"),
               T("So connected containers fill to the same level.", "c_shape")], diagram="d_vessels"),
        slide("k04", "concepts", "Air pressure falls with height", 4,
              ("air is squeezed by the air above it, so it gets thinner as you go up.",
               "why is it hard to breathe on a high mountain? (Less air in each breath.)",
               "each step up, the pressure drops by the same fraction."),
              [T("Air thins out as you climb: pressure falls by the same fraction for each step up.", "c_air"),
               EQ("p = p_0\\, e^{-\\alpha y}, \\quad \\alpha = \\frac{m g}{k_B T}"),
               T("$m$: mass of one molecule; $k_B$: Boltzmann’s constant; $T$: temperature in kelvin.", level=1)]),

        slide("e1a", "example", "Example 1: the force on a dam", 1,
              ("the book's dam example (Example 14.1).", "guess: is the force huge? (Yes.)",
               "pressure times area, but which pressure?"),
              [T(f"A dam is {dm['w']} m wide. The water is {dm['h']} m deep at the dam."),
               T("Find the average pressure on the dam and the total force."), water], diagram="d_dam"),
        slide("e1b", "example", "Example 1: solution", 4,
              ("pressure grows evenly with depth, so the average is the pressure halfway down.",
               "why not use the full depth? (That is the largest pressure, not the average.)",
               "average pressure × area."),
              [T(f"Pressure grows evenly, so use half the depth, {dm['half']} m:"),
               EQ(f"p_{{avg}} = \\rho g \\frac{{h}}{{2}} = {dm['p']}\\;\\mathrm{{Pa}}", answer=True),
               T(f"Area $A = {dm['A']}$ m², so:"),
               EQ(f"F = p_{{avg}} A = {dm['F']}\\;\\mathrm{{N}}", answer=True)],
              diagram="d_dam"),
        slide("e2a", "example", "Example 2: how thick is the air?", 1,
              ("the book's estimate for the atmosphere.", "guess: kilometres or hundreds of km?",
               "the height where the pressure has dropped by a factor e."),
              [T(f"Air is mostly nitrogen: $m = {sh['m']}$ kg per molecule, at $T = {sh['T']}$ K."),
               T(f"Find $1/\\alpha$, the height over which the pressure falls by a factor $e$. "
                 f"Use $g = {sh['g']}$ m/s².")]),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"Boltzmann's constant from the book: k_B = {sh['k_txt']} J/K.",
               "is that higher than the tallest mountains? (About as high.)",
               f"every {sh['H_km']} km up, the pressure drops to about {sh['pct']}%."),
              [EQ(f"\\frac{{1}}{{\\alpha}} = \\frac{{k_B T}}{{m g}} = {sh['H']}\\;\\mathrm{{m}}", answer=True),
               T(f"That is about {sh['H_km']} km. There, the pressure is $p_0/e$, about {sh['pct']}% of $p_0$.")]),

        slide("y01", "example", "Your turn: the bottom of a pool", 3,
              ("gauge pressure counts only the water; absolute adds the air on top.",
               "which is bigger? (Absolute.)", "ρgh, then add p₀."),
              [T(f"A pool is {pl['h']} m deep. Find the pressure from the water at the bottom ($\\rho g h$)."),
               T(f"Then add the air: $p_0 = {pl['atm']}$ Pa."), water]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the air above adds much more than 2 m of water.", "how deep must you go for the water to add one more "
               f"atmosphere? (About {pl['one_atm']} m.)", "water: ρgh; total: add p₀."),
              [EQ(f"\\rho g h = {pl['pg']}\\;\\mathrm{{Pa}}", answer=True),
               EQ(f"p = p_0 + \\rho g h = {pl['pabs']}\\;\\mathrm{{Pa}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 14.4: how pressure is measured.", "what sets the pressure: depth or shape? (Depth.)",
               "p = p₀ + ρgh."),
              [T("$p = p_0 + \\rho g h$ in a liquid at rest."), T("Only depth matters, not shape."),
               T("Fluid pressure pushes equally in all directions."),
               T("Air pressure falls by the same fraction for each step up.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); examples are the book's dam "
               "example and its estimate for the atmosphere.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Find the pressure at a depth in a liquid.",
                   "Explain why the shape of the container does not matter.",
                   "Describe how air pressure falls with height."],
                  slides,
                  [claim("c_depth", "In a liquid of constant density at rest, p = p0 + rho g h at depth h."),
                   claim("c_column", "The extra pressure rho g h is the weight of the liquid column per unit area."),
                   claim("c_shape", "The pressure in a static fluid depends only on depth, not on the container's "
                                    "shape."),
                   claim("c_air", "At constant temperature, air pressure falls exponentially with height: "
                                  "p = p0 exp(-alpha y), alpha = mg/(k_B T).")],
                  [drawing("d_depth", "depth_column", "An open tank: p = p0 + rho g h at depth h, in every "
                                                       "direction."),
                   drawing("d_vessels", "vessels", "Connected vessels of different shapes fill to one level."),
                   drawing("d_dam", "dam", "Water pushes on a dam harder with depth.")])
