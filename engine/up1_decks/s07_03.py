"""7.03 Kinetic Energy (OpenStax 7.2). Our own words. Book values come from assets/up1/data/ch07.json;
every number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "7.03"
TITLE = "Kinetic Energy"


def objects() -> dict:
    """The book's Example 1: (a) 80 kg athlete at 10 m/s; (b) the Chicxulub asteroid, 4.2 x 10^23 J at 22 km/s,
    m = 2K / v^2; (c) a thermal neutron, 1.68 x 10^-27 kg at 2.2 km/s."""
    a, s, n = data(7)["athlete"], data(7)["asteroid"], data(7)["neutron"]
    va, vn = s["v_kms"] * 1000, n["v_kms"] * 1000
    Ka = 0.5 * a["m"] * a["v"] ** 2
    p = a["m"] * a["v"]
    return {"p": g(p), "Kp": sf(p * p / (2 * a["m"]) / 1000, 2), "am": g(a["m"]), "av": g(a["v"]), "Ka": sf(Ka / 1000, 2), "K": sci(s["K"], 2), "vk": g(s["v_kms"]),
            "vm": sci(va, 2), "M": sci(2 * s["K"] / va ** 2, 2), "nm": sci(n["m"], 3), "nvk": g(n["v_kms"]),
            "nv": sci(vn, 2), "Kn": sci(0.5 * n["m"] * vn ** 2, 2)}


def subway() -> dict:
    """The book's Example 2: a 75.0 kg person walks at 1.50 m/s in a train moving at 15.0 m/s.
    K relative to the car, to the tracks (walking forward or back), and to the walker."""
    s = data(7)["subway"]
    K = lambda v: 0.5 * s["m"] * v * v  # noqa: E731
    fw, bk = s["v_train"] + s["v_rel"], s["v_train"] - s["v_rel"]
    return {"m": sf(s["m"], 3), "u": sf(s["v_rel"], 3), "V": sf(s["v_train"], 3), "Kc": sf(K(s["v_rel"]), 3),
            "fw": sf(fw, 3), "bk": sf(bk, 3), "Kf": sf(K(fw) / 1000, 3), "Kb": sf(K(bk) / 1000, 3), "bv": f"{s['book_v']:.2f}"}


def ball() -> dict:
    """The book's Example 3(a): a 624 g basketball passed 15 m in 2 s; horizontal K."""
    b = data(7)["basketball"]
    v = b["d"] / b["t"]
    m = b["m_g"] / 1000
    return {"mg": g(b["m_g"]), "m": g(m), "d": g(b["d"]), "t": g(b["t"]), "v": g(v), "K": sf(0.5 * m * v * v, 3)}


