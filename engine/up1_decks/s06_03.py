"""6.03 Solving Problems with Newton's Laws, Part 2 (OpenStax 6.1). Our own words and drawings. Book values come
from assets/up1/data/ch06.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks import vec
from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "6.03"
TITLE = "Solving Problems with Newton's Laws (Part 2)"
G = data(6)["g"]


def runner() -> dict:
    """The book's Example 6.6: from rest to 8.00 m/s in 2.50 s; 70.0 kg."""
    r = data(6)["runner"]
    a = r["v"] / r["t"]
    return {"v": sf(r["v"], 3), "t": sf(r["t"], 3), "m": sf(r["m"], 3), "a": sf(a, 3), "F": sf(r["m"] * a, 3)}


def heli() -> dict:
    """The book's Example 6.7: 1.50 kg; v from 5.00 j to (6.00 i + 12.00 j) m/s in 2.00 s. Direction: its exercise."""
    h = data(6)["heli"]
    a = vec.mul(1 / h["dt"], vec.sub(tuple(h["v1"]), tuple(h["v0"])))
    F = vec.mul(h["m"], a)
    return {"m": sf(h["m"], 3), "v0": f"{sf(h['v0'][1], 3)}\\,\\hat{{j}}\\;\\mathrm{{m/s}}",
            "v1": vec.vtex(tuple(h["v1"]), dp=2, unit="m/s"), "dt": sf(h["dt"], 3),
            "a": vec.vtex(a, dp=2, unit="m/s^2"), "F": vec.vtex(F, dp=2, unit="N"), "mag": sf(vec.mag(F), 3),
            "ang": sf(vec.angle(F), 3)}


def tractor() -> dict:
    """The book's Example 6.8: tractor 650.0 kg pulls carts of 250.0 and 150.0 kg with F = 820.0 t N for 3.00 s, from
    rest. a = k t / M; v = k t^2 / (2M); cable force T = F - m_t a. The book rounds a two ways and gets 938 N."""
    d6 = data(6)["tractor"]
    M = d6["m_t"] + d6["m_a"] + d6["m_b"]
    c = d6["k"] / M
    t = d6["t"]
    v = c * t * t / 2
    F = d6["k"] * t
    T_ = F - d6["m_t"] * c * t
    return {"mt": sf(d6["m_t"], 4), "ma": sf(d6["m_a"], 4), "mb": sf(d6["m_b"], 4), "k": sf(d6["k"], 4),
            "t": sf(t, 3), "M": sf(M, 5), "c": sf(c, 4), "h": sf(c / 2, 4), "v": sf(v, 3), "F": sf(F, 4),
            "T": sf(T_, 3), "book": g(d6["book_T"])}


def mortar() -> dict:
    """The book's Example 6.9 and its exercise: 10.0 kg shell up at 50.0 m/s; drag 0.0100 v^2 N.
    a = -(k/m) v^2 - g; h = (m / 2k) ln(1 + k v0^2 / (m g)). Without air: h = v0^2 / 2g."""
    m = data(6)["mortar"]
    h_air = m["m"] / (2 * m["k"]) * math.log(1 + m["k"] * m["v0"] ** 2 / (m["m"] * G))
    return {"m": sf(m["m"], 3), "v0": sf(m["v0"], 3), "k": sf(m["k"], 3), "g": sf(G, 3),
            "h0": sf(m["v0"] ** 2 / (2 * G), 3), "h": sf(h_air, 3), "ka": sf(m["k"] / m["m"], 3),
            "f": g(m["m"] / (2 * m["k"]))}


