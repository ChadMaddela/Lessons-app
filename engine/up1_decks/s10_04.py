"""10.4 Relating Angular and Translational Quantities (OpenStax 10.4). Our own words and drawings. Book values
come from assets/up1/data/ch10.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "10.04"
TITLE = "Relating Angular and Translational Quantities"


def centrifuge() -> dict:
    """The book's Example 1: a centrifuge of radius 20 cm at 1.0 x 10^4 rpm stops steadily in 30.0 s; at t = 29.0 s
    find the tip's total acceleration. alpha = -omega0 / T; a_t = r alpha; omega(t); a_c = v^2 / r. The book
    rounds omega(29 s) to 35.1 rad/s (exactly omega0 / 30 = 34.9) and prints a_c = 245.0 m/s^2."""
    c = data(10)["centrifuge"]
    w0 = c["rpm"] * 2 * math.pi / 60
    a = -w0 / c["t_stop"]
    w = w0 + a * c["t"]
    v = c["r"] * w
    ac, at = v ** 2 / c["r"], c["r"] * a
    tot = math.hypot(ac, at)
    return {"r": sf(c["r"], 2), "rcm": g(c["r"] * 100), "rpm": sci(c["rpm"], 2), "T": sf(c["t_stop"], 3),
            "t": sf(c["t"], 3), "w0": sf(w0, 4), "a": sf(a, 3), "at": sf(at, 3), "aw": sf(a * c["t"], 5),
            "w": sf(w, 3), "v": sf(v, 3), "ac": sf(ac, 3), "tot": sf(tot, 3), "ang": sf(math.degrees(math.atan2(-at, ac)), 2), "at_abs": sf(abs(at), 3),
            "book": sf(c["book_ac"], 4)}


def line() -> dict:
    """Our own follow-up to 10.3 Example 1: the reel (radius 4.50 cm) at omega = 110 x 2.00 rad/s with alpha = 110
    rad/s^2. Line speed v = r omega, its rate of change a_t = r alpha, and line let out s = r theta."""
    r = data(10)["reel"]
    R = r["r_cm"] / 100
    w = r["alpha"] * r["t"]
    th = 0.5 * r["alpha"] * r["t"] ** 2
    return {"rcm": sf(r["r_cm"], 3), "r": sf(R, 3), "a": g(r["alpha"]), "t": sf(r["t"], 3), "w": sf(w, 3),
            "th": sf(th, 3), "v": sf(R * w, 3), "at": sf(R * r["alpha"], 3), "s": sf(R * th, 3)}


def boy() -> dict:
    """The book's exercise: a merry-go-round of radius 5 m speeds up steadily from rest to 5 rad/s in 20 s; the
    distance the boy at the edge travels is s = r theta with theta = omega_bar t (the book prints no answer)."""
    b = data(10)["merry_boy"]
    a = b["w"] / b["t"]
    th = 0.5 * b["w"] * b["t"]
    return {"r": g(b["r"]), "w": g(b["w"]), "t": g(b["t"]), "a": g(a), "th": g(th), "s": g(b["r"] * th)}


def spec() -> dict:
    ce, ln, by = centrifuge(), line(), boy()
    slides = [
        slide("s01", "intro", TITLE, 2, ("each point of a turning body moves on a circle; its speed depends on "
              "its radius.", "on a spinning record, does the edge or the centre move faster? (The edge.)",
              "multiply by r."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("link ω and α to the speed and acceleration of a point.", "what do you multiply by? (The radius.)",
               "angle to distance: × r."),
              [T("Match each straight-line equation with its rotation partner."),
               T("Find the distance, speed and acceleration of a point on a turning body.")]),

        slide("k01", "concepts", "Partners", 3,
              ("every straight-line quantity has a rotation partner.", "what is the partner of a? (α.)",
               "x→θ, v→ω, a→α."),
              [T("$x \\leftrightarrow \\theta$, $v \\leftrightarrow \\omega$, $a \\leftrightarrow \\alpha$.", "c_pair"),
               EQ("v_f = v_0 + at \\;\\leftrightarrow\\; \\omega_f = \\omega_0 + \\alpha t"),
               EQ("x_f = x_0 + v_0 t + \\tfrac{1}{2}at^2 \\;\\leftrightarrow\\; \\theta_f = \\theta_0 + \\omega_0 t + "
                  "\\tfrac{1}{2}\\alpha t^2")]),
        slide("k02", "concepts", "From angle to distance", 3,
              ("multiply by the radius; angles must be in radians.", "a point twice as far out: speed? (Twice.)",
               "× r."),
              [EQ("s = r\\theta, \\quad v_t = r\\omega, \\quad a_t = r\\alpha"),
               T("$a_t$ changes the speed; it points along the circle.", "c_link"),
               T("Use radians.", "c_link")], diagram="d_two"),
        slide("k03", "concepts", "Centripetal and total acceleration", 3,
              ("turning the velocity needs a_c toward the centre, even at steady speed.", "steady spin: is there any "
               "acceleration? (Yes: a_c.)", "a_c turns v; a_t changes its size."),
              [EQ("a_c = \\frac{v_t^2}{r} = r\\omega^2"),
               EQ("\\vec{a} = \\vec{a}_c + \\vec{a}_t, \\quad a = \\sqrt{a_c^2 + a_t^2}"),
               T("$a_c$ and $a_t$ are at right angles.", "c_total")], diagram="d_circ"),
        slide("k04", "concepts", "Two cases", 2,
              ("steady spin or changing spin.", "a wheel slowing down: which way is a_t? (Backward, against v.)",
               "α = 0: only a_c."),
              [T("Steady spin, $\\alpha = 0$: $a = a_c$, toward the centre.", "c_total"),
               T("Changing spin: $a_t$ too; $\\vec{a}$ tilts off the centre line.", "c_total")]),

        slide("e1a", "example", "Example 1: a centrifuge slowing down", 2,
              ("the book's centrifuge; it is switched off and slows steadily.", "near the end, is a_c large or "
               "small? (Still large: ω is not zero yet.)", "α, then ω, then a_c and a_t."),
              [T(f"A centrifuge of radius {ce['rcm']} cm spins at ${ce['rpm']}$ rpm."),
               T(f"It slows steadily and stops in {ce['T']} s."),
               T(f"Find the total acceleration of its tip at $t$ = {ce['t']} s, and its direction.")],
              diagram="d_cent"),
        slide("e1b", "example", "Example 1: α and ω", 3,
              ("rpm to rad/s, then constant-α equations.", "why is a_t negative? (It slows down.)",
               "α = Δω/Δt; ω = ω₀ + αt."),
              [EQ(f"\\omega_0 = ({ce['rpm']})\\frac{{2\\pi}}{{60}} = {ce['w0']}\\;\\mathrm{{rad/s}}"),
               EQ(f"\\alpha = \\frac{{0 - {ce['w0']}}}{{{ce['T']}}} = {ce['a']}\\;\\mathrm{{rad/s}}^2"),
               EQ(f"a_t = r\\alpha = ({ce['r']})({ce['a']}) = {ce['at']}\\;\\mathrm{{m/s}}^2"),
               EQ(f"\\omega = {ce['w0']} + ({ce['a']})({ce['t']}) = {ce['w']}\\;\\mathrm{{rad/s}}")]),
        slide("e1c", "example", "Example 1: total acceleration", 3,
              (f"the book's ω here is slightly too high, so it prints a_c = {ce['book']} m/s².", "is the tilt large? "
               "(No: a_c is far bigger.)", "Pythagoras, then the angle."),
              [EQ(f"v_t = r\\omega = ({ce['r']})({ce['w']}) = {ce['v']}\\;\\mathrm{{m/s}}"),
               EQ(f"a_c = \\frac{{v_t^2}}{{r}} = \\frac{{({ce['v']})^2}}{{{ce['r']}}} = {ce['ac']}\\;\\mathrm{{m/s}}^2"),
               EQ(f"a = \\sqrt{{({ce['ac']})^2 + ({ce['at']})^2}} = {ce['tot']}\\;\\mathrm{{m/s}}^2", answer=True),
               EQ(f"\\varphi = \\tan^{{-1}}\\frac{{|a_t|}}{{a_c}} = \\tan^{{-1}}\\frac{{{ce['at_abs']}}}{{{ce['ac']}}} = "
                  f"{ce['ang']}^\\circ", answer=True),
               T("φ is measured from the line to the centre, toward the back (clockwise side).")]),

        slide("e2a", "example", "Example 2: the fishing line", 2,
              ("our own follow-up to the reel of 10.3, which turns at 110 rad/s² for 2.00 s.", "will the line move "
               "faster than the reel's ω? (Different units: m/s against rad/s.)", "× r."),
              [T(f"The reel of 10.3 Example 1 has radius {ln['rcm']} cm; after {ln['t']} s, ω = {ln['w']} rad/s."),
               T("Find the line's speed and its rate of speeding up then."),
               T(f"How much line has gone out (θ = {ln['th']} rad)?")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the line moves with the rim of the reel.", "double the radius: line speed? (Double.)", "× r."),
              [EQ(f"v = r\\omega = ({ln['r']})({ln['w']}) = {ln['v']}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"a_t = r\\alpha = ({ln['r']})({ln['a']}) = {ln['at']}\\;\\mathrm{{m/s}}^2", answer=True),
               EQ(f"s = r\\theta = ({ln['r']})({ln['th']}) = {ln['s']}\\;\\mathrm{{m}}", answer=True)]),

        slide("y01", "example", "Your turn: a merry-go-round", 2,
              ("the book's exercise; it prints no answer.", "first find what? (The angle.)", "θ, then s = rθ."),
              [T(f"A boy is at the edge of a merry-go-round of radius {by['r']} m, at rest."),
               T(f"It speeds up steadily to {by['w']} rad/s in {by['t']} s."),
               T("How far does the boy travel?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("average ω times time gives the angle.", f"how many radians? ({by['th']} rad.)", "s = rθ."),
              [EQ(f"\\theta = \\bar{{\\omega}}\\,t = \\frac{{0 + {by['w']}}}{{2}}({by['t']}) = {by['th']}\\;\\mathrm{{rad}}"),
               EQ(f"s = r\\theta = ({by['r']})({by['th']}) = {by['s']}\\;\\mathrm{{m}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: kinetic energy of rotation.", "what is the acceleration of steady spin? (a_c.)", "× r."),
              [T("$s = r\\theta$, $v_t = r\\omega$, $a_t = r\\alpha$ (radians)."),
               T("$a_c = v_t^2/r$ toward the centre."), T("$a = \\sqrt{a_c^2 + a_t^2}$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example is the book's "
               "centrifuge; the fishing-line follow-up is ours; the exercise is the book's merry-go-round.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Given the linear kinematic equation, write the corresponding rotational kinematic equation.",
                   "Calculate the linear distances, velocities, and accelerations of points on a rotating system "
                   "given the angular velocities and accelerations."],
                  slides,
                  [claim("c_pair", "Each translational quantity has a rotational partner: x-theta, v-omega, a-alpha, "
                                   "and the kinematic equations correspond."),
                   claim("c_link", "For a point at radius r: s = r theta, v_t = r omega, a_t = r alpha, angles in "
                                   "radians."),
                   claim("c_total", "Centripetal acceleration a_c = v_t^2 / r points to the centre; with angular "
                                    "acceleration the total acceleration is a_c + a_t, magnitude sqrt(a_c^2 + a_t^2).")],
                  [drawing("d_two", "spinner", "Points farther out move faster.",
                           points=[[0.45, 40, "$r_1$"], [0.9, 40, "$r_2$"]], omega=["$\\omega$", 1], radius=""),
                   drawing("d_circ", "circular", "A point speeding up on a circle: a_c inward, a_t along the path.",
                           tangential=True, t_label="$\\vec{a}_t$"),
                   drawing("d_cent", "spinner", "The centrifuge turns counterclockwise and is slowing down.",
                           points=[[1.0, 60, "tip"]], omega=["$\\omega$", 1], alpha=["$\\alpha$", -1],
                           radius="$r$")])
