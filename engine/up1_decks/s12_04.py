"""12.04 Stress, Strain, and Elastic Modulus (Part 1) (OpenStax 12.3, first half): tension, compression, Young's
modulus. Our own words and drawings. Moduli come from the book's table (assets/up1/data/ch12.json); every number
on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import claim, course, data, drawing, finish, number, references, sci, sf

ID = "12.04"
TITLE = "Stress, Strain, and Elastic Modulus (Part 1)"
G = 9.80  # m/s^2, as the book uses


def moduli() -> dict:
    y = data(12)["young_GPa"]
    return {**{k: f"{v:g}" for k, v in y.items()}, "steel_over_concrete": f"{y['steel'] / y['concrete']:g}"}


def rod() -> dict:
    """The book's Example 12.4.2: a 2.0 m steel rod, 0.30 cm^2, holds a 550 kg platform. Stress and stretch?"""
    y_steel = data(12)["young_GPa"]["steel"] * 1e9
    length, area, mass = 2.0, 0.30e-4, 550.0
    f = mass * G
    stress = f / area
    strain = stress / y_steel
    dl = strain * length
    assert abs(dl - f * length / (area * y_steel)) < 1e-15  # the one-line formula agrees
    return {"L": sf(length, 2), "A_cm": sf(0.30, 2), "A": sci(area, 2), "m": sf(mass, 2), "F": sci(f, 3),
            "stress": sci(stress, 2), "strain": sci(strain, 2), "dl": sci(dl, 2), "dl_mm": sf(dl * 1000, 2),
            "Y": sci(y_steel, 2)}


def pillar() -> dict:
    """The book's Example 12.4.1: a 10,000 N sculpture on a 6.0 m granite pillar (0.20 m^2, 2700 kg/m^3).
    Stress 3.0 m below the top, and the strain of that top 3.0 m."""
    y_gran = data(12)["young_GPa"]["granite"] * 1e9
    w_top, area, rho, depth = 10_000.0, 0.20, 2700.0, 3.0
    w_seg = rho * area * depth * G
    n = w_top + w_seg
    stress = n / area
    strain = stress / y_gran
    return {"W": f"{w_top:,.0f}", "A": sf(area, 2), "rho": f"{rho:.0f}", "h": sf(depth, 2), "Wseg": sci(w_seg, 3),
            "N": sci(n, 3), "stress": sci(stress, 2), "strain": sci(strain, 2), "Y": sci(y_gran, 2)}


def wire() -> dict:
    """Your turn: a 2.0 m steel wire stretches 1.0 mm. Strain? Stress?"""
    y_steel = data(12)["young_GPa"]["steel"] * 1e9
    length, dl = 2.0, 1.0e-3
    strain = dl / length
    stress = y_steel * strain
    return {"L": sf(length, 2), "dl_mm": sf(1.0, 2), "strain": sci(strain, 2), "stress": sci(stress, 2),
            "Y": sci(y_steel, 2)}


