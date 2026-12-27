"""10.4 Kirchhoff's Rules (University Physics Vol. 2, 10.4). Our own words; the single-loop example is the book's
(example 2), the two-loop circuit and the exercise are ours, with values in assets/up2/data/ch10.json, and every
number on a slide is computed below (the two-loop equations are solved in code)."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "10.04"
TITLE = "Kirchhoff's Rules"


def single() -> dict:
    """The book's single loop: 24 V and 12 V sources opposing, with 10, 30 and 20 ohm in series."""
    p = data(10)["loop"]
    r1, r2, r3 = p["R"]
    i = (p["emf2"] - p["emf1"]) / (r1 + r2 + r3)
    return {"V2": sf(p["emf2"], 2), "V1": sf(p["emf1"], 2), "R1": sf(r1, 2), "R2": sf(r2, 2), "R3": sf(r3, 2),
            "I": sf(i, 2), "P1": sf(i ** 2 * r1, 2), "P2": sf(i ** 2 * r2, 2), "P3": sf(i ** 2 * r3, 2),
            "PV1": sf(i * p["emf1"], 2), "PV2": sf(i * p["emf2"], 2)}


def two() -> dict:
    """Our two-loop circuit: e1 with R1 on the left, R3 in the middle, e2 with R2 on the right.
    Junction: I1 + I2 = I3. Left loop: e1 - I1 R1 - I3 R3 = 0. Right loop: e2 - I2 R2 - I3 R3 = 0."""
    o = data(10)["own"]
    e1, e2 = o["two_emf"]
    r1, r2, r3 = o["two_R"]
    a, b, c_, d_ = r1 + r3, r3, r3, r2 + r3
    det = a * d_ - b * c_
    i1 = (e1 * d_ - b * e2) / det
    i2 = (a * e2 - c_ * e1) / det
    return {"e1": sf(e1, 3), "e2": sf(e2, 3), "R1": sf(r1, 3), "R2": sf(r2, 3), "R3": sf(r3, 3),
            "a": sf(a, 3), "b": sf(b, 3), "d": sf(d_, 3), "det": sf(det, 3),
            "I1": sf(i1, 4), "I2": sf(i2, 4).replace("-", "−"), "I2a": sf(abs(i2), 4), "I3": sf(i1 + i2, 4)}


def turn() -> dict:
    """Our exercise: one loop with two opposing batteries."""
    o = data(10)["own"]
    ea, eb = o["loop_emf"]
    ra, rb = o["loop_R"]
    i = (ea - eb) / (ra + rb)
    return {"ea": sf(ea, 2), "eb": sf(eb, 2), "Ra": sf(ra, 2), "Rb": sf(rb, 2), "I": sf(i, 2), "Vb": sf(i * rb, 2)}


