"""14.02 Fluids, Density, and Pressure (Part 1) (OpenStax 14.1, first part). Our own words and drawings. Book
values come from assets/up1/data/ch14.json; every number on a slide is computed below. The section has no worked
examples, so Examples 1 and 2 are our own, using the book's density table."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "14.02"
TITLE = "Fluids, Density, and Pressure (Part 1)"

NAMES = {"water": "Water", "ice": "Ice", "aluminum": "Aluminium", "lead": "Lead", "air": "Air"}


def unknown_metal() -> dict:
    """Our Example 1: a block 2.00 cm x 3.00 cm x 5.00 cm of mass 81.0 g. Density, then the closest metal."""
    rho = data(14)["density_kg_m3"]
    sides_cm, m_g = (2.00, 3.00, 5.00), 81.0
    v_cm3 = sides_cm[0] * sides_cm[1] * sides_cm[2]
    v_m3, m_kg = v_cm3 * 1e-6, m_g * 1e-3
    r = m_kg / v_m3
    assert abs(r - 1000 * m_g / v_cm3) < 1e-9  # g/cm^3 times 1000 is kg/m^3
    metals = ("aluminum", "brass", "copper", "iron", "lead")
    best = min(metals, key=lambda k: abs(rho[k] - r))
    assert abs(rho[best] - r) / r < 0.005
    return {"a": f"{sides_cm[0]:.2f}", "b": f"{sides_cm[1]:.2f}", "c": f"{sides_cm[2]:.2f}", "m_g": f"{m_g:.1f}",
            "V_cm3": f"{v_cm3:.1f}", "V": sci(v_m3, 3), "m": f"{m_kg:.4f}", "rho": sci(r, 3),
            "rho_g": sf(r / 1000, 3), "metal": NAMES.get(best, best.capitalize()), "table": sci(rho[best], 3)}


def heel() -> dict:
    """Our Example 2: a 60.0 kg person on one flat foot (150 cm^2) and then on one stiletto heel (1.00 cm^2)."""
    g, m, foot_cm2, heel_cm2 = data(14)["g"], 60.0, 150.0, 1.00
    w = m * g
    p_foot, p_heel = w / (foot_cm2 * 1e-4), w / (heel_cm2 * 1e-4)
    return {"m": f"{m:.1f}", "w": sf(w, 3), "foot": f"{foot_cm2:.0f}", "heel": f"{heel_cm2:.2f}",
            "A_foot": sci(foot_cm2 * 1e-4, 3), "A_heel": sci(heel_cm2 * 1e-4, 3), "p_foot": sci(p_foot, 3),
            "p_heel": sci(p_heel, 3), "times": f"{p_heel / p_foot:.0f}"}


def mercury_litre() -> dict:
    """Your turn: the mass of 1.00 L of mercury, and its specific gravity."""
    rho = data(14)["density_kg_m3"]
    v = 1.00e-3
    m = rho["mercury"] * v
    sg = rho["mercury"] / rho["water"]
    assert abs(m / (rho["water"] * v) - sg) < 1e-9  # a litre of water has mass 1 kg: the ratio is the s.g.
    return {"V": sci(v, 3), "rho": sci(rho["mercury"], 3), "m": sf(m, 3), "sg": sf(sg, 3),
            "water_m": sf(rho["water"] * v, 3)}


def spec() -> dict:
    rho = data(14)["density_kg_m3"]
    b, h, y = unknown_metal(), heel(), mercury_litre()
    per_g_cm3 = 1e-3 / 1e-6  # kg/m^3 in 1 g/cm^3
    sg_ice = sf(rho["ice"] / rho["water"], 3)
    slides = [
        slide("s01", "intro", TITLE, 2, ("water, air and blood all flow; this chapter is about things that flow.",
              "which is heavier: a kilogram of feathers or a kilogram of steel? (Neither.)",
              "two ideas today: density and pressure."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("phases, then density, then pressure.", "what do a knife edge and a snowshoe have in common? "
               "(Both are about area.)", "how packed a material is, and how hard a push is spread."),
              [T("Tell solids, liquids and gases apart."), T("Find density from mass and volume."),
               T("Find pressure from force and area.")]),

        slide("k01", "concepts", "Phases of matter", 3,
              ("particles in a solid stay in place; in a liquid they touch but slide; in a gas they are far "
               "apart.", "is honey a solid or a liquid? (A liquid: it flows, slowly.)",
               "solid keeps its shape; liquid and gas take the shape of the container."),
              [T("Solid: particles held in place; it keeps its shape.", "c_phase"),
               T("Liquid: particles touch but slide; it flows.", "c_phase"),
               T("Gas: particles far apart; it flows and is easy to squeeze.", "c_phase")],
              diagram="d_phases"),
        slide("k02", "concepts", "What is a fluid?", 2,
              ("a fluid cannot hold its shape against a sideways push.",
               "can you squeeze a sealed syringe of water? Of air? (Air only.)",
               "fluid = anything that flows: liquids and gases."),
              [T("Liquids and gases both flow: both are fluids.", "c_fluid"),
               T("A fluid cannot resist a sideways (shear) push for long.", "c_fluid"),
               T("Liquids are hard to compress; gases are easy to compress.", "c_fluid")]),
        slide("k03", "concepts", "Density", 3,
              ("density says how much mass is packed into each cubic metre.",
               "a big log floats but a small stone sinks: which is denser? (The stone.)",
               "density = mass ÷ volume."),
              [T("Density is mass per volume:", "c_rho"), EQ("\\rho = \\frac{m}{V}"),
               T(f"Unit: kg/m³. 1 g/cm³ = {per_g_cm3:.0f} kg/m³.", "c_rho")]),
        slide("k04", "concepts", "Comparing densities", 3,
              ("values from the book's density table.", "which of these would float on water? (Ice, air.)",
               "less dense than water floats; denser sinks."),
              [T(f"{NAMES[k]}: ${sci(rho[k], 3)}$ kg/m³") for k in ("water", "ice", "aluminum", "lead", "air")]),
        slide("k05", "concepts", "Specific gravity", 2,
              ("specific gravity compares a density with water's, so it has no unit.",
               "is the specific gravity of ice more or less than 1? (Less: it floats.)",
               "how many times denser than water."),
              [T("Specific gravity is density compared with water:", "c_sg"),
               EQ("\\text{s.g.} = \\frac{\\rho}{\\rho_{water}}"),
               T(f"It has no unit. Ice: {sg_ice}, less than 1, so ice floats.", "c_sg")]),
        slide("k06", "concepts", "Pressure", 4,
              ("the same force spread over a bigger area presses less on each square metre.",
               "why does a sharp knife cut better? (Small area, big pressure.)",
               "pressure = force ÷ area."),
              [T("Pressure is force per area:", "c_p"), EQ("p = \\frac{F}{A}"),
               T("Unit: pascal, 1 Pa = 1 N/m².", "c_p"),
               T("Same force on a smaller area: bigger pressure.", "c_p")], diagram="d_area"),
        slide("k07", "concepts", "Pressure in a fluid", 2,
              ("a fluid pushes on every surface it touches, straight into the surface.",
               "which way does water push on the side of a glass? (Outward, at right angles.)",
               "fluid pressure pushes at right angles on every surface."),
              [T("A fluid pushes at right angles on every surface it touches.", "c_perp"),
               T("Pressure has a size but no direction: it is a scalar.", "c_perp")]),

        slide("e1a", "example", "Example 1: what metal is it?", 1,
              ("our own example, using the book's density table.", "guess first: heavy or light metal?",
               "find the volume first."),
              [T(f"A block measures {b['a']} cm × {b['b']} cm × {b['c']} cm. Its mass is {b['m_g']} g."),
               T("Find its density, and name the metal from the table.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("change to SI units before dividing.", "why convert cm³ to m³? (To get kg/m³.)",
               f"density {b['rho_g']} g/cm³ matches {b['metal'].lower()}."),
              [T(f"$V = {b['V_cm3']}$ cm³ $= {b['V']}$ m³; $m = {b['m']}$ kg."),
               EQ(f"\\rho = \\frac{{m}}{{V}} = {b['rho']}\\;\\mathrm{{kg/m^3}}", answer=True),
               T(f"Closest in the table: {b['metal'].lower()} (${b['table']}$ kg/m³).")]),
        slide("e2a", "example", "Example 2: foot or heel?", 1,
              ("our own example.", "which hurts more if stepped on? (The heel.)",
               "same weight, very different areas."),
              [T(f"A {h['m']} kg person stands on one flat foot ({h['foot']} cm²)."),
               T(f"Then on one stiletto heel ({h['heel']} cm²). Find the pressure on the floor each time.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"the weight is mg = {h['w']} N; 1 cm² = 10⁻⁴ m².", "how many times bigger? "
               f"({h['times']} times.)", "smaller area, bigger pressure."),
              [EQ(f"p_{{foot}} = \\frac{{m g}}{{A}} = \\frac{{{h['w']}}}{{{h['A_foot']}}} = {h['p_foot']}"
                  "\\;\\mathrm{Pa}", answer=True),
               EQ(f"p_{{heel}} = \\frac{{{h['w']}}}{{{h['A_heel']}}} = {h['p_heel']}\\;\\mathrm{{Pa}}",
                  answer=True),
               T(f"The heel presses {h['times']} times harder on the floor.")]),

        slide("y01", "example", "Your turn: a litre of mercury", 3,
              ("1 L = 10⁻³ m³.", "could you lift it with one hand? (Just.)", "mass = density × volume."),
              [T(f"Mercury has density ${y['rho']}$ kg/m³."),
               T("Find the mass of 1.00 L of mercury, and its specific gravity.")]),
        slide("y02", "example", "Your turn: answer", 2,
              (f"a litre of water is only {y['water_m']} kg.", "why is the s.g. the same number as the mass in kg? "
               "(A litre of water is 1 kg.)", "dense liquid: heavy litre."),
              [EQ(f"m = \\rho V = ({y['rho']})({y['V']}) = {y['m']}\\;\\mathrm{{kg}}", answer=True),
               EQ(f"\\text{{s.g.}} = {y['sg']}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, part 2: how pressure grows with depth.", "what is the unit of pressure? (Pa = N/m².)",
               "density: mass per volume; pressure: force per area."),
              [T("Liquids and gases flow: they are fluids."), T("$\\rho = m/V$, in kg/m³."),
               T("$p = F/A$, in Pa."), T("Fluid pressure pushes at right angles on surfaces.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); densities from the book's "
               "Table 14.1.", "where can you read more? (The section page listed here.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Tell solids, liquids and gases apart.", "Find density from mass and volume.",
                   "Find pressure from force and area."],
                  slides,
                  [claim("c_phase", "Solids keep their shape; liquids flow and are hard to compress; gases flow and "
                                    "are easy to compress."),
                   claim("c_fluid", "Liquids and gases are fluids: they cannot resist a shear stress for long."),
                   claim("c_rho", "Density is mass per unit volume, rho = m/V, SI unit kg/m^3."),
                   claim("c_sg", "Specific gravity is the ratio of a density to that of water; it has no unit."),
                   claim("c_p", "Pressure is force per unit area, p = F/A, SI unit the pascal (N/m^2)."),
                   claim("c_perp", "Pressure in a fluid acts perpendicular to any surface and is a scalar.")],
                  [drawing("d_phases", "phases", "Particles in a solid, a liquid and a gas."),
                   drawing("d_area", "pressure_area", "The same force on a large and on a small area.")])