def spec() -> dict:
    r, h, t, y = runner(), heli(), tractor(), mortar()
    slides = [
        slide("s01", "intro", TITLE, 2, ("forces give acceleration; then kinematics and calculus finish the job.",
              "if you know a, how do you get v? (v = v₀ + at, or integrate.)", "force, then motion."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("Newton gives a; chapters 3 and 4 give the motion.", "what links force to motion? (Acceleration.)",
               "a is the bridge."),
              [T("Combine Newton's laws with the motion equations."), T("Handle forces in two directions."),
               T("Use calculus when a force changes with time or speed.")]),

        slide("k01", "concepts", "Force gives acceleration", 3,
              ("find a from the forces, then use it in the motion equations.", "does a constant force give constant "
               "acceleration? (Yes.)", "a is the link."),
              [EQ("\\vec{a} = \\frac{\\sum\\vec{F}}{m}"),
               T("Constant force: use the chapter 3 and 4 equations.", "c_kin"),
               T("Or work backwards: from the motion, find $a$, then the force.", "c_kin")]),
        slide("k02", "concepts", "When the force changes", 3,
              ("if F depends on time, integrate a to get v.", "is v = at still right if a grows with t? (No.)",
               "integrate."),
              [EQ("a(t) = \\frac{F(t)}{m}, \\quad v = v_0 + \\int_0^t a\\,dt"),
               T("Use this when the force depends on time.", "c_calc")]),
        slide("k03", "concepts", "When the force depends on speed", 3,
              ("drag grows with speed, so a changes as the object moves.", "why does a thrown ball slow faster at "
               "first? (Drag is largest when it is fastest.)", "swap dt for dy."),
              [EQ("a\\,dy = v\\,dv"),
               T("It comes from $dt = dy/v = dv/a$.", "c_calc"),
               T("Separate $v$ and $y$, then integrate.", "c_calc")]),

        slide("e1a", "example", "Example 1: a sprinter's push", 2,
              ("the book's Example 6.6.", "who pushes the player forward? (The ground.)", "a from the motion, then F."),
              [T(f"A {r['m']} kg player goes from rest to {r['v']} m/s in {r['t']} s."),
               T("Find her average acceleration and the average forward force on her.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("motion first, then Newton.", "what exerts this force? (The ground, by the third law.)", "a, then F."),
              [EQ("a = \\frac{\\Delta v}{\\Delta t}"),
               EQ(f"a = \\frac{{{r['v']}}}{{{r['t']}}} = {r['a']}\\;\\mathrm{{m/s^2}}", answer=True),
               EQ(f"F = ma = ({r['m']})({r['a']}) = {r['F']}\\;\\mathrm{{N}}", answer=True)]),

        slide("e2a", "example", "Example 2: a model helicopter", 2,
              ("the book's Example 6.7 and its follow-up exercise.", "is the force along the velocity? (No: along the "
               "change of velocity.)", "Δv/Δt, then F = ma."),
              [T(f"A {h['m']} kg model helicopter has constant acceleration."),
               EQ(f"\\vec{{v}}(0) = {h['v0']}, \\quad \\vec{{v}}({h['dt']}\\;\\mathrm{{s}}) = {h['v1']}"),
               T("Find the net force: size and direction.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("subtract the velocities, divide by the time, times the mass.", "which way does it point? (Up and to "
               "the right.)", "vector Δv/Δt."),
              [EQ(f"\\vec{{a}} = \\frac{{\\Delta\\vec{{v}}}}{{\\Delta t}} = {h['a']}"),
               EQ(f"\\sum\\vec{{F}} = m\\vec{{a}} = {h['F']}", answer=True),
               EQ(f"F = {h['mag']}\\;\\mathrm{{N}}, \\quad \\theta = {h['ang']}^\\circ", answer=True),
               T("The angle is measured from the horizontal $\\hat{i}$ axis.")]),

        slide("e3a", "example", "Example 3: a baggage tractor", 2,
              ("the book's Example 6.8: the push grows with time.", "can we use v = at? (No: a is not constant.)",
               "a(t), then integrate."),
              [T(f"A {t['mt']} kg tractor pulls carts of {t['ma']} kg and {t['mb']} kg, from rest."),
               T(f"The driving force is $F = {t['k']}\\,t$ N for {t['t']} s."),
               T("Find the speed at the end, and the force on the cable behind the tractor.")]),
        slide("e3b", "example", "Example 3: solution", 4,
              (f"the book rounds a two ways and gets {t['book']} N; one value throughout gives {t['T']} N.",
               "why is the cable force less than F? (Part of F speeds up the tractor.)", "whole train, then tractor."),
              [EQ(f"a = \\frac{{{t['k']}\\,t}}{{{t['M']}}} = {t['c']}\\,t \\;\\Rightarrow\\; v = {t['h']}\\,t^2"),
               EQ(f"v({t['t']}) = {t['v']}\\;\\mathrm{{m/s}}", answer=True),
               T("Tractor alone: $F - T = m_{tractor}\\,a$."),
               EQ(f"T = {t['F']} - ({t['mt']})({t['c']})({t['t']}) = {t['T']}\\;\\mathrm{{N}}", answer=True)]),

        slide("y01", "example", "Your turn: a shell fired straight up", 2,
              ("the book's exercise after Example 6.9.", "is calculus needed without air? (No: a = −g is constant.)",
               "v² = v₀² − 2gh."),
              [T(f"A {y['m']} kg shell is fired straight up at {y['v0']} m/s."),
               T("Ignoring air, how high does it go?"),
               T(f"The book adds drag $F_D = {y['k']}\\,v^2$ N: how high then?")]),
        slide("y02", "example", "Your turn: answers", 3,
              (f"with drag, a = −{y['ka']}v² − g; separate and integrate a dy = v dv (the book's Example 6.9).",
               "why lower with drag? (Drag adds to gravity on the way up.)", "drag costs height."),
              [EQ(f"h = \\frac{{v_0^2}}{{2g}} = \\frac{{{y['v0']}^2}}{{2({y['g']})}} = {y['h0']}\\;\\mathrm{{m}}",
                  answer=True),
               T("With drag, integrating $a\\,dy = v\\,dv$ gives:"),
               EQ(f"h = {y['f']}\\ln\\left(1 + \\frac{{{y['k']}\\,v_0^2}}{{mg}}\\right) = {y['h']}\\;\\mathrm{{m}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: friction.", "what do you find first, a or v? (a, from the forces.)", "force, then motion."),
              [T("Forces give $\\vec{a}$; the motion equations give the rest."),
               T("Force changing with time: integrate $a\\,dt$."),
               T("Force changing with speed: use $a\\,dy = v\\,dv$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 6.6 to 6.9 and the shell exercise.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Apply problem-solving techniques to problems combining Newton's laws and kinematics.",
                   "Use calculus when a force varies with time or speed."],
                  slides,
                  [claim("c_kin", "Newton's second law gives the acceleration; kinematics relates it to velocity and "
                                  "position, in either direction."),
                   claim("c_calc", "For a time-varying force integrate a = dv/dt; for a speed- or position-dependent "
                                   "acceleration use a ds = v dv.")],
                  [])
