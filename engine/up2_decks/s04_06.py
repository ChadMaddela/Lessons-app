"""4.6 The Carnot Cycle (University Physics Vol. 2, 4.6). Our own words and drawings; the examples and the exercise
are the book's, with values in assets/up2/data/ch04.json, and every number on a slide is computed below. The book's
heat-pump answer is rounded to 2 kJ; the data give 2.05 kJ. Its in-text engine exercise writes Q_h = eW (it is
W/e)."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "04.06"
TITLE = "The Carnot Cycle"


def cycle() -> dict:
    """A Carnot cycle on a pV diagram (arbitrary units, nR = 1, monatomic gamma = 5/3): isotherm at T_h = 1 from
    V = 1 to 2, adiabat to T_c = 0.6, isotherm back, adiabat up. Shape only; nothing on it is a printed value."""
    th, tc, gm1 = 1.0, 0.5, 2 / 3
    k = (th / tc) ** (1 / gm1)
    vm, vn = 1.0, 2.5
    vo, vp = vn * k, vm * k

    def iso(t, a, b):
        xs = [a + (b - a) * i / 30 for i in range(31)]
        return xs, [round(t / x, 4) for x in xs]

    def adi(t0, a, b):
        xs = [a + (b - a) * i / 30 for i in range(31)]
        return xs, [round(t0 * a ** gm1 / x ** (gm1 + 1), 4) for x in xs]

    c1, c2, c3, c4 = iso(th, vm, vn), adi(th, vn, vo), iso(tc, vo, vp), adi(tc, vp, vm)
    mid = lambda cu: [cu[0][13], cu[1][13], cu[0][17], cu[1][17]]
    return {"curves": [["", *c1, "red"], ["", *c2, "grey"], ["", *c3, "blue"], ["", *c4, "grey"]],
            "points": [[vm, th / vm, "1", "ink", "left"], [vn, th / vn, "2", "ink", "left"],
                       [vo, tc / vo, "3", "ink", "left"], [vp, tc / vp, "", "ink"]],
            "arrows": [[*mid(c1), "red"], [*mid(c2), "grey"], [*mid(c3), "blue"], [*mid(c4), "grey"]],
            "texts": [[vp - 0.35, tc / vp - 0.12, "4", "ink"], [1.5, th / 1.5 + 0.06, "$T_h$", "red", "left"], [(vo + vp) / 2, tc / ((vo + vp) / 2) - 0.05,
                                                                        "$T_c$", "blue", "left"]]}


def carnot() -> dict:
    """The book's example: e and T_c given; T_h = T_c / (1 - e); Q_h = W / e; Q_c = Q_h - W."""
    c = data(4)["carnot"]
    qh = c["W"] / c["e"]
    return {"e": sf(c["e"], 2), "Tc": g(c["Tc"]), "W": g(c["W"]), "om": sf(1 - c["e"], 2),
            "Th": g(round(c["Tc"] / (1 - c["e"]))), "Qh": g(round(qh)), "Qc": g(round(qh - c["W"]))}


def heat_pump() -> dict:
    """The book's example: Carnot heat pump; W = Q_h (T_h - T_c) / T_h (book rounds to 2 kJ)."""
    p, k = data(4)["pump"], data(4)["const"]["K_add"]
    th, tc = p["Th_C"] + k, p["Tc_C"] + k
    w = p["Qh_kJ"] * (th - tc) / th
    return {"TcC": g(p["Tc_C"]), "ThC": sf(p["Th_C"], 3), "Qh": sf(p["Qh_kJ"], 3), "Th": g(th), "Tc": g(tc),
            "dT": g(th - tc), "W": sf(w, 3), "book": g(p["book_W"]), "K": sf(th / (th - tc), 3)}


def engine_ex() -> dict:
    """The book's in-text exercise: Carnot engine between two Celsius temperatures; e = 1 - T_c/T_h, Q_h = W/e,
    Q_c = Q_h - W."""
    x, k = data(4)["engine_ex"], data(4)["const"]["K_add"]
    th, tc = x["Th_C"] + k, x["Tc_C"] + k
    e = 1 - tc / th
    qh = x["W"] / e
    return {"ThC": g(x["Th_C"]), "TcC": g(x["Tc_C"]), "Th": g(th), "Tc": g(tc), "W": sf(x["W"], 2), "e": sf(e, 3),
            "Qh": sf(qh, 2), "Qc": sf(qh - x["W"], 2)}


