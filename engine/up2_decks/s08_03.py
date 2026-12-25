"""8.3 Capacitors in Series and in Parallel (University Physics Vol. 2, 8.3). Our own words; the series, parallel and
12/2/4 uF network examples are the book's, the exercise is ours, with values in assets/up2/data/ch08.json, and
every number on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "08.03"
TITLE = "Capacitors in Series and in Parallel"


def trio() -> dict:
    """The book's examples 1-2: 1, 5, 8 uF in series and in parallel."""
    c = data(8)["trio_uF"]
    inv = sum(1 / x for x in c)
    return {"c": [sf(x, 4) for x in c], "inv": sf(inv, 4), "S": sf(1 / inv, 4), "P": sf(sum(c), 4)}


def network() -> dict:
    """The book's network: C1 in series with (C2 parallel C3), across V."""
    n = data(8)["net"]
    c1, c2, c3 = n["C_uF"]
    v = n["V"]
    c23 = c2 + c3
    ceq = 1 / (1 / c1 + 1 / c23)
    q = ceq * v
    v1, v23 = q / c1, q / c23
    return {"c1": sf(c1, 3), "c2": sf(c2, 2), "c3": sf(c3, 2), "V": sf(v, 3), "c23": sf(c23, 2), "C": sf(ceq, 2),
            "Q1": sf(q, 2), "V1": sf(v1, 2), "V23": sf(v23, 2), "Q2": sf(c2 * v23, 2), "Q3": sf(c3 * v23, 2)}


def turn() -> dict:
    """Our exercise: two capacitors in series across a battery."""
    o = data(8)["own"]
    c1, c2 = o["ser_uF"]
    v = o["ser_V"]
    ceq = 1 / (1 / c1 + 1 / c2)
    q = ceq * v
    return {"c1": sf(c1, 3), "c2": sf(c2, 3), "V": sf(v, 3), "C": sf(ceq, 3), "Q": sf(q, 3), "V1": sf(q / c1, 3),
            "V2": sf(q / c2, 3)}


