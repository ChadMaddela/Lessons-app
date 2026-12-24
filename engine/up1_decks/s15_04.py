"""15.4 Comparing Simple Harmonic Motion and Circular Motion (OpenStax 15.4). Our own words and drawings. The
section has no worked example; ours (a peg on a turning disk) uses the assumed values in
assets/up1/data/ch15.json under "own". Every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "15.04"
TITLE = "Comparing Simple Harmonic Motion and Circular Motion"


def peg() -> dict:
    """Our example: a peg 0.10 m from the centre of a disk turning at 2.0 rev/s, started on the +x axis.
    omega = 2 pi f, v_max = A omega, a_max = A omega^2, x(t) = A cos(omega t). Your turn: the shadow first
    reaches x = 0 at t = T / 4, moving at v_max toward -x."""
    p = data(15)["own"]["peg"]
    A, f, t = p["R"], p["rev_s"], p["t"]
    w = 2 * math.pi * f
    ph = w * t
    T_ = 1 / f
    v0 = -A * w * math.sin(w * T_ / 4)
    assert abs(A * math.cos(w * T_ / 4)) < 1e-15 and abs(v0 + A * w) < 1e-12
    return {"A": sf(A, 2), "f": sf(f, 2), "t": sf(t, 2), "w": sf(w, 4), "vmax": sf(A * w, 3),
            "amax": sf(A * w * w, 3), "ph": sf(ph, 4), "cos": sf(math.cos(ph), 3), "x": sf(A * math.cos(ph), 3),
            "T": sf(T_, 2), "t0": sf(T_ / 4, 3)}


def spec() -> dict:
    p = peg()
    slides = [
        slide("s01", "intro", TITLE, 2, ("shine a light on a turning wheel: the shadow of a "
              "point on the rim moves back and forth.", "what does the shadow of a merry-go-round rider do? (Goes "
              "back and forth.)", "circular motion, seen edge-on, is SHM."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one picture explains where the cosine comes from.", "where have we seen cos ωt before? (x(t) in "
               "SHM.)", "a shadow makes SHM visible."),
              [T("Describe how the sine and cosine functions relate to circular motion."),
               T("Describe the connection between simple harmonic motion and circular motion.")]),

        slide("k01", "concepts", "A peg and its shadow", 3,
              ("the peg goes round at a steady ω; light from above throws its shadow on the x axis.",
               "where is the shadow when the peg is at the top? (At x = 0.)", "shadow position = A cos ωt."),
              [T("A peg on the rim of a disk, radius $A$, turns counterclockwise at a steady ω.", "c_peg"),
               T("Its angle grows as θ = ω$t$.", "c_peg"),
               T("Its shadow on the $x$ axis:", "c_peg"),
               EQ("x(t) = A\\cos\\omega t")], diagram="d_x"),
        slide("k02", "concepts", "The shadow's velocity", 3,
              ("the peg's velocity is tangent to the circle, size Aω. The shadow keeps only its x part.",
               "where is the shadow fastest? (At x = 0, when the peg is at the top or bottom.)", "v = −Aω sin ωt."),
              [T("The peg moves at speed $A\\omega$, along the tangent.", "c_vel"),
               T("The shadow moves with the $x$ part of that velocity:", "c_vel"),
               EQ("v(t) = -A\\omega\\sin\\omega t, \\quad v_{\\max} = A\\omega")], diagram="d_v"),
        slide("k03", "concepts", "The shadow's acceleration", 3,
              ("the peg's acceleration is centripetal: toward the centre, size Aω².", "which way does the shadow "
               "accelerate when x > 0? (Toward −x.)", "a = −ω²x: the SHM rule."),
              [T("The peg accelerates toward the centre at $A\\omega^2$.", "c_acc"),
               EQ("a(t) = -A\\omega^2\\cos\\omega t = -\\omega^2 x"),
               T("This is SHM: the disk's ω is the oscillator's ω.", "c_acc")], diagram="d_a"),

        slide("e1a", "example", "Example: a peg on a disk", 2,
              ("our example; the peg starts on the +x axis.", "how many radians in one turn? (2π.)",
               "ω from the turns per second."),
              [T(f"A peg is {p['A']} m from the centre of a disk turning counterclockwise at {p['f']} rev/s."),
               T("It starts on the $+x$ axis."),
               T("Find ω and the shadow's top speed and acceleration,"),
               T(f"and the shadow's position at $t$ = {p['t']} s.")], diagram="d_x"),
        slide("e1b", "example", "Example: solution", 4,
              ("the angle ωt is in radians: set the calculator to radians.", "is x at that time positive? (Yes: the "
               "peg is still in the first quarter turn.)", "ω = 2πf, then A, Aω, Aω²."),
              [EQ(f"\\omega = 2\\pi f = 2\\pi({p['f']}) = {p['w']}\\;\\mathrm{{rad/s}}", answer=True),
               EQ(f"v_{{\\max}} = A\\omega = ({p['A']})({p['w']}) = {p['vmax']}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"a_{{\\max}} = A\\omega^2 = ({p['A']})({p['w']})^2 = {p['amax']}\\;\\mathrm{{m/s}}^2", answer=True),
               EQ(f"x = ({p['A']})\\cos({p['ph']}) = ({p['A']})({p['cos']}) = {p['x']}\\;\\mathrm{{m}}", answer=True)]),

        slide("y01", "example", "Your turn: crossing the middle", 2,
              ("our own question, same disk.", "where is the peg when the shadow is at x = 0? (At the top.)",
               "a quarter of a turn."),
              [T(f"The same disk: $A$ = {p['A']} m, {p['f']} rev/s, peg starting on the $+x$ axis."),
               T("(a) When does the shadow first reach $x = 0$?"),
               T("(b) How fast, and which way, is it moving then?")]),
        slide("y02", "example", "Your turn: answer", 3,
              ("at the top, the peg's velocity is all along −x, so the shadow has the full speed.",
               "what is the shadow's acceleration then? (Zero: x = 0.)", "t = T/4; speed = v_max."),
              [EQ(f"T = \\frac{{1}}{{f}} = {p['T']}\\;\\mathrm{{s}}, \\quad t = \\frac{{T}}{{4}} = {p['t0']}\\;"
                  f"\\mathrm{{s}}", answer=True),
               EQ("\\omega t = \\frac{2\\pi}{T}\\cdot\\frac{T}{4} = \\frac{\\pi}{2}"),
               EQ(f"v = -A\\omega\\sin\\frac{{\\pi}}{{2}} = -{p['vmax']}\\;\\mathrm{{m/s}}", answer=True),
               T(f"It moves toward $-x$ at {p['vmax']} m/s, its top speed.")]),

        slide("z01", "close", "Summary", 2,
              ("next: pendulums.", "what plays the part of ω for the shadow? (The disk's angular velocity.)",
               "SHM = shadow of steady circular motion."),
              [T("The shadow of a peg in steady circular motion moves in SHM."),
               T("$x = A\\cos\\omega t$, $v = -A\\omega\\sin\\omega t$, $a = -A\\omega^2\\cos\\omega t$."),
               T("The disk's angular velocity is the oscillator's ω.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the section has no worked "
               "example, so the peg values are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe how the sine and cosine functions relate to the concepts of circular motion.",
                   "Describe the connection between simple harmonic motion and circular motion."],
                  slides,
                  [claim("c_peg", "The projection (shadow) of a point moving in a circle of radius A at constant "
                                  "angular velocity omega has position x = A cos(omega t)."),
                   claim("c_vel", "The shadow's velocity is the x component of the point's tangential velocity, "
                                  "v = -A omega sin(omega t), with v_max = A omega."),
                   claim("c_acc", "The shadow's acceleration is the x component of the centripetal acceleration, "
                                  "a = -A omega^2 cos(omega t) = -omega^2 x, so the shadow moves in SHM.")],
                  [drawing("d_x", "peg_shadow", "A peg on a turning disk and its shadow on the x axis.",
                           comp="$x = A\\cos\\omega t$"),
                   drawing("d_v", "peg_shadow", "The peg's velocity and the shadow's velocity.", show="v",
                           vec="$A\\omega$", comp="$v$"),
                   drawing("d_a", "peg_shadow", "The peg's centripetal acceleration and the shadow's acceleration.",
                           show="a", vec="$A\\omega^2$", comp="$a$")])
