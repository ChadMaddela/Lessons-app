"""8.6 Molecular Model of a Dielectric (University Physics Vol. 2, 8.6). Our own words; the Teflon fields and the
battery-connected case are the book's examples, breakdown voltages use the book's dielectric strengths, the exercise
is ours, with values in assets/up2/data/ch08.json, and every number on a slide is computed below. Results that use
kappa = 2.1 are given to two significant figures."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "08.06"
TITLE = "Molecular Model of a Dielectric"


def fields() -> dict:
    """The book's Teflon capacitor (isolated, 40 V, 2.0 mm): field without and with the slab, and induced charge."""
    p = data(8)["teflon"]
    k, v0, d = p["kappa"], p["V0"], p["d_mm"] / 1000
    q0 = p["C0_pF"] * v0 / 1000  # nC
    e0 = v0 / d
    return {"k": sf(k, 2), "V0": sf(v0, 2), "d": sf(p["d_mm"], 2), "E0": sci(e0, 2), "E": sci(e0 / k, 2),
            "Q0": sf(q0, 2), "Qi": sf((1 - 1 / k) * q0, 2)}


def battery() -> dict:
    """The book's second case: the slab goes in while the battery stays connected (V fixed)."""
    p = data(8)["teflon"]
    k, c0, v0 = p["kappa"], p["C0_pF"], p["V0"]
    q0, u0 = c0 * v0 / 1000, 0.5 * c0 * v0 ** 2 / 1000
    return {"k": sf(k, 2), "V0": sf(v0, 2), "C0": sf(c0, 2), "C": sf(k * c0, 2), "Q": sf(k * q0, 2),
            "U0": sf(u0, 2),
            "U": sf(k * u0, 2)}


def breakdown() -> dict:
    """Largest voltage across a 1 mm gap: V = E_c d, in kV."""
    b = data(8)["breakdown"]
    d = b["d_mm"] / 1000
    return {"d": sf(b["d_mm"], 2), "air": sci(b["air_Ec"], 2), "tef": sci(b["teflon_Ec"], 2),
            "Va": sf(b["air_Ec"] * d / 1000, 2), "Vt": sf(b["teflon_Ec"] * d / 1000, 2)}


def turn() -> dict:
    """Our exercise: field inside and field of the induced charges, kappa = 4."""
    o = data(8)["own"]
    k, e0 = o["pol_kappa"], o["pol_E0"]
    return {"k": sf(k, 3), "E0": sci(e0, 3), "E": sci(e0 / k, 3), "Ei": sci(round((1 / k - 1) * e0, 6), 3)}