def spec() -> dict:
    sg, tw, ty = single(), two(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("some circuits cannot be reduced to series and parallel; two rules solve "
              "them all.", "what is conserved in a circuit? (Charge and energy.)", "two rules for any circuit."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("junction rule from charge, loop rule from energy.", "where do currents split? (At junctions.)",
               "junctions and loops."),
              [T("State the junction rule and the loop rule."),
               T("Write loop equations with the right signs."),
               T("Solve a circuit with two loops.")]),

        slide("k01", "concepts", "Junction rule", 2,
              ("charge does not pile up, so what flows in must flow out.", "two amperes in, one out on one wire: "
               "the other? (One out.)", "in equals out."),
              [T("A junction is where three or more wires meet.", "junction"),
               EQ("\\sum I_{\\mathrm{in}} = \\sum I_{\\mathrm{out}}")]),
        slide("k02", "concepts", "Loop rule", 2,
              ("go round any closed loop and you return to the same potential.", "what do the rises and drops add "
               "to? (Zero.)", "round a loop, sum is zero."),
              [T("Around any closed loop the changes in potential add to zero:", "loop"),
               EQ("\\sum V = 0")]),
        slide("k03", "concepts", "Signs", 3,
              ("choose a direction for each current, walk round the loop, and use these signs.", "a current comes "
               "out negative: what does it mean? (It flows the other way.)", "with I: minus IR."),
              [T("Across a resistor in the direction of $I$: $-IR$; against $I$: $+IR$.", "signs"),
               T("Through a source from − to +: $+\\varepsilon$; from + to −: $-\\varepsilon$.", "signs"),
               T("A negative answer means the current flows the other way.", "signs")]),

        slide("e1a", "example", "Example 1: one loop", 1,
              ("the book's example: two batteries facing each other.", "which battery wins? (The larger one.)",
               "one loop, one current."),
              [T(f"A {sg['V2']} V and a {sg['V1']} V battery oppose each other in one loop with {sg['R1']} Ω, "
                 f"{sg['R2']} Ω and {sg['R3']} Ω."),
               T("Find the current and the power in each part.")], diagram="d_one"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("walk round with the current; the smaller battery is being charged.", "do power in and power out "
               "match? (Yes.)", "net emf over total R."),
              [EQ(f"\\varepsilon_2 - IR_1 - \\varepsilon_1 - IR_2 - IR_3 = 0 \\;\\Rightarrow\\; I = \\frac{{{sg['V2']} - {sg['V1']}}}"
                  f"{{{sg['R1']} + {sg['R2']} + {sg['R3']}}} = {sg['I']}\\;\\mathrm{{A}}", answer=True),
               EQ(f"P_R = {sg['P1']},\\ {sg['P2']},\\ {sg['P3']}\\;\\mathrm{{W}}; \\quad P_{{\\varepsilon_1}} = {sg['PV1']}"
                  f"\\;\\mathrm{{W}}\\ (\\text{{absorbed}})", answer=True),
               EQ(f"P_{{\\varepsilon_2}} = I\\varepsilon_2 = {sg['PV2']}\\;\\mathrm{{W}}\\ (\\text{{supplied}})")]),
        slide("e2a", "example", "Example 2: two loops", 2,
              ("our own circuit: two batteries share the middle resistor.", "how many unknown currents? (Three.)",
               "three unknowns, three equations."),
              [T(f"$\\varepsilon_1$ = {tw['e1']} V, $\\varepsilon_2$ = {tw['e2']} V; $R_1$ = {tw['R1']} Ω, "
                 f"$R_2$ = {tw['R2']} Ω, $R_3$ = {tw['R3']} Ω."),
               T("Find $I_1$, $I_2$ and $I_3$ (directions as drawn).")], diagram="d_two"),
        slide("e2b", "example", "Example 2: equations", 3,
              ("one junction equation and one equation for each small loop.", "why only two loop equations? (A "
               "third adds nothing new.)", "junction plus two loops."),
              [T("Junction:"),
               EQ("I_1 + I_2 = I_3"),
               T("Left loop, walking clockwise with $I_1$:"),
               EQ("\\varepsilon_1 - I_1R_1 - I_3R_3 = 0"),
               T("Right loop, walking counter-clockwise with $I_2$:"),
               EQ("\\varepsilon_2 - I_2R_2 - I_3R_3 = 0")]),
        slide("e2c", "example", "Example 2: solving", 3,
              ("put the junction equation into both loop equations, leaving two unknowns.", "what do we substitute "
               "for I₃? (I₁ plus I₂.)", "substitute, then solve two equations."),
              [T("Put $I_3 = I_1 + I_2$ into both loop equations:"),
               EQ(f"{tw['a']}I_1 + {tw['b']}I_2 = {tw['e1']}, \\qquad {tw['b']}I_1 + {tw['d']}I_2 = {tw['e2']}"),
               T("Solve the pair (elimination or Cramer's rule):"),
               EQ(f"D = ({tw['a']})({tw['d']}) - ({tw['b']})({tw['b']}) = {tw['det']}")]),
        slide("e2d", "example", "Example 2: solution", 2,
              ("solve the three equations together.", "what does the minus sign on I₂ tell you? (It flows "
               "down through ε₂, charging it.)", "minus means reversed."),
              [EQ(f"I_1 = {tw['I1']}\\;\\mathrm{{A}}, \\quad I_2 = {tw['I2']}\\;\\mathrm{{A}}, \\quad I_3 = {tw['I3']}"
                  "\\;\\mathrm{A}", answer=True),
               T(f"$I_2$ is negative: {tw['I2a']} A flows the other way through $\\varepsilon_2$.", "signs")]),

        slide("y01", "example", "Your turn: one loop", 2,
              ("our own exercise.", "which way does the current go? (Pushed by the bigger battery.)",
               "loop rule."),
              [T(f"A {ty['ea']} V and a {ty['eb']} V battery oppose each other with {ty['Ra']} Ω and {ty['Rb']} Ω "
                 "in one loop."),
               T(f"Find the current and the voltage across the {ty['Rb']} Ω resistor.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("net emf over total resistance.", "check: does the loop sum come to zero? (Yes.)",
               "difference over sum."),
              [EQ(f"I = \\frac{{{ty['ea']} - {ty['eb']}}}{{{ty['Ra']} + {ty['Rb']}}} = {ty['I']}\\;\\mathrm{{A}}",
                  answer=True),
               EQ(f"V = IR = {ty['Vb']}\\;\\mathrm{{V}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: how meters measure current and voltage.", "which rule comes from charge? (Junction.) From "
               "energy? (Loop.)", "in equals out; loop sums to zero."),
              [T("Junction: $\\sum I_{\\mathrm{in}} = \\sum I_{\\mathrm{out}}$."),
               T("Loop: $\\sum V = 0$; with $I$ across $R$: $-IR$."),
               T("A negative current flows the other way.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 is the book's; example 2 and the "
               "exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["State Kirchhoff's junction rule.", "State Kirchhoff's loop rule.",
                   "Analyze complex circuits using Kirchhoff's rules."],
                  slides,
                  [claim("junction", "At a junction of three or more wires the currents in equal the currents out "
                                     "(conservation of charge)."),
                   claim("loop", "Around any closed loop the changes in potential sum to zero (conservation of "
                                 "energy)."),
                   claim("signs", "Crossing a resistor along the chosen current gives -IR, against it +IR; crossing a "
                                  "source from - to + gives +emf; a negative result means the current flows the other "
                                  "way.")],
                  [drawing("d_one", "e_circuit", "One loop: two opposing batteries and three resistors; I clockwise.",
                           mode="oneloop", labels=["$\\varepsilon_2$", "$R_1$", "$\\varepsilon_1$", "$R_2$", "$R_3$",
                                                   "$I$"]),
                   drawing("d_two", "e_circuit", "Two batteries sharing a middle resistor R3; currents as drawn.",
                           mode="twoloop", labels=["$\\varepsilon_1$", "$R_1$", "$R_3$", "$R_2$", "$\\varepsilon_2$",
                                                   "$I_1$", "$I_3$", "$I_2$"])])
