"""9.07 Types of Collisions (OpenStax 9.4). Our own words and drawings. Book values come from
assets/up1/data/ch09.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "9.07"
TITLE = "Types of Collisions"
G = data(9)["g"]


def deuteron() -> dict:
    """The book's Example 1: a proton (+7.0 x 10^6 m/s) and a neutron (-4.0 x 10^6 m/s), masses taken equal,
    stick to form a deuteron of mass 2M: M v_p + M v_n = 2M v_d. The text gives the directions the other way
    round; its figure and solution use these signs."""
    d = data(9)["deuteron"]
    return {"vp": sci(d["vp"], 2), "vn": sci(d["vn"], 2), "vna": sci(abs(d["vn"]), 2),
            "vd": sci((d["vp"] + d["vn"]) / 2, 2)}


def hockey() -> dict:
    """The book's Example 2: red 15 g at rest, blue 12 g at -2.5 m/s (left), perfectly elastic. With puck 2
    moving into puck 1 at rest: v1f = 2 m2 v2i / (m1 + m2), v2f = (m2 - m1) v2i / (m1 + m2). The book prints
    2.22 and -0.28; with left negative they are -2.22 (left) and +0.28 (right). K before and after is checked."""
    h = data(9)["hockey2"]
    m1, m2, v = h["m1_g"] / 1000, h["m2_g"] / 1000, h["v2"]
    v1f = 2 * m2 * v / (m1 + m2)
    v2f = (m2 - m1) * v / (m1 + m2)
    Ki, Kf = 0.5 * m2 * v ** 2, 0.5 * m1 * v1f ** 2 + 0.5 * m2 * v2f ** 2
    assert math.isclose(Ki, Kf) and math.isclose(m2 * v, m1 * v1f + m2 * v2f)
    return {"m1": g(h["m1_g"]), "m2": g(h["m2_g"]), "v": sf(abs(v), 2), "vs": sf(v, 2), "v1f": sf(v1f, 3),
            "v2f": sf(v2f, 2), "v1a": sf(abs(v1f), 3), "v2a": sf(abs(v2f), 2), "K": sf(Ki * 1000, 3),
            "b1": g(h["book_v1f"]), "b2": g(h["book_v2f"]).replace("-", "−")}


def crash() -> dict:
    """The book's Example 4: a 3000 kg truck hits a 1200 kg car at rest and stops; the car slides 10 m with
    mu_k = 0.62. Car: v = sqrt(2 mu g d); truck: v_T = (m_c / m_T) v. Check: K after (car) is larger than K before
    (truck), so the book's crash could not happen as stated; the deck says so."""
    c = data(9)["crash"]
    vc = math.sqrt(2 * c["mu"] * G * c["d"])
    return {"mT": g(c["mT"]), "mc": g(c["mc"]), "d": g(c["d"]), "mu": g(c["mu"]), "g": g(G), "vc": sf(vc, 3),
            "vT": sf(c["mc"] / c["mT"] * vc, 2), "KT": sci(0.5 * c["mc"] ** 2 / c["mT"] * vc ** 2, 2),
            "Kc": sci(0.5 * c["mc"] * vc ** 2, 2), "x": sf(c["mT"] / c["mc"], 2)}


def hammer() -> dict:
    """The book's Example 3, renamed: a thrown hammer covers 10 m in about 1 s and sticks to a 200 kg armoured suit
    at rest; together they cover 2 m in about 0.75 s. M_H v_H = (M_H + M) v gives M_H = M v / (v_H - v).
    The book then uses 70 kg for K_i and prints 2540 J lost."""
    h = data(9)["hammer"]
    vH, v = h["d_hit"] / h["t_hit"], h["d_tree"] / h["t_tree"]
    MH = h["M"] * v / (vH - v)
    Ki, Kf = 0.5 * MH * vH ** 2, 0.5 * (MH + h["M"]) * v ** 2
    return {"M": g(h["M"]), "vH": g(vH), "v": sf(v, 4), "dt": g(h["d_tree"]), "tt": g(h["t_tree"]), "MH": sf(MH, 2),
            "MH3": sf(MH, 3), "Ki": sf(Ki, 3), "Kf": sf(Kf, 3), "lost": sf(Ki - Kf, 2), "tot": sf(MH + h["M"], 4),
            "book_m": g(h["book_MH_used"]), "book": g(h["book_lost"])}


