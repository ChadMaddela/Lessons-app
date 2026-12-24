"""11.5 Precession of a Gyroscope (OpenStax 11.5). Our own words and drawings. Book values come from
assets/up1/data/ch11.json (the Moon's mass and radius from ch13.json); every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, sci, slide
from engine.up1_decks.common import gnum as g

ID = "11.05"
TITLE = "Precession of a Gyroscope"
IU = "\\;\\mathrm{kg}\\cdot\\mathrm{m}^2"


def gyro() -> dict:
    """The book's example: a 0.3 kg disk of radius 5.0 cm spins at 20 rev/s; its centre of mass is 5.0 cm from the
    pivot. I = M R^2 / 2; omega_P = r M g / (I omega); T_P = 2 pi / omega_P (the book rounds 2.01 s to 2.0 s)."""
    gy = data(11)["gyro"]
    G = data(11)["g"]
    R, r = gy["R_cm"] / 100, gy["r_cm_cm"] / 100
    I = 0.5 * gy["m"] * R ** 2
    w = gy["rev_s"] * 2 * math.pi
    tau = r * gy["m"] * G
    wp = tau / (I * w)
    return {"m": sf(gy["m"], 1), "Rcm": sf(gy["R_cm"], 2), "R": sf(R, 2), "rcm": sf(gy["r_cm_cm"], 2), "r": sf(r, 2),
            "rev": g(gy["rev_s"]), "g": g(G), "I": sci(I, 3), "w": sf(w, 4), "tau": sf(tau, 3),
            "L": sf(I * w, 3), "wp": sf(wp, 3), "T": sf(2 * math.pi / wp, 3), "book": sf(gy["book_T"], 2),
            "rev2": g(2 * gy["rev_s"]), "wp2": sf(wp / 2, 3), "T2": sf(4 * math.pi / wp, 3)}


def moon() -> dict:
    """The book's exercise: a gyroscope precesses at 5.0 rad/s on Earth; the same gyroscope (same spin) on the
    Moon. omega_P = r M g / (I omega) is proportional to g; g_Moon = G M / R^2 from the chapter 13 Moon data
    (the book prints no answer)."""
    w = data(11)["gyro_moon"]["w_earth"]
    G = data(11)["g"]
    c13 = data(13)
    mo = c13["moon"]
    gm = c13["G"] * mo["mass_kg"] / mo["radius_m"] ** 2
    return {"we": sf(w, 2), "g": g(G), "GG": sci(c13["G"], 3), "M": sci(mo["mass_kg"], 3),
            "Rm": sci(mo["radius_m"], 2), "gm": sf(gm, 2), "wm": sf(w * gm / G, 2)}


def spec() -> dict:
    gy, mo = gyro(), moon()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a spinning top leans but does not fall; its axis slowly circles.",
              "what would a top do if it were not spinning? (Fall over.)", "spin turns falling into circling."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("gravity's torque changes the direction of L, not its size.", "what changes L? (Torque.)",
               "τ sideways ⇒ L swings sideways."),
              [T("Explain why a spinning gyroscope precesses instead of falling."),
               T("Find the precession rate $\\omega_P$ and its period.")]),

        slide("k01", "concepts", "A gyroscope on a pivot", 3,
              ("the weight pulls down at the centre of mass, r from the pivot.", "which way does the torque point? "
               "(Sideways: into the page here.)", "τ = r × Mg, at right angles to L."),
              [T("One end of the spinning axle rests on a pivot.", "c_torque"),
               EQ("\\vec{\\tau} = \\vec{r}\\times M\\vec{g}, \\quad \\tau = rMg"),
               T("$\\vec{\\tau}$ is horizontal, at right angles to $\\vec{L}$.", "c_torque")], diagram="d_side"),
        slide("k02", "concepts", "L changes direction", 3,
              ("dL is at right angles to L, so L swings around; its size stays the same.", "does the gyroscope fall? "
               "(No: its axis swings round the pivot.)", "dL ⟂ L: turning, not growing."),
              [EQ("d\\vec{L} = \\vec{\\tau}\\,dt"),
               T("$d\\vec{L}$ is at right angles to $\\vec{L}$: only its direction changes.", "c_prec"),
               T("The axle sweeps a horizontal circle: precession.", "c_prec")], diagram="d_top"),
        slide("k03", "concepts", "The precession rate", 3,
              ("the angle swept is dL over L.", "spin it faster: precession faster or slower? (Slower: L is larger.)",
               "ω_P = rMg / (Iω)."),
              [EQ("d\\phi = \\frac{dL}{L} = \\frac{\\tau\\,dt}{L}"),
               EQ("\\omega_P = \\frac{d\\phi}{dt} = \\frac{\\tau}{L} = \\frac{rMg}{I\\omega}"),
               T("Holds when the spin is fast ($\\omega_P \\ll \\omega$).", "c_rate")]),

        slide("e1a", "example", "Example: a gyroscope", 2,
              ("the book's example; the disk is solid.", "what is I for a solid disk? (½MR².)", "I, ω, then ω_P."),
              [T(f"A {gy['m']} kg disk, radius {gy['Rcm']} cm, spins at {gy['rev']} rev/s."),
               T(f"Its centre of mass is {gy['rcm']} cm from the pivot."),
               T("Find the precession rate and the time for one circle.")], diagram="d_side"),
        slide("e1b", "example", "Example: solution", 4,
              (f"the book rounds the period to {gy['book']} s.", "is ω_P much smaller than ω? (Yes, so the formula "
               "holds.)", "ω_P = rMg / (Iω)."),
              [EQ(f"I = \\tfrac{{1}}{{2}}MR^2 = \\tfrac{{1}}{{2}}({gy['m']})({gy['R']})^2 = {gy['I']}{IU}"),
               EQ(f"\\omega = ({gy['rev']})(2\\pi) = {gy['w']}\\;\\mathrm{{rad/s}}"),
               EQ(f"\\omega_P = \\frac{{({gy['r']})({gy['m']})({gy['g']})}}{{({gy['I']})({gy['w']})}} = "
                  f"{gy['wp']}\\;\\mathrm{{rad/s}}", answer=True),
               EQ(f"T_P = \\frac{{2\\pi}}{{\\omega_P}} = \\frac{{2\\pi}}{{{gy['wp']}}} = {gy['T']}\\;\\mathrm{{s}}",
                  answer=True)]),

        slide("e2", "example", "Example 2: spin it faster", 3,
              ("our follow-up: double the spin, double L, half the precession rate.", "what happens as the spin "
               "dies down? (Precession speeds up, then it falls.)", "ω_P ∝ 1/ω."),
              [T(f"The same gyroscope now spins at {gy['rev2']} rev/s."),
               EQ(f"\\omega_P = \\frac{{rMg}}{{I(2\\omega)}} = \\frac{{{gy['wp']}}}{{2}} = {gy['wp2']}\\;\\mathrm{{rad/s}}",
                  answer=True),
               EQ(f"T_P = \\frac{{2\\pi}}{{{gy['wp2']}}} = {gy['T2']}\\;\\mathrm{{s}}", answer=True)]),

        slide("y01", "example", "Your turn: on the Moon", 2,
              ("the book's exercise; it prints no answer. The Moon's data are from chapter 13.", "weaker gravity: "
               "faster or slower precession? (Slower.)", "ω_P ∝ g."),
              [T(f"A gyroscope precesses at {mo['we']} rad/s on Earth."),
               T("The same gyroscope, spinning as fast, is taken to the Moon. Find its precession rate there."),
               T(f"Moon: $M = {mo['M']}$ kg, $R = {mo['Rm']}$ m.")]),
        slide("y02", "example", "Your turn: answer", 3,
              ("only g changes; r, M, I and ω stay.", f"what is g on the Moon? ({mo['gm']} m/s².)",
               "scale ω_P by g."),
              [EQ(f"g_M = \\frac{{GM}}{{R^2}} = \\frac{{({mo['GG']})({mo['M']})}}{{({mo['Rm']})^2}} = "
                  f"{mo['gm']}\\;\\mathrm{{m/s}}^2"),
               EQ(f"\\omega_P = ({mo['we']})\\frac{{{mo['gm']}}}{{{mo['g']}}} = {mo['wm']}\\;\\mathrm{{rad/s}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("this ends angular momentum; next: static equilibrium.", "what sets the precession rate? "
               "(rMg / (Iω).)", "τ ⟂ L ⇒ L swings around."),
              [T("Gravity's torque is at right angles to $\\vec{L}$."),
               T("$\\vec{L}$ changes direction, not size: precession."),
               T("$\\omega_P = rMg / (I\\omega)$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example is the book's "
               "gyroscope; example 2 is our follow-up; the exercise is the book's Moon question.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the physical processes behind the precession of a gyroscope.",
                   "Calculate the precessional angular velocity of a gyroscope."],
                  slides,
                  [claim("c_torque", "For a gyroscope resting on a pivot, gravity's torque r x Mg is horizontal and "
                                     "perpendicular to the angular momentum."),
                   claim("c_prec", "Because dL = tau dt is perpendicular to L, L changes direction but not size, and "
                                   "the axle sweeps a horizontal circle: precession."),
                   claim("c_rate", "The precession angular velocity is omega_P = tau / L = r M g / (I omega), valid "
                                   "when the spin is fast.")],
                  [drawing("d_side", "gyro_side", "A spinning gyroscope with one end of its axle on a pivot."),
                   drawing("d_top", "gyro_top", "Seen from above: dL is at right angles to L, so L swings round.")])
