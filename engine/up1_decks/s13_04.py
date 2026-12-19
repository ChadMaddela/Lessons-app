"""13.04 Gravitational Potential Energy and Total Energy (OpenStax 13.3). Our own words and drawings. Constants
come from the book (assets/up1/data/ch13.json); every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "13.04"
TITLE = "Gravitational Potential Energy and Total Energy"


def lift() -> dict:
    """The book's Example 13.4.1: lift a 9000 kg payload to the station, 400 km up. Then compare with mgh."""
    d = data(13)
    gm, re, h, m = d["G"] * d["earth"]["mass_kg"], d["earth"]["radius_m"], d["iss_altitude_m"], 9000.0
    du = gm * m * (1 / re - 1 / (re + h))
    mgh = m * d["g"] * h
    assert du > 0 and mgh > du  # mgh overestimates: g gets smaller on the way up
    return {"m": f"{m:.0f}", "h_km": f"{h / 1000:.0f}", "dU": sci(du, 3), "mgh": sci(mgh, 3),
            "err": sf(100 * (mgh - du) / du, 2), "R": sci(re, 3), "r2": sci(re + h, 3),
            "M": sci(d["earth"]["mass_kg"], 3)}


def escape() -> dict:
    """The book's Example 13.4.2: escape speed from Earth's surface, and from the Sun starting at Earth's orbit."""
    d = data(13)
    v_e = math.sqrt(2 * d["G"] * d["earth"]["mass_kg"] / d["earth"]["radius_m"])
    v_s = math.sqrt(2 * d["G"] * d["sun"]["mass_kg"] / d["sun"]["earth_orbit_m"])
    return {"vE": sci(v_e, 3), "vE_km": f"{v_e / 1000:.1f}", "vS": sci(v_s, 3), "vS_km": f"{v_s / 1000:.0f}",
            "MS": sci(d["sun"]["mass_kg"], 3), "RES": sci(d["sun"]["earth_orbit_m"], 3)}


def how_far() -> dict:
    """The book's Example 13.4.3: a probe moving straight out from the Sun at 30 km/s, starting at Earth's orbit.
    How far does it get before it stops?"""
    d = data(13)
    gm, r1, v = d["G"] * d["sun"]["mass_kg"], d["sun"]["earth_orbit_m"], 30.0e3
    r2 = 1 / (1 / r1 - v ** 2 / (2 * gm))
    assert abs((0.5 * v ** 2 - gm / r1) - (0 - gm / r2)) < 1e-3 * gm / r1  # energy is the same at both ends
    return {"v_km": f"{v / 1000:.0f}", "r1": sci(r1, 3), "r2": sci(r2, 2), "ratio": sf(r2 / r1, 2)}


def moon_escape() -> dict:
    """Your turn: escape speed from the Moon's surface."""
    d = data(13)
    v = math.sqrt(2 * d["G"] * d["moon"]["mass_kg"] / d["moon"]["radius_m"])
    return {"M": sci(d["moon"]["mass_kg"], 3), "R": sci(d["moon"]["radius_m"], 2), "v": sci(v, 2),
            "v_km": sf(v / 1000, 2)}