def spec() -> dict:
    y, r, p, w = moduli(), rod(), pillar(), wire()
    slides = [
        {"id": "s01", "section": "intro", "layout": "title", "title": TITLE, "minutes": 2,
         "notes": "• Discuss: so far bodies were rigid. Real bodies stretch and squash a little.\n"
                  "• Ask: what happens to a rubber band when you pull it?\n"
                  "• Simply: today we measure how much things stretch."},
        {"id": "s02", "section": "intro", "layout": "content", "title": "What you will be able to do", "minutes": 2,
         "body": [{"text": "Tell tension from compression."},
                  {"text": "Work out stress and strain."},
                  {"text": "Use Young’s modulus to find how much a rod stretches."}],
         "notes": "• Discuss: three ideas, two examples, one for you.\n"
                  "• Ask: have you seen a rope stretch under a load?\n"
                  "• Simply: push or pull, how hard, how much it changes."},

        {"id": "k01", "section": "concepts", "layout": "content_diagram", "title": "Tension and compression",
         "diagram": "d_tension", "minutes": 3,
         "body": [{"text": "Tension: forces pull the ends apart; the rod gets longer.", "claim": "c_tc"},
                  {"text": "Compression: forces push the ends together; it gets shorter.", "claim": "c_tc"},
                  {"text": "The change, $\\Delta L$, is usually tiny compared with $L_0$."}],
         "notes": "• Discuss: a hanging rod is in tension; a pillar under a statue is in compression.\n"
                  "• Ask: is a rope holding a bucket in tension or compression? (Tension.)\n"
                  "• Simply: pulled is tension, squashed is compression."},
        {"id": "k02", "section": "concepts", "layout": "content", "title": "Stress: force on each square metre",
         "minutes": 4,
         "body": [{"text": "Stress is the force divided by the area it acts across:", "claim": "c_stress"},
                  {"eq": "\\text{stress} = \\frac{F_{\\perp}}{A}"},
                  {"text": "$F_{\\perp}$ is perpendicular to the area $A$.", "level": 1},
                  {"text": "Unit: pascal, 1 Pa = 1 N/m². Real stresses are in MPa or GPa.", "claim": "c_pa"}],
         "notes": "• Discuss: the same force on a thinner rod gives a bigger stress.\n"
                  "• Ask: why does a sharp knife cut better? (Small area, big stress.)\n"
                  "• Simply: stress is how concentrated the force is."},
        {"id": "k03", "section": "concepts", "layout": "content", "title": "Strain: how much it changes",
         "minutes": 3,
         "body": [{"text": "Strain is the change in length divided by the original length:", "claim": "c_strain"},
                  {"eq": "\\text{strain} = \\frac{\\Delta L}{L_0}"},
                  {"text": "Strain has no unit: it is a ratio, often a tiny decimal."}],
         "notes": "• Discuss: the same 1 mm stretch is a smaller strain on a longer rod.\n"
                  "• Ask: does a long rod or a short rod stretch more under the same stress? (The long one.)\n"
                  "• Simply: strain is the stretch as a fraction."},
        {"id": "k04", "section": "concepts", "layout": "content", "title": "Young’s modulus", "minutes": 4,
         "body": [{"text": "For small changes, stress is proportional to strain:", "claim": "c_young"},
                  {"eq": "Y = \\frac{F_{\\perp}/A}{\\Delta L / L_0}"},
                  {"text": "Rearranged to find the stretch:"},
                  {"eq": "\\Delta L = \\frac{F_{\\perp}\\,L_0}{A\\,Y}"}],
         "notes": "• Discuss: Y is a property of the material, not of the shape.\n"
                  "• Ask: which makes ΔL bigger: more force or more area? (More force.)\n"
                  "• Simply: stiff materials have a big Y and stretch little."},
        {"id": "k05", "section": "concepts", "layout": "content", "title": "Typical values of Y", "minutes": 3,
         "body": [{"text": f"Steel: {y['steel']} GPa. Iron: {y['iron']} GPa.", "claim": "c_values"},
                  {"text": f"Copper: {y['copper']} GPa. Aluminum: {y['aluminum']} GPa.", "claim": "c_values"},
                  {"text": f"Concrete: {y['concrete']} GPa. Hardwood: {y['hardwood']} GPa.", "claim": "c_values"},
                  {"text": "1 GPa = $10^9$ Pa. Approximate values from the book’s table.", "level": 1}],
         "notes": f"• Discuss: steel’s Y is {y['steel_over_concrete']} times concrete’s.\n"
                  "• Ask: why do engineers put steel bars inside concrete? (Steel carries tension well.)\n"
                  "• Simply: bigger number, stiffer material."},
        {"id": "k06", "section": "concepts", "layout": "content", "title": "Bending mixes the two", "minutes": 2,
         "body": [{"text": "A diving board bent down by a diver stretches on top and squashes underneath.",
                   "claim": "c_bend"},
                  {"text": "The middle layer barely changes."},
                  {"text": "I-beams put most material at the top and bottom, where stress is largest."}],
         "notes": "• Discuss: bend a foam ruler and watch the marks on each face.\n"
                  "• Ask: a shelf held at both ends sags in the middle: which face is in tension? (The bottom.)\n"
                  "• Simply: bending is tension on one side, compression on the other."},

        {"id": "e1a", "section": "example", "layout": "content", "title": "Example 1: stretching a steel rod",
         "minutes": 3,
         "body": [{"text": f"A {r['L']} m steel rod with cross-section {r['A_cm']} cm² holds a {r['m']} kg "
                           "platform."},
                  {"text": f"Steel: $Y = {r['Y']}$ Pa. Ignore the rod’s weight."},
                  {"text": "Find the stress in the rod and how much it stretches."}],
         "notes": "• Discuss: the book’s Example 12.4.2. Convert the area first: 1 cm² = 10⁻⁴ m².\n"
                  "• Ask: tension or compression? (Tension: the rod holds the platform up.)\n"
                  "• Simply: find F, divide by A, then use Y."},
        {"id": "e1b", "section": "example", "layout": "content", "title": "Example 1: solution", "minutes": 4,
         "body": [{"eq": f"F = m g = {r['m']}(9.80) = {r['F']}\\;\\mathrm{{N}}"},
                  {"eq": f"\\text{{stress}} = \\frac{{F}}{{A}} = \\frac{{{r['F']}}}{{{r['A']}}} = {r['stress']}"
                         "\\;\\mathrm{Pa}", "answer": True},
                  {"eq": f"\\Delta L = \\frac{{\\text{{stress}}}}{{Y}}\\,L_0 = {r['dl']}\\;\\mathrm{{m}}",
                   "answer": True},
                  {"text": f"About {r['dl_mm']} mm: small, as expected for steel."}],
         "notes": f"• Discuss: the strain is {r['strain']}; multiply by the length to get ΔL.\n"
                  "• Ask: would an aluminum rod stretch more or less? (More: smaller Y.)\n"
                  "• Simply: a heavy load, a thin rod, still only millimetres."},
        {"id": "e2a", "section": "example", "layout": "content", "title": "Example 2: stress in a pillar",
         "minutes": 3,
         "body": [{"text": f"A {p['W']} N sculpture sits on a granite pillar of area {p['A']} m²."},
                  {"text": f"Granite: density {p['rho']} kg/m³, $Y = {p['Y']}$ Pa."},
                  {"text": f"Find the stress {p['h']} m below the top, and the strain of that top part."}],
         "notes": "• Discuss: the book’s Example 12.4.1. The pillar’s own weight adds to the load lower down.\n"
                  "• Ask: is the stress bigger at the top or at the bottom? (The bottom.)\n"
                  "• Simply: each layer holds up everything above it."},
        {"id": "e2b", "section": "example", "layout": "content", "title": "Example 2: solution", "minutes": 4,
         "body": [{"text": f"Weight of the top {p['h']} m of pillar: $\\rho A h g = {p['Wseg']}$ N."},
                  {"eq": f"N = {p['W']} + {p['Wseg']} = {p['N']}\\;\\mathrm{{N}}"},
                  {"eq": f"\\text{{stress}} = \\frac{{N}}{{A}} = {p['stress']}\\;\\mathrm{{Pa}}", "answer": True},
                  {"eq": f"\\text{{strain}} = \\frac{{\\text{{stress}}}}{{Y}} = {p['strain']}", "answer": True}],
         "notes": "• Discuss: the strain uses the stress at the cut, as the book does: a good estimate.\n"
                  "• Ask: is this strain big enough to see? (No: millionths.)\n"
                  "• Simply: stone pillars barely squash."},

        {"id": "y01", "section": "example", "layout": "content", "title": "Your turn: a stretched wire",
         "minutes": 3,
         "body": [{"text": f"A {w['L']} m steel wire stretches {w['dl_mm']} mm under a load."},
                  {"text": f"Find the strain, then the stress. Steel: $Y = {w['Y']}$ Pa."}],
         "notes": "• Discuss: the book’s exercise after Example 12.4.2, plus a stress step.\n"
                  "• Ask: what unit does strain have? (None.)\n"
                  "• Simply: change over original, then times Y."},
        {"id": "y02", "section": "example", "layout": "content", "title": "Your turn: answer", "minutes": 2,
         "body": [{"eq": f"\\text{{strain}} = \\frac{{1.0 \\times 10^{{-3}}}}{{{w['L']}}} = {w['strain']}",
                   "answer": True},
                  {"eq": f"\\text{{stress}} = Y \\times \\text{{strain}} = {w['stress']}\\;\\mathrm{{Pa}}",
                   "answer": True}],
         "notes": "• Discuss: convert mm to m before dividing.\n"
                  "• Ask: is this stress large for steel? (It is a real working stress.)\n"
                  "• Simply: tiny strain, big stress, because steel is stiff."},

        {"id": "z01", "section": "close", "layout": "summary", "title": "Summary", "minutes": 2,
         "body": [{"text": "Stress = force ÷ area (Pa); strain = change ÷ original length (no unit)."},
                  {"text": "Young’s modulus: $Y$ = stress ÷ strain."},
                  {"text": "Stretch: $\\Delta L = F L_0 / (A Y)$."},
                  {"text": "Bending: tension on one side, compression on the other."}],
         "notes": "• Ask: which material in the table is stiffest? (Steel and iron.)\n"
                  "• Discuss: next, section 12.5: squeezing from all sides, and shearing.\n"
                  "• Simply: stiffness tells us how little something stretches."},
        {"id": "z02", "section": "close", "layout": "references", "title": "References", "minutes": 1,
         "notes": "• Discuss: text and drawings are our own, from the LibreTexts copy (CC BY 4.0). Moduli are the "
                  "book’s approximate values; examples are the book’s Examples 12.4.1 and 12.4.2.\n"
                  "• Simply: anyone may reuse this book if they credit it."},
    ]
    return finish({
        "schema_version": 1, "spec_version": 1, "course": course(), "week": 12, "tag": f"Section {number(ID)}",
        "title": TITLE, "minutes": 0,
        "outcomes": ["Tell tension from compression.", "Work out stress and strain.",
                     "Use Young's modulus to find a stretch."],
        "sections": [{"id": "intro", "title": "Title and outcomes", "minutes": 0},
                     {"id": "concepts", "title": "Concepts", "minutes": 0},
                     {"id": "example", "title": "Worked examples and practice", "minutes": 0},
                     {"id": "close", "title": "Summary and references", "minutes": 0}],
        "slides": slides,
        "claims": [
            claim("c_tc", "Tensile forces lengthen an object; compressive forces shorten it."),
            claim("c_stress", "Stress is the perpendicular force per unit area."),
            claim("c_pa", "The SI unit of stress is the pascal, 1 Pa = 1 N/m^2."),
            claim("c_strain", "Tensile or compressive strain is the change in length over the original length."),
            claim("c_young", "In the linear range, stress is proportional to strain; the constant is Young's "
                             "modulus Y."),
            claim("c_values", "Approximate Young's moduli (GPa, from the book's table): "
                  + ", ".join(f"{k} {y[k]}" for k in ("steel", "iron", "copper", "aluminum", "concrete",
                                                       "hardwood")) + "."),
            claim("c_bend", "In bending, one side of a beam is in tension and the other in compression."),
        ],
        "diagrams": [
            drawing("d_tension", "rod_axial", "A rod of original length L0 pulled by equal forces F at each end "
                                              "grows longer by Delta L.", mode="tension"),
        ],
        "references": references(ID),
    })