def spec() -> dict:
    o, s, b = objects(), subway(), ball()
    slides = [
        slide("s01", "intro", TITLE, 2, ("anything moving has energy because it moves.", "what has more energy of "
              "motion: a rolling marble or a rolling truck at the same speed? (The truck.)", "energy of motion."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("kinetic energy depends on mass and speed.", "can kinetic energy be negative? (No.)", "½mv²."),
              [T("Find kinetic energy from mass and speed."), T("Find it from momentum."),
               T("See that it depends on who is watching.")]),

        slide("k01", "concepts", "Kinetic energy", 4,
              ("half the mass times the speed squared.", "double the speed: how much more energy? (Four times.)",
               "½mv²."),
              [EQ("K = \\tfrac{1}{2}mv^2"),
               T("Unit: kg·m²/s² = J, the same as work.", "c_ke"),
               T("It depends on speed, not direction, and is never negative.", "c_ke"),
               T("For many particles, add each one's $\\tfrac{1}{2}mv^2$.", "c_ke")]),
        slide("k02", "concepts", "From momentum", 2,
              ("momentum p = mv, so K can be written with p.", "same momentum, which has more K: light or heavy? "
               "(Light.)", "p²/2m."),
              [EQ("p = mv \\;\\Rightarrow\\; K = \\frac{p^2}{2m}"),
               T("Useful when the momentum is known.", "c_p"),
               T(f"Check: the {o['am']} kg athlete at {o['av']} m/s has $p$ = {o['p']} kg·m/s;"),
               EQ(f"\\frac{{p^2}}{{2m}} = \\frac{{{o['p']}^2}}{{2({o['am']})}} = {o['Kp']}\\;\\mathrm{{kJ}}")]),
        slide("k03", "concepts", "It depends on the frame", 3,
              ("speed depends on who measures it, so K does too.", "your K sitting in a moving bus, seen by the "
               "driver? (Zero.)", "measure speed first, then K."),
              [T("Kinetic energy is measured relative to a chosen frame.", "c_frame"),
               T("Use the speed in that frame.", "c_frame"),
               T("Names: translational, rotational, thermal; all are $\\tfrac{1}{2}mv^2$ of the parts.", "c_kinds")]),

        slide("e1a", "example", "Example 1: three moving things", 2,
              ("the book's first example: tiny to enormous.", "which do you guess is largest? (The asteroid, by far.)",
               "½mv², or rearrange."),
              [T(f"(a) An {o['am']} kg athlete runs at {o['av']} m/s. Find $K$."),
               T(f"(b) An asteroid at {o['vk']} km/s had $K = {o['K']}$ J. Find its mass."),
               T(f"(c) A neutron, $m = {o['nm']}$ kg, moves at {o['nvk']} km/s. Find $K$.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("change km/s to m/s first.", "why such a big mass in (b)? (A mountain-sized rock.)", "½mv²; m = 2K/v²."),
              [EQ(f"(a)\\;\\; K = \\tfrac{{1}}{{2}}({o['am']})({o['av']})^2 = {o['Ka']}\\;\\mathrm{{kJ}}", answer=True),
               EQ(f"(b)\\;\\; m = \\frac{{2K}}{{v^2}} = \\frac{{2({o['K']})}}{{({o['vm']})^2}} = {o['M']}\\;\\mathrm{{kg}}",
                  answer=True),
               EQ(f"(c)\\;\\; K = \\tfrac{{1}}{{2}}({o['nm']})({o['nv']})^2 = {o['Kn']}\\;\\mathrm{{J}}",
                  answer=True)]),

        slide("e2a", "example", "Example 2: walking on a train", 2,
              ("the book's second example.", "relative to whom? (That decides the speed.)", "speed in the frame, "
               "then ½mv²."),
              [T(f"A {s['m']} kg person walks at {s['u']} m/s along a train moving at {s['V']} m/s."),
               T("Find $K$ relative to (a) the train, (b) the tracks, (c) the walker.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"the book prints {s['bv']} m/s in (a): a slip; {s['u']} m/s gives its {s['Kc']} J.", "which way is the walker going "
               "in (b)? (Either: we do both.)", "add or subtract the speeds."),
              [EQ(f"(a)\\;\\; K = \\tfrac{{1}}{{2}}({s['m']})({s['u']})^2 = {s['Kc']}\\;\\mathrm{{J}}", answer=True),
               T(f"(b) Speed over the tracks: {s['V']} ± {s['u']}, so {s['fw']} or {s['bk']} m/s."),
               EQ(f"K = {s['Kf']}\\;\\mathrm{{kJ}}, \\quad K = {s['Kb']}\\;\\mathrm{{kJ}}", answer=True),
               T("(c) Relative to the walker: $K = 0$.")]),

        slide("y01", "example", "Your turn: a basketball pass", 2,
              ("the book's third example, part (a).", "which speed? (The horizontal one: distance over time.)",
               "v = d/t, then ½mv²."),
              [T(f"A {b['mg']} g basketball is passed {b['d']} m across the court in {b['t']} s."),
               T("Find its horizontal kinetic energy.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("grams to kilograms first.", "is the energy of its air molecules' random motion bigger? (Yes, far "
               "bigger, says the book.)", "v = d/t."),
              [EQ(f"v = \\frac{{{b['d']}}}{{{b['t']}}} = {b['v']}\\;\\mathrm{{m/s}}"),
               EQ(f"K = \\tfrac{{1}}{{2}}({b['m']})({b['v']})^2 = {b['K']}\\;\\mathrm{{J}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the work-energy theorem links work and kinetic energy.", "what unit is K? (Joules.)", "½mv²."),
              [T("$K = \\tfrac{1}{2}mv^2 = p^2/2m$, never negative."),
               T("Same unit as work: the joule."),
               T("It depends on the frame used to measure speed.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's athlete, asteroid, "
               "neutron, train walker and basketball.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Calculate the kinetic energy of a particle given its mass and its velocity or momentum.",
                   "Evaluate the kinetic energy of a body, relative to different frames of reference."],
                  slides,
                  [claim("c_ke", "Kinetic energy is K = (1/2) m v^2, in joules, never negative; for a system it is "
                                 "the sum over particles."),
                   claim("c_p", "With momentum p = m v, K = p^2 / (2 m)."),
                   claim("c_frame", "Kinetic energy depends on the frame of reference."),
                   claim("c_kinds", "Translational, rotational, internal and thermal kinetic energy are all the same "
                                    "physical quantity.")],
                  [])
