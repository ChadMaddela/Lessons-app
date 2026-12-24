"""10.9 Work and Power for Rotational Motion (OpenStax 10.9). Our own words and drawings. Book values come from
assets/up1/data/ch10.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "10.09"
TITLE = "Work and Power for Rotational Motion"
TU = "\\;\\mathrm{N}\\cdot\\mathrm{m}"
IU = "\\;\\mathrm{kg}\\cdot\\mathrm{m}^2"


def spin() -> dict:
    """The book's Example 1: a constant 12.0 N m torque on a body with I = 30.0 kg m^2, from rest, for eight
    turns. W = tau dtheta = K_B; omega_B = sqrt(2 W / I)."""
    s = data(10)["work_spin"]
    th = s["rev"] * 2 * math.pi
    W = s["tau"] * th
    return {"tau": sf(s["tau"], 3), "I": sf(s["I"], 3), "rev": g(s["rev"]), "th": sf(th, 3), "W": sf(W, 3),
            "w": sf(math.sqrt(2 * W / s["I"]), 3), "pi": g(2 * s["rev"])}


def pulley() -> dict:
    """The book's Example 2: a string on a pulley (R = 0.10 m, I = 2.5 x 10^-3 kg m^2), pulled with a steady 50.0 N;
    1.0 m unwinds from rest. theta = D / R; W = F R theta = F D; omega = sqrt(2 W / I)."""
    p = data(10)["pulley"]
    th = p["D"] / p["R"]
    W = p["F"] * p["R"] * th
    return {"F": sf(p["F"], 3), "R": sf(p["R"], 2), "I": sci(p["I"], 2), "D": sf(p["D"], 2), "th": g(th),
            "W": g(W), "w": g(round(math.sqrt(2 * W / p["I"]), 6))}


def boat() -> dict:
    """The book's Example 3: an engine delivers 9.0 x 10^4 W to a propeller at 300 rev/min; tau = P / omega.
    The book prints 2864.8 N m (from omega = 10 pi); the 2-figure data give 2.9 x 10^3 N m."""
    b = data(10)["boat"]
    w = b["rpm"] * 2 * math.pi / 60
    return {"P": sci(b["P"], 2), "rpm": g(b["rpm"]), "w": sf(w, 3), "tau": sci(b["P"] / w, 2),
            "book": g(b["book_tau"])}


def wind() -> dict:
    """The book's exercise: a constant torque of 500 kN m keeps a wind turbine at 6 rad/s; P = tau omega (the book
    prints no answer)."""
    w = data(10)["wind"]
    tau = w["tau_kNm"] * 1000
    return {"kNm": g(w["tau_kNm"]), "tau": sci(tau, 2), "w": g(w["w"]), "P": sci(tau * w["w"], 2),
            "MW": sf(tau * w["w"] / 1e6, 2)}


def spec() -> dict:
    sp_, pu, bo, wi = spin(), pulley(), boat(), wind()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a torque that turns a body through an angle does work on it.",
              "winding up a toy car: where does your work go? (Into its spin.)", "W = τΔθ."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("work, energy and power, now for turning.", "what is the rotation version of F·d? (τ·Δθ.)",
               "same ideas, rotation letters."),
              [T("Find the work done by a torque."), T("Use work and energy to find ω."),
               T("Find the power from torque and ω.")]),

        slide("k01", "concepts", "Work done by a torque", 3,
              ("a force at the rim moves along an arc r dθ, so its work is F r dθ = τ dθ.", "a torque but no "
               "turning: any work? (No.)", "W = τΔθ (radians)."),
              [EQ("dW = \\Big(\\sum_i \\tau_i\\Big)\\,d\\theta"),
               EQ("W = \\int_{\\theta_A}^{\\theta_B} \\Big(\\sum_i \\tau_i\\Big)\\,d\\theta"),
               T("Constant torque: $W = \\tau\\,\\Delta\\theta$, θ in radians.", "c_work")], diagram="d_push"),
        slide("k02", "concepts", "Work and kinetic energy", 3,
              ("the net work changes the rotational kinetic energy.", "negative work: speeds up or slows down? "
               "(Slows down.)", "W = ΔK."),
              [EQ("W_{AB} = \\tfrac{1}{2}I\\omega_B^2 - \\tfrac{1}{2}I\\omega_A^2"),
               T("Steps: find each torque; find its work; set the total equal to ΔK.", "c_wke")]),
        slide("k03", "concepts", "Power", 2,
              ("power is how fast work is done.", "same torque, twice the ω: power? (Twice.)", "P = τω."),
              [EQ("P = \\frac{dW}{dt} = \\tau\\,\\omega \\quad (\\mathrm{W})"),
               T("Straight-line partner: $P = \\vec{F}\\cdot\\vec{v}$.", "c_power")]),
        slide("k04", "concepts", "Rotation and straight-line partners", 3,
              ("the whole chapter in one table.", "what is the partner of ΣF = ma? (Στ = Iα.)", "swap the letters."),
              [EQ("I \\leftrightarrow m, \\quad K = \\tfrac{1}{2}I\\omega^2 \\leftrightarrow \\tfrac{1}{2}mv^2"),
               EQ("\\sum\\tau = I\\alpha \\leftrightarrow \\sum F = ma"),
               EQ("W = \\int\\tau\\,d\\theta \\leftrightarrow \\int F\\,dx, \\quad P = \\tau\\omega \\leftrightarrow Fv")]),

        slide("e1a", "example", "Example 1: eight turns", 2,
              ("the book's example; it starts from rest.", f"how many radians in {sp_['rev']} turns? ({sp_['pi']}π.)",
               "W = τΔθ, then W = ΔK."),
              [T(f"A steady torque of {sp_['tau']} N·m turns a body with $I = {sp_['I']}{IU}$."),
               T(f"It starts at rest. Find ω after {sp_['rev']} turns.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("all the work becomes rotational kinetic energy.", "double the torque: ω? (√2 times.)", "W = ½Iω²."),
              [EQ(f"\\Delta\\theta = {sp_['pi']}\\pi = {sp_['th']}\\;\\mathrm{{rad}}"),
               EQ(f"W = \\tau\\Delta\\theta = ({sp_['tau']})({sp_['th']}) = {sp_['W']}\\;\\mathrm{{J}}"),
               EQ("W = \\tfrac{1}{2}I\\omega^2 - 0"),
               EQ(f"\\omega = \\sqrt{{\\frac{{2W}}{{I}}}} = \\sqrt{{\\frac{{2({sp_['W']})}}{{{sp_['I']}}}}} = "
                  f"{sp_['w']}\\;\\mathrm{{rad/s}}", answer=True)]),

        slide("e2a", "example", "Example 2: a pulley", 2,
              ("the book's pulley; the string does not slip.", f"how far does the rim turn when {pu['D']} m of string "
               f"comes off? ({pu['D']} m of arc.)", "θ = D/R."),
              [T(f"A string wound on a pulley (radius {pu['R']} m, $I = {pu['I']}{IU}$) is pulled down with "
                 f"{pu['F']} N."),
               T(f"It starts at rest. Find ω when {pu['D']} m of string has unwound.")], diagram="d_pulley"),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the axle force does no work: it does not move.", "is W = FD a coincidence? (No: Rθ = D.)",
               "W = FRθ = FD."),
              [EQ(f"\\theta = \\frac{{D}}{{R}} = \\frac{{{pu['D']}}}{{{pu['R']}}} = {pu['th']}\\;\\mathrm{{rad}}"),
               EQ(f"W = (FR)\\theta = FD = ({pu['F']})({pu['D']}) = {pu['W']}\\;\\mathrm{{J}}"),
               EQ("W = \\tfrac{1}{2}I\\omega^2 - 0"),
               EQ(f"\\omega = \\sqrt{{\\frac{{2({pu['W']})}}{{{pu['I']}}}}} = {pu['w']}\\;\\mathrm{{rad/s}}", answer=True)]),

        slide("e3a", "example", "Example 3: a boat propeller", 2,
              ("the book's boat engine.", "faster spin for the same power: more or less torque? (Less.)",
               "τ = P/ω."),
              [T(f"A boat engine delivers ${bo['P']}$ W to the propeller at {bo['rpm']} rpm."),
               T("Find the torque on the propeller shaft.")]),
        slide("e3b", "example", "Example 3: solution", 2,
              (f"the book prints {bo['book']} N·m; two-figure data give two figures.", "what unit is W/(rad/s)? "
               "(N·m.)", "τ = P/ω."),
              [EQ(f"\\omega = ({bo['rpm']})\\frac{{2\\pi}}{{60}} = {bo['w']}\\;\\mathrm{{rad/s}}"),
               EQ(f"\\tau = \\frac{{P}}{{\\omega}} = \\frac{{{bo['P']}}}{{{bo['w']}}} = {bo['tau']}{TU}", answer=True)]),

        slide("y01", "example", "Your turn: a wind turbine", 2,
              ("the book's exercise; it prints no answer.", "change kN·m to N·m first? (Yes: × 1000.)", "P = τω."),
              [T(f"A steady torque of {wi['kNm']} kN·m keeps a wind turbine turning at {wi['w']} rad/s."),
               T("What power does it take?")]),
        slide("y02", "example", "Your turn: answer", 1,
              (f"that is {wi['MW']} MW.", "where does that power go? (Into the generator.)", "P = τω."),
              [EQ(f"P = \\tau\\omega = ({wi['tau']})({wi['w']}) = {wi['P']}\\;\\mathrm{{W}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("end of the chapter.", "what is the rotation version of P = Fv? (P = τω.)", "τΔθ, ΔK, τω."),
              [T("$W = \\tau\\,\\Delta\\theta$ (constant torque)."), T("$W = \\Delta K = \\Delta(\\tfrac{1}{2}I\\omega^2)$."),
               T("$P = \\tau\\omega$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "eight turns, pulley and boat propeller; the exercise is the book's wind turbine.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Use the work-energy theorem to analyze rotation to find the work done on a system when it is "
                   "rotated about a fixed axis for a finite angular displacement.",
                   "Solve for the angular velocity of a rotating rigid body using the work-energy theorem.",
                   "Find the power delivered to a rotating rigid body given the applied torque and angular velocity.",
                   "Summarize the rotational variables and equations and relate them to their translational "
                   "counterparts."],
                  slides,
                  [claim("c_work", "The work done by torques is W = integral of the net torque d theta; for a "
                                   "constant torque W = tau Delta theta."),
                   claim("c_wke", "Work-energy theorem for rotation: the net work equals the change in rotational "
                                  "kinetic energy, (1/2) I omega_B^2 - (1/2) I omega_A^2."),
                   claim("c_power", "The power delivered by a torque is P = tau omega, the partner of P = F v.")],
                  [drawing("d_push", "spinner", "A push at the rim turns the body through dθ.",
                           force=[0, "$\\vec{F}$"], radius="$r$", radius_deg=0, omega=["$d\\theta$", 1]),
                   drawing("d_pulley", "pulley_pull", "The string is pulled down; the pulley turns.")])
