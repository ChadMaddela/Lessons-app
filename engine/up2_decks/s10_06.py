"""10.6 RC Circuits (University Physics Vol. 2, 10.6). Our own words; the windshield-wiper and flashing-lamp examples
are the book's, the RC example and the exercise are ours, with values in assets/up2/data/ch10.json, and every number
on a slide is computed below. The book prints f = 0.55 Hz for the lamp; 1/(8.13 s) is 0.123 Hz. The graph is drawn
from q/Q = 1 - e^(-t/tau)."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "10.06"
TITLE = "RC Circuits"


def curve() -> dict:
    """Charging curve q/Q against t/tau, with the value at one time constant."""
    xs = [0.1 * i for i in range(51)]
    ys = [1 - math.exp(-x) for x in xs]
    at1 = 1 - math.exp(-1)
    return {"curve": [["", xs, ys, "red"]], "xt": [[1.0, "$\\tau$"]], "yt": [[at1, sf(at1, 3)], [1.0, "1"]],
            "dashed": [[1.0, 0.0, 1.0, at1], [0.0, at1, 1.0, at1]], "at1": sf(at1, 3), "rest": sf(1 - at1, 3)}


def own() -> dict:
    """Our example: charging a 500 uF capacitor through 2.00 kOhm from 9.00 V."""
    o = data(10)["own"]
    r, c, e = o["rc_R_k"] * 1e3, o["rc_C_uF"] * 1e-6, o["rc_emf"]
    tau, q, i0 = r * c, c * e, e / r
    return {"R": sf(o["rc_R_k"], 3), "C": sf(o["rc_C_uF"], 3), "e": sf(e, 3), "tau": sf(tau, 3),
            "Q": sf(q * 1e3, 3), "q1": sf(q * (1 - math.exp(-1)) * 1e3, 3), "I0": sf(i0 * 1e3, 3),
            "I1": sf(i0 * math.exp(-1) * 1e3, 3), "q2": sf(q * math.exp(-2) * 1e3, 3), "f2": sf(math.exp(-2), 4)}


def wiper() -> dict:
    """The book's wiper timer: the resistance for a 10.00 s period, and the longest period."""
    p = data(10)["wiper"]
    c = p["C_mF"] * 1e-3
    lnf = math.log(1 - p["Vout"] / p["V"])
    tmax = -p["Rmax"] * c * lnf
    return {"V": sf(p["V"], 4), "Vo": sf(p["Vout"], 4), "C": sf(p["C_mF"], 4), "t": sf(p["t"], 4),
            "R": sf(-p["t"] / (c * lnf), 4), "Rmax": sf(p["Rmax"] / 1e3, 4), "tmax": sf(tmax, 4),
            "min": sf(tmax / 60, 3)}


def flash() -> dict:
    """The book's flashing lamp: charges through R + r until 80 V, then discharges at once."""
    p = data(10)["flash"]
    tau = (p["R"] + p["r"]) * p["C_mF"] * 1e-3
    t = -tau * math.log(1 - p["V"] / p["emf"])
    return {"e": sf(p["emf"], 3), "r": sf(p["r"], 3), "R": sf(p["R"], 3), "C": sf(p["C_mF"], 3), "V": sf(p["V"], 3),
            "Rr": sf(p["R"] + p["r"], 3),
            "tau": sf(tau, 3), "T": sf(t, 3), "f": sf(1 / t, 3)}


