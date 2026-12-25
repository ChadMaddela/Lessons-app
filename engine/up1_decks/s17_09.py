"""17.9 Shock Waves (OpenStax 17.9). Our own words and drawings. Book values come from
assets/up1/data/ch17.json; every number on a slide is computed below. The book prints sin(theta) = v / w_s for
v / v_s."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "17.09"
TITLE = "Shock Waves"


def sr71() -> dict:
    """The book's example: a plane at 3529.60 km/h, Mach 2.85. v_s in m/s; the sound speed v = v_s / M;
    the cone half-angle theta = arcsin(1 / M)."""
    s = data(17)["sr71"]
    vs = s["kmh"] / 3.6
    M = s["mach"]
    return {"kmh": f"{s['kmh']:.2f}", "M": sf(M, 3), "vs": sf(vs, 4), "v": sf(vs / M, 3),
            "inv": sf(1 / M, 3), "th": sf(math.degrees(math.asin(1 / M)), 3), "Mraw": M}


def boom() -> dict:
    """Our exercise: a jet at Mach M flies level at height h right over you. The cone reaches you when the jet is
    a distance x = h / tan(theta) past you, a time t = x / v_s later."""
    o = data(17)["own"]
    M, v, h = o["jet_mach"], o["mach_v"], o["boom_h"]
    th = math.asin(1 / M)
    vs = M * v
    x = h / math.tan(th)
    return {"M": sf(M, 3), "v": g(v), "h": g(h), "hk": g(h / 1000), "vs": sf(vs, 3), "th": sf(math.degrees(th), 3),
            "tan": sf(math.tan(th), 3), "x": sf(x, 3), "xk": sf(x / 1000, 3), "t": sf(x / vs, 3)}


def spec() -> dict:
    sr, bm = sr71(), boom()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a fast jet passes overhead in silence, then a sudden boom.",
              "is the boom heard only when the jet breaks the sound barrier? (No: all the time it flies that "
              "fast.)", "faster than sound = a shock cone."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one picture, one angle formula.", "can a source outrun its own sound? (Yes.)", "M = v_s/v."),
              [T("Explain the Mach number and the shock wave of a fast source."),
               T("Find the angle of the shock cone."),
               T("Describe the sonic boom.")]),

        slide("k01", "concepts", "Faster than sound", 3,
              ("each circle is a crest sent out earlier; the source is now ahead of all of them.", "where do the "
               "circles pile up? (Along a cone behind the source.)", "crests pile up on a cone."),
              [T("The source moves faster than its own crests.", "c_shock"),
               T("The crests pile up on a cone: a shock wave.", "c_shock"),
               T("Mach number:", "c_mach"),
               EQ("M = \\frac{v_s}{v}")], diagram="d_cone"),
        slide("k02", "concepts", "The cone angle", 3,
              ("in time t the sound goes vt, the source goes v_s t; these make a right triangle.", "a faster source: "
               "wider or narrower cone? (Narrower.)", "sin θ = v/v_s = 1/M."),
              [EQ("\\sin\\theta = \\frac{v}{v_s} = \\frac{1}{M}"),
               T("θ: the half-angle of the cone.", "c_mach"),
               T("Larger $M$: narrower cone.", "c_mach")], diagram="d_tri"),
        slide("k03", "concepts", "The sonic boom", 2,
              ("the cone drags along the ground behind the plane; everyone it sweeps past hears a boom.", "do the "
               "pilots hear the boom? (No: the cone trails behind them.)", "the cone sweeps the ground."),
              [T("The cone moves with the source and sweeps over the ground.", "c_boom"),
               T("Each listener hears one boom as it passes.", "c_boom"),
               T("Boats make the same pattern on water: a bow wake.", "c_boom")]),

        slide("e1a", "example", "Example: a fast spy plane", 2,
              ("the book's example.", f"what does Mach {sr['M']} mean? ({sr['M']} times the speed of sound.)",
               "θ from M."),
              [T(f"A plane flies at {sr['kmh']} km/h, which is Mach {sr['M']}."),
               T("(a) Find the speed of sound where it flies."),
               T("(b) Find the half-angle of its shock cone.")]),
        slide("e1b", "example", "Example: solution", 3,
              ("divide km/h by 3.6 to get m/s.", "is this sound speed the same everywhere? (No: it depends on the air "
               "temperature where the plane flies.)", "v = v_s/M; θ = sin⁻¹(1/M)."),
              [EQ(f"v_s = \\frac{{{sr['kmh']}}}{{3.6}} = {sr['vs']}\\;\\mathrm{{m/s}}"),
               EQ(f"v = \\frac{{v_s}}{{M}} = \\frac{{{sr['vs']}}}{{{sr['M']}}} = {sr['v']}\\;\\mathrm{{m/s}}",
                  answer=True),
               EQ(f"\\theta = \\sin^{{-1}}\\frac{{1}}{{{sr['M']}}} = {sr['th']}^\\circ", answer=True)]),

        slide("y01", "example", "Your turn: when is the boom?", 2,
              ("our own exercise. Draw the cone touching you, with the jet ahead of you.", "is the jet overhead when "
               "you hear the boom? (No: it is already past.)", "x = h/tan θ, t = x/v_s."),
              [T(f"A jet at Mach {bm['M']} flies level {bm['hk']} km up, straight over you. Use $v$ = {bm['v']} m/s."),
               T("How far past you is it when you hear the boom, and how long after it was overhead?")]),
        slide("y02", "example", "Your turn: answer", 3,
              ("the cone's edge meets the ground behind the jet.", "would a faster jet be farther past? (Yes: "
               "a narrower cone.)", "θ, then x, then t."),
              [EQ(f"\\theta = \\sin^{{-1}}\\frac{{1}}{{{bm['M']}}} = {bm['th']}^\\circ"),
               EQ(f"v_s = Mv = ({bm['M']})({bm['v']}) = {bm['vs']}\\;\\mathrm{{m/s}}"),
               EQ(f"x = \\frac{{h}}{{\\tan\\theta}} = \\frac{{{bm['h']}}}{{{bm['tan']}}} = {bm['x']}\\;\\mathrm{{m}}",
                  answer=True),
               EQ(f"t = \\frac{{x}}{{v_s}} = \\frac{{{bm['x']}}}{{{bm['vs']}}} = {bm['t']}\\;\\mathrm{{s}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("this ends sound and waves.", "what is the cone angle at Mach 1? (90°: a flat wall.)",
               "sin θ = 1/M."),
              [T("Faster than sound: the crests pile up on a cone."),
               T("$M = v_s/v$; $\\sin\\theta = 1/M$."),
               T("The cone sweeps the ground: a sonic boom.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example is the book's; "
               "the exercise is ours. The book's angle formula has a typo (w for v).",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the mechanism behind sonic booms.",
                   "Describe the difference between sonic booms and shock waves.",
                   "Describe a bow wake."],
                  slides,
                  [claim("c_shock", "When a source moves faster than the wave speed, the wave crests pile up into a "
                                    "cone-shaped shock wave."),
                   claim("c_mach", "The Mach number is M = v_s / v, and the half-angle of the shock cone satisfies "
                                   "sin(theta) = v / v_s = 1/M."),
                   claim("c_boom", "A sonic boom is heard as the shock cone sweeps past the listener; a bow wake is "
                                   "the same effect on water.")],
                  [drawing("d_cone", "doppler", "A source faster than sound: the crests pile up on a cone of "
                                                "half-angle θ.", ratio=sr["Mraw"]),
                   drawing("d_tri", "doppler", "In time t the source moves v_s t and the oldest crest grows to "
                                               "radius v t: a right triangle with sin θ = v / v_s.",
                           ratio=sr["Mraw"], hyp="$v_s t$", leg="$vt$")])
