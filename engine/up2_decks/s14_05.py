"""14.5 RL Circuits (University Physics Vol. 2, 14.5). Our own words; the examples and the exercise are the book's,
with values in assets/up2/data/ch14.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "14.05"
TITLE = "RL Circuits"


def rl() -> dict:
    p = data(14)["rl"]
    tau, i0 = p["L"] / p["R"], p["emf"] / p["R"]
    f = p["energy_frac"]
    return {"emf": sf(p["emf"], 2), "R": sf(p["R"], 2), "L": sf(p["L"], 2), "tau": sf(tau, 2), "Iinf": sf(i0, 2),
            "I2": sf(i0 * (1 - math.exp(-2)), 2), "V0": sf(p["emf"], 2), "V2": sf(p["emf"] * math.exp(-2), 2),
            "half": sf(tau * math.log(2), 2), "pct": sf(f * 100, 2), "f": sf(f, 2),
            "t1": sf(-tau / 2 * math.log(f), 2)}


def rl90() -> dict:
    p = data(14)["rl90"]
    tau = p["t"] / -math.log(1 - p["frac"])
    L = tau * p["R"]
    tau2 = L / p["R2"]
    return {"t": sf(p["t"], 2), "pct": sf(p["frac"] * 100, 2), "R": sf(p["R"], 2), "R2": sf(p["R2"], 3),
            "rest": sf(1 - p["frac"], 2), "tau": sf(tau, 2), "tau3": sf(tau, 3), "L": sf(L, 2), "tau2": sf(tau2, 3),
            "t2": sf(float(f"{-tau2 * math.log(1 - p['frac']):.12g}"), 2)}


def spec() -> dict:
    r, e = rl(), rl90()
    slides = [
        slide("s01", "intro", TITLE, 2, ("an inductor makes current rise and fall smoothly instead of jumping.",
              "does a lamp in series with a big coil light at once? (No: it brightens slowly.)",
              "inductors slow changes."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("same exponential shapes as RC circuits.", "what sets the time scale? (L over R.)", "rise and decay."),
              [T("Find how the current grows and decays in an RL circuit."),
               T("Use the time constant $L/R$.")]),

        slide("k01", "concepts", "Current growing", 3,
              ("at first the inductor blocks change, so the current starts at zero.", "what is the current after a "
               "long time? (emf over R.)", "rises to emf over R."),
              [EQ("I = \\frac{\\varepsilon}{R}\\left(1 - e^{-t/\\tau}\\right), \\qquad \\tau = \\frac{L}{R}"),
               T("Across the inductor: $|V_L| = \\varepsilon\\,e^{-t/\\tau}$, all of the emf at first, none at the "
                 "end.", "grow")], diagram="d_rl"),
        slide("k02", "concepts", "Current decaying", 2,
              ("remove the battery and the inductor keeps the current going for a while.", "how long until it is "
               "gone? (A few time constants.)", "dies away over tau."),
              [EQ("I = I_0\\,e^{-t/\\tau}"),
               T("The stored energy $\\frac{1}{2}LI^2$ falls as $e^{-2t/\\tau}$: twice as fast as the current.",
                 "decay"),
               T("After one time constant the current has fallen to about a third of its start.", "decay")]),

        slide("e1a", "example", "Example 1: switching on", 1,
              ("the book's example.", "what is tau? (L over R.)", "tau first."),
              [T(f"A {r['emf']} V battery, a {r['R']} Ω resistor and a {r['L']} H inductor are switched into series."),
               T("Find τ, the current and the inductor voltage at $t$ = 0, at $2\\tau$ and after a long time.")],
              diagram="d_rl"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("put t = 2 tau into each formula.", "where is the battery's voltage at the start? (All across the "
               "inductor.)", "grow and fade."),
              [EQ(f"\\tau = \\frac{{L}}{{R}} = \\frac{{{r['L']}}}{{{r['R']}}} = {r['tau']}\\;\\mathrm{{s}}, \\qquad "
                  f"\\frac{{\\varepsilon}}{{R}} = \\frac{{{r['emf']}}}{{{r['R']}}} = {r['Iinf']}\\;\\mathrm{{A}}"),
               EQ(f"t = 0:\\; I = 0, \\quad |V_L| = {r['V0']}\\;\\mathrm{{V}}", answer=True),
               EQ(f"t = 2\\tau:\\; I = {r['Iinf']}(1 - e^{{-2}}) = {r['I2']}\\;\\mathrm{{A}}, \\quad |V_L| = "
                  f"{r['V0']}e^{{-2}} = {r['V2']}\\;\\mathrm{{V}}", answer=True),
               EQ(f"t \\to \\infty:\\; I = {r['Iinf']}\\;\\mathrm{{A}}, \\quad |V_L| = 0", answer=True)]),
        slide("e2a", "example", "Example 2: switching off", 1,
              ("the book's example: a two-way switch takes the battery out of the loop once the current is steady.",
               "is the energy gone at one time constant? (No.)", "decay times."),
              [T(f"The same circuit, with {r['Iinf']} A flowing, has its battery replaced by a plain wire."),
               T(f"When has the current halved? When is the stored energy down to {r['pct']} % of its start?")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("take logs of the exponentials; energy falls twice as fast as current.", "why twice as fast? (U goes "
               "as I squared.)", "logs of the decay."),
              [EQ(f"e^{{-t/\\tau}} = \\tfrac{{1}}{{2}} \\;\\Rightarrow\\; t = \\tau\\ln 2 = {r['half']}\\;\\mathrm{{s}}",
                  answer=True),
               EQ(f"e^{{-2t/\\tau}} = {r['f']} \\;\\Rightarrow\\; t = -\\frac{{\\tau}}{{2}}\\ln({r['f']}) = "
                  f"{r['t1']}\\;\\mathrm{{s}}", answer=True)]),

        slide("y01", "example", "Your turn: finding L", 2,
              ("the book's exercise.", "what fraction is still missing at that time? (One tenth.)",
               "solve for tau, then L."),
              [T(f"In an RL circuit with a battery, the current reaches {e['pct']} % of its final value after "
                 f"{e['t']} s."),
               T(f"Find τ and $L$ if $R$ = {e['R']} Ω. With {e['R2']} Ω instead, when is {e['pct']} % reached?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("a bigger R makes the circuit faster.", "why? (Tau equals L over R.)", "tau from logs."),
              [EQ(f"e^{{-t/\\tau}} = {e['rest']} \\;\\Rightarrow\\; \\tau = \\frac{{{e['t']}}}{{\\ln(1/{e['rest']})}} = "
                  f"{e['tau3']} \\approx {e['tau']}\\;\\mathrm{{s}}", answer=True),
               EQ(f"L = \\tau R = ({e['tau3']})({e['R']}) = {e['L']}\\;\\mathrm{{H}}", answer=True),
               EQ(f"\\tau' = \\frac{{\\tau R}}{{{e['R2']}}} = {e['tau2']}\\;\\mathrm{{s}}, \\qquad "
                  f"t' = \\tau'\\ln(1/{e['rest']}) = {e['t2']}\\;\\mathrm{{s}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: circuits with an inductor and a capacitor.", "the time constant? (L over R.)",
               "smooth rise, smooth fall."),
              [T("Growth: $I = (\\varepsilon/R)(1 - e^{-t/\\tau})$; decay: $I = I_0 e^{-t/\\tau}$."),
               T("$\\tau = L/R$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the examples and exercise are the book's.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Analyze circuits that have an inductor and resistor in series.",
                   "Describe how current and voltage exponentially grow or decay based on the initial conditions."],
                  slides,
                  [claim("grow", "Switched onto an emf, an RL circuit's current grows as (emf/R)(1 - e^(-t/tau)), "
                                 "tau = L/R, while the inductor voltage falls as emf e^(-t/tau)."),
                   claim("decay", "Without the emf the current decays as I0 e^(-t/tau) and the stored energy as "
                                  "e^(-2t/tau).")],
                  [drawing("d_rl", "e_circuit", "A battery, switch S, resistor R and inductor L in series.",
                           mode="rl", labels=["$S$", "$R$", "$L$"], battery="ε")])