def fridge_ex() -> dict:
    """The book's in-text exercise: Carnot refrigerator; K_R = T_c/(T_h - T_c), Q_c = K_R W, Q_h = Q_c + W."""
    x, k = data(4)["fridge_ex"], data(4)["const"]["K_add"]
    th, tc = x["Th_C"] + k, x["Tc_C"] + k
    kr = tc / (th - tc)
    qc = kr * x["W"]
    return {"ThC": g(x["Th_C"]), "TcC": g(x["Tc_C"]), "Th": g(th), "Tc": g(tc), "dT": g(th - tc), "W": g(x["W"]),
            "K": sf(kr, 3), "Qc": sci(qc, 3), "Qh": sci(qc + x["W"], 3)}


def spec() -> dict:
    cy, ca, hp, en, fx = cycle(), carnot(), heat_pump(), engine_ex(), fridge_ex()
    slides = [
        slide("s01", "intro", TITLE, 2, ("Sadi Carnot asked: what is the best any engine could do?",
              "does the answer depend on the fuel? (No: only on the two temperatures.)",
              "the best engine depends only on T_h and T_c."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one ideal cycle sets the limit for every real engine.", "can a real engine match it? (No.)",
               "e_C = 1 − T_c/T_h."),
              [T("Describe the four steps of the Carnot cycle."),
               T("Use the Carnot efficiency and coefficients of performance."),
               T("Explain why no engine can beat a Carnot engine.")]),

        slide("k01", "concepts", "Four reversible steps", 4,
              ("two isotherms and two adiabats, all reversible. Heat flows only on the isotherms.", "on which step "
               "does the gas take in heat? (1 → 2, at T_h.)", "isotherm, adiabat, isotherm, adiabat."),
              [T("1 → 2: isothermal expansion at $T_h$; takes in $Q_h$.", "c_steps"),
               T("2 → 3: adiabatic expansion; cools to $T_c$.", "c_steps"),
               T("3 → 4: isothermal compression at $T_c$; gives out $Q_c$.", "c_steps"),
               T("4 → 1: adiabatic compression; warms to $T_h$.", "c_steps")], diagram="d_cycle"),
        slide("k02", "concepts", "Carnot efficiency", 3,
              ("for the Carnot cycle the heats are in the same ratio as the kelvin temperatures.", "what makes e "
               "bigger? (Hotter T_h or colder T_c.)", "kelvins only."),
              [EQ("\\frac{Q_c}{Q_h} = \\frac{T_c}{T_h}"),
               EQ("e_C = 1 - \\frac{T_c}{T_h}"),
               T("Temperatures in kelvins.", "c_carnot")]),
        slide("k03", "concepts", "Carnot's principle", 2,
              ("this follows from the second law, as in the last section.", "could e reach 1? (Only if T_c = 0 K.)",
               "no engine beats Carnot."),
              [T("No engine between two reservoirs is more efficient than a Carnot engine.", "c_principle"),
               T("$e = 1$ would need $T_c = 0$ K, which cannot be reached.", "c_principle")]),
        slide("k04", "concepts", "Carnot refrigerator and heat pump", 3,
              ("run the cycle backward. Small temperature differences give large K.", "why does a heat pump work "
               "worse on a very cold day? (T_h − T_c is bigger.)", "K grows as ΔT shrinks."),
              [EQ("K_R = \\frac{T_c}{T_h - T_c}"),
               EQ("K_P = \\frac{T_h}{T_h - T_c}"),
               T("These are the best possible values.", "c_coeff")]),

        slide("e1a", "example", "Example 1: a Carnot engine", 2,
              ("the book's example.", "how hot must the hot side be? (Guess.)", "e, then Q_h, then Q_c."),
              [T(f"A Carnot engine has efficiency {ca['e']} and a cold reservoir at {ca['Tc']} K."),
               T(f"It does {ca['W']} J of work per cycle."),
               T("Find $T_h$, $Q_h$ and $Q_c$.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("rearrange e = 1 − T_c/T_h for T_h.", "check: is Q_c/Q_h = T_c/T_h? (Yes.)", "three short steps."),
              [EQ(f"T_h = \\frac{{T_c}}{{1 - e}} = \\frac{{{ca['Tc']}}}{{{ca['om']}}} = {ca['Th']}\\;\\mathrm{{K}}",
                  answer=True),
               EQ(f"Q_h = \\frac{{W}}{{e}} = \\frac{{{ca['W']}}}{{{ca['e']}}} = {ca['Qh']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"Q_c = Q_h - W = {ca['Qh']} - {ca['W']} = {ca['Qc']}\\;\\mathrm{{J}}", answer=True)]),
        slide("e2a", "example", "Example 2: a Carnot heat pump", 2,
              ("the book's example.", "most of the heat from outside, or from the work? (Outside.)", "kelvins first."),
              [T(f"A Carnot heat pump keeps a house at {hp['ThC']} °C when it is {hp['TcC']} °C outside."),
               T(f"How much work is needed to deliver {hp['Qh']} kJ of heat?")], diagram="d_pump"),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"the book rounds this to {hp['book']} kJ.", "is K_P big or small here? (Big: small ΔT.)", "W = Q_h/K_P."),
              [EQ(f"T_h = {hp['Th']}\\;\\mathrm{{K}},\\quad T_c = {hp['Tc']}\\;\\mathrm{{K}}"),
               EQ(f"W = \\frac{{Q_h}}{{K_P}} = Q_h\\,\\frac{{T_h - T_c}}{{T_h}} = ({hp['Qh']})\\frac{{{hp['dT']}\\;\\mathrm{{K}}}}"
                  f"{{{hp['Th']}\\;\\mathrm{{K}}}} = {hp['W']}\\;\\mathrm{{kJ}}", answer=True),
               T(f"The book rounds this to {hp['book']} kJ.")]),
        slide("e3a", "example", "Example 3: engine between two temperatures", 2,
              ("the book's in-text exercise.", "high or low efficiency? (Guess.)", "kelvins, then e."),
              [T(f"A Carnot engine works between {en['ThC']} °C and {en['TcC']} °C and does {en['W']} J of work per "
                 "cycle."),
               T("Find $e$, $Q_h$ and $Q_c$.")]),
        slide("e3b", "example", "Example 3: solution", 3,
              ("the book's answer line writes Q_h = eW; it should be W/e.", "what if T_c were 0 K? (e = 1.)",
               "Q_h = W/e."),
              [EQ(f"e = 1 - \\frac{{T_c}}{{T_h}} = 1 - \\frac{{{en['Tc']}}}{{{en['Th']}}} = {en['e']}", answer=True),
               EQ(f"Q_h = \\frac{{W}}{{e}} = \\frac{{{en['W']}}}{{{en['e']}}} = {en['Qh']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"Q_c = Q_h - W = {en['Qc']}\\;\\mathrm{{J}}", answer=True)]),

        slide("y01", "example", "Your turn: a Carnot refrigerator", 2,
              ("from the book's in-text exercise.", "is K_R big or small for a small ΔT? (Big.)", "K_R, Q_c, Q_h."),
              [T(f"A Carnot refrigerator works between {fx['TcC']} °C and {fx['ThC']} °C, using {fx['W']} J of work."),
               T("Find $K_R$, the heat removed, and the heat given out.")]),
        slide("y02", "example", "Your turn: answer", 3,
              ("a small temperature difference makes a fridge very effective.", "what if the room were hotter? "
               "(K_R falls.)", "Q_c = K_R W."),
              [EQ(f"K_R = \\frac{{T_c}}{{T_h - T_c}} = \\frac{{{fx['Tc']}}}{{{fx['dT']}}} = {fx['K']}", answer=True),
               EQ(f"Q_c = K_RW = ({fx['K']})({fx['W']}) = {fx['Qc']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"Q_h = Q_c + W = {fx['Qh']}\\;\\mathrm{{J}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: entropy, the quantity behind the second law.", "what is the Carnot efficiency? (1 − T_c/T_h.)",
               "kelvins!"),
              [T("Carnot cycle: two isotherms and two adiabats, all reversible."),
               T("$e_C = 1 - T_c/T_h$; no engine between $T_h$ and $T_c$ does better."),
               T("$K_R = T_c/(T_h - T_c)$; $K_P = T_h/(T_h - T_c)$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples and the exercise are "
               "the book's.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the Carnot cycle with the roles of all four processes involved.",
                   "Outline the Carnot principle and its implications.",
                   "Demonstrate the equivalence of the Carnot principle and the second law of thermodynamics."],
                  slides,
                  [claim("c_steps", "The Carnot cycle is isothermal expansion at T_h, adiabatic expansion, isothermal "
                                    "compression at T_c and adiabatic compression, all reversible."),
                   claim("c_carnot", "For a Carnot cycle Q_c/Q_h = T_c/T_h and e = 1 - T_c/T_h, with temperatures in "
                                     "kelvins."),
                   claim("c_principle", "No engine operating between two reservoirs can be more efficient than a "
                                        "Carnot engine; e = 1 would need T_c = 0 K."),
                   claim("c_coeff", "Carnot refrigerator K_R = T_c/(T_h - T_c); Carnot heat pump "
                                    "K_P = T_h/(T_h - T_c).")],
                  [drawing("d_cycle", "graph", "A Carnot cycle (not to scale): isotherms at T_h and T_c, adiabats "
                           "in grey.", curves=cy["curves"], points=cy["points"], arrows=cy["arrows"],
                           texts=cy["texts"], xlabel="$V$", ylabel="$p$"),
                   drawing("d_pump", "reservoirs", "A heat pump between the outside and the house.", mode="fridge",
                           device="heat pump", hot="house $T_h$", cold="outside $T_c$")])
