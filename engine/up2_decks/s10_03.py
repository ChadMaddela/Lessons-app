"""10.3 Resistors in Series and Parallel (University Physics Vol. 2, 10.3). Our own words; the series and parallel
examples are the book's, the combination example and the exercise are ours, with values in
assets/up2/data/ch10.json, and every number on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "10.03"
TITLE = "Resistors in Series and Parallel"


def series() -> dict:
    """The book's example: four 20 ohm and one 10 ohm resistor in series on 9 V."""
    p = data(10)["series"]
    rs = sum(p["R"])
    i = p["V"] / rs
    return {"V": sf(p["V"], 1), "Rs": sf(rs, 2), "I": sf(i, 1), "P20": sf(i ** 2 * p["R"][0], 1),
            "P10": sf(i ** 2 * p["R"][4], 1), "Pt": sf(i * p["V"], 1)}


def parallel() -> dict:
    """The book's example: 1, 2 and 2 ohm in parallel on 3.00 V."""
    p = data(10)["parallel"]
    r = p["R"]
    rp = 1 / sum(1 / x for x in r)
    v = p["V"]
    return {"R": [sf(x, 3) for x in r], "V": sf(v, 3), "Rp": sf(rp, 3), "I": sf(v / rp, 3),
            "Ii": [sf(v / x, 3) for x in r], "Pi": [sf(v ** 2 / x, 3) for x in r], "P": sf(v ** 2 / rp, 3)}


def combo() -> dict:
    """Our combination: R1 in series with (R2 parallel R3)."""
    o = data(10)["own"]
    r1, r2, r3 = o["combo_R"]
    v = o["combo_V"]
    r23 = 1 / (1 / r2 + 1 / r3)
    i = v / (r1 + r23)
    v23 = i * r23
    return {"V": sf(v, 3), "R1": sf(r1, 3), "R2": sf(r2, 3), "R3": sf(r3, 3), "R23": sf(r23, 3),
            "Req": sf(r1 + r23, 3), "I": sf(i, 3), "V1": sf(i * r1, 3), "V23": sf(v23, 3), "I2": sf(v23 / r2, 3),
            "I3": sf(v23 / r3, 3)}


def turn() -> dict:
    """Our exercise: the same shape with other values."""
    o = data(10)["own"]
    r1, r2, r3 = o["ser_par_R"]
    v = o["ser_par_V"]
    r23 = 1 / (1 / r2 + 1 / r3)
    i = v / (r1 + r23)
    return {"V": sf(v, 3), "R1": sf(r1, 3), "R2": sf(r2, 3), "R3": sf(r3, 3), "R23": sf(r23, 3),
            "Req": sf(r1 + r23, 3), "I4": sf(i, 4), "I": sf(i, 3), "V23": sf(i * r23, 3)}


