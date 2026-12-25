"""2.5 Distribution of Molecular Speeds (University Physics Vol. 2, 2.5). Our own words and drawings. Book values
come from assets/up2/data/ch02.json; every number on a slide is computed below, and the speed curves are drawn from
the Maxwell-Boltzmann formula. The book's ratio example states 273 C but solves with T = 300 K; we state 300 K."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "02.05"
TITLE = "Distribution of Molecular Speeds"


def f(v: float, m_kg_mol: float, t: float) -> float:
    """Maxwell-Boltzmann speed distribution f(v), in s/m, for molar mass M (kg/mol) at temperature T."""
    c = data(2)["const"]
    a = m_kg_mol / (2 * c["R"] * t)
    return 4 / math.sqrt(math.pi) * a ** 1.5 * v ** 2 * math.exp(-a * v ** 2)


def three(m: float, t: float) -> tuple[float, float, float]:
    """Most probable, average and rms speeds sqrt(2RT/M), sqrt(8RT/(pi M)), sqrt(3RT/M)."""
    r = data(2)["const"]["R"]
    return math.sqrt(2 * r * t / m), math.sqrt(8 * r * t / (math.pi * m)), math.sqrt(3 * r * t / m)


def curves() -> dict:
    """N2 speed curves (f x 10^3 against v) at the two 'own' temperatures, and the three speeds on the first."""
    o, m = data(2)["own"], data(2)["speeds"]["M"]
    vs = list(range(0, 1601, 10))
    t1, t2 = o["n2_T"], o["n2_T2"]
    y1 = [round(1e3 * f(v, m, t1), 5) for v in vs]
    y2 = [round(1e3 * f(v, m, t2), 5) for v in vs]
    vp, va, vr = three(m, t1)
    pts = [[vp, 1e3 * f(vp, m, t1), "", "ink"], [va, 1e3 * f(va, m, t1), "", "ink"],
           [vr, 1e3 * f(vr, m, t1), "", "ink"]]
    dashed = [[x, 0, x, y] for x, y, *_ in pts]
    xt = [[v, g(v)] for v in (500, 1000, 1500)]
    n1 = vs.index(1100)  # the single curve is drawn only to 1100 m/s, so the three speeds spread out
    xt1 = [[v, g(v)] for v in (500, 1000)]
    ym = max(y1)
    key = [[650, 0.85 * ym, "dashed, left to right:", "ink", "left"],
           [650, 0.7 * ym, "$v_p$,  $\\bar v$,  $v_{\\mathrm{rms}}$", "ink", "left"]]
    return {"one": [["", vs[:n1 + 1], y1[:n1 + 1], "red"]], "xt1": xt1, "key": key, "two": [[f"{g(t1)} K", vs, y1, "red", y1.index(max(y1)), "left"],
                                                    [f"{g(t2)} K", vs, y2, "blue", y2.index(max(y2)), "left"]],
            "pts": pts, "dashed": dashed, "xt": xt}


def ratio() -> dict:
    """The book's example: f(v2)/f(v1) = (v2/v1)^2 exp(-m (v2^2 - v1^2) / (2 k_B T)) for N2 at T."""
    s, c = data(2)["speeds"], data(2)["const"]
    m = s["M"] / c["NA"]
    x = m * (s["v2"] ** 2 - s["v1"] ** 2) / (2 * c["kB"] * s["T"])
    return {"M": sf(s["M"] * 1000, 3), "T": g(s["T"]), "v1": g(s["v1"]), "v2": g(s["v2"]), "m": sci(m, 3),
            "kB": sci(c["kB"], 3), "dv": sci(s["v2"] ** 2 - s["v1"] ** 2, 2), "x": sf(x, 3),
            "sq": g((s["v2"] / s["v1"]) ** 2), "r": sf((s["v2"] / s["v1"]) ** 2 * math.exp(-x), 3),
            "Tp": g(s["T_printed_C"])}


def nitrogen() -> dict:
    """Our example: the three speeds of N2 at T."""
    o, m, r = data(2)["own"], data(2)["speeds"]["M"], data(2)["const"]["R"]
    vp, va, vr = three(m, o["n2_T"])
    return {"T": g(o["n2_T"]), "M": sf(m, 3), "R": sf(r, 3), "vp": sf(vp, 3), "va": sf(va, 3), "vr": sf(vr, 3)}