def spec() -> dict:
    fd, bt, br, ty = fields(), battery(), breakdown(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("why does a dielectric weaken the field? Look at its molecules.",
              "what does a field do to a molecule? (Pulls its charges apart a little.)", "molecules line up."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the slab's own charges fight the plates' field.", "what is the largest voltage a gap can take? "
               "(Set by breakdown.)", "induced charge weakens E."),
              [T("Explain polarization and induced charge in a dielectric."),
               T("Find the field inside a dielectric and the induced charge."),
               T("Find the largest voltage before breakdown.")]),

        slide("k01", "concepts", "Polarization", 3,
              ("the field turns and stretches the molecules; their ends make a thin layer of charge on each face.",
               "which sign gathers on the face next to the positive plate? (Negative.)", "slab charges oppose "
               "the field."),
              [T("The field lines up the molecules: the dielectric is polarized.", "polar"),
               T("Induced charges on its faces make a field $E_i$ opposite to $E_0$.", "polar"),
               EQ("E = \\frac{E_0}{\\kappa}, \\qquad E_i = \\left(\\frac{1}{\\kappa} - 1\\right)E_0"),
               T("With $E_0$'s direction positive: $E = E_0 + E_i$.", "polar")],
              diagram="d_pol"),
        slide("k02", "concepts", "Induced charge", 2,
              ("the induced charge is smaller than the plate charge, so some field is left.", "could the induced "
               "charge equal the plate charge? (Only for a conductor.)", "a fraction of Q."),
              [T("Each face of the dielectric carries induced charge $Q_i$:", "induced"),
               EQ("Q_i = \\left(1 - \\frac{1}{\\kappa}\\right)Q_0"),
               T("$Q_0$ is the charge on the plates.", "induced")]),
        slide("k04", "concepts", "Battery connected", 2,
              ("with the battery on, the voltage cannot change, so the battery pushes more charge on.", "isolated "
               "or connected: which keeps Q fixed? (Isolated.)", "V fixed; Q and U times kappa."),
              [T("Keep the battery connected: $V_0$ stays fixed while the dielectric goes in.", "battery"),
               EQ("Q = \\kappa C_0 V_0 = \\kappa Q_0, \\qquad U = \\tfrac{1}{2}\\kappa C_0 V_0^2 = \\kappa U_0")]),
        slide("k03", "concepts", "Breakdown", 2,
              ("too strong a field tears electrons free and a spark jumps.", "why use a dielectric with a high "
               "strength? (The gap takes more voltage.)", "spark above E_c."),
              [T("Above the dielectric strength $E_c$, the insulator conducts (a spark).", "breakdown"),
               EQ("V_{\\mathrm{max}} = E_c\\, d")]),

        slide("e1a", "example", "Example 1: Teflon fields", 1,
              ("the book's Teflon capacitor from section 8.5, still isolated.", "will the field inside go up or "
               "down? (Down.)", "E₀ is V over d."),
              [T(f"Isolated capacitor at {fd['V0']} V, gap {fd['d']} mm, charge {fd['Q0']} nC."),
               T(f"Teflon ($\\kappa$ = {fd['k']}) fills the gap. Find $E_0$, $E$ and $Q_i$.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("field from V over d, then divide by kappa; induced charge is a fraction of Q.", "is the induced "
               "charge less than Q? (Yes.)", "E over kappa."),
              [EQ(f"E_0 = \\frac{{V_0}}{{d}} = \\frac{{{fd['V0']}}}{{{fd['d']}\\times 10^{{-3}}}} = {fd['E0']}"
                  "\\;\\mathrm{V/m}", answer=True),
               EQ(f"E = \\frac{{E_0}}{{\\kappa}} = {fd['E']}\\;\\mathrm{{V/m}}", answer=True),
               EQ(f"Q_i = \\left(1 - \\frac{{1}}{{{fd['k']}}}\\right)({fd['Q0']}) = {fd['Qi']}\\;\\mathrm{{nC}}",
                  answer=True)]),
        slide("e2a", "example", "Example 2: battery connected", 2,
              ("now the battery stays on, so V is fixed and the charge grows.", "what stays fixed this time? "
               "(The voltage.)", "V fixed; Q and U grow."),
              [T(f"Same capacitor ($C_0$ = {bt['C0']} pF, $U_0$ = {bt['U0']} nJ), but the battery stays "
                 f"connected at {bt['V0']}\u00a0V while the Teflon goes in."),
               T("Find $C$, $Q$ and $U$.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("multiply by kappa; the battery supplies the extra charge.", "compare with the isolated case: "
               "energy up or down? (Up here.)", "Q and U times kappa."),
              [EQ(f"C = \\kappa C_0 = ({bt['k']})({bt['C0']}) = {bt['C']}\\;\\mathrm{{pF}}, \\qquad Q = CV_0 = {bt['Q']}"
                  "\\;\\mathrm{nC}", answer=True),
               EQ(f"U = \\kappa U_0 = ({bt['k']})({bt['U0']}) = {bt['U']}\\;\\mathrm{{nJ}}", answer=True)]),
        slide("e3a", "example", "Example 3: breakdown", 1,
              ("the book's dielectric strengths across a one millimetre gap.", "which gap takes more voltage? "
               "(Teflon.)", "V is E_c times d."),
              [T(f"Gap {br['d']} mm: air $E_c = {br['air']}$ V/m, Teflon $E_c = {br['tef']}$ V/m."),
               T("Find the largest voltage across the gap for each.")]),
        slide("e3b", "example", "Example 3: solution", 2,
              ("multiply; millimetres into metres first.", "why use Teflon in high-voltage parts? (It takes far "
               "more voltage.)", "E_c times d."),
              [EQ(f"V_{{\\mathrm{{max}}}} = E_c d: \\quad {br['Va']}\\;\\mathrm{{kV}}\\ (\\text{{air}}), \\quad "
                  f"{br['Vt']}\\;\\mathrm{{kV}}\\ (\\text{{Teflon}})", answer=True)]),

        slide("y01", "example", "Your turn: fields", 2,
              ("our own exercise.", "what sign will E_i have? (Negative: it opposes.)", "E over kappa."),
              [T(f"A field $E_0 = {ty['E0']}$ V/m acts on a dielectric with $\\kappa$ = {ty['k']}."),
               T("Find the field inside, $E$, and the field of the induced charges, $E_i$.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the induced field is opposite, so it is negative.", "check: does E₀ plus E_i give E? (Yes.)",
               "E plus E_i."),
              [EQ(f"E = \\frac{{E_0}}{{\\kappa}} = {ty['E']}\\;\\mathrm{{V/m}}", answer=True),
               EQ(f"E_i = \\left(\\frac{{1}}{{\\kappa}} - 1\\right)E_0 = {ty['Ei']}\\;\\mathrm{{V/m}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("end of chapter 8; next: current and resistance.", "isolated vs connected: what is fixed in each? "
               "(Q; V.)", "molecules line up and weaken E."),
              [T("Polarized molecules give induced charge; $E = E_0/\\kappa$."),
               T("$Q_i = (1 - 1/\\kappa)Q_0$; $E_i$ opposes $E_0$."),
               T("Battery connected: $V$ fixed, $Q$ and $U$ times $\\kappa$."),
               T("Breakdown: $V_{\\mathrm{max}} = E_c d$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples are the book's; the exercise is "
               "ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the polarization of a dielectric in a uniform electrical field.",
                   "Describe the effect of a polarized dielectric on the electrical field between capacitor plates.",
                   "Explain dielectric breakdown."],
                  slides,
                  [claim("polar", "A field polarizes a dielectric; the induced surface charges make a field opposite "
                                  "to the applied one, so E = E0/kappa."),
                   claim("induced", "The induced charge on each face of the dielectric is Q_i = (1 - 1/kappa) Q."),
                   claim("battery", "With the battery connected the voltage is fixed, so inserting a dielectric "
                                    "multiplies the charge and the stored energy by kappa."),
                   claim("breakdown", "Above its dielectric strength E_c an insulator breaks down and conducts; the "
                                      "largest voltage across a gap d is E_c d.")],
                  [drawing("d_pol", "e_caps", "Polarized molecules in a dielectric between charged plates: the field E0 "
                           "in the gaps and the weaker field E inside.", mode="polarized",
                           labels=["dielectric, $\\kappa$", "$E_0$", "$E$"])])
