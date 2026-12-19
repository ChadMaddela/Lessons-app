"""14.04 Measuring Pressure (OpenStax 14.2). Our own words and drawings. Book values come from
assets/up1/data/ch14.json; every number on a slide is computed below. The book's only example is in symbols
(Example 14.4.1), so we give it numbers; the tire, barometer and manometer examples are our own."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "14.04"
TITLE = "Measuring Pressure"


def units() -> dict:
    """1 atm in Pa, mm Hg, psi and bar, from the book's values (psi corrected; see ch14.json)."""
    d = data(14)
    atm = d["atm_pa"]
    return {"atm": sci(atm, 4), "mmhg": f"{d['atm_mmhg']:.0f}", "psi_per_atm": sf(atm / d["psi_pa"], 3),
            "psi": sci(d["psi_pa"], 4), "bar": sci(d["bar_pa"], 1), "atm_bar": sf(atm / d["bar_pa"], 4)}


def tire() -> dict:
    """Our Example 1: a tire gauge reads 32.0 psi. Gauge and absolute pressure in Pa."""
    d = data(14)
    psi = 32.0
    pg = psi * d["psi_pa"]
    return {"psi": f"{psi:.1f}", "pg": sci(pg, 3), "pabs": sci(pg + d["atm_pa"], 3), "atm": sci(d["atm_pa"], 4),
            "psi_pa": sci(d["psi_pa"], 4), "psi_txt": f"{d['psi_pa']:.0f}"}


def barometer_heights() -> dict:
    """Our Example 2: the column that 1 atm holds up, in mercury and in water."""
    d = data(14)
    rho, g, atm = d["density_kg_m3"], d["g"], d["atm_pa"]
    h_hg, h_w = atm / (rho["mercury"] * g), atm / (rho["water"] * g)
    assert abs(1000 * h_hg - d["atm_mmhg"]) / d["atm_mmhg"] < 0.005  # agrees with 1 atm = 760 mm Hg
    return {"h_hg": sf(h_hg, 3), "h_w": sf(h_w, 3), "rho_hg": sci(rho["mercury"], 3), "times": sf(h_w / h_hg, 3)}


def two_liquids() -> dict:
    """The book's Example 14.4.1 with numbers: water (rho1) in a U-tube, olive oil (rho2) poured on one side to
    h2 = 10.0 cm above the interface. rho1 h1 = rho2 h2."""
    rho = data(14)["density_kg_m3"]
    r1, r2, h2 = rho["water"], rho["olive_oil"], 10.0
    h1 = r2 / r1 * h2
    diff = h2 - h1
    assert abs(diff - (1 - r2 / r1) * h2) < 1e-12  # the book's form of the answer
    return {"r1": sci(r1, 3), "r2": sci(r2, 3), "h2": f"{h2:.1f}", "h1": sf(h1, 3), "diff": sf(diff, 2)}


def mercury_manometer() -> dict:
    """Your turn: an open mercury manometer stands 5.00 cm higher on the open side."""
    d = data(14)
    h = 5.00e-2
    pg = d["density_kg_m3"]["mercury"] * d["g"] * h
    return {"h": f"{100 * h:.2f}", "pg": sci(pg, 3), "pabs": sci(pg + d["atm_pa"], 3)}


