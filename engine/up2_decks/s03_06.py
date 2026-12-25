"""3.6 Heat Capacities of an Ideal Gas (University Physics Vol. 2, 3.6). Our own words; the example and exercise are
ours, with values in assets/up2/data/ch03.json, and every number on a slide is computed below. The book's table
prints C_V = 24.04 J/(mol K) for a polyatomic gas; 3R = 24.9, which we show."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "03.06"
TITLE = "Heat Capacities of an Ideal Gas"


def table() -> dict:
    """C_p, C_V (in units of R and in J/(mol K)) and gamma = C_p / C_V for the three kinds of ideal gas."""
    t, r = data(3)["table"], data(3)["const"]["R"]
    rows = {}
    for k in ("mono", "di", "poly"):
        cp, cv = t[k]
        rows[k] = {"cpR": g(cp), "cvR": g(cv), "cp": sf(cp * r, 3), "cv": sf(cv * r, 3), "gam": sf(cp / cv, 3)}
    return {**rows, "R": sf(r, 3), "book": g(t["book_poly_CV"])}


def heating() -> dict:
    """Our example: a diatomic gas heated at constant pressure: Q = n C_p dT, Delta E = n C_V dT, W = n R dT."""
    o, r = data(3)["own"], data(3)["const"]["R"]
    n, dt = o["heat_n"], o["heat_dT"]
    q, de, w = n * 3.5 * r * dt, n * 2.5 * r * dt, n * r * dt
    return {"n": sf(n, 3), "dT": sf(dt, 3), "R": sf(r, 3), "Q": sci(q, 3), "dE": sci(de, 3), "W": g(round(w))}


def mono() -> dict:
    """Our exercise: a monatomic gas heated at constant volume: Q = n (3/2) R dT."""
    o, r = data(3)["own"], data(3)["const"]["R"]
    return {"n": sf(o["mono_n"], 3), "dT": sf(o["mono_dT"], 3), "R": sf(r, 3),
            "Q": sci(o["mono_n"] * 1.5 * r * o["mono_dT"], 3)}


def spec() -> dict:
    tb, he, mo = table(), heating(), mono()
    m, d, p = tb["mono"], tb["di"], tb["poly"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("heating air in a closed bottle is quicker than heating it in a balloon that "
              "can grow.", "why does the balloon need more heat? (Some goes into pushing the air back.)",
              "constant pressure needs more heat."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("two molar heat capacities and their ratio γ.", "which is larger, C_p or C_V? (C_p.)",
               "C_p = C_V + R."),
              [T("Define $C_V$ and $C_p$ for an ideal gas."),
               T("Explain why $C_p = C_V + R$."),
               T("Use $\\gamma = C_p/C_V$.")]),

        slide("k01", "concepts", "Constant volume", 3,
              ("at constant volume no work is done, so all the heat raises E_int.", "for helium, what is C_V? "
               "((3/2)R.)", "Q = nC_VΔT."),
              [EQ("Q = nC_V\\,\\Delta T"),
               T("$W = 0$, so $\\Delta E_{\\mathrm{int}} = nC_V\\,\\Delta T$.", "c_cv"),
               T("$\\Delta E_{\\mathrm{int}} = nC_V\\Delta T$ holds for any ideal-gas process; $Q = nC_V\\Delta T$ only at "
                 "constant $V$.", "c_cv")]),
        slide("k02", "concepts", "Constant pressure", 3,
              ("at constant pressure the gas expands and does work pΔV = nRΔT, so it needs R more per mole per kelvin.",
               "what is C_p for helium? ((5/2)R.)", "C_p = C_V + R."),
              [T("First law, with $W = p\\Delta V$:", "c_table"),
               EQ("Q = nC_p\\,\\Delta T = nC_V\\,\\Delta T + p\\,\\Delta V"),
               T("Ideal gas at constant $p$: $p\\Delta V = nR\\Delta T$, so", "c_table"),
               EQ("C_p = C_V + R")]),
        slide("k03", "concepts", "Values for ideal gases", 3,
              (f"from equipartition (chapter 2). The book's table prints {tb['book']} for the polyatomic C_V; 3R gives "
               f"{p['cv']}.", "which kind has the largest C_V? (Polyatomic.)", "C_V = (d/2)R."),
              [T(f"Monatomic: $C_V$ = {m['cvR']}$R$ = {m['cv']}, $C_p$ = {m['cpR']}$R$ = {m['cp']}.", "c_table"),
               T(f"Diatomic: $C_V$ = {d['cvR']}$R$ = {d['cv']}, $C_p$ = {d['cpR']}$R$ = {d['cp']}.", "c_table"),
               T(f"Polyatomic: $C_V$ = {p['cvR']}$R$ = {p['cv']}, $C_p$ = {p['cpR']}$R$ = {p['cp']}.", "c_table"),
               T("Values in J/(mol·K), with $R$ = " + tb["R"] + f" J/(mol·K). (The book's table prints {tb['book']} "
                 f"for the polyatomic $C_V$.)", "c_table")]),
        slide("k04", "concepts", "The ratio γ", 2,
              ("γ is the ratio of the two; it sets how steep an adiabat is (next section).", "is γ ever below 1? "
               "(No: C_p > C_V.)", "γ = C_p/C_V."),
              [EQ("\\gamma = \\frac{C_p}{C_V}"),
               T(f"Monatomic: $\\gamma$ = {m['gam']}; diatomic: {d['gam']}; polyatomic: {p['gam']}.", "c_table")]),

        slide("e1a", "example", "Example 1: heating at constant pressure", 2,
              ("our own example.", "will all the heat go into internal energy? (No: some becomes work.)",
               "Q, ΔE_int and W."),
              [T(f"{he['n']} mol of a diatomic ideal gas is heated by {he['dT']} K at constant pressure."),
               T("Find $Q$, $\\Delta E_{\\mathrm{int}}$ and $W$.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("diatomic: C_p = (7/2)R, C_V = (5/2)R.", "check: does Q − W equal ΔE? (Yes.)", "three products."),
              [EQ(f"Q = nC_p\\,\\Delta T = ({he['n']})(3.5)({he['R']})({he['dT']}) = {he['Q']}\\;\\mathrm{{J}}",
                  answer=True),
               EQ(f"\\Delta E_{{\\mathrm{{int}}}} = nC_V\\,\\Delta T = ({he['n']})(2.5)({he['R']})({he['dT']}) = {he['dE']}"
                  "\\;\\mathrm{J}", answer=True),
               EQ(f"W = nR\\,\\Delta T = ({he['n']})({he['R']})({he['dT']}) = {he['W']}\\;\\mathrm{{J}}", answer=True)]),

        slide("y01", "example", "Your turn: constant volume", 2,
              ("our own exercise.", "is any work done? (No.)", "Q = nC_VΔT."),
              [T(f"{mo['n']} mol of a monatomic ideal gas is heated by {mo['dT']} K at constant volume."),
               T("How much heat is needed?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("monatomic: C_V = (3/2)R.", "and at constant pressure? (5/3 as much.)", "nC_VΔT."),
              [EQ(f"Q = nC_V\\,\\Delta T = ({mo['n']})(1.5)({mo['R']})({mo['dT']}) = {mo['Q']}\\;\\mathrm{{J}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: adiabatic processes, where γ matters.", "why is C_p bigger? (The gas also does work.)",
               "C_p = C_V + R."),
              [T("$Q = nC_V\\Delta T$ at constant volume; $Q = nC_p\\Delta T$ at constant pressure."),
               T("$C_p = C_V + R$; $\\Delta E_{\\mathrm{int}} = nC_V\\Delta T$ for any ideal-gas process."),
               T(f"$\\gamma = C_p/C_V$: {m['gam']}, {d['gam']}, {p['gam']} (mono-, di-, polyatomic).")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the example and the exercise are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define heat capacity of an ideal gas for a specific process.",
                   "Calculate the specific heat of an ideal gas for either an isobaric or isochoric process.",
                   "Explain the difference between the heat capacities of an ideal gas and a real gas.",
                   "Estimate the change in specific heat of a gas over temperature ranges."],
                  slides,
                  [claim("c_cv", "At constant volume Q = n C_V dT; Delta E_int = n C_V dT for any ideal-gas process "
                                 "because E_int depends only on T."),
                   claim("c_table", "Ideal gases: monatomic C_V = 3R/2, C_p = 5R/2; diatomic 5R/2, 7R/2; "
                                    "polyatomic 3R, 4R; gamma = C_p/C_V, with C_p = C_V + R.")],
                  [])