def spec() -> dict:
    cv, ow, wp, fl = curve(), own(), wiper(), flash()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a capacitor charged through a resistor fills up gradually, not at once.",
              "what makes a wiper pause between sweeps? (An RC timer.)", "slow fill, slow empty."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one number, the time constant, sets how fast.", "bigger R or C: faster or slower? (Slower.)",
               "tau = RC."),
              [T("Describe how a capacitor charges through a resistor."),
               T("Describe how it discharges."),
               T("Use the time constant $\\tau = RC$ in simple timers.")]),

        slide("k01", "concepts", "Charging", 3,
              ("at first current flows easily; as charge builds, the capacitor pushes back and the current dies "
               "away.", "after one time constant, how full? (About two thirds.)", "fills to Q, slowly."),
              [T("Close switch S: the battery charges $C$ through $R$.", "charge"),
               T("$Q = C\\varepsilon$ is the final charge; $\\tau = RC$ is the time constant.", "charge"),
               EQ("q = Q\\left(1 - e^{-t/\\tau}\\right)"),
               EQ("I = I_0e^{-t/\\tau}, \\qquad I_0 = \\frac{\\varepsilon}{R}")],
              diagram="d_rcc"),
        slide("k02", "concepts", "The charging curve", 2,
              ("the curve rises fast at first, then levels off at Q.", "does it ever quite reach Q? (Only after a "
               "long time.)", "fast, then slower."),
              [T(f"At $t = \\tau$: $q$ = {cv['at1']} $Q$.", "charge"),
               T(f"At $t = \\tau$: $I$ = {cv['rest']} $I_0$.", "charge"),
               T("After about five τ the capacitor is nearly full.", "charge")], diagram="d_rc"),
        slide("k03", "concepts", "Discharging", 2,
              ("remove the battery and join the plates through R: the charge drains away the same slow way.",
               "how much is left after one time constant? (About a third.)", "empties slowly."),
              [T("Discharging through $R$ from charge $Q$:", "discharge"),
               EQ("q = Qe^{-t/\\tau}, \\qquad V_C = \\frac{q}{C}"),
               T("The current flows the opposite way to charging.", "discharge")], diagram="d_rcd"),

        slide("e1a", "example", "Example 1: charging", 1,
              ("our own example.", "guess tau before calculating.", "tau first."),
              [T(f"$R$ = {ow['R']} kΩ, $C$ = {ow['C']} μF, ε = {ow['e']} V; the capacitor starts empty."),
               T("Find τ, $Q$, the charge after one τ, and the current at the start and after one τ.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("kilo-ohms times microfarads; then use the fractions at one tau.", "why does the current fall? (The "
               "capacitor pushes back.)", "tau, Q, then fractions."),
              [EQ(f"\\tau = RC = ({ow['R']}\\times 10^{{3}})({ow['C']}\\times 10^{{-6}}) = {ow['tau']}\\;\\mathrm{{s}}",
                  answer=True),
               EQ(f"Q = C\\varepsilon = {ow['Q']}\\;\\mathrm{{mC}}, \\quad q(\\tau) = {ow['q1']}\\;\\mathrm{{mC}}",
                  answer=True),
               EQ(f"I_0 = \\frac{{\\varepsilon}}{{R}} = {ow['I0']}\\;\\mathrm{{mA}}, \\quad I(\\tau) = {ow['I1']}"
                  "\\;\\mathrm{mA}", answer=True)]),
        slide("e2a", "example", "Example 2: wiper timer", 1,
              ("the book's example: the wiper moves when the capacitor reaches a set voltage.", "bigger R: longer "
               "or shorter pause? (Longer.)", "solve the charging formula for R."),
              [T(f"A {wp['C']} mF capacitor charges through $R$ from a {wp['V']} V source; the wiper moves when it reaches {wp['Vo']} V."),
               T(f"Find $R$ for a {wp['t']} s pause, and the longest pause with $R$ = {wp['Rmax']} kΩ.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("take the log of the charging formula and rearrange.", "how many minutes is the longest pause? "
               "(About three.)", "R from the log."),
              [EQ("V = \\varepsilon\\left(1 - e^{-t/RC}\\right) \\;\\Rightarrow\\; R = \\frac{-t}{C\\ln(1 - V/\\varepsilon)}"),
               EQ(f"R = \\frac{{-{wp['t']}}}{{({wp['C']}\\times 10^{{-3}})\\ln(1 - {wp['Vo']}/{wp['V']})}} = {wp['R']}\\;\\Omega", answer=True),
               EQ(f"t_{{\\mathrm{{max}}}} = -R_{{\\mathrm{{max}}}}C\\ln(1 - V/\\varepsilon) = {wp['tmax']}\\;\\mathrm{{s}} \\approx {wp['min']}"
                  "\\;\\mathrm{min}", answer=True)]),
        slide("e3a", "example", "Example 3: flashing lamp", 1,
              ("the book's example: a neon lamp fires when the capacitor reaches a set voltage, then drains it.",
               "what sets the time between flashes? (The RC charging time.)", "time to reach the firing voltage."),
              [T(f"Emf {fl['e']} V with internal resistance {fl['r']} Ω charges {fl['C']} mF through {fl['R']} Ω."),
               T(f"The lamp flashes at {fl['V']} V and empties the capacitor at once. Find the period.")]),
        slide("e3b", "example", "Example 3: solution", 2,
              ("the internal resistance adds to R.", "how many flashes per second? (Fewer than one.)",
               "tau, then the log."),
              [EQ(f"\\tau = (R + r)C = ({fl['Rr']})({fl['C']}\\times 10^{{-3}}) = {fl['tau']}\\;\\mathrm{{s}}"),
               EQ(f"T = -\\tau\\ln\\left(1 - \\frac{{{fl['V']}}}{{{fl['e']}}}\\right) = {fl['T']}\\;\\mathrm{{s}}, "
                  f"\\quad f = \\frac{{1}}{{T}} = {fl['f']}\\;\\mathrm{{Hz}}", answer=True)]),

        slide("y01", "example", "Your turn: discharging", 2,
              ("our own exercise, using Example 1's capacitor.", "what fraction is left after two tau? (Use the "
               "formula.)", "Q times e to the minus two."),
              [T(f"The full capacitor from Example 1 ($Q$ = {ow['Q']} mC) now discharges through the same $R$."),
               T("How much charge is left after 2τ?")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("each tau multiplies by the same fraction.", "after many tau? (Nearly empty.)", "e to the minus "
               "two."),
              [EQ(f"q = Qe^{{-2}} = ({ow['Q']})({ow['f2']}) = {ow['q2']}\\;\\mathrm{{mC}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: wiring in the home and electrical safety.", "what is tau? (R times C.)",
               "tau = RC sets the pace."),
              [T("$\\tau = RC$; charging $q = Q(1 - e^{-t/\\tau})$."),
               T("Discharging $q = Qe^{-t/\\tau}$; the current dies away the same way."),
               T("Uses: timers, wipers, flashing lamps.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 2 and 3 are the book's; example 1 "
               "and the exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the charging process of a capacitor.", "Describe the discharging process of a capacitor.",
                   "List some applications of RC circuits."],
                  slides,
                  [claim("charge", "A capacitor charged through R from emf gains q = Q(1 - e^(-t/RC)) with Q = C emf; "
                                   "the current is (emf/R) e^(-t/RC)."),
                   claim("discharge", "A capacitor discharging through R keeps q = Q e^(-t/RC); the current flows "
                                      "opposite to the charging current.")],
                  [drawing("d_rcc", "e_circuit", "Charging: a battery, switch S, resistor R and capacitor C.",
                           mode="rc", labels=["S", "$R$", "$C$"], battery="ε"),
                   drawing("d_rcd", "e_circuit", "Discharging: a charged capacitor C, switch S and resistor R.",
                           mode="rcdis", labels=["S", "$R$", "$C$"]),
                   drawing("d_rc", "graph", "Charge against time while charging, in units of Q and tau.",
                           curves=cv["curve"], xlabel="$t$", ylabel="$q/Q$", xticks=cv["xt"], yticks=cv["yt"],
                           dashed=cv["dashed"])])
