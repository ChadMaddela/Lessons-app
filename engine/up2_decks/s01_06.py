"""1.6 Phase Changes (University Physics Vol. 2, 1.6). Our own words and drawings. Book values come from
assets/up2/data/ch01.json; every number on a slide is computed below. The book rounds the soda example to 13 C;
we show 13.3 C."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up2_decks.common import gnum as g

ID = "01.06"
TITLE = "Phase Changes"


def kj(v: float) -> str:
    """Joules written in kJ to three significant figures."""
    return sf(v / 1000, 3)


def ice() -> dict:
    """Our example: m kg of ice at T0 heated to steam at 100 C, in four steps: warm the ice to 0 C, melt it, warm the
    water to 100 C, boil it. Also the heating-curve points (Q in kJ against T)."""
    o, p, c, sc = data(1)["own"], data(1)["phase"], data(1)["heat"]["c"], data(1)["scales"]
    m, t0, t100 = o["ice_m"], o["ice_T"], sc["boil_C"]
    q = [m * c["ice"] * (0 - t0), m * p["Lf"], m * c["water"] * t100, m * p["Lv"]]
    cum = [0.0]
    for v in q:
        cum.append(cum[-1] + v)
    xs = [v / 1000 for v in cum]
    ys = [0, -t0, -t0, t100 - t0, t100 - t0]  # shifted up by -T0: the axis sits at T0, not on the melt line
    return {"m": sf(m, 3), "T0": g(t0).replace("-", "−"), "dT0": g(-t0), "ci": g(c["ice"] / 1000), "cw": g(c["water"] / 1000),
            "Lf": g(p["Lf"] / 1000), "Lv": g(p["Lv"] / 1000), "t100": g(t100),
            "q1": kj(q[0]), "q2": kj(q[1]), "q3": kj(q[2]), "q4": kj(q[3]), "q": kj(cum[-1]),
            "pv": sf(100 * q[3] / cum[-1], 2),
            "curve": [["", xs, ys, "red"]],
            "texts": [[xs[2] + 60, ys[1], "melting", "ink", "left"],
                      [(xs[2] + xs[3]) / 2 + 80, (ys[2] + ys[3]) / 2, "water", "ink", "left"],
                      [(xs[3] + xs[4]) / 2, ys[3], "boiling", "ink"]],
            "xt": [[round(v), g(round(v))] for v in (xs[2], xs[3], xs[4])],
            "yt": [[0, g(t0).replace("-", "−")], [ys[1], "0"], [ys[3], g(t100)]]}


def soda() -> dict:
    """The book's example: n ice cubes of cube_g grams at 0 C dropped into m_soda kg of soda (water) at T. Heat to
    melt the ice and warm the melt to T_f equals heat lost by the soda:
    T_f = (m_s c T - m_i L_f) / ((m_s + m_i) c)."""
    s, p, c = data(1)["soda"], data(1)["phase"], data(1)["heat"]["c"]["water"]
    mi = s["n"] * s["cube_g"] / 1000
    top, melt, bot = s["m_soda"] * c * s["T"], mi * p["Lf"], (s["m_soda"] + mi) * c
    return {"n": g(s["n"]), "cube": sf(s["cube_g"], 2), "mi": g(mi), "ms": g(s["m_soda"]), "T": g(s["T"]),
            "c": g(c), "Lf": g(p["Lf"] / 1000), "Lfj": g(p["Lf"]), "mt": g(round(s["m_soda"] + mi, 3)),
            "top": g(round(top)), "melt": g(round(melt)), "bot": g(round(bot)),
            "Tf": sf((top - melt) / bot, 3), "book": g(s["book"])}


def steam() -> dict:
    """Our exercise: m kg of steam at 100 C condenses on skin and the water cools to skin temperature; compare with
    the same mass of boiling water cooling to skin temperature. Q_steam = m L_v + m c dT; Q_water = m c dT."""
    o, p, c, sc = data(1)["own"], data(1)["phase"], data(1)["heat"]["c"]["water"], data(1)["scales"]
    m, dT = o["steam_m"], sc["boil_C"] - o["skin_C"]
    qc, qw = m * p["Lv"], m * c * dT
    return {"m": sf(m, 3), "skin": g(o["skin_C"]), "t100": g(sc["boil_C"]), "dT": g(dT), "Lv": g(p["Lv"] / 1000),
            "c": g(c / 1000), "qc": kj(qc), "qw": kj(qw), "q": kj(qc + qw), "r": sf((qc + qw) / qw, 2)}


def spec() -> dict:
    ic, sd, st = ice(), soda(), steam()
    p = data(1)["phase"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("a pot of water on the stove: once it boils, its temperature stops rising even "
              "though the flame is still on.", "where does the heat go? (Into turning water into steam.)",
              "melting and boiling need heat without warming."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("phases, phase diagrams and latent heat.", "name the three phases of water. (Ice, water, steam.)",
               "Q = mL."),
              [T("Read a phase diagram."),
               T("Use latent heat, $Q = mL$, for melting and boiling."),
               T("Combine $Q = mc\\Delta T$ and $Q = mL$ in one problem.")]),

        slide("k01", "concepts", "Phases and the phase diagram", 3,
              ("a phase diagram tells which phase a substance is in at each pressure and temperature. On a line, two "
               "phases exist together.", "at a higher pressure, does water boil hotter or colder? (Hotter: pressure "
               "cookers.)", "lines = two phases together."),
              [T("Solid, liquid and gas: the phases of matter.", "c_phase"),
               T("On a line of the diagram, two phases coexist.", "c_phase"),
               T("Pressure changes the melting and boiling temperatures.", "c_phase")], diagram="d_phase"),
        slide("k02", "concepts", "Triple and critical points", 2,
              ("at the triple point all three phases coexist. Past the critical point, liquid and gas can no longer be "
               "told apart.", "is the triple point of water near 0 °C? (Yes, just above.)",
               "two special points."),
              [T(f"Water's triple point: {g(p['triple_C'])} °C at {g(p['triple_Pa'])} Pa.", "c_points"),
               T(f"Water's critical point: {g(p['crit_C'])} °C at {g(p['crit_atm'])} atm.", "c_points"),
               T("Above the critical point there is no separate liquid and gas.", "c_points")], diagram="d_phase"),
        slide("k03", "concepts", "Latent heat", 3,
              ("during melting or boiling the heat breaks bonds between molecules, so the temperature stays the same.",
               "which needs more heat, melting or boiling 1 kg of water? (Boiling, by far.)", "Q = mL."),
              [EQ("Q = mL"),
               T("$L_f$: heat of fusion (melting). $L_v$: heat of vaporization (boiling).", "c_latent"),
               T(f"Water: $L_f$ = {g(p['Lf'] / 1000)} kJ/kg; $L_v$ = {g(p['Lv'] / 1000)} kJ/kg.", "c_latent"),
               T("The temperature does not change during the phase change.", "c_latent")]),
        slide("k04", "concepts", "The heating curve", 3,
              ("our ice example drawn as temperature against heat added: slopes are warming, flat parts are phase "
               "changes.", "which flat part is longest? (Boiling.)", "flat = phase change."),
              [T("Sloped parts: $Q = mc\\Delta T$.", "c_latent"),
               T("Flat parts: $Q = mL$ at a fixed temperature.", "c_latent")], diagram="d_curve"),

        slide("e1a", "example", "Example 1: ice to steam", 2,
              ("our own example, the heating curve in numbers.", "how many steps? (Four.)",
               "warm, melt, warm, boil."),
              [T(f"{ic['m']} kg of ice at {ic['T0']} °C is heated until it is all steam at {ic['t100']} °C."),
               T(f"$c_{{ice}}$ = {ic['ci']}, $c_{{w}}$ = {ic['cw']} kJ/kg·°C; $L_f$ = {ic['Lf']}, $L_v$ = {ic['Lv']} kJ/kg."),
               T("How much heat is needed in all?")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"boiling alone takes about {ic['pv']} % of the total.", "why is steam so dangerous? (It carries all "
               "that latent heat.)", "add the four steps."),
              [EQ(f"Q_1 = ({ic['m']})({ic['ci']})({ic['dT0']}) = {ic['q1']}\\;\\mathrm{{kJ}}"),
               EQ(f"Q_2 = ({ic['m']})({ic['Lf']}) = {ic['q2']}\\;\\mathrm{{kJ}}"),
               EQ(f"Q_3 = ({ic['m']})({ic['cw']})({ic['t100']}) = {ic['q3']}\\;\\mathrm{{kJ}}"),
               EQ(f"Q_4 = ({ic['m']})({ic['Lv']}) = {ic['q4']}\\;\\mathrm{{kJ}}")]),
        slide("e1c", "example", "Example 1: total", 2,
              ("the four steps are the four pieces of the heating curve.", "which step is smallest? (Warming the "
               "ice.)", "total = sum."),
              [EQ(f"Q = {ic['q1']} + {ic['q2']} + {ic['q3']} + {ic['q4']}"),
               EQ(f"Q = {ic['q']}\\;\\mathrm{{kJ}}", answer=True)], diagram="d_curve"),
        slide("e2a", "example", "Example 2: ice in soda", 2,
              ("the book's example: treat the soda as water; the ice starts at 0 °C.", "will the drink end below 0 "
               "°C? (No: the ice all melts.)", "heat lost by soda = heat to melt and warm the ice."),
              [T(f"{sd['n']} ice cubes of {sd['cube']} g each, at 0 °C, go into {sd['ms']} kg of soda at {sd['T']} °C."),
               T("All the ice melts. Find the final temperature.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"the book rounds the answer to {sd['book']} °C.", "why does melting cool the drink so much? (L_f is large.)",
               "melt first, then warm the melt."),
              [EQ("m_s c(T - T_f) = m_i L_f + m_i c\\,(T_f - 0)"),
               EQ("T_f = \\frac{m_s c T - m_i L_f}{(m_s + m_i)c}")]),
        slide("e2c", "example", "Example 2: numbers", 3,
              ("work out each product first, then divide.", "why subtract m_i L_f? (That heat goes into melting, not "
               "warming.)", "top: heat left over; bottom: heat per degree."),
              [EQ(f"m_s c T = ({sd['ms']})({sd['c']})({sd['T']}) = {sd['top']}\\;\\mathrm{{J}}"),
               EQ(f"m_i L_f = ({sd['mi']})({sd['Lfj']}) = {sd['melt']}\\;\\mathrm{{J}}"),
               EQ(f"(m_s + m_i)c = ({sd['mt']})({sd['c']}) = {sd['bot']}\\;\\mathrm{{J}}/^\\circ\\mathrm{{C}}"),
               EQ(f"T_f = \\frac{{{sd['top']} - {sd['melt']}}}{{{sd['bot']}}} = {sd['Tf']}\\;^\\circ\\mathrm{{C}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: a steam burn", 2,
              ("our own exercise: compare steam with boiling water.", "which burns worse? (Steam.)",
               "condense, then cool."),
              [T(f"{st['m']} kg of steam at {st['t100']} °C condenses on skin and cools to body temperature ({st['skin']} °C)."),
               T(f"How much heat goes into the skin? Compare with {st['m']} kg of boiling water.")]),
        slide("y02", "example", "Your turn: answer", 3,
              (f"steam gives about {st['r']} times as much heat.", "where does most of it come from? (Condensing.)",
               "latent heat is large."),
              [EQ(f"Q_{{water}} = mc\\,\\Delta T = ({st['m']})({st['c']})({st['dT']}) = {st['qw']}\\;\\mathrm{{kJ}}"),
               EQ(f"Q_{{steam}} = mL_v + mc\\,\\Delta T = ({st['m']})({st['Lv']}) + {st['qw']}"),
               EQ(f"Q_{{steam}} = {st['q']}\\;\\mathrm{{kJ}}", answer=True),
               T(f"Steam gives about {st['r']} times as much heat.")]),

        slide("z01", "close", "Summary", 2,
              ("next: how heat moves by conduction, convection and radiation.", "what stays constant during melting? "
               "(Temperature.)", "Q = mL at a fixed temperature."),
              [T("A phase diagram shows the phase at each $p$ and $T$."),
               T("Phase change: $Q = mL$, with no temperature change."),
               T("Warming: $Q = mc\\Delta T$; add the steps.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the soda example is the book's; "
               "the ice example and the exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Interpret a phase diagram.",
                   "Solve problems involving latent heat and phase changes."],
                  slides,
                  [claim("c_phase", "A phase diagram shows the phase of a substance at each pressure and temperature; "
                                    "two phases coexist along its lines."),
                   claim("c_points", "All three phases coexist at the triple point; above the critical point liquid "
                                     "and gas are indistinguishable."),
                   claim("c_latent", "During a phase change the heat is Q = m L at constant temperature, with L_f for "
                                     "melting and L_v for vaporization.")],
                  [drawing("d_phase", "phase_diagram", "Phases of water against pressure and temperature (not to "
                           "scale)."),
                   drawing("d_curve", "graph", f"Heating {ic['m']} kg of ice to steam: temperature against heat added.",
                           curves=ic["curve"], texts=ic["texts"], xlabel="$Q$ (kJ)", ylabel="$T$ (°C)",
                           xticks=ic["xt"], yticks=ic["yt"])])
