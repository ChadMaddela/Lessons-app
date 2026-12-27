"""15.7 Transformers (University Physics Vol. 2, 15.7). Our own words; the step-down example and the doorbell exercise
are the book's (the book rounds the doorbell turns ratio to 12 before finding 0.042 A and 2.6e3 ohm; we keep it
unrounded), with values in assets/up2/data/ch15.json, and every number on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, lesson, sci, sf, slide

ID = "15.07"
TITLE = "Transformers"


def step() -> dict:
    p = data(15)["xfmr"]
    ratio = p["Vp"] / p["Vs"]
    i_s = p["Ip"] * ratio
    return {"Vp": sf(p["Vp"] / 1000, 2), "Vps": sci(p["Vp"], 2), "Vs": p["Vs"], "Ip": sf(p["Ip"], 2),
            "Rl": p["Rline"], "ratio": round(ratio), "Is": sf(i_s, 2), "loss": sf(p["Ip"] ** 2 * p["Rline"], 2),
            "loss2": sci(i_s ** 2 * p["Rline"], 2), "P": sf(p["Vp"] * p["Ip"] / 1000, 2)}


def bell() -> dict:
    p = data(15)["bell"]
    ratio = p["Vp"] / p["Vs"]
    ip = p["Is"] / ratio
    return {"Vp": p["Vp"], "Vs": sf(p["Vs"], 2), "Is": sf(p["Is"], 2), "ratio": sf(ratio, 3), "Ip": sf(ip, 2),
            "Rp": sci(p["Vp"] / ip, 2)}


def spec() -> dict:
    s, b = step(), bell()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a transformer changes an ac voltage up or down using two coils on one iron "
              "core.", "why is the phone charger smaller than the wall voltage? (A transformer steps it down.)",
              "two coils, one core."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("turns ratio sets the voltage ratio.", "why send power at high voltage? (Less current, less loss.)",
               "turns and transmission."),
              [T("Relate the voltages and currents of a transformer to its numbers of turns."),
               T("Explain why power is sent over long lines at high voltage and low current.")]),

        slide("k01", "concepts", "Turns ratio", 3,
              ("the changing flux in the core links both coils, so each turn gets the same emf.", "more turns on the "
               "secondary: step up or down? (Up.)", "voltage follows turns."),
              [EQ("\\frac{V_s}{V_p} = \\frac{N_s}{N_p}, \\qquad \\frac{I_s}{I_p} = \\frac{N_p}{N_s}"),
               T("p: primary coil (input); s: secondary coil (output).", "turns"),
               T("An ideal transformer wastes nothing: $I_pV_p = I_sV_s$. It works only on ac.", "turns")]),
        slide("k02", "concepts", "Why high voltage", 2,
              ("for the same power, ten times the voltage means a tenth of the current and a hundredth of the loss.",
               "where does the lost power go? (Heat in the lines.)", "high voltage, low loss."),
              [EQ("P_{\\mathrm{loss}} = I^2 R_{\\mathrm{line}}"),
               T("Step up at the power station, send at high voltage, step down near homes.", "line")]),

        slide("e1a", "example", "Example 1: a step-down transformer", 1,
              ("the book's example.", "what is the voltage ratio? (Divide the two voltages.)", "ratio first."),
              [T(f"A transformer steps {s['Vp']} kV down to {s['Vs']} V. The primary current (in the line feeding it) is "
                 f"$I_p$ = {s['Ip']} A, and the line's resistance is {s['Rl']} Ω."),
               T("Find the turns ratio, the output current, the power lost in the line, and the loss if the power "
                 "were sent at the output voltage instead.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("the same power at a much lower voltage needs a much bigger current.", "which loss is acceptable? "
               "(The high-voltage one.)", "current squared times R."),
              [EQ(f"\\frac{{N_s}}{{N_p}} = \\frac{{{s['Vs']}}}{{{s['Vps']}}} = \\frac{{1}}{{{s['ratio']}}}, \\qquad "
                  f"I_s = \\frac{{N_p}}{{N_s}}I_p = ({s['ratio']})({s['Ip']}) = {s['Is']}\\;\\mathrm{{A}}", answer=True),
               EQ(f"P_{{\\mathrm{{loss}}}} = ({s['Ip']})^2({s['Rl']}) = {s['loss']}\\;\\mathrm{{W}}", answer=True),
               EQ(f"\\text{{at }}{s['Vs']}\\;\\mathrm{{V}}:\\; P_{{\\mathrm{{loss}}}} = ({s['Is']})^2({s['Rl']}) = "
                  f"{s['loss2']}\\;\\mathrm{{W}}", answer=True),
               T(f"That is far more than the {s['P']} kW being sent: at {s['Vs']} V the power could not be delivered "
                 "at all.")]),

        slide("y01", "example", "Your turn: a doorbell", 2,
              ("the book's exercise.", "step up or down? (Down.)", "ratio, current, then resistance."),
              [T(f"A doorbell transformer steps {b['Vp']} V down to {b['Vs']} V and delivers {b['Is']} A to the bell."),
               T("Find the turns ratio $N_p/N_s$, the primary current, and the resistance the source sees "
                 "($V_p/I_p$).")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the small primary current means the source sees a large resistance.", "what if you round the "
               "ratio to a whole number first? (The answers shift slightly.)", "power in equals power out."),
              [EQ(f"\\frac{{N_p}}{{N_s}} = \\frac{{{b['Vp']}}}{{{b['Vs']}}} = {b['ratio']}, \\qquad I_p = "
                  f"\\frac{{{b['Is']}}}{{{b['ratio']}}} = {b['Ip']}\\;\\mathrm{{A}}", answer=True),
               EQ(f"\\frac{{V_p}}{{I_p}} = \\frac{{{b['Vp']}}}{{{b['Ip']}}} = {b['Rp']}\\;\\Omega", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("end of chapter 15.", "voltage ratio of a transformer? (The turns ratio.)", "turns set the voltage."),
              [T("$V_s/V_p = N_s/N_p$; $I_s/I_p = N_p/N_s$; power in = power out."),
               T("High-voltage lines carry less current, so they lose less power ($I^2R$).")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the example and exercise are the book's.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain why power plants transmit electricity at high voltages and low currents and how they do "
                   "this.",
                   "Develop relationships among current, voltage, and the number of windings in step-up and step-down "
                   "transformers."],
                  slides,
                  [claim("turns", "In an ideal transformer V_s/V_p = N_s/N_p and I_s/I_p = N_p/N_s, so I_p V_p = I_s "
                                  "V_s; it needs a changing (ac) current."),
                   claim("line", "Line loss is I^2 R, so power is sent at high voltage and low current.")],
                  [])
