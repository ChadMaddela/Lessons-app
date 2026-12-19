"""12.06 Elasticity and Plasticity (OpenStax 12.4). Our own words; the stress-strain curve is drawn in code (shape
only). Strength and modulus values come from the book (assets/up1/data/ch12.json); every number is computed below."""

from __future__ import annotations

from engine.up1_decks.common import claim, course, data, drawing, finish, number, references, sci, sf

ID = "12.06"
TITLE = "Elasticity and Plasticity"


def breaking_load() -> dict:
    """How much load breaks an aluminum rod of 1 square inch? (The book quotes 3.2 x 10^4 lb; we check it.)"""
    d = data(12)
    su, u = d["ultimate_stress_Pa"]["aluminum"], d["units"]
    area = u["in_m"] ** 2
    f = su * area
    f_lb = f / u["lb_N"]
    assert abs(f_lb - 3.2e4) / 3.2e4 < 0.02, "should agree with the book's 3.2 x 10^4 lb"
    steel = d["ultimate_stress_Pa"]["steel_up_to"]
    return {"su": sci(su, 2), "A": sci(area, 3), "F": sci(f, 2), "F_lb": sci(f_lb, 2), "steel": sci(steel, 2),
            "ratio": f"{steel / su:.0f}"}


def safe_load() -> dict:
    """Is a 5.0 kN pull safe on an aluminum rod of 1.00 cm^2? How far below breaking, and is it still linear?"""
    d = data(12)
    su, y = d["ultimate_stress_Pa"]["aluminum"], d["young_GPa"]["aluminum"] * 1e9
    f, area = 5.0e3, 1.00e-4
    stress = f / area
    margin = su / stress
    strain = stress / y
    return {"F": sf(f / 1000, 2), "A": sf(1.00, 3), "stress": sci(stress, 2), "su": sci(su, 2), "margin": sf(margin, 2),
            "strain": sci(strain, 2), "pct": sf(strain * 100, 2), "Y": sci(y, 2)}


def min_area() -> dict:
    """Your turn: the smallest aluminum rod area that will not break under 10.0 kN."""
    su = data(12)["ultimate_stress_Pa"]["aluminum"]
    f = 10.0e3
    area = f / su
    return {"F": sf(f / 1000, 3), "A": sci(area, 2), "A_cm": sf(area * 1e4, 2), "su": sci(su, 2)}


