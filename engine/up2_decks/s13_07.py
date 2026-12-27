"""13.7 Electric Generators and Back Emf (University Physics Vol. 2, 13.7). Our own words; the generator coil, motor
coil and series-wound motor are the book's (the book calls the generator's peak emf an average and prints it as
131 V), with values in assets/up2/data/ch13.json, and every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "13.07"
TITLE = "Electric Generators and Back Emf"


def generator() -> dict:
    p = data(13)["generator"]
    area = math.pi * p["r"] ** 2
    w = (math.pi / 2) / p["dt"]
    return {"N": p["N"], "r": sf(p["r"] * 100, 3), "rs": sf(p["r"], 3), "B": sf(p["B"], 2), "dt": sf(p["dt"] * 1e3, 3),
            "dts": sci(p["dt"], 3), "A": sci(area, 3), "w": sf(w, 3), "emf": sf(p["N"] * p["B"] * area * w, 3)}


def motor() -> dict:
    p = data(13)["motor"]
    i0, i = p["V"] / p["R"], (p["V"] - p["back"]) / p["R"]
    return {"R": sf(p["R"], 3), "V": sf(p["V"], 3), "eb": sf(p["back"], 3), "I0": sf(i0, 3), "P0": sci(i0 ** 2 * p["R"], 3),
            "dV": sf(p["V"] - p["back"], 2), "I": sf(i, 2), "P": sci(i ** 2 * p["R"], 2)}


def series() -> dict:
    p = data(13)["series"]
    I = p["I"][0]
    emf = p["V"] - I * p["R"]
    return {"R": sf(p["R"], 2), "V": sf(p["V"], 3), "I": sf(I, 2), "emf": sf(emf, 2), "Pm": sci(emf * I, 2),
            "PR": sci(I ** 2 * p["R"], 2), "PS": sci(p["V"] * I, 2)}


def spec() -> dict:
    gn, mo, se = generator(), motor(), series()
    slides = [
        slide("s01", "intro", "Electric Generators\nand Back Emf", 2, ("a coil turning in a field makes alternating "
              "voltage; a motor is the same machine run backwards.", "where does mains electricity come from? "
              "(Turning generators.)", "spin a coil, get AC."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("generator first, then the motor's back emf.", "does a running motor also make an emf? (Yes.)",
               "generators and motors."),
              [T("Explain how a generator works and find its emf at any time."),
               T("Explain back emf and use it to find a motor's current.")]),

        slide("k01", "concepts", "Generator", 3,
              ("as the coil turns, the flux through it rises and falls, so the emf alternates.", "when is the emf "
               "largest? (When the coil's plane is along B and the flux changes fastest.)", "turning coil, sine emf."),
              [EQ("\\Phi_m = BA\\cos\\omega t \\;\\Rightarrow\\; \\varepsilon = NBA\\omega\\sin\\omega t"),
               EQ("\\varepsilon_0 = NBA\\omega, \\qquad f = \\frac{\\omega}{2\\pi}"),
               T("$\\varepsilon_0$: peak emf; the emf changes sign each half turn (alternating).", "gen")],
              diagram="d_gen"),
        slide("k02", "concepts", "Back emf", 3,
              ("a turning motor coil is also a generator; its emf pushes against the supply.", "why does a motor "
               "draw a big current at start-up? (No back emf yet.)", "back emf limits the current."),
              [EQ("I = \\frac{V - \\varepsilon_b}{R}"),
               T("$V$: supply voltage; $\\varepsilon_b$: back emf, which grows with speed; $R$: coil resistance.",
                 "back"),
               T("At start-up $\\varepsilon_b$ = 0, so the current is largest.", "back")]),

        slide("e1a", "example", "Example 1: a generator coil", 1,
              ("the book's example.", "what is omega? (A quarter turn in the given time.)", "peak emf."),
              [T(f"A coil of {gn['N']} turns and radius {gn['r']} cm turns in a {gn['B']} T field, a quarter turn in "
                 f"{gn['dt']} ms."),
               T("Find the peak emf for this rate of turning.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("area, angular speed, then N B A omega.", "how could you get more emf? (More turns, stronger field, "
               "faster turning.)", "N B A omega."),
              [EQ(f"A = \\pi r^2 = {gn['A']}\\;\\mathrm{{m^2}}, \\qquad \\omega = \\frac{{\\pi/2}}{{{gn['dts']}}} = "
                  f"{gn['w']}\\;\\mathrm{{rad/s}}"),
               EQ(f"\\varepsilon_0 = NBA\\omega = ({gn['N']})({gn['B']})({gn['A']})({gn['w']}) = {gn['emf']}"
                  "\\;\\mathrm{V}", answer=True)]),
        slide("e2a", "example", "Example 2: a motor coil", 1,
              ("the book's example.", "which case has the bigger current? (Start-up.)", "two cases."),
              [T(f"A motor coil of resistance {mo['R']} Ω runs on {mo['V']} V. At full speed the back emf is "
                 f"{mo['eb']} V."),
               T("Find the current and the heating power in the coil at start-up and at full speed.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("at full speed only the difference drives the current.", "why do motors burn out when jammed? (Huge "
               "current, no back emf.)", "back emf protects the coil."),
              [EQ(f"\\text{{start: }} I = \\frac{{{mo['V']}}}{{{mo['R']}}} = {mo['I0']}\\;\\mathrm{{A}}, \\qquad "
                  f"I^2R = {mo['P0']}\\;\\mathrm{{W}}", answer=True),
               EQ(f"\\text{{running: }} I = \\frac{{{mo['dV']}}}{{{mo['R']}}} = {mo['I']}\\;\\mathrm{{A}}, \\qquad "
                  f"I^2R = {mo['P']}\\;\\mathrm{{W}}", answer=True)]),

        slide("y01", "example", "Your turn: a motor's power balance", 2,
              ("the book's example.", "where does the supply's power go? (Into work and heat.)",
               "back emf, then powers."),
              [T(f"A motor with total resistance {se['R']} Ω runs on {se['V']} V and draws {se['I']} A at steady "
                 "speed."),
               T("Find the back emf, the mechanical power, the heating power and the power from the source.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("power out as work is back emf times current.", "do the powers add up? (Yes: work plus heat equals "
               "the supply.)", "energy balance."),
              [EQ(f"\\varepsilon_b = V - IR = {se['V']} - ({se['I']})({se['R']}) = {se['emf']}\\;\\mathrm{{V}}",
                  answer=True),
               EQ(f"P_m = \\varepsilon_b I = ({se['emf']})({se['I']}) = {se['Pm']}\\;\\mathrm{{W}}", answer=True),
               EQ(f"P_R = I^2 R = ({se['I']}^2)({se['R']}) = {se['PR']}\\;\\mathrm{{W}}, \\qquad "
                  f"P_S = VI = ({se['V']})({se['I']}) = {se['PS']}\\;\\mathrm{{W}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: everyday uses of induction.", "peak emf of a generator? (N B A omega.)",
               "generators make AC; motors make back emf."),
              [T("Generator: $\\varepsilon = NBA\\omega\\sin\\omega t$, peak $NBA\\omega$."),
               T("Motor: $I = (V - \\varepsilon_b)/R$; the back emf grows with speed.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's (it calls the "
               "generator's peak emf an average and rounds it down).", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how an electric generator works.",
                   "Determine the induced emf in a loop at any time interval, rotating at a constant rate in a "
                   "magnetic field.",
                   "Show that rotating coils have an induced emf; in motors this is called back emf because it opposes "
                   "the emf input to the motor."],
                  slides,
                  [claim("gen", "A coil of N turns and area A turning at omega in a field B has emf N B A omega "
                                "sin(omega t), alternating, with peak N B A omega."),
                   claim("back", "A running motor's coil makes a back emf that opposes the supply and grows with "
                                 "speed; the current is (V - back emf)/R, largest at start-up.")],
                  [drawing("d_gen", "m_induct", "A rectangular coil turning about a vertical axis between N and S pole "
                                                "faces.", mode="generator",
                           labels=["$\\vec{B}$", "$\\omega$", "coil"])])