def spec() -> dict:
    se, pa, cb, ty = series(), parallel(), combo(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("circuits join resistors in a chain or side by side; we replace a group "
              "by one.", "how are the lights in your house joined? (Side by side.)", "one equal resistor."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the rules are the reverse of the capacitor rules.", "which way adds the values directly? "
               "(Series.)", "series or parallel."),
              [T("Define the equivalent resistance."),
               T("Find the equivalent resistance of series and parallel groups."),
               T("Find each current and voltage in a simple network.")]),

        slide("k01", "concepts", "Series", 3,
              ("one path: the same current through each; the voltages add.", "add a resistor in series: more or "
               "less current? (Less.)", "same I; add the R's."),
              [T("Same current $I$ through each; voltages add.", "series"),
               EQ("R_S = R_1 + R_2 + R_3 + \\dots"),
               T("$R_S$ is larger than the largest resistor.", "series")], diagram="d_series"),
        slide("k02", "concepts", "Parallel", 3,
              ("several paths: the same voltage on each; the currents add.", "add a branch: more or less total "
               "current? (More.)", "same V; add the 1/R's."),
              [T("Same voltage $V$ on each; currents add (junction rule).", "par"),
               EQ("\\frac{1}{R_P} = \\frac{1}{R_1} + \\frac{1}{R_2} + \\frac{1}{R_3} + \\dots"),
               T("$R_P$ is smaller than the smallest resistor.", "par")], diagram="d_par"),

        slide("e1a", "example", "Example 1: series", 1,
              ("the book's example.", "guess: what is the total? (Just add.)", "add, then V over R."),
              [T(f"Four 20 Ω resistors and one 10 Ω resistor in series on a {se['V']} V battery."),
               T("Find $R_S$, the current, and the power in each resistor.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("one current through all; power is I squared R.", "do the powers add to I times V? (Yes.)",
               "add, then I squared R."),
              [EQ(f"R_S = {se['Rs']}\\;\\Omega, \\qquad I = \\frac{{V}}{{R_S}} = {se['I']}\\;\\mathrm{{A}}",
                  answer=True),
               EQ(f"P_{{20}} = I^2R = {se['P20']}\\;\\mathrm{{W}}\\ \\text{{each}}, \\qquad P_{{10}} = {se['P10']}"
                  "\\;\\mathrm{W}", answer=True),
               EQ(f"P_{{\\mathrm{{total}}}} = IV = {se['Pt']}\\;\\mathrm{{W}}")]),
        slide("e2a", "example", "Example 2: parallel", 1,
              ("the book's example.", "which branch takes the most current? (The smallest R.)",
               "same V on each."),
              [T(f"{pa['R'][0]} Ω, {pa['R'][1]} Ω and {pa['R'][2]} Ω in parallel on {pa['V']} V."),
               T("Find $R_P$, the total current, each current and each power.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("flip at the end; each branch sees the full voltage.", "do the branch currents add to the total? "
               "(Yes.)", "V over each R."),
              [EQ(f"\\frac{{1}}{{R_P}} = \\frac{{1}}{{{pa['R'][0]}}} + \\frac{{1}}{{{pa['R'][1]}}} + "
                  f"\\frac{{1}}{{{pa['R'][2]}}} \\;\\Rightarrow\\; R_P = {pa['Rp']}\\;\\Omega, \\quad I = {pa['I']}"
                  "\\;\\mathrm{A}", answer=True),
               EQ(f"I_i = {pa['Ii'][0]},\\ {pa['Ii'][1]},\\ {pa['Ii'][2]}\\;\\mathrm{{A}}; \\quad P_i = "
                  f"{pa['Pi'][0]},\\ {pa['Pi'][1]},\\ {pa['Pi'][2]}\\;\\mathrm{{W}}", answer=True),
               EQ(f"P = IV = {pa['P']}\\;\\mathrm{{W}}")]),
        slide("e3a", "example", "Example 3: a combination", 1,
              ("our own example: a series resistor feeding a parallel pair.", "which pair is clearly parallel? "
               "(R₂ and R₃.)", "pair first."),
              [T(f"$R_1$ = {cb['R1']} Ω in series with $R_2$ = {cb['R2']} Ω and $R_3$ = {cb['R3']} Ω in parallel, "
                 f"on {cb['V']} V."),
               T("Find $R_{\\mathrm{eq}}$, the current, and the current in $R_2$ and $R_3$.")], diagram="d_combo"),
        slide("e3b", "example", "Example 3: solution", 3,
              ("shrink the pair, add R₁, then work back.", "do I₂ and I₃ add to I? (Yes.)",
               "shrink, then work back."),
              [EQ(f"R_{{23}} = \\left(\\frac{{1}}{{{cb['R2']}}} + \\frac{{1}}{{{cb['R3']}}}\\right)^{{-1}} = "
                  f"{cb['R23']}\\;\\Omega, \\quad R_{{\\mathrm{{eq}}}} = {cb['Req']}\\;\\Omega"),
               EQ(f"I = \\frac{{{cb['V']}}}{{{cb['Req']}}} = {cb['I']}\\;\\mathrm{{A}}, \\quad V_1 = {cb['V1']}"
                  f"\\;\\mathrm{{V}}, \\quad V_{{23}} = {cb['V23']}\\;\\mathrm{{V}}", answer=True),
               EQ(f"I_2 = \\frac{{V_{{23}}}}{{R_2}} = {cb['I2']}\\;\\mathrm{{A}}, \\quad I_3 = {cb['I3']}"
                  "\\;\\mathrm{A}", answer=True)]),

        slide("y01", "example", "Your turn: a combination", 2,
              ("our own exercise, same shape.", "what do you combine first? (The parallel pair.)", "same steps."),
              [T(f"$R_1$ = {ty['R1']} Ω in series with {ty['R2']} Ω and {ty['R3']} Ω in parallel, on {ty['V']} V."),
               T("Find $R_{\\mathrm{eq}}$, the current, and the voltage across the pair.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the pair is smaller than either resistor.", "check: do the voltages add to the battery's? (Yes.)",
               "pair, total, current."),
              [EQ(f"R_{{23}} = {ty['R23']}\\;\\Omega, \\quad R_{{\\mathrm{{eq}}}} = {ty['Req']}\\;\\Omega",
                  answer=True),
               EQ(f"I = \\frac{{{ty['V']}}}{{{ty['Req']}}} = {ty['I4']} \\approx {ty['I']}\\;\\mathrm{{A}}, \\quad V_{{23}} = ({ty['I4']})({ty['R23']}) = {ty['V23']}\\;\\mathrm{{V}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: Kirchhoff's rules for circuits that do not reduce.", "series: same what? (Current.) "
               "Parallel: same what? (Voltage.)", "series add R; parallel add 1/R."),
              [T("Series: same $I$; $R_S = \\sum R_i$."),
               T("Parallel: same $V$; $1/R_P = \\sum 1/R_i$."),
               T("Networks: reduce step by step, then work back.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 and 2 are the book's; example 3 "
               "and the exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define the term equivalent resistance.",
                   "Calculate the equivalent resistance of resistors connected in series.",
                   "Calculate the equivalent resistance of resistors connected in parallel."],
                  slides,
                  [claim("series", "Resistors in series carry the same current; R_S is the sum of the R_i and is "
                                   "larger than the largest."),
                   claim("par", "Resistors in parallel share the same voltage and their currents add; 1/R_P is the "
                                "sum of the 1/R_i and R_P is smaller than the smallest.")],
                  [drawing("d_series", "e_circuit", "Resistors in series with a battery.", mode="chain",
                           labels=["$R_1$", "$R_2$", "$R_3$"], battery="$V$", current="$I$"),
                   drawing("d_par", "e_circuit", "Resistors in parallel with a battery.", mode="bank",
                           labels=["$R_1$", "$R_2$", "$R_3$"], battery="$V$"),
                   drawing("d_combo", "e_circuit", "R1 in series with R2 and R3 in parallel.", mode="combo",
                           labels=["$R_1$", "$R_2$", "$R_3$"], battery="$V$")])
