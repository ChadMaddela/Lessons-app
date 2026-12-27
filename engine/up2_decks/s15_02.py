"""15.2 AC Sources (University Physics Vol. 2, 15.2). Our own words; the European zero-crossing exercise is the book's,
the Philippine mains example is ours (220 V rms, 60 Hz), with values in
assets/up2/data/ch15.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "15.02"
TITLE = "AC Sources"


def wave() -> dict:
    """One sine wave over two periods, in units of T and V0."""
    xs = [0.02 * i for i in range(101)]
    return {"curve": [["", xs, [math.sin(2 * math.pi * x) for x in xs], "red"]],
            "xt": [[0.5, "$T/2$"], [1.0, "$T$"]], "yt": [[1.0, "$V_0$"], [-1.0, "$-V_0$"]],
            "dashed": [[0.25, 0.0, 0.25, 1.0], [0.0, 1.0, 0.25, 1.0]]}


def ph() -> dict:
    """Our example: the Philippine mains, labelled by its rms voltage."""
    o = data(15)["own"]
    w = 2 * math.pi * o["ph_f"]
    return {"rms": o["ph_Vrms"], "f": o["ph_f"], "w": sf(w, 3), "T": sf(1000 / o["ph_f"], 3),
            "V0": sf(o["ph_Vrms"] * math.sqrt(2), 3), "flips": 2 * o["ph_f"]}


def eu() -> dict:
    p = data(15)["mains"]
    return {"V0": p["eu_V0"], "f": p["eu_f"], "T": sf(1000 / p["eu_f"], 2), "half": sf(500 / p["eu_f"], 2),
            "rms": sf(p["eu_V0"] / math.sqrt(2), 3)}


def spec() -> dict:
    wv, u, e = wave(), ph(), eu()
    slides = [
        slide("s01", "intro", TITLE, 2, ("the wall socket pushes current back and forth, not one way like a battery.",
              "why does a fan plug work either way round? (The voltage keeps swapping sides.)",
              "ac swings back and forth."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("two numbers describe an ac source: how big and how often.", "what is the frequency of the mains "
               "here? (Ask the class.)", "size and rate."),
              [T("Tell direct current (dc) from alternating current (ac)."),
               T("Describe an ac voltage by its amplitude (peak) and frequency.")]),

        slide("k01", "concepts", "DC and AC", 3,
              ("a battery gives a steady voltage; a generator gives one that swings as a sine.", "what happens to the "
               "current in a resistor? (It swings in step with the voltage.)", "steady or swinging."),
              [T("dc: the voltage and current keep one direction. ac: they reverse many times a second.", "acdc"),
               EQ("v(t) = V_0\\sin\\omega t"),
               EQ("\\omega = 2\\pi f, \\qquad T = \\frac{1}{f}"),
               T("$V_0$: amplitude (peak voltage); $f$: frequency in hertz; $T$: period.", "acdc")],
              diagram="d_wave"),
        slide("k02", "concepts", "In a resistor", 2,
              ("the current follows the voltage exactly, just scaled down by R.", "when is the current zero? (When the "
               "voltage is zero.)", "current follows voltage."),
              [EQ("i(t) = I_0\\sin\\omega t, \\qquad I_0 = \\frac{V_0}{R}"),
               T("The current reverses each half period, at the same moments as the voltage.", "res")]),

        slide("e1a", "example", "Example 1: our mains", 1,
              ("our own example: the socket in this room.", "is the label value the peak? (No: it is the rms value.)", "peak, omega, then period."),
              [T(f"A Philippine socket is labelled {u['rms']} V (an rms value, section 15.3) at {u['f']} Hz."),
               T("Find the amplitude $V_0 = \\sqrt{2}\\,V_{\\mathrm{rms}}$, ω and the period, and write $v(t)$.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("the peak is well above the label value.", "how many reversals per second? (Two each period: twice the frequency.)",
               "two pi f, then one over f."),
              [EQ(f"V_0 = \\sqrt{{2}}({u['rms']}) = {u['V0']}\\ \\mathrm{{V}}", answer=True),
               EQ(f"\\omega = 2\\pi f = 2\\pi({u['f']}) = {u['w']}\\;\\mathrm{{rad/s}}, \\qquad T = \\frac{{1}}{{f}} = "
                  f"{u['T']}\\;\\mathrm{{ms}}", answer=True),
               EQ(f"v(t) = ({u['V0']}\\;\\mathrm{{V}})\\sin({u['w']}t)", answer=True)]),

        slide("y01", "example", "Your turn: a European socket", 1,
              ("the book's exercise.", "how often does the voltage pass through zero? (Twice a period.)",
               "half a period."),
              [T(f"A European socket runs at {e['f']} Hz. How long is it between one zero of the voltage and the "
                 "next?")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("zeros come every half period.", "and for our mains? (A little shorter.)", "half of one swing."),
              [EQ(f"T = \\frac{{1}}{{{e['f']}}} = {e['T']}\\;\\mathrm{{ms}}, \\qquad \\frac{{T}}{{2}} = {e['half']}"
                  "\\;\\mathrm{ms}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: capacitors and inductors on ac.", "what two numbers describe ac? (Amplitude and frequency.)",
               "ac swings as a sine."),
              [T("$v = V_0\\sin\\omega t$, $\\omega = 2\\pi f$, $T = 1/f$."),
               T("In a resistor the current is in step with the voltage: $I_0 = V_0/R$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the exercise is the book's; example 1 is ours "
               "from the book's stated figures.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the differences between direct current (dc) and alternating current (ac).",
                   "Define characteristic features of alternating current and voltage, such as the amplitude or peak "
                   "and the frequency."],
                  slides,
                  [claim("acdc", "Direct current keeps one direction; an ac voltage varies as V0 sin(omega t), with "
                                 "omega = 2 pi f and period T = 1/f."),
                   claim("res", "In a resistor on ac the current I0 sin(omega t), I0 = V0/R, is in phase with the "
                                "voltage.")],
                  [drawing("d_wave", "graph", "An ac voltage against time: a sine of amplitude V0 and period T.",
                           curves=wv["curve"], xlabel="$t$", ylabel="$v$", xticks=wv["xt"], yticks=wv["yt"],
                           dashed=wv["dashed"])])