def spec() -> dict:
    tr, nw, ty = trio(), network(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("circuits often join capacitors together; we replace a group by one "
              "equal capacitor.", "why combine them? (To get a value you do not have.)", "one capacitor that "
              "acts the same."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("two ways to join: in a chain (series) or side by side (parallel).", "which way adds the values "
               "directly? (Parallel.)", "series or parallel."),
              [T("Find the equivalent capacitance of series and parallel groups."),
               T("Find the charge on and voltage across each capacitor."),
               T("Reduce a network step by step.")]),

        slide("k01", "concepts", "Series", 3,
              ("in a chain, every capacitor gets the same charge; the voltages add up.", "is the total bigger or "
               "smaller than the smallest one? (Smaller.)", "same Q; add the 1/C's."),
              [T("Same charge $Q$ on each; voltages add: $V = V_1 + V_2 + \\dots$", "c_series"),
               EQ("\\frac{1}{C_S} = \\frac{1}{C_1} + \\frac{1}{C_2} + \\frac{1}{C_3} + \\dots"),
               T("$C_S$ is smaller than the smallest capacitor.", "c_series")], diagram="d_series"),
        slide("k02", "concepts", "Parallel", 3,
              ("side by side, every capacitor has the same voltage; the charges add up.", "is the total bigger "
               "than the biggest one? (Yes.)", "same V; add the C's."),
              [T("Same voltage $V$ on each; charges add: $Q = Q_1 + Q_2 + \\dots$", "c_par"),
               EQ("C_P = C_1 + C_2 + C_3 + \\dots"),
               T("$C_P$ is larger than the largest capacitor.", "c_par")], diagram="d_parallel"),
        slide("k03", "concepts", "Networks", 2,
              ("find a pair that is clearly series or clearly parallel, replace it, and repeat.", "what do you do "
               "after finding the total? (Work back for each Q and V.)", "shrink, then work back."),
              [T("Replace a clear series or parallel group by one capacitor; repeat.", "c_net"),
               T("Then work back: $Q = CV$ for each part.", "c_net")]),

        slide("e1a", "example", "Example 1: series and parallel", 1,
              ("the book's two examples together.", "guess first: series below the smallest, parallel above the "
               "largest.", "add 1/C, or add C."),
              [T(f"Capacitors of {tr['c'][0]}, {tr['c'][1]} and {tr['c'][2]} μF."),
               T("Find the equivalent capacitance in series, and in parallel.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("series answer is below the smallest capacitor, as expected.", "which is bigger, and why? "
               "(Parallel: the plate areas add.)", "flip at the end for series."),
              [EQ(f"\\frac{{1}}{{C_S}} = \\frac{{1}}{{{tr['c'][0]}}} + \\frac{{1}}{{{tr['c'][1]}}} + "
                  f"\\frac{{1}}{{{tr['c'][2]}}} = {tr['inv']}\\;\\mu\\mathrm{{F}}^{{-1}}"),
               EQ(f"C_S = {tr['S']}\\;\\mu\\mathrm{{F}}", answer=True),
               EQ(f"C_P = {tr['c'][0]} + {tr['c'][1]} + {tr['c'][2]} = {tr['P']}\\;\\mu\\mathrm{{F}}", answer=True)]),
        slide("e2a", "example", "Example 2: a network", 2,
              ("the book's example.", "which two are clearly in parallel? (C₂ and C₃.)", "parallel pair first."),
              [T(f"$C_1$ = {nw['c1']} μF is in series with $C_2$ = {nw['c2']} μF and $C_3$ = {nw['c3']} μF "
                 "in parallel."),
               T(f"A {nw['V']} V battery is connected. Find $C$, and each $Q$ and $V$.")], diagram="d_net"),
        slide("e2b", "example", "Example 2: total", 2,
              ("combine the parallel pair, then the series pair; microfarads times volts give microcoulombs.",
               "is the total below C₁? (Yes: series.)",
               "parallel, then series."),
              [EQ(f"C_{{23}} = {nw['c2']} + {nw['c3']} = {nw['c23']}\\;\\mu\\mathrm{{F}}"),
               EQ(f"\\frac{{1}}{{C}} = \\frac{{1}}{{{nw['c1']}}} + \\frac{{1}}{{{nw['c23']}}} \\;\\Rightarrow\\; "
                  f"C = {nw['C']}\\;\\mu\\mathrm{{F}}", answer=True),
               EQ(f"Q_1 = CV = ({nw['C']})({nw['V']}) = {nw['Q1']}\\;\\mu\\mathrm{{C}}")]),
        slide("e2c", "example", "Example 2: each capacitor", 3,
              ("C₁ and the pair carry the same charge; the pair shares one voltage.", "do the voltages add to "
               "the battery's? (Yes.)", "Q/C for V; CV for Q."),
              [EQ(f"V_1 = \\frac{{Q_1}}{{C_1}} = {nw['V1']}\\;\\mathrm{{V}}, \\qquad V_2 = V_3 = "
                  f"\\frac{{Q_1}}{{C_{{23}}}} = {nw['V23']}\\;\\mathrm{{V}}", answer=True),
               EQ(f"Q_2 = C_2V_2 = {nw['Q2']}\\;\\mu\\mathrm{{C}}, \\qquad Q_3 = C_3V_3 = {nw['Q3']}"
                  "\\;\\mu\\mathrm{C}", answer=True)]),

        slide("y01", "example", "Your turn: two in series", 2,
              ("our own exercise.", "which capacitor gets the bigger voltage? (The smaller one.)",
               "same Q; V = Q/C."),
              [T(f"{ty['c1']} μF and {ty['c2']} μF capacitors are in series across a {ty['V']} V battery."),
               T("Find $C$, the charge, and the voltage across each.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the smaller capacitor takes the bigger share of the voltage.", "do the voltages add up to the "
               "battery's? (Yes.)", "C, then Q, then each V."),
              [EQ(f"\\frac{{1}}{{C}} = \\frac{{1}}{{{ty['c1']}}} + \\frac{{1}}{{{ty['c2']}}} \\;\\Rightarrow\\; "
                  f"C = {ty['C']}\\;\\mu\\mathrm{{F}}", answer=True),
               EQ(f"Q = CV = {ty['Q']}\\;\\mu\\mathrm{{C}}", answer=True),
               EQ(f"V_1 = \\frac{{Q}}{{C_1}} = {ty['V1']}\\;\\mathrm{{V}}, \\qquad V_2 = \\frac{{Q}}{{C_2}} = "
                  f"{ty['V2']}\\;\\mathrm{{V}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: energy stored in a capacitor.", "series: same what? (Charge.) Parallel: same what? "
               "(Voltage.)", "series 1/C add; parallel C add."),
              [T("Series: same $Q$; $1/C_S = \\sum 1/C_i$; smaller than the smallest."),
               T("Parallel: same $V$; $C_P = \\sum C_i$; larger than the largest."),
               T("Networks: replace groups step by step, then work back.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 and 2 are the book's; the "
               "exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how to determine the equivalent capacitance of capacitors in series and in parallel "
                   "combinations.",
                   "Compute the potential difference across the plates and the charge on the plates for a capacitor "
                   "in a network and determine the net capacitance of a network of capacitors."],
                  slides,
                  [claim("c_series", "Capacitors in series carry the same charge and their voltages add, so 1/C_S is "
                                     "the sum of the 1/C_i and C_S is less than the smallest."),
                   claim("c_par", "Capacitors in parallel share the same voltage and their charges add, so C_P is "
                                  "the sum of the C_i and exceeds the largest."),
                   claim("c_net", "A network is reduced by replacing series or parallel groups step by step, then "
                                  "working back for each charge and voltage.")],
                  [drawing("d_series", "e_caps", "Three capacitors in series with a battery.", mode="series",
                           labels=["$C_1$", "$C_2$", "$C_3$"], battery="$V$"),
                   drawing("d_parallel", "e_caps", "Three capacitors in parallel with a battery.", mode="parallel",
                           labels=["$C_1$", "$C_2$", "$C_3$"], battery="$V$"),
                   drawing("d_net", "e_caps", "Example 2: C1 in series with C2 and C3 in parallel.", mode="network",
                           labels=["$C_1$", "$C_2$", "$C_3$"], battery="$V$")])
