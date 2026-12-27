"""15.6 Resonance in an AC Circuit (University Physics Vol. 2, 15.6). Our own words; the two examples and the exercise
are the book's, with values in assets/up2/data/ch15.json, and every number on
a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "15.06"
TITLE = "Resonance in an AC Circuit"


def curve() -> dict:
    """Average power against omega for a circuit of quality factor 3, in units of omega0 and of the peak power."""
    q = 3.0
    xs = [0.2 + 0.02 * i for i in range(91)]
    ys = [1 / (1 + q ** 2 * (x - 1 / x) ** 2) for x in xs]
    lo = (-1 / q + math.sqrt(1 / q ** 2 + 4)) / 2
    hi = lo + 1 / q
    return {"curve": [["", xs, ys, "red"]], "xt": [[1.0, "$\\omega_0$"]], "yt": [[1.0, "max"], [0.5, "max/2"]],
            "dashed": [[1.0, 0.0, 1.0, 1.0], [lo, 0.5, hi, 0.5]], "lo": lo, "hi": hi}


def first() -> dict:
    p = data(15)["rlc"]
    w0 = 1 / math.sqrt(p["L"] * p["C"])
    return {"R": sf(p["R"], 3), "Ls": sci(p["L"], 3), "Cs": sci(p["C"], 3), "V0": sf(p["V0"], 3),
            "f0": sf(w0 / (2 * math.pi), 3), "I0": sci(p["V0"] / p["R"], 3)}


def second() -> dict:
    p = data(15)["res2"]
    w0 = 1 / math.sqrt(p["L"] * p["C"])
    q = w0 * p["L"] / p["R"]
    return {"R": sf(p["R"], 3), "Ls": sci(p["L"], 3), "Cs": sci(p["C"], 3), "V0": sf(p["V0"], 3), "w0": sci(w0, 3),
            "P": sf(p["V0"] ** 2 / (2 * p["R"]), 3), "Q": sf(q, 3), "dw": sf(w0 / q, 3), "Lb": sci(p["L"], 3)}


def ex() -> dict:
    p = data(15)["res_ex"]
    w0 = 1 / math.sqrt(p["L"] * p["C"])
    return {"Ls": sci(p["L"], 2), "Cs": sci(p["C"], 2), "R": p["R"], "V0": p["V0"], "w0": sci(w0, 2),
            "f0": sf(w0 / (2 * math.pi), 2), "I0": sf(p["V0"] / p["R"], 2)}


def spec() -> dict:
    cv, a, b, e = curve(), first(), second(), ex()
    slides = [
        slide("s01", "intro", "Resonance in\nan AC Circuit", 2, ("at one frequency the capacitor and inductor cancel "
              "and the current is largest: that is how a radio tunes.", "how does a radio pick one station? (Its "
              "circuit resonates at that frequency.)", "one frequency wins."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the resonant frequency depends only on L and C.", "does R change the resonant frequency? (No.)",
               "peak frequency and sharpness."),
              [T("Find the resonant angular frequency of a series RLC circuit."),
               T("Describe the width of the resonance peak with the bandwidth and the quality factor.")]),

        slide("k01", "concepts", "Resonance", 3,
              ("when X_L equals X_C they cancel, Z drops to R and the current peaks.", "what is the phase angle at "
               "resonance? (Zero.)", "X_L equals X_C."),
              [EQ("\\omega_0 = \\frac{1}{\\sqrt{LC}}, \\qquad f_0 = \\frac{\\omega_0}{2\\pi}"),
               T("At $\\omega_0$: $X_L = X_C$, $Z = R$, $\\phi = 0$ and $I_0 = V_0/R$ (largest).", "res"),
               T("The average power then peaks at $V_{\\mathrm{rms}}^2/R$.", "res")], diagram="d_res"),
        slide("k02", "concepts", "Sharpness", 2,
              ("the bandwidth is the width of the peak where the power is half its top value.", "small R: sharp or "
               "broad peak? (Sharp.)", "small R, sharp peak."),
              [EQ("Q = \\frac{\\omega_0 L}{R}, \\qquad \\Delta\\omega = \\frac{\\omega_0}{Q}"),
               T("$Q$: quality factor; $\\Delta\\omega$: bandwidth (width of the peak at half power).", "sharp")],
              diagram="d_bw"),

        slide("e1a", "example", "Example 1: the circuit of 15.4", 1,
              ("the book's example, using the circuit of section 15.4.", "what sets f0? (L and C only.)",
               "f0, then current."),
              [T(f"$R$ = {a['R']} Ω, $L$ = ${a['Ls']}$ H and $C$ = ${a['Cs']}$ F, with a {a['V0']} V amplitude source."),
               T("Find the resonant frequency and the current amplitude at resonance.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("at resonance only R limits the current.", "is this current bigger than in section 15.4? (Yes.)",
               "one over root L C, then V over R."),
              [EQ(f"f_0 = \\frac{{1}}{{2\\pi\\sqrt{{LC}}}} = \\frac{{1}}{{2\\pi\\sqrt{{({a['Ls']})({a['Cs']})}}}} = "
                  f"{a['f0']}\\;\\mathrm{{Hz}}", answer=True),
               EQ(f"I_0 = \\frac{{V_0}}{{R}} = \\frac{{{a['V0']}}}{{{a['R']}}} = {a['I0']}\\;\\mathrm{{A}}", answer=True)]),
        slide("e2a", "example", "Example 2: a sharp resonance", 1,
              ("the book's example: a very small resistance.", "expect a sharp or broad peak? (Sharp.)",
               "omega0, power, Q."),
              [T(f"$R$ = {b['R']} Ω, $L$ = ${b['Ls']}$ H and $C$ = ${b['Cs']}$ F, with a {b['V0']} V amplitude source."),
               T("Find ω₀, the average power at resonance, $Q$ and the bandwidth.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the peak is very narrow compared with its frequency.", "why so sharp? (R is tiny.)",
               "high Q, narrow peak."),
              [EQ(f"\\omega_0 = \\frac{{1}}{{\\sqrt{{({b['Ls']})({b['Cs']})}}}} = {b['w0']}\\;\\mathrm{{rad/s}}",
                  answer=True),
               EQ(f"P_{{\\mathrm{{ave}}}} = \\frac{{V_{{\\mathrm{{rms}}}}^2}}{{R}} = \\frac{{V_0^2}}{{2R}} = \\frac{{({b['V0']})^2}}{{2({b['R']})}}"
                  f" = {b['P']}\\;\\mathrm{{W}}", answer=True),
               EQ(f"Q = \\frac{{\\omega_0 L}}{{R}} = \\frac{{({b['w0']})({b['Lb']})}}{{{b['R']}}} = {b['Q']}", answer=True),
               EQ(f"\\Delta\\omega = \\frac{{\\omega_0}}{{Q}} = {b['dw']}\\;\\mathrm{{rad/s}}", answer=True)]),

        slide("y01", "example", "Your turn: tuning a circuit", 2,
              ("the book's exercise.", "what is Z at resonance? (R.)", "f0, Z, then current."),
              [T(f"$L$ = ${e['Ls']}$ H, $C$ = ${e['Cs']}$ F and $R$ = {e['R']} Ω, with a {e['V0']} V amplitude source."),
               T("Find the resonant frequency, the impedance at resonance and the current $i(t)$ there.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("at resonance the circuit acts like R alone.", "and the phase angle? (Zero.)", "R alone at resonance."),
              [EQ(f"\\omega_0 = \\frac{{1}}{{\\sqrt{{LC}}}} = {e['w0']}\\;\\mathrm{{rad/s}}, \\qquad f_0 = {e['f0']}"
                  "\\;\\mathrm{Hz}", answer=True),
               EQ(f"Z = R = {e['R']}\\;\\Omega, \\qquad i = ({e['I0']}\\;\\mathrm{{A}})\\sin({e['w0']}\\,t)",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: transformers.", "what happens at resonance? (X_L = X_C, Z = R.)", "one frequency wins."),
              [T("$\\omega_0 = 1/\\sqrt{LC}$; at resonance $Z = R$ and the current and power peak."),
               T("$Q = \\omega_0 L/R$; bandwidth $\\Delta\\omega = \\omega_0/Q$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the examples and exercise are the book's.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Determine the peak ac resonant angular frequency for a RLC circuit.",
                   "Explain the width of the average power versus angular frequency curve and its significance using "
                   "terms like bandwidth and quality factor."],
                  slides,
                  [claim("res", "A series RLC circuit resonates at omega0 = 1/sqrt(LC), where X_L = X_C, Z = R, the "
                                "phase angle is zero and the current and average power are largest."),
                   claim("sharp", "The quality factor Q = omega0 L / R; the bandwidth at half power is omega0/Q.")],
                  [drawing("d_res", "graph", "Average power against angular frequency: a peak at omega0.",
                           curves=cv["curve"], xlabel="$\\omega$", ylabel="$P$", xticks=cv["xt"], yticks=cv["yt"][:1],
                           dashed=cv["dashed"][:1]),
                   drawing("d_bw", "graph", "The same peak with its width at half the maximum power, the bandwidth.",
                           curves=cv["curve"], xlabel="$\\omega$", ylabel="$P$", xticks=cv["xt"], yticks=cv["yt"],
                           dashed=cv["dashed"], texts=[[(cv["lo"] + cv["hi"]) / 2, 0.5, "$\\Delta\\omega$", "ink", "center"]])])