def spec() -> dict:
    u, t, b, tl, mm = units(), tire(), barometer_heights(), two_liquids(), mercury_manometer()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a tire gauge, a blood-pressure cuff and a weather barometer all measure "
              "pressure.", "what does a flat tire read? (Zero, yet there is still air inside.)",
              "two kinds of reading: gauge and absolute."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("most gauges read the pressure above the air's.", "what unit is on a tire gauge? (psi.)",
               "gauge vs absolute, two instruments, units."),
              [T("Tell gauge pressure from absolute pressure."),
               T("Explain how a manometer and a barometer work."), T("Change between units of pressure.")]),

        slide("k01", "concepts", "Gauge and absolute pressure", 4,
              ("a gauge compares with the air around it, so it reads the extra pressure only.",
               "can a gauge read less than zero? (Yes, down to minus one atmosphere: a vacuum.)",
               "absolute = gauge + air."),
              [T("Most gauges read the pressure above the air’s: gauge pressure.", "c_gauge"),
               EQ("p_{abs} = p_g + p_{atm}"),
               T("A flat tire reads zero, but the air inside is still at $p_{atm}$.", "c_gauge")]),
        slide("k02", "concepts", "The open-tube manometer", 4,
              ("the gas pushes one side down, the air pushes the other; the difference holds up a column h.",
               "which side is higher if the gas is above air pressure? (The open side.)",
               "height difference ↔ gauge pressure."),
              [T("A U-tube of liquid: one side to the gas, one side open to the air.", "c_mano"),
               T("The liquid stands $h$ higher on the open side:", "c_mano"),
               EQ("p_g = p - p_{atm} = \\rho g h")], diagram="d_mano"),
        slide("k03", "concepts", "The barometer", 3,
              ("above the mercury there is almost nothing, so the column is held up by the air alone.",
               "what happens to the column on a high mountain? (It gets shorter.)",
               "the air's push holds up the column."),
              [T("A tube of mercury stands upside down in a dish.", "c_baro"),
               T("The air pushing on the dish holds up the column:", "c_baro"),
               EQ("p_{atm} = \\rho g h")], diagram="d_baro"),
        slide("k04", "concepts", "Units of pressure", 3,
              ("all these describe the same air pressure at sea level.",
               "why mm of mercury? (It is the barometer reading.)", "1 atm, many names."),
              [T(f"1 atm $= {u['atm']}$ Pa $=$ {u['mmhg']} mm Hg $=$ {u['psi_per_atm']} psi.", "c_units"),
               T(f"1 psi $= {u['psi']}$ Pa; 1 bar $= {u['bar']}$ Pa.", "c_units"),
               T("mm Hg (also called torr): the height of a mercury barometer.", "c_units")]),

        slide("e1a", "example", "Example 1: a tire gauge", 1,
              ("our own example.", f"is the air in the tire at {t['psi']} psi or more? (More: add the air outside.)",
               "change units, then add p_atm."),
              [T(f"A tire gauge reads {t['psi']} psi."),
               T("Find the gauge pressure and the absolute pressure in pascals.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"1 psi = {t['psi_txt']} Pa.", "which number does the "
               "tire maker quote? (Gauge.)", "gauge + air = absolute."),
              [EQ(f"p_g = ({t['psi']})({t['psi_pa']}) = {t['pg']}\\;\\mathrm{{Pa}}", answer=True),
               EQ(f"p_{{abs}} = p_g + p_{{atm}} = {t['pabs']}\\;\\mathrm{{Pa}}", answer=True)]),
        slide("e2a", "example", "Example 2: how tall is a barometer?", 1,
              ("our own example.", "mercury or water: which column is taller? (Water.)",
               "solve p_atm = ρgh for h."),
              [T(f"Air pressure is ${u['atm']}$ Pa. Mercury: ${b['rho_hg']}$ kg/m³; water: "
                 f"${tl['r1']}$ kg/m³; $g = {data(14)['g']:.2f}$ m/s²."),
               T("Find the height of the column it holds up in mercury, and in water.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"mercury is {b['times']} times denser than water, so its column is that many times shorter.",
               "would a water barometer fit in a room? (No.)", "dense liquid, short column."),
              [EQ(f"h_{{Hg}} = \\frac{{p_{{atm}}}}{{\\rho g}} = {b['h_hg']}\\;\\mathrm{{m}}", answer=True),
               EQ(f"h_{{water}} = {b['h_w']}\\;\\mathrm{{m}}", answer=True),
               T(f"So 1 atm = {u['mmhg']} mm Hg. Mercury keeps a barometer short.")]),
        slide("e3a", "example", "Example 3: two liquids in a U-tube", 1,
              ("the book's Example 14.4.1, with our numbers.", "which side stands higher? (The oil side.)",
               "same pressure at the same level in the same liquid."),
              [T("A U-tube holds water. Olive oil is poured on one side; it floats on the water."),
               T(f"The oil stands {tl['h2']} cm above the oil–water boundary. How high does the water stand "
                 "on the other side?"),
               T(f"Water: ${tl['r1']}$ kg/m³; oil: ${tl['r2']}$ kg/m³.")], diagram="d_two"),
        slide("e3b", "example", "Example 3: solution", 3,
              (f"water {tl['r1']}, olive oil {tl['r2']} kg/m³; heights measured from the boundary level.",
               "why are the pressures equal at the dashed line? (Same depth in the same liquid below it.)",
               "lighter liquid, taller column."),
              [T(f"1 = water, 2 = oil, $h_2 = {tl['h2']}$ cm. Same pressure at the dashed line:"),
               EQ("\\rho_1 h_1 = \\rho_2 h_2"),
               EQ(f"h_1 = \\frac{{\\rho_2}}{{\\rho_1}} h_2 = {tl['h1']}\\;\\mathrm{{cm}}", answer=True),
               T(f"The oil side is {tl['diff']} cm higher.")], diagram="d_two"),

        slide("y01", "example", "Your turn: a mercury manometer", 3,
              ("the column difference gives gauge pressure.", "is the gas above or below air pressure? (Above.)",
               "ρgh, then add p_atm."),
              [T(f"An open mercury manometer stands {mm['h']} cm higher on the open side."),
               T("Find the gauge and absolute pressure of the gas."),
               T(f"Mercury: ${b['rho_hg']}$ kg/m³; $p_{{atm}} = {u['atm']}$ Pa.")], diagram="d_mano"),
        slide("y02", "example", "Your turn: answer", 2,
              ("convert cm to m first.", "how many mm Hg is that? (The height itself.)", "gauge = ρgh."),
              [EQ(f"p_g = \\rho g h = {mm['pg']}\\;\\mathrm{{Pa}}", answer=True),
               EQ(f"p_{{abs}} = {mm['pabs']}\\;\\mathrm{{Pa}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 14.5: pushing on a closed fluid.", "what does a flat tire's gauge read? (Zero.)",
               "gauge pressure is measured from air pressure."),
              [T("$p_{abs} = p_g + p_{atm}$."), T("Manometer: $p_g = \\rho g h$."),
               T("Barometer: $p_{atm} = \\rho g h$."), T(f"1 atm $=$ {u['mmhg']} mm Hg $=$ {u['psi_per_atm']} psi.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); Example 3 is the book's "
               "Example 14.4.1 with numbers added.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Tell gauge pressure from absolute pressure.", "Explain how a manometer and a barometer work.",
                   "Change between units of pressure."],
                  slides,
                  [claim("c_gauge", "Gauge pressure is pressure above atmospheric: p_abs = p_g + p_atm."),
                   claim("c_mano", "In an open-tube manometer, the gauge pressure is rho g h."),
                   claim("c_baro", "A mercury barometer's column height h satisfies p_atm = rho g h."),
                   claim("c_units", f"1 atm = {u['mmhg']} mm Hg = {data(14)['atm_pa']:.4g} Pa = "
                                    f"{u['psi_per_atm']} psi.")],
                  [drawing("d_mano", "manometer", "An open-tube manometer: the column difference h gives the "
                                                  "gauge pressure."),
                   drawing("d_baro", "barometer", "A mercury barometer: the air holds up the column h."),
                   drawing("d_two", "two_liquids", "Water and oil in a U-tube: rho1 h1 = rho2 h2 from the "
                                                   "boundary level.")])
