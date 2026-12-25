"""8.5 Capacitor with a Dielectric (University Physics Vol. 2, 8.5). Our own words; the Teflon example is the book's,
the exercise is ours, with values in assets/up2/data/ch08.json, and every number on a slide is computed below. The
dielectric constant has two significant figures, so results that use it are given to two."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "08.05"
TITLE = "Capacitor with a Dielectric"


def teflon() -> dict:
    """The book's example: an isolated 20 pF capacitor charged to 40 V, then filled with Teflon."""
    p = data(8)["teflon"]
    c0, v0, k = p["C0_pF"], p["V0"], p["kappa"]
    u0 = 0.5 * c0 * v0 ** 2 / 1000  # pF x V^2 = pJ -> nJ
    return {"C0": sf(c0, 2), "V0": sf(v0, 2), "k": sf(k, 2), "C": sf(k * c0, 2), "Q0": sf(c0 * v0 / 1000, 2),
            "V": sf(v0 / k, 2), "U0": sf(u0, 2), "U": sf(u0 / k, 2)}


def turn() -> dict:
    """Our exercise: the same steps with kappa = 3."""
    o = data(8)["own"]
    c0, v0, k = o["di_C0_pF"], o["di_V0"], o["di_kappa"]
    u0 = 0.5 * c0 * v0 ** 2 / 1000
    return {"C0": sf(c0, 3), "V0": sf(v0, 3), "k": sf(k, 3), "C": sf(k * c0, 3), "Q": sf(c0 * v0, 3),
            "V": sf(v0 / k, 3), "U0": sf(u0, 3), "U": sf(u0 / k, 3)}


def spec() -> dict:
    tf, ty = teflon(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("filling the gap with an insulator raises the capacitance.", "why put "
              "plastic between the plates? (More capacitance, and it keeps them apart.)", "an insulator helps."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one number, kappa, tells how much the insulator helps.", "what stays fixed if the capacitor is "
               "disconnected? (The charge.)", "kappa multiplies C."),
              [T("Describe the effect of a dielectric on capacitance."),
               T("Find the new voltage and energy when a dielectric is put into an isolated capacitor.")]),

        slide("k01", "concepts", "Dielectric constant", 3,
              ("an insulator in the gap is called a dielectric; kappa says how many times C grows; the charges "
               "drawn on the slab are explained in the next section.", "can kappa be "
               "less than one? (No; vacuum is one.)", "C times kappa."),
              [T("A dielectric fills the gap; $\\kappa$ is its dielectric constant.", "kappa"),
               EQ("C = \\kappa C_0, \\qquad \\kappa \\ge 1"),
               T("$C_0$ is the capacitance with vacuum (air is very close).", "kappa")], diagram="d_diel"),
        slide("k02", "concepts", "Isolated capacitor", 3,
              ("disconnected, the charge has nowhere to go; so V and U drop by kappa.", "where does the lost energy "
               "go? (The slab is pulled in; work is done.)", "Q fixed; V and U divide by kappa."),
              [T("Charge it, disconnect it, then insert the dielectric: $Q_0$ stays the same.", "isolated"),
               EQ("V = \\frac{Q_0}{\\kappa C_0} = \\frac{V_0}{\\kappa}, \\qquad U = \\frac{Q_0^2}{2\\kappa C_0} = "
                  "\\frac{U_0}{\\kappa}"),
               T("The field between the plates is weaker (see the next section).", "isolated")]),

        slide("e1a", "example", "Example: Teflon", 1,
              ("the book's example.", "guess: does V go up or down? (Down.)", "Q fixed."),
              [T(f"A {tf['C0']} pF capacitor is charged to {tf['V0']} V and disconnected."),
               T(f"Teflon ($\\kappa$ = {tf['k']}) then fills the gap."),
               T("Find $C$, $Q_0$, the new $V$, and the energy before and after.")]),
        slide("e1b", "example", "Example: C and charge", 2,
              ("multiply by kappa; the charge comes from before the slab went in.", "does the charge change? (No, "
               "it is isolated.)", "C times kappa; Q is C₀V₀."),
              [EQ(f"C = \\kappa C_0 = ({tf['k']})({tf['C0']}) = {tf['C']}\\;\\mathrm{{pF}}", answer=True),
               EQ(f"Q_0 = C_0V_0 = ({tf['C0']}\\;\\mathrm{{pF}})({tf['V0']}\\;\\mathrm{{V}}) = {tf['Q0']}"
                  "\\;\\mathrm{nC}", answer=True)]),
        slide("e1c", "example", "Example: voltage and energy", 3,
              ("divide by kappa for both.", "is the new energy bigger or smaller? (Smaller.)", "V and U divide by "
               "kappa."),
              [EQ(f"V = \\frac{{V_0}}{{\\kappa}} = \\frac{{{tf['V0']}}}{{{tf['k']}}} = {tf['V']}\\;\\mathrm{{V}}",
                  answer=True),
               EQ(f"U_0 = \\tfrac{{1}}{{2}}C_0V_0^2 = \\tfrac{{1}}{{2}}({tf['C0']}\\times 10^{{-12}})({tf['V0']})^2 = "
                  f"{tf['U0']}\\;\\mathrm{{nJ}}", answer=True),
               EQ(f"U = \\frac{{U_0}}{{\\kappa}} = {tf['U']}\\;\\mathrm{{nJ}}", answer=True)]),

        slide("y01", "example", "Your turn: kappa of three", 2,
              ("our own exercise; same steps.", "which value does not change? (The charge.)", "same steps."),
              [T(f"A {ty['C0']} pF capacitor is charged to {ty['V0']} V and disconnected."),
               T(f"A dielectric with $\\kappa$ = {ty['k']} fills the gap. Find $C$, $Q_0$, $V$, $U_0$ and $U$.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("everything divides or multiplies by kappa except the charge.", "check: is Q = CV still true after? "
               "(Yes.)", "C up, V and U down."),
              [EQ(f"C = {ty['C']}\\;\\mathrm{{pF}}, \\qquad Q_0 = C_0V_0 = {ty['Q']}\\;\\mathrm{{pC}}", answer=True),
               EQ(f"V = \\frac{{V_0}}{{\\kappa}} = {ty['V']}\\;\\mathrm{{V}}", answer=True),
               EQ(f"U_0 = {ty['U0']}\\;\\mathrm{{nJ}}, \\qquad U = \\frac{{U_0}}{{\\kappa}} = {ty['U']}"
                  "\\;\\mathrm{nJ}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: why the dielectric weakens the field, molecule by molecule.", "isolated capacitor: what stays "
               "the same? (Charge.)", "C up by kappa."),
              [T("A dielectric raises the capacitance: $C = \\kappa C_0$."),
               T("Isolated capacitor: $Q$ fixed; $V$ and $U$ divide by $\\kappa$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the Teflon example is the book's; the "
               "exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the effects a dielectric in a capacitor has on capacitance and other properties.",
                   "Calculate the capacitance of a capacitor containing a dielectric."],
                  slides,
                  [claim("kappa", "Filling the gap with a dielectric multiplies the capacitance by its dielectric "
                                  "constant kappa, which is at least one."),
                   claim("isolated", "For an isolated capacitor the charge stays fixed, so inserting a dielectric "
                                     "divides the voltage and the stored energy by kappa.")],
                  [drawing("d_diel", "e_caps", "A charged capacitor with a dielectric slab between its plates.",
                           mode="dielectric", labels=["dielectric, $\\kappa$"])])