def hydrogen() -> dict:
    """Our exercise: the most probable speed of H2 at T."""
    o, c = data(2)["own"], data(2)["const"]
    m = data(2)["molar"]["H2"] / 1000
    return {"T": g(o["h2_T"]), "Mg": sf(data(2)["molar"]["H2"], 3), "M": g(m), "R": sf(c["R"], 3),
            "vp": sf(math.sqrt(2 * c["R"] * o["h2_T"] / m), 3)}


def spec() -> dict:
    cu, ra, n2, h2 = curves(), ratio(), nitrogen(), hydrogen()
    slides = [
        slide("s01", "intro", TITLE, 2, ("in a gas, molecules do not all move at the same speed: some crawl, most are "
              "near a typical speed, a few are very fast.", "why does a puddle evaporate below boiling? (The fastest "
              "molecules escape.)", "a spread of speeds."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("we describe the spread with one curve and three typical speeds.", "is the average speed the same as "
               "the most common speed? (No.)", "v_p < v̄ < v_rms."),
              [T("Describe the spread of molecular speeds in a gas."),
               T("Find the most probable, average and rms speeds.")]),

        slide("k01", "concepts", "A speed distribution", 3,
              ("f(v) tells what fraction of molecules have speeds near v; the area under the curve between two speeds "
               "is the fraction in that range.", "what is the total area? (1: all the molecules.)",
               "area = fraction."),
              [T("$f(v)\\,dv$: fraction of molecules with speeds between $v$ and $v + dv$.", "c_dist"),
               EQ("dN = Nf(v)\\,dv,\\qquad \\int_0^\\infty f(v)\\,dv = 1"),
               T("$f$ has units of s/m.", "c_dist")]),
        slide("k02", "concepts", "The Maxwell–Boltzmann formula", 3,
              ("v² makes the curve start at zero; the exponential kills very high speeds.", "why is f zero at v = 0? "
               "(The v² factor.)", "rise, peak, long tail."),
              [EQ("f(v) = \\frac{4}{\\sqrt{\\pi}}\\left(\\frac{m}{2k_BT}\\right)^{3/2} v^2 e^{-mv^2/2k_BT}"),
               T("$m$: mass of a molecule; $T$ in kelvins.", "c_mb")], diagram="d_two"),
        slide("k03", "concepts", "Three typical speeds", 3,
              ("the long tail of fast molecules pulls the average above the peak, and the rms higher still.",
               "which one did we use for kinetic energy? (v_rms.)", "v_p < v̄ < v_rms."),
              [EQ("v_p = \\sqrt{\\frac{2RT}{M}}"),
               EQ("\\bar v = \\sqrt{\\frac{8RT}{\\pi M}}"),
               EQ("v_{\\mathrm{rms}} = \\sqrt{\\frac{3RT}{M}}"),
               T("Most probable < average < rms.", "c_speeds")], diagram="d_one"),
        slide("k04", "concepts", "Temperature and mass", 2,
              ("hotter gas or lighter molecules: the curve spreads to higher speeds.", "what happens as T rises? (The "
               "peak moves right and gets lower.)", "speeds ∝ √(T/M)."),
              [T("Higher $T$: the peak moves to higher speed and the curve flattens.", "c_mb"),
               T("Lighter molecules move faster at the same $T$.", "c_speeds")], diagram="d_two"),

        slide("e1a", "example", "Example 1: comparing two speeds", 2,
              (f"the book's example; it prints the temperature as {ra['Tp']} °C but solves with {ra['T']} K, so we use "
               f"{ra['T']} K.",
               "more molecules near which speed? (Guess.)", "ratio of f values."),
              [T(f"Nitrogen (N₂, $M$ = {ra['M']} g/mol) is at {ra['T']} K."),
               T(f"Find the ratio of molecules with speeds near {ra['v2']} m/s to those near {ra['v1']} m/s.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("the constants in front cancel; the factor 9 favours the faster speed, and the exponential cuts it "
               "back.", "why do the constants in front cancel? (Same gas, same T.)", "only v² and the exponential differ."),
              [EQ(f"\\frac{{f(v_2)}}{{f(v_1)}} = \\left(\\frac{{v_2}}{{v_1}}\\right)^2 "
                  "e^{-m(v_2^2 - v_1^2)/2k_BT}"),
               EQ(f"\\frac{{m(v_2^2 - v_1^2)}}{{2k_BT}} = \\frac{{({ra['m']})({ra['dv']})}}{{2({ra['kB']})({ra['T']})}}"
                  f" = {ra['x']}"),
               EQ(f"\\frac{{f(v_2)}}{{f(v_1)}} = {ra['sq']}\\,e^{{-{ra['x']}}} = {ra['r']}", answer=True)]),
        slide("e2a", "example", "Example 2: three speeds of nitrogen", 2,
              ("our own example.", "which is largest? (v_rms.)", "same RT/M, different factors."),
              [T(f"Find $v_p$, $\\bar v$ and $v_{{\\mathrm{{rms}}}}$ for nitrogen ($M$ = {n2['M']} kg/mol) at "
                 f"{n2['T']} K.")], diagram="d_one"),
        slide("e2b", "example", "Example 2: solution", 3,
              ("all three are 1.2 to 1.5 times the speed of sound in air.", "what changes if T doubles? (All grow by "
               "√2.)", "factors 2, 8/π, 3."),
              [EQ(f"v_p = \\sqrt{{\\frac{{2({n2['R']})({n2['T']})}}{{{n2['M']}}}}} = {n2['vp']}\\;\\mathrm{{m/s}}"),
               EQ(f"\\bar v = \\sqrt{{\\frac{{8({n2['R']})({n2['T']})}}{{\\pi({n2['M']})}}}} = {n2['va']}"
                  "\\;\\mathrm{m/s}"),
               EQ(f"v_{{\\mathrm{{rms}}}} = \\sqrt{{\\frac{{3({n2['R']})({n2['T']})}}{{{n2['M']}}}}} = {n2['vr']}"
                  "\\;\\mathrm{m/s}", answer=True)]),

        slide("y01", "example", "Your turn: hydrogen", 2,
              ("our own exercise.", "faster or slower than nitrogen? (Much faster.)", "v_p = √(2RT/M)."),
              [T(f"Find the most probable speed of hydrogen molecules (H₂, $M$ = {h2['Mg']} g/mol) at {h2['T']} K.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("M in kg/mol again.", "why does Earth's air hold little hydrogen? (It is fast enough to leak away.)",
               "light = fast."),
              [EQ(f"v_p = \\sqrt{{\\frac{{2({h2['R']})({h2['T']})}}{{{h2['M']}}}}} = {h2['vp']}\\;\\mathrm{{m/s}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("this ends the chapter on the kinetic theory of gases.", "put the three speeds in order. (v_p, v̄, "
               "v_rms.)", "one curve, three speeds."),
              [T("$f(v)$: the spread of speeds; the area under it is 1."),
               T("$v_p = \\sqrt{2RT/M} < \\bar v = \\sqrt{8RT/\\pi M} < v_{\\mathrm{rms}} = \\sqrt{3RT/M}$."),
               T("Hotter or lighter: faster, wider spread.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); example 1 is the book's; example "
               "2 and the exercise are ours. The curves are drawn from the formula.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the distribution of speeds of molecules in an ideal gas.",
                   "Find the average and most probable molecular speeds in an ideal gas."],
                  slides,
                  [claim("c_dist", "f(v) dv is the fraction of molecules with speeds in dv; dN = N f(v) dv and the "
                                   "integral of f over all speeds is 1."),
                   claim("c_mb", "The Maxwell-Boltzmann distribution f(v) = (4/sqrt(pi)) (m/2k_BT)^(3/2) v^2 "
                                 "exp(-mv^2/2k_BT); higher temperature shifts it to higher speeds."),
                   claim("c_speeds", "v_p = sqrt(2RT/M), v_avg = sqrt(8RT/(pi M)), v_rms = sqrt(3RT/M), with "
                                     "v_p < v_avg < v_rms.")],
                  [drawing("d_one", "graph", f"Speeds of nitrogen molecules at {n2['T']} K, with the three typical "
                           "speeds.", curves=cu["one"], points=cu["pts"], dashed=cu["dashed"], xlabel="$v$ (m/s)",
                           ylabel="$f(v)$", xticks=cu["xt1"], texts=cu["key"]),
                   drawing("d_two", "graph", "Speeds of nitrogen molecules at two temperatures.", curves=cu["two"],
                           xlabel="$v$ (m/s)", ylabel="$f(v)$", xticks=cu["xt"])])
