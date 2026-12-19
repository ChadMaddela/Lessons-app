"""12.05 Stress, Strain, and Elastic Modulus (Part 2) (OpenStax 12.3, second half): bulk and shear. Our own words
and drawings; the hydraulic press figure is reused under CC BY 4.0 with credit. Moduli come from the book's table
(assets/up1/data/ch12.json); every number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import claim, course, data, drawing, figure, finish, number, references, sci, sf

ID = "12.05"
TITLE = "Stress, Strain, and Elastic Modulus (Part 2)"


def values() -> dict:
    d = data(12)
    b, s = d["bulk_GPa"], d["shear_GPa"]
    k_water = d["units"]["atm_Pa"] / (b["water"] * 1e9)  # compressibility per atm = 1/B, with B in atm
    return {"B_steel": f"{b['steel']:g}", "B_water": f"{b['water']:g}", "B_al": f"{b['aluminum']:g}",
            "S_steel": f"{s['steel']:g}", "S_al": f"{s['aluminum']:g}", "S_cu": f"{s['copper']:g}",
            "k_water": sci(k_water, 2)}


def press() -> dict:
    """The book's Example 12.5.1: 250 L of oil, pressure raised by 2300 psi, compressibility 2.0e-5 per atm.
    Bulk strain and the drop in volume."""
    u = data(12)["units"]
    v0, dp_psi, k = 250.0, 2300.0, 2.0e-5
    dp_atm = dp_psi / u["atm_psi"]
    strain = -k * dp_atm  # k = -(dV/V0)/dp, so the strain is negative: the volume shrinks
    dv = strain * v0
    assert dv < 0
    return {"V0": f"{v0:.0f}", "dp": f"{dp_psi:.0f}", "k": sci(k, 2), "dp_atm": sf(dp_atm, 3),
            "dp_Pa": sci(dp_psi * u["psi_Pa"], 3), "dV_abs": sf(-dv, 2),
            "strain": sci(strain, 2), "dV": sf(dv, 2), "atm_psi": f"{u['atm_psi']:g}"}


def shelf() -> dict:
    """The book's Example 12.5.2: an old bookshelf leans 15.0 cm over 180.0 cm under a 50.0 N sideways push;
    its top is 30.0 cm by 90.0 cm. Shear stress, shear strain and the shear modulus."""
    f, dx, l0, a = 50.0, 0.150, 1.800, 0.300 * 0.900
    stress = f / a
    strain = dx / l0
    s = stress / strain
    assert abs(s - f * l0 / (a * dx)) < 1e-9
    return {"F": sf(f), "dx": sf(dx * 100), "L0": sf(l0 * 100, 4), "A": sf(a, 3), "stress": sf(stress, 3),
            "strain": sf(strain, 3), "S": sci(s, 3)}


def cube() -> dict:
    """Your turn (the book's exercise): a 1.0 m^3 steel cube; the force on each face rises by 1.0e7 N.
    Change in volume?"""
    b = data(12)["bulk_GPa"]["steel"] * 1e9
    v0, side_area, df = 1.0, 1.0, 1.0e7
    dp = df / side_area
    dv = -v0 * dp / b
    return {"V0": sf(v0, 2), "dF": sci(df, 2), "dp": sci(dp, 2), "B": sci(b, 2), "dV": sci(dv, 2),
            "dV_cm3": sf(abs(dv) * 1e6, 2)}


def spec() -> dict:
    v, p, sh, cu = values(), press(), shelf(), cube()
    slides = [
        {"id": "s01", "section": "intro", "layout": "title", "title": TITLE, "minutes": 2,
         "notes": "• Discuss: last time we pulled and pushed along a rod. Today: squeezing from all sides, and "
                  "sliding layers.\n• Ask: what happens to a sponge squeezed in your fist?\n"
                  "• Simply: two new ways to deform a body."},
        {"id": "s02", "section": "intro", "layout": "content", "title": "What you will be able to do", "minutes": 2,
         "body": [{"text": "Use the bulk modulus to find a change in volume."},
                  {"text": "Use compressibility for liquids."},
                  {"text": "Use the shear modulus to find how far a body leans."}],
         "notes": "• Discuss: same pattern as Young’s modulus: stress = modulus × strain.\n"
                  "• Ask: which is easier to squash: water or steel? (Water, but only a little.)\n"
                  "• Simply: three kinds of stress, one pattern."},

        {"id": "k01", "section": "concepts", "layout": "content", "title": "Three kinds of stress", "minutes": 3,
         "body": [{"text": "Tension or compression: along one line. Modulus $Y$.", "claim": "c_kinds"},
                  {"text": "Bulk: equal push on every face. Modulus $B$.", "claim": "c_kinds"},
                  {"text": "Shear: forces sideways, along the faces. Modulus $S$.", "claim": "c_kinds"},
                  {"text": "All three follow one rule:"},
                  {"eq": "\\text{stress} = \\text{modulus} \\times \\text{strain}"}],
         "notes": "• Discuss: each modulus is stress over strain, so each has units of Pa.\n"
                  "• Ask: which kind acts on a submarine deep in the sea? (Bulk.)\n"
                  "• Simply: pull, squeeze, or slide."},
        {"id": "k02", "section": "concepts", "layout": "content_diagram", "title": "Bulk stress and bulk strain",
         "diagram": "d_bulk", "minutes": 3,
         "body": [{"text": "Bulk stress: the extra pressure $\\Delta p$ on every face.", "claim": "c_bulk"},
                  {"text": "Bulk strain: the fractional change in volume.", "claim": "c_bulk"},
                  {"eq": "\\text{bulk strain} = \\frac{\\Delta V}{V_0}"}],
         "notes": "• Discuss: pressure is force per area, so it is a stress.\n"
                  "• Ask: does the shape change? (No, only the size.)\n"
                  "• Simply: squeeze evenly, it shrinks evenly."},
        {"id": "k03", "section": "concepts", "layout": "content", "title": "Bulk modulus", "minutes": 3,
         "body": [{"text": "Bulk modulus: extra pressure over bulk strain.", "claim": "c_B"},
                  {"eq": "B = -\\,\\Delta p\\,\\frac{V_0}{\\Delta V}"},
                  {"text": "The minus sign: more pressure makes $\\Delta V$ negative, so $B$ stays positive."},
                  {"text": f"Steel: {v['B_steel']} GPa. Aluminum: {v['B_al']} GPa. Water: {v['B_water']} GPa.",
                   "level": 1, "claim": "c_Bvalues"}],
         "notes": "• Discuss: liquids have a bulk modulus too; they resist squeezing.\n"
                  "• Ask: which has the smallest B in the list? (Water.)\n"
                  "• Simply: big B, hard to squash."},
        {"id": "k04", "section": "concepts", "layout": "content", "title": "Compressibility", "minutes": 2,
         "body": [{"text": "For liquids we often use compressibility, the inverse of $B$:", "claim": "c_k"},
                  {"eq": "k = \\frac{1}{B} = -\\frac{\\Delta V / V_0}{\\Delta p}"},
                  {"text": f"Water: $k = {v['k_water']}$ per atm."}],
         "notes": f"• Discuss: one extra atmosphere shrinks water by the fraction {v['k_water']}: tiny.\n"
                  "• Ask: why do hydraulic machines use oil? (It hardly squashes, so it passes force on.)\n"
                  "• Simply: big k, easy to squash."},

        {"id": "e1a", "section": "example", "layout": "content_diagram", "title": "Example 1: a hydraulic press",
         "diagram": "d_press", "minutes": 3,
         "body": [{"text": f"A press holds {p['V0']} L of oil."},
                  {"text": f"Its pressure rises by {p['dp']} psi."},
                  {"text": f"Oil: $k = {p['k']}$ per atm."},
                  {"text": "Find the bulk strain and how much the oil’s volume drops."}],
         "notes": f"• Discuss: the book’s Example 12.5.1. 1 atm = {p['atm_psi']} psi.\n"
                  "• Ask: which formula links k to the strain? (strain = −k Δp.)\n"
                  "• Simply: convert to atm, multiply by k, then by the volume."},
        {"id": "e1b", "section": "example", "layout": "content", "title": "Example 1: solution", "minutes": 4,
         "body": [{"eq": f"\\Delta p = \\frac{{{p['dp']}\\;\\mathrm{{psi}}}}{{{p['atm_psi']}\\;\\mathrm{{psi/atm}}}}"
                         f" = {p['dp_atm']}\\;\\mathrm{{atm}}"},
                  {"text": f"In SI units that is ${p['dp_Pa']}$ Pa."},
                  {"eq": f"\\frac{{\\Delta V}}{{V_0}} = -k\\,\\Delta p = {p['strain']}", "answer": True},
                  {"eq": f"\\Delta V = ({p['strain']})({p['V0']}\\;\\mathrm{{L}}) = {p['dV']}\\;\\mathrm{{L}}",
                   "answer": True},
                  {"text": f"The minus sign means the oil’s volume drops by {p['dV_abs']} L."}],
         "notes": "• Discuss: the volume drops by this amount; the sign is a decrease.\n"
                  "• Ask: is the drop big compared with the whole tank? (No, well under one percent.)\n"
                  "• Simply: oil barely shrinks, so the press works."},

        {"id": "k05", "section": "concepts2", "layout": "content_diagram", "title": "Shear stress and shear strain",
         "diagram": "d_shear", "minutes": 4,
         "body": [{"text": "Shear: equal, opposite forces along two faces.", "claim": "c_shear"},
                  {"eq": "\\text{shear stress} = \\frac{F_{\\parallel}}{A}"},
                  {"eq": "\\text{shear strain} = \\frac{\\Delta x}{L_0}"},
                  {"text": "$\\Delta x$: how far the top slides; $L_0$: the height.", "level": 1}],
         "notes": "• Discuss: push the top of a thick book sideways while the bottom stays put.\n"
                  "• Ask: which force keeps the bottom from sliding? (Friction from the table.)\n"
                  "• Simply: the block leans over."},
        {"id": "k06", "section": "concepts2", "layout": "content", "title": "Shear modulus", "minutes": 3,
         "body": [{"text": "Shear modulus: shear stress over shear strain.", "claim": "c_S"},
                  {"eq": "S = \\frac{F_{\\parallel}/A}{\\Delta x / L_0}"},
                  {"text": f"Steel: {v['S_steel']} GPa. Copper: {v['S_cu']} GPa. Aluminum: {v['S_al']} GPa.",
                   "claim": "c_Svalues"},
                  {"text": "Liquids and gases have no shear modulus: they flow.", "claim": "c_fluid"}],
         "notes": "• Discuss: S is smaller than Y for the same metal: sliding layers is easier than stretching.\n"
                  "• Ask: why can’t you lean a glass of water over? (Water flows; it has no S.)\n"
                  "• Simply: big S, hard to make lean."},
        {"id": "e2a", "section": "example", "layout": "content", "title": "Example 2: a wobbly bookshelf",
         "minutes": 3,
         "body": [{"text": f"An old bookshelf is {sh['L0']} cm tall; its top is 30.0 cm × 90.0 cm."},
                  {"text": f"A {sh['F']} N sideways push on the top makes it lean {sh['dx']} cm."},
                  {"text": "Find the shear stress, the shear strain and the shear modulus."}],
         "notes": "• Discuss: the book’s Example 12.5.2. The books’ weight is not part of the shear.\n"
                  "• Ask: which area does the push act along? (The top face.)\n"
                  "• Simply: stress, strain, then divide."},
        {"id": "e2b", "section": "example", "layout": "content", "title": "Example 2: solution", "minutes": 4,
         "body": [{"eq": f"\\text{{stress}} = \\frac{{{sh['F']}}}{{{sh['A']}\\;\\mathrm{{m}}^{{2}}}} = {sh['stress']}"
                         "\\;\\mathrm{Pa}"},
                  {"eq": f"\\text{{strain}} = \\frac{{{sh['dx']}}}{{{sh['L0']}}} = {sh['strain']}"},
                  {"eq": f"S = \\frac{{\\text{{stress}}}}{{\\text{{strain}}}} = {sh['S']}\\;\\mathrm{{Pa}}",
                   "answer": True}],
         "notes": "• Discuss: compare with steel’s S in gigapascals: this shelf is very floppy.\n"
                  "• Ask: why so small? (It is a loose frame, not a solid block.)\n"
                  "• Simply: an easy lean means a small S."},

        {"id": "y01", "section": "example2", "layout": "content", "title": "Your turn: squeezing steel",
         "minutes": 3,
         "body": [{"text": f"A steel cube of volume {cu['V0']} m³ has faces of 1.0 m²."},
                  {"text": f"The force on every face rises by ${cu['dF']}$ N."},
                  {"text": f"Find the change in volume. Steel: $B = {cu['B']}$ Pa."}],
         "notes": "• Discuss: the book’s exercise after Example 12.5.1.\n"
                  "• Ask: what is the extra pressure? (Force over area.)\n"
                  "• Simply: Δp, then ΔV = −V₀ Δp / B."},
        {"id": "y02", "section": "example2", "layout": "content", "title": "Your turn: answer", "minutes": 2,
         "body": [{"eq": f"\\Delta p = \\frac{{{cu['dF']}}}{{1.0}} = {cu['dp']}\\;\\mathrm{{Pa}}"},
                  {"eq": f"\\Delta V = -\\frac{{V_0\\,\\Delta p}}{{B}} = {cu['dV']}\\;\\mathrm{{m}}^{{3}}",
                   "answer": True},
                  {"text": f"That is {cu['dV_cm3']} cm³ from a whole cubic metre."}],
         "notes": "• Discuss: the minus sign means the volume went down.\n"
                  "• Ask: could you see this change? (No.)\n"
                  "• Simply: steel hardly squashes at all."},

        {"id": "z01", "section": "close", "layout": "summary", "title": "Summary", "minutes": 2,
         "body": [{"text": "Bulk: $B = -\\Delta p\\,V_0/\\Delta V$; compressibility $k = 1/B$."},
                  {"text": "Shear: $S = (F_{\\parallel}/A)/(\\Delta x/L_0)$."},
                  {"text": "Every modulus is stress ÷ strain, in pascals."},
                  {"text": "Fluids resist squeezing but not shearing."}],
         "notes": "• Ask: which modulus does a liquid not have? (Shear.)\n"
                  "• Discuss: next, section 12.6: what happens when we push too far.\n"
                  "• Simply: squeeze, slide, same pattern."},
        {"id": "z02", "section": "close", "layout": "references", "title": "References", "minutes": 1,
         "notes": "• Discuss: text and drawings are our own, from the LibreTexts copy (CC BY 4.0). The press figure "
                  "is reused with credit; moduli are the book’s approximate values; examples are the book’s.\n"
                  "• Simply: anyone may reuse this book if they credit it."},
    ]
    return finish({
        "schema_version": 1, "spec_version": 1, "course": course(), "week": 12, "tag": f"Section {number(ID)}",
        "title": TITLE, "minutes": 0,
        "outcomes": ["Use the bulk modulus.", "Use compressibility for liquids.", "Use the shear modulus."],
        "sections": [{"id": "intro", "title": "Title and outcomes", "minutes": 0},
                     {"id": "concepts", "title": "Bulk stress", "minutes": 0},
                     {"id": "example", "title": "Bulk example", "minutes": 0},
                     {"id": "concepts2", "title": "Shear stress", "minutes": 0},
                     {"id": "example2", "title": "Practice", "minutes": 0},
                     {"id": "close", "title": "Summary and references", "minutes": 0}],
        "slides": slides,
        "claims": [
            claim("c_kinds", "Tensile/compressive, bulk and shear stress have elastic moduli Y, B and S."),
            claim("c_bulk", "Bulk stress is a uniform pressure increase; bulk strain is Delta V / V0."),
            claim("c_B", "Bulk modulus B = -Delta p V0 / Delta V."),
            claim("c_Bvalues", f"Approximate bulk moduli from the book's table (GPa): steel {v['B_steel']}, "
                               f"aluminum {v['B_al']}, water {v['B_water']}."),
            claim("c_k", "Compressibility is the reciprocal of the bulk modulus."),
            claim("c_shear", "Shear stress is F parallel / A; shear strain is Delta x / L0."),
            claim("c_S", "Shear modulus S = (F/A) / (Delta x / L0)."),
            claim("c_Svalues", f"Approximate shear moduli from the book's table (GPa): steel {v['S_steel']}, "
                               f"copper {v['S_cu']}, aluminum {v['S_al']}."),
            claim("c_fluid", "Fluids have a bulk modulus but no shear (or Young's) modulus."),
        ],
        "diagrams": [
            drawing("d_bulk", "bulk_cube", "A block squeezed by equal forces on every face shrinks from V0 by "
                                           "Delta V."),
            figure("d_press", ID, "press.png",
                   "A hydraulic press: a small push on a small piston raises the oil pressure, and a large piston "
                   "presses up on an object.", "12.5.2"),
            drawing("d_shear", "shear_block", "A block fixed at the bottom and pushed sideways at the top leans "
                                              "over by Delta x across its height L0."),
        ],
        "references": references(ID),
    })