def spec() -> dict:
    b, s, m = breaking_load(), safe_load(), min_area()
    slides = [
        {"id": "s01", "section": "intro", "layout": "title", "title": TITLE, "minutes": 2,
         "notes": "• Discuss: what happens when we stretch something too far?\n"
                  "• Ask: bend a paper clip a little, then a lot. What is different?\n"
                  "• Simply: some changes spring back, some stay."},
        {"id": "s02", "section": "intro", "layout": "content", "title": "What you will be able to do", "minutes": 2,
         "body": [{"text": "Read a stress-strain diagram."},
                  {"text": "Tell elastic from plastic behaviour."},
                  {"text": "Use breaking stress to check whether a part is safe."}],
         "notes": "• Discuss: one picture, the stress-strain curve, carries the whole section.\n"
                  "• Ask: have you seen a metal part bent for good?\n"
                  "• Simply: how far can we push before it breaks?"},

        {"id": "k01", "section": "concepts", "layout": "content", "title": "Elastic and plastic", "minutes": 3,
         "body": [{"text": "Elastic: the body returns to its shape when the load is removed.", "claim": "c_elastic"},
                  {"text": "Plastic: it stays deformed, even after unloading.", "claim": "c_plastic"},
                  {"text": "A rubber band is elastic; a bent paper clip has gone plastic."}],
         "notes": "• Discuss: stretch a rubber band gently and let go; then bend a paper clip hard.\n"
                  "• Ask: which one came back? (The rubber band.)\n"
                  "• Simply: elastic springs back, plastic stays bent."},
        {"id": "k02", "section": "concepts", "layout": "content_diagram", "title": "The stress-strain diagram",
         "diagram": "d_curve", "minutes": 4,
         "body": [{"text": "Load a sample more and more; plot stress against strain.", "claim": "c_curve"},
                  {"text": "Each material has its own curve."},
                  {"text": "This is a typical metal (shape only)."}],
         "notes": "• Discuss: trace the curve with your finger from the origin to fracture.\n"
                  "• Ask: where is the curve a straight line? (At the start.)\n"
                  "• Simply: the curve tells the life story of the sample."},
        {"id": "k03", "section": "concepts", "layout": "content_diagram", "title": "The straight part: up to H",
         "diagram": "d_H", "minutes": 3,
         "body": [{"text": "Up to the proportional limit H, stress is proportional to strain.", "claim": "c_H"},
                  {"text": "Here $Y$, $B$ and $S$ from sections 12.4 and 12.5 apply."},
                  {"text": "For metals this is usually a strain below about 1%.", "claim": "c_onepct"}],
         "notes": "• Discuss: everything we calculated so far lives on this straight part.\n"
                  "• Ask: what is the slope of the straight part? (Young’s modulus.)\n"
                  "• Simply: straight line, simple formulas."},
        {"id": "k04", "section": "concepts", "layout": "content_diagram", "title": "The elastic limit: E",
         "diagram": "d_E", "minutes": 3,
         "body": [{"text": "Between H and E the curve bends, but the body still springs back.", "claim": "c_E"},
                  {"text": "E is the elastic limit: the most stress with no permanent change.", "claim": "c_E"},
                  {"text": "These limits are really narrow ranges, not sharp points.", "claim": "c_ranges"}],
         "notes": "• Discuss: designers keep working stresses well below E.\n"
                  "• Ask: is the H to E part still elastic? (Yes, but not proportional.)\n"
                  "• Simply: below E, no damage."},
        {"id": "k05", "section": "concepts", "layout": "content_diagram", "title": "Past E: plastic deformation",
         "diagram": "d_P", "minutes": 3,
         "body": [{"text": "Past E, unloading does not return to zero strain.", "claim": "c_plastic"},
                  {"text": "From a point P it comes down a line parallel to the straight part."},
                  {"text": "The strain left over is a permanent stretch.", "claim": "c_set"}],
         "notes": "• Discuss: follow the dashed blue line from P down to the strain axis.\n"
                  "• Ask: why is the dashed line parallel to the first part? (The springy part comes back; "
                  "the rest stays.)\n• Simply: the part that does not come back is the damage."},
        {"id": "k06", "section": "concepts", "layout": "content_diagram", "title": "Breaking", "diagram": "d_U",
         "minutes": 3,
         "body": [{"text": "The top of the curve, U, is the ultimate (breaking) stress: the most it can carry.",
                   "claim": "c_break"},
                  {"text": "Past U the sample thins at one spot and soon snaps: fracture.", "claim": "c_break"},
                  {"text": f"Aluminum: about ${b['su']}$ Pa.", "claim": "c_al"}],
         "notes": f"• Discuss: strong steels reach about {b['steel']} Pa, roughly {b['ratio']} times aluminum.\n"
                  "• Ask: is breaking stress the same as the elastic limit? (No, it is higher.)\n"
                  "• Simply: once past the top of the curve, it fails."},
        {"id": "k07", "section": "concepts", "layout": "content", "title": "Materials behave differently",
         "minutes": 2,
         "body": [{"text": "Metals stretch a lot for little extra stress, then neck and break.", "claim": "c_materials"},
                  {"text": "Rubber stiffens as it stretches, then breaks.", "claim": "c_materials"},
                  {"text": "Always check which part of the curve your load reaches."}],
         "notes": "• Discuss: pull a rubber band hard: it gets harder to stretch near the end.\n"
                  "• Ask: which would you rather have in a car body: a part that bends or one that snaps? (Bends.)\n"
                  "• Simply: each material has its own curve."},

        {"id": "e1a", "section": "example", "layout": "content", "title": "Example 1: what breaks a rod?",
         "minutes": 3,
         "body": [{"text": "An aluminum rod has a cross-section of 1 square inch."},
                  {"text": f"Aluminum breaks at about ${b['su']}$ Pa."},
                  {"text": "What load breaks the rod?"},
                  {"eq": f"F = \\sigma_u A = ({b['su']})({b['A']}\\;\\mathrm{{m}}^{{2}}) = {b['F']}\\;\\mathrm{{N}}",
                   "answer": True},
                  {"text": f"That is about ${b['F_lb']}$ lb, as the book says."}],
         "notes": "• Discuss: 1 in = 0.0254 m, so 1 in² is that number squared.\n"
                  "• Ask: is that a big load? (Yes: many tonnes.)\n"
                  "• Simply: breaking stress times area gives the breaking load."},
        {"id": "e2a", "section": "example", "layout": "content", "title": "Example 2: is the load safe?",
         "minutes": 4,
         "body": [{"text": f"A {s['F']} kN pull acts on an aluminum rod of {s['A']} cm²."},
                  {"eq": f"\\text{{stress}} = \\frac{{F}}{{A}} = {s['stress']}\\;\\mathrm{{Pa}}"},
                  {"text": f"Breaking stress ÷ stress = {s['margin']}: well below breaking.", "level": 0},
                  {"eq": f"\\text{{strain}} = \\frac{{\\text{{stress}}}}{{Y}} = {s['strain']} = {s['pct']}\\%",
                   "answer": True},
                  {"text": "Far below 1%, so it is on the straight, elastic part."}],
         "notes": f"• Discuss: aluminum’s Y is {s['Y']} Pa, from section 12.4.\n"
                  "• Ask: would the rod spring back when unloaded? (Yes.)\n"
                  "• Simply: low stress, straight line, no damage."},

        {"id": "y01", "section": "example", "layout": "content", "title": "Your turn: size a rod", "minutes": 3,
         "body": [{"text": f"An aluminum rod must carry {m['F']} kN without breaking."},
                  {"text": f"Breaking stress: ${m['su']}$ Pa."},
                  {"text": "What is the smallest cross-section area it can have?"}],
         "notes": "• Discuss: real designs add a safety factor on top; this is the bare minimum.\n"
                  "• Ask: which formula? (A = F / σ_u.)\n"
                  "• Simply: divide the load by the breaking stress."},
        {"id": "y02", "section": "example", "layout": "content", "title": "Your turn: answer", "minutes": 2,
         "body": [{"eq": f"A = \\frac{{F}}{{\\sigma_u}} = {m['A']}\\;\\mathrm{{m}}^{{2}}", "answer": True},
                  {"text": f"That is {m['A_cm']} cm². Choose a bigger rod for safety."}],
         "notes": "• Discuss: convert m² to cm² by multiplying by 10⁴.\n"
                  "• Ask: why choose bigger? (Flaws, wear, surprise loads.)\n"
                  "• Simply: never design right at the breaking point."},

        {"id": "z01", "section": "close", "layout": "summary", "title": "Summary", "minutes": 2,
         "body": [{"text": "Up to H: straight line; the moduli apply."},
                  {"text": "Up to E: still springs back (elastic)."},
                  {"text": "Past E: permanent stretch (plastic)."},
                  {"text": "Ultimate stress U, then fracture; design well below U."}],
         "notes": "• Ask: what do H, E and fracture mean? (Proportional limit, elastic limit, breaking.)\n"
                  "• Discuss: this ends chapter 12.\n"
                  "• Simply: spring back, stay bent, or break."},
        {"id": "z02", "section": "close", "layout": "references", "title": "References", "minutes": 1,
         "notes": "• Discuss: text and the curve drawing are our own, from the LibreTexts copy (CC BY 4.0). Strength "
                  "and modulus values are the book’s.\n• Simply: anyone may reuse this book if they credit it."},
    ]
    return finish({
        "schema_version": 1, "spec_version": 1, "course": course(), "week": 12, "tag": f"Section {number(ID)}",
        "title": TITLE, "minutes": 0,
        "outcomes": ["Read a stress-strain diagram.", "Tell elastic from plastic behaviour.",
                     "Use breaking stress to check a part."],
        "sections": [{"id": "intro", "title": "Title and outcomes", "minutes": 0},
                     {"id": "concepts", "title": "Concepts", "minutes": 0},
                     {"id": "example", "title": "Worked examples and practice", "minutes": 0},
                     {"id": "close", "title": "Summary and references", "minutes": 0}],
        "slides": slides,
        "claims": [
            claim("c_elastic", "An elastic body returns to its original size and shape when the load is removed."),
            claim("c_plastic", "Beyond the elastic limit, deformation is permanent (plastic)."),
            claim("c_curve", "A stress-strain diagram plots stress against strain for increasing load; each "
                             "material has a characteristic curve."),
            claim("c_H", "Below the proportionality limit, stress is directly proportional to strain."),
            claim("c_onepct", "For a typical metal the linear range ends below about 1% strain."),
            claim("c_E", "Between the proportionality and elastic limits the response is nonlinear but elastic."),
            claim("c_ranges", "The linear, elastic and plastic limits are ranges rather than sharp points."),
            claim("c_set", "Unloading from the plastic region leaves a permanent strain."),
            claim("c_break", "The highest stress on the curve is the ultimate (breaking) stress; fracture follows soon "
                             "after it."),
            claim("c_al", f"The ultimate stress of aluminum is about {data(12)['ultimate_stress_Pa']['aluminum']:.1e} "
                          "Pa."),
            claim("c_materials", "Ductile metals stretch a lot for little extra stress in the plastic region; "
                                 "rubber-like materials stiffen before breaking."),
        ],
        "diagrams": [
            drawing("d_curve", "stress_strain", "A typical stress-strain curve for a metal: straight to H, elastic "
                                                "to E, plastic beyond, ending at fracture; unloading from P leaves a "
                                                "permanent stretch."),
            drawing("d_H", "stress_strain", "The same curve with point H ringed.", highlight="H"),
            drawing("d_E", "stress_strain", "The same curve with point E ringed.", highlight="E"),
            drawing("d_P", "stress_strain", "The same curve with point P ringed.", highlight="P"),
            drawing("d_U", "stress_strain", "The same curve with its highest point U ringed.", highlight="U"),
        ],
        "references": references(ID),
    })