def spec() -> dict:
    p, e, f, y = lift(), escape(), how_far(), moon_escape()
    slides = [
        slide("s01", "intro", TITLE, 2, ("energy makes space trips much easier to reason about than forces.",
              "how fast must a rocket go to leave Earth for good?", "energy far from Earth."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("one new formula for U, then conservation of energy as before.",
               "what is conserved when only gravity acts? (Total mechanical energy.)",
               "U far away, escape speed, bound or free."),
              [T("Find changes in potential energy far from Earth."), T("Use energy to find escape speed."),
               T("Tell whether a body is bound by gravity.")]),

        slide("k01", "concepts", "Why mgh is not enough", 3,
              ("mgh assumes g stays the same; far from Earth it does not.",
               f"is g at {p['h_km']} km the same as at the ground? (No, it is noticeably smaller.)",
               "for big heights we need a better formula."),
              [T("$U = mgh$ assumes $g$ is constant.", "c_mgh"),
               T("Far from the surface $g$ gets smaller, so we need a formula that follows it.", "c_mgh")]),
        slide("k02", "concepts", "Potential energy far from Earth", 4,
              ("we choose U = 0 very far away. Coming closer, U drops, so it is negative.",
               "where is U largest? (Far away, where it is zero.)",
               "U is negative and rises toward zero as you move away."),
              [T("With $U = 0$ very far away:", "c_U"),
               EQ("U = -\\frac{G M m}{r}"),
               T("$U$ is always negative and grows toward zero with distance.", "c_U")], diagram="d_U"),
        slide("k03", "concepts", "Energy is conserved", 4,
              ("only gravity does work, so kinetic plus potential stays the same.",
               "as a rocket coasts away, what happens to its speed? (It drops.)",
               "speed is traded for height, and back."),
              [T("Between any two points:", "c_cons"),
               EQ("\\tfrac{1}{2} m v_1^2 - \\frac{G M m}{r_1} = \\tfrac{1}{2} m v_2^2 - \\frac{G M m}{r_2}"),
               T("Change in $U$ between two distances:"),
               EQ("\\Delta U = G M m \\left(\\frac{1}{r_1} - \\frac{1}{r_2}\\right)")]),
        slide("k04", "concepts", "Escape speed", 3,
              ("escape means just reaching very far away with zero speed left.",
               "does a heavier rocket need a bigger escape speed? (No: m cancels.)",
               "fast enough to never fall back."),
              [T("Start at radius $R$; arrive very far away with zero speed:", "c_esc"),
               EQ("v_{esc} = \\sqrt{\\frac{2 G M}{R}}"),
               T("It does not depend on the mass that is escaping.", "c_esc")]),
        slide("k05", "concepts", "Bound or free?", 3,
              ("E = K + U. If E is negative the body cannot reach r where U would exceed E.",
               "is the Moon bound to Earth? (Yes: E < 0.)",
               "negative total energy: trapped. Zero or more: free."),
              [T("Total energy $E = K + U$.", "c_bound"),
               T("$E < 0$: bound; the body turns back.", "c_bound"),
               T("$E \\geq 0$: the body escapes.", "c_bound")], diagram="d_E"),

        slide("e1a", "example", "Example 1: lifting a payload", 3,
              ("the book’s Example 13.4.1.", "do we expect mgh to be too big or too small? (Too big.)",
               "use ΔU with 1/r, then compare with mgh."),
              [T(f"Lift a {p['m']} kg payload from the ground to {p['h_km']} km up."),
               T(f"Earth: $M_E = {p['M']}$ kg, $R_E = {p['R']}$ m."),
               T("Find the change in potential energy.")]),
        slide("e1b", "example", "Example 1: solution", 4,
              ("mgh uses the ground value of g the whole way up.",
               "why is mgh too big? (g is smaller up there.)",
               "near Earth mgh is close; far away it is not."),
              [EQ(f"\\Delta U = G M_E m \\left(\\frac{{1}}{{R_E}} - \\frac{{1}}{{R_E + h}}\\right) = "
                  f"{p['dU']}\\;\\mathrm{{J}}", answer=True),
               T(f"With $mgh$: ${p['mgh']}$ J, about {p['err']}% too big.")]),
        slide("e2a", "example", "Example 2: escape speeds", 4,
              ("the book’s Example 13.4.2.", "which is bigger: escaping Earth, or escaping the Sun from here? "
               "(The Sun.)", "same formula, different M and R."),
              [T(f"Sun: $M_S = {e['MS']}$ kg; Earth’s orbit $r = {e['RES']}$ m."),
               EQ(f"\\text{{Earth: }} v_{{esc}} = \\sqrt{{\\frac{{2 G M_E}}{{R_E}}}} = {e['vE']}\\;\\mathrm{{m/s}}",
                  answer=True),
               T(f"About {e['vE_km']} km/s."),
               EQ(f"\\text{{Sun, from Earth’s orbit: }} v_{{esc}} = {e['vS']}\\;\\mathrm{{m/s}}", answer=True),
               T(f"About {e['vS_km']} km/s.")]),
        slide("e3a", "example", "Example 3: how far can it go?", 4,
              (f"the book’s Example 13.4.3. {f['v_km']} km/s is less than the {e['vS_km']} km/s needed to escape.",
               "will it escape the Sun? (No: too slow.)",
               "set the final speed to zero and solve for r."),
              [T(f"A probe at Earth’s orbit ($r_1 = {f['r1']}$ m) moves straight away from the Sun at "
                 f"{f['v_km']} km/s."),
               EQ("\\tfrac{1}{2} v^2 - \\frac{G M_S}{r_1} = 0 - \\frac{G M_S}{r_2}"),
               EQ(f"r_2 = {f['r2']}\\;\\mathrm{{m}}", answer=True),
               T(f"About {f['ratio']} times as far as it started.")]),

        slide("y01", "example", "Your turn: leaving the Moon", 3,
              ("give three minutes.", f"will it be more or less than Earth’s {e['vE_km']} km/s? (Less.)",
               "same formula with the Moon’s numbers."),
              [T(f"The Moon: $M = {y['M']}$ kg, $R = {y['R']}$ m."), T("Find the escape speed from its surface.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("this is why lunar landers needed only small rockets to leave the Moon.",
               "why so much less? (Much smaller mass.)", "small mass, small escape speed."),
              [EQ(f"v_{{esc}} = \\sqrt{{\\frac{{2 G M}}{{R}}}} = {y['v']}\\;\\mathrm{{m/s}}", answer=True),
               T(f"About {y['v_km']} km/s.")]),

        slide("z01", "close", "Summary", 2,
              ("next, section 13.5: satellites in orbit and their energy.",
               "what sign does E have for a bound body? (Negative.)",
               "U = −GMm/r; energy is conserved."),
              [T("$U = -GMm/r$, zero far away."), T("$K + U$ stays the same when only gravity acts."),
               T("$v_{esc} = \\sqrt{2GM/R}$."), T("$E < 0$ bound; $E \\geq 0$ escapes.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); examples are the book’s "
               "Examples 13.4.1 to 13.4.3.", "where can you read more? (The section page listed here.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Find changes in gravitational potential energy far from Earth.",
                   "Use conservation of energy to find escape speed.",
                   "Decide whether a body is gravitationally bound."],
                  slides,
                  [claim("c_mgh", "U = mgh assumes constant g and fails over large distances."),
                   claim("c_U", "U = -GMm/r, taking U = 0 at infinite separation."),
                   claim("c_cons", "With only gravity acting, K + U is conserved."),
                   claim("c_esc", "Escape speed is sqrt(2GM/R), independent of the escaping mass."),
                   claim("c_bound", "A body with total energy E < 0 is gravitationally bound; E >= 0 escapes.")],
                  [drawing("d_U", "potential_curve", "Gravitational potential energy U = -GMm/r against r, "
                                                     "from the surface R outward (shape only)."),
                   drawing("d_E", "potential_curve", "The same curve with two total-energy lines: E < 0 turns "
                                                     "back, E >= 0 escapes.", energies=True)])