def spec() -> dict:
    de, hk, cr, hm = deuteron(), hockey(), crash(), hammer()
    slides = [
        slide("s01", "intro", TITLE, 2, ("momentum is always conserved in a collision; kinetic energy may not be.",
              "a lump of clay hits a wall and sticks: where did its kinetic energy go? (Heat, sound, shape.)",
              "momentum always; energy sometimes."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("classify a collision by what happens to K.", "is a car crash elastic? (No.)", "compare K before and "
               "after."),
              [T("Identify the type of a collision."), T("Label a collision elastic or inelastic."),
               T("Use kinetic energy with momentum to analyse it.")]),

        slide("k01", "concepts", "Four types", 3,
              ("compare kinetic energy after with before.", "a firework bursting: which type? (Explosion: K grows.)",
               "K_f against K_i."),
              [T("Elastic: $K_f = K_i$.", "c_types"),
               T("Inelastic: $0 < K_f < K_i$.", "c_types"),
               T("Perfectly inelastic: they stick; the largest loss.", "c_types"),
               T("Explosion: $K_f > K_i$, from stored energy.", "c_types")]),
        slide("k02", "concepts", "Equations", 3,
              ("momentum gives one equation; for elastic, energy gives a second.", "two unknown speeds: how many "
               "equations? (Two.)", "momentum always, energy if elastic."),
              [EQ("m_1 v_{1i} + m_2 v_{2i} = m_1 v_{1f} + m_2 v_{2f}"),
               T("Elastic: also", "c_eqs"),
               EQ("\\tfrac{1}{2}m_1 v_{1i}^2 + \\tfrac{1}{2}m_2 v_{2i}^2 = \\tfrac{1}{2}m_1 v_{1f}^2 + "
                  "\\tfrac{1}{2}m_2 v_{2f}^2"),
               T("Stuck together: $v_{1f} = v_{2f}$.", "c_eqs")]),
        slide("k03", "concepts", "Elastic, one at rest", 2,
              ("solving the two equations once gives these results.", "equal masses: what happens? (They swap "
               "velocities.)", "a shortcut for head-on elastic hits."),
              [T("Object 2 moving at $v$ hits object 1 at rest:", "c_el"),
               EQ("v_{1f} = \\frac{2m_2}{m_1 + m_2}v, \\quad v_{2f} = \\frac{m_2 - m_1}{m_1 + m_2}v")]),

        slide("e1a", "example", "Example 1: forming a deuteron", 2,
              ("the book's nuclear example; take right as positive. The book's text gives the directions the other "
               "way; its figure and solution use these.", "which way will the deuteron move? (Right: the proton "
               "is faster.)", "stick together."),
              [T(f"A proton moving right at ${de['vp']}$ m/s meets a neutron moving left at ${de['vna']}$ m/s."),
               T("Take their masses as equal. They stick to form a deuteron."),
               T("Find the deuteron's velocity.")], diagram="d_deut"),
        slide("e1b", "example", "Example 1: solution", 2,
              ("the masses cancel.", "elastic or not? (Perfectly inelastic: they stick.)", "average of the "
               "velocities."),
              [EQ("Mv_p + Mv_n = 2Mv_d \\;\\Rightarrow\\; v_d = \\frac{v_p + v_n}{2}"),
               EQ(f"v_d = \\frac{{{de['vp']} + ({de['vn']})}}{{2}} = {de['vd']}\\;\\mathrm{{m/s}}", answer=True),
               T("To the right.")]),

        slide("e2a", "example", "Example 2: an elastic hit", 2,
              ("the book's second hockey example; left is negative.", "does the light puck bounce back? (Yes.)",
               "use the elastic shortcut."),
              [T(f"A {hk['m2']} g blue puck (2) moving left at {hk['v']} m/s hits a {hk['m1']} g red puck (1) at rest."),
               T("The collision is perfectly elastic. Find both final velocities.")], diagram="d_puck2"),
        slide("e2b", "example", "Example 2: solution", 4,
              (f"the book prints {hk['b1']} and {hk['b2']}; with left negative the signs are the other way. Check: K is "
               f"{hk['K']} mJ before and after.", "why does blue bounce back? (It is lighter than red.)",
               "shortcut, then signs."),
              [EQ(f"v_{{1f}} = \\frac{{2({hk['m2']})}}{{{hk['m1']} + {hk['m2']}}}({hk['vs']}) = {hk['v1f']}"
                  "\\;\\mathrm{m/s}", answer=True),
               EQ(f"v_{{2f}} = \\frac{{{hk['m2']} - {hk['m1']}}}{{{hk['m1']} + {hk['m2']}}}({hk['vs']}) = "
                  f"+{hk['v2f']}\\;\\mathrm{{m/s}}", answer=True),
               T(f"Red: {hk['v1a']} m/s left. Blue: {hk['v2a']} m/s right.")]),

        slide("e3a", "example", "Example 3: a car crash", 2,
              ("the book's crash example: work back from the skid.", "elastic? (We check the energy after solving.)",
               "skid gives car speed; momentum gives truck speed."),
              [T(f"A {cr['mT']} kg truck hits a {cr['mc']} kg car at rest and stops at once."),
               T(f"The car slides {cr['d']} m to a stop; $\\mu_k$ = {cr['mu']}."),
               T("How fast was the truck going?")]),
        slide("e3b", "example", "Example 3: solution", 3,
              ("two stages: the collision, then the slide.", "does the car's mass matter for its sliding speed? "
               "(No, it cancels.)", "energy for the slide, momentum for the hit."),
              [EQ("\\mu_k m_c g\\,d = \\tfrac{1}{2}m_c v_c^2 \\;\\Rightarrow\\; v_c = \\sqrt{2\\mu_k g d}"),
               EQ(f"v_c = \\sqrt{{2({cr['mu']})({cr['g']})({cr['d']})}} = {cr['vc']}\\;\\mathrm{{m/s}}"),
               EQ(f"m_T v_T = m_c v_c \\;\\Rightarrow\\; v_T = \\frac{{{cr['mc']}}}{{{cr['mT']}}}({cr['vc']}) = "
                  f"{cr['vT']}\\;\\mathrm{{m/s}}", answer=True)]),
        slide("e3c", "example", "Example 3: check the energy", 2,
              (f"K after is about {cr['x']} times K before: the collision would have to add energy.",
               "what could be wrong? (A real truck does not stop dead; it keeps rolling.)",
               "always check K: it can only go down in a crash."),
              [EQ(f"K_i = \\tfrac{{1}}{{2}}m_T v_T^2 \\approx {cr['KT']}\\;\\mathrm{{J}}"),
               EQ(f"K_f = \\tfrac{{1}}{{2}}m_c v_c^2 \\approx {cr['Kc']}\\;\\mathrm{{J}}"),
               T("$K_f > K_i$: a crash cannot gain energy."),
               T("So the book's story cannot be exact: the truck would not stop dead.")]),

        slide("y01", "example", "Your turn: a thrown hammer", 2,
              ("the book's superhero example, renamed. Speeds come from distance over time.", "light or heavy "
               "hammer? (Heavy.)", "stick together, then K before and after."),
              [T(f"A hammer thrown at about {hm['vH']} m/s hits and sticks to a {hm['M']} kg armoured suit at rest."),
               T(f"Together they then cover {hm['dt']} m in {hm['tt']} s."),
               T("Find the hammer's mass and the kinetic energy lost.")]),
        slide("y02", "example", "Your turn: answer", 4,
              (f"the book uses {hm['book_m']} kg for K and prints {hm['book']} J lost.", "where did the energy go? "
               "(Bending, heat, sound.)", "momentum, then K."),
              [T(f"$M$ = {hm['M']} kg (suit); $v_H$ = {hm['vH']} m/s; $v = {hm['dt']}/{hm['tt']}$ = {hm['v']} m/s."),
               EQ(f"M_H v_H = (M_H + M)\\,v \\;\\Rightarrow\\; M_H = \\frac{{Mv}}{{v_H - v}} = {hm['MH3']}"
                  f"\\;\\mathrm{{kg}}", answer=True),
               EQ(f"K_i = \\tfrac{{1}}{{2}}({hm['MH3']})({hm['vH']})^2 = {hm['Ki']}\\;\\mathrm{{J}}"),
               EQ(f"K_f = \\tfrac{{1}}{{2}}({hm['tot']})({hm['v']})^2 = {hm['Kf']}\\;\\mathrm{{J}}"),
               EQ(f"K_i - K_f \\approx {hm['lost']}\\;\\mathrm{{J}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: collisions in two dimensions.", "which type loses the most K? (Perfectly inelastic.)",
               "p always; K only if elastic."),
              [T("Momentum is conserved in every collision."), T("Elastic: $K$ conserved too."),
               T("Stuck together: largest $K$ loss.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "deuteron, elastic pucks and car crash, and its thrown-hammer example.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Identify the type of collision.", "Correctly label a collision as elastic or inelastic.",
                   "Use kinetic energy along with momentum and impulse to analyze a collision."],
                  slides,
                  [claim("c_types", "Collisions are elastic (K conserved), inelastic (K decreases), perfectly "
                                    "inelastic (objects stick, maximum K loss) or explosions (K increases)."),
                   claim("c_eqs", "Momentum is conserved in every collision of a closed system; in an elastic "
                                  "collision kinetic energy is also conserved."),
                   claim("c_el", "Solving momentum and kinetic energy together gives the final velocities of a "
                                 "head-on elastic collision.")],
                  [drawing("d_deut", "collide", "A proton and a neutron meet and stick to form a deuteron.",
                           rows=[["before", [["$p$", 0.2, "$\\vec{v}_p$", 1, 0.7], ["$n$", 0.75, "$\\vec{v}_n$", -1, 0.7]]],
                                 ["after", [["$p$", 0.45, "$\\vec{v}_d$", 1, 0.7], ["$n$", None, "", 0, 0.7]]]]),
                   drawing("d_puck2", "collide", "Blue (lighter) moves left toward red, at rest.",
                           rows=[["before", [["red", 0.3, "at rest", 0, 1.0], ["blue", 0.75, "", -1, 0.85]]]])])
