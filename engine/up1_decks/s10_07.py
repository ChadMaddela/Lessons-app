"""10.7 Torque (OpenStax 10.7). Our own words and drawings. Book values come from assets/up1/data/ch10.json;
every number on a slide is computed below (each torque as the z-part of r x F)."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "10.07"
TITLE = "Torque"
TU = "\\;\\mathrm{N}\\cdot\\mathrm{m}"


def _tau(x: float, y: float, F: float, deg: float) -> float:
    """z-component of r x F for a force of size F at deg from +x, acting at (x, y)."""
    return x * F * math.sin(math.radians(deg)) - y * F * math.cos(math.radians(deg))


def _between(x: float, y: float, deg: float) -> float:
    """Signed angle from r to F, in (-180, 180] degrees."""
    a = deg - math.degrees(math.atan2(y, x))
    return (a + 180) % 360 - 180


def _dir(deg: float) -> str:
    """Words for a force direction given in degrees from +x."""
    deg %= 360
    axes = {0: "along +x", 90: "along +y", 180: "along −x", 270: "along −y"}
    if round(deg) in axes:
        return axes[round(deg)]
    if deg < 90:
        return f"{g(round(deg))}° above the +x axis"
    if deg < 180:
        return f"{g(round(180 - deg))}° above the −x axis"
    if deg < 270:
        return f"{g(round(deg - 180))}° below the −x axis"
    return f"{g(round(360 - deg))}° below the +x axis"


def four() -> dict:
    """The book's Example 1: four forces on a body pinned at the origin (40 N at (4, 0) up; 20 N at (0, -3) to
    the left; 30 N at (-5, 0), 53 degrees below the -x axis; 20 N at (0, 1), 60 degrees above the -x axis).
    tau = r F sin(theta), theta from r to F; the sum is the net torque. The book rounds 119.8 to 120."""
    fs = data(10)["four_forces"]
    rows, total = [], 0.0
    for k, f in enumerate(fs, 1):
        r = math.hypot(f["x"], f["y"])
        th = _between(f["x"], f["y"], f["deg"])
        t = _tau(f["x"], f["y"], f["F"], f["deg"])
        assert abs(t - r * f["F"] * math.sin(math.radians(th))) < 1e-9
        total += t
        rows.append({"k": k, "F": g(f["F"]), "x": g(f["x"]), "y": g(f["y"]), "r": g(r), "th": g(round(th)),
                     "t": g(round(t)), "dir": _dir(f["deg"])})
    return {"rows": rows, "net": sf(total, 3), "raw": fs,
            "sum": " + ".join(f"({rw['t']})" for rw in rows)}


def flywheel() -> dict:
    """The book's Example 2 as solved there: a flywheel of radius 0.5 m on a fixed axle; F1 = 20 N at the rim at
    150 degrees from r; F2 = 30 N at the rim, perpendicular, turning it clockwise; F3 = 30 N along a radius.
    (The book's figure text places F1 and F3 at the centre; its solution uses the rim.)"""
    w = data(10)["flywheel_forces"]
    r = w["r"]
    t1 = _tau(r, 0, w["F1"], w["deg1"])
    t2 = _tau(-r, 0, w["F2"], 90)
    t3 = _tau(0, r, w["F3"], 90)
    return {"r": g(r), "F1": g(w["F1"]), "F2": g(w["F2"]), "F3": g(w["F3"]), "d1": g(w["deg1"]),
            "t1": sf(t1, 2), "t2": sf(t2, 3), "t3": "0" if abs(t3) < 1e-9 else sf(t3, 2), "net": sf(t1 + t2 + t3, 2), "raw": w}


def wrench() -> dict:
    """Our own exercise (assumed values): an 80 N pull at 60 degrees to a 0.25 m wrench; tau = r F sin(theta) and
    the lever arm r sin(theta)."""
    w = data(10)["wrench_assumed"]
    s = math.sin(math.radians(w["deg"]))
    return {"r": sf(w["r"], 2), "F": g(w["F"]), "deg": g(w["deg"]), "sin": sf(s, 3), "t": sf(w["r"] * w["F"] * s, 3),
            "arm": sf(w["r"] * s, 3), "f90": sf(w["F"] * s, 3)}


def spec() -> dict:
    fo, fw, wr = four(), flywheel(), wrench()
    rw, raw = fo["rows"], fo["raw"]
    w = fw["raw"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("torque is the turning effect of a force.", "where do you push a door to "
              "open it easily? (Far from the hinges, straight on.)", "force × lever arm."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("size, sign, then the sum.", "push at the hinge: does the door turn? (No.)", "τ = rF sin θ."),
              [T("Find the size of a torque from the lever arm and the angle."),
               T("Give a torque its sign."), T("Add torques about one axis.")]),

        slide("k01", "concepts", "Torque", 3,
              ("three things matter: how hard, how far from the axis, at what angle.", "push straight at the hinge "
               "line: torque? (Zero: θ = 0.)", "τ = rF sin θ."),
              [EQ("\\tau = rF\\sin\\theta \\quad (\\mathrm{N}\\cdot\\mathrm{m})"),
               T("$r$: from the axis to where $F$ acts.", "c_tau"),
               T("θ: angle from $\\vec{r}$ to $\\vec{F}$, counterclockwise +; largest at 90°.", "c_tau")], diagram="d_lever"),
        slide("k02", "concepts", "The lever arm", 3,
              ("the lever arm is the shortest distance from the axis to the force's line.", "long wrench or short "
               "wrench for a stuck bolt? (Long: bigger lever arm.)", "τ = r⊥F."),
              [EQ("r_\\perp = r\\sin\\theta, \\quad \\tau = r_\\perp F"),
               T("Extend the line of the force; drop a perpendicular from the axis.", "c_tau")], diagram="d_perp"),
        slide("k03", "concepts", "Sign and direction", 3,
              ("torque is a vector along the axis, found with the right-hand rule.", "curl the fingers "
               "counterclockwise: thumb points? (Out of the page.)", "counterclockwise +, clockwise −."),
              [EQ("\\vec{\\tau} = \\vec{r}\\times\\vec{F}"),
               T("Counterclockwise: +. Clockwise: −.", "c_sign"),
               T("In the plane: $\\tau = xF_y - yF_x$.", "c_sign")], diagram="d_signs"),
        slide("k04", "concepts", "Net torque", 2,
              ("add the signed torques about one axis.", "can two torques cancel? (Yes: equal size, opposite "
               "sign.)", "sum with signs."),
              [EQ("\\tau_{\\mathrm{net}} = \\sum_i \\tau_i"),
               T("1) Put the origin on the axis. 2) Find θ for each force.", "c_net"),
               T("3) $\\tau = rF\\sin\\theta$ with its sign. 4) Add.", "c_net")]),

        slide("e1a", "example", "Example 1: four forces", 2,
              ("the book's four-force example; the body turns about the origin.", "which force turns it clockwise? "
               f"(F₂.)", "τ for each, then add."),
              [T("A body is pinned at $O$ (positions in m). Find each torque about $O$ and the net torque:")]
              + [T(f"$F_{rw_['k']}$ = {rw_['F']} N at ({rw_['x']}, {rw_['y']}), {rw_['dir']}.", level=1) for rw_ in rw]
              , diagram="d_four"),
        slide("e1b", "example", "Example 1: forces 1 and 2", 3,
              ("θ is measured from r to F; going clockwise makes it negative.", "why is τ₂ negative? (It turns the "
               "body clockwise.)", "rF sin θ with sign."),
              [EQ(f"\\tau_1 = ({rw[0]['r']})({rw[0]['F']})\\sin({rw[0]['th']}^\\circ) = {rw[0]['t']}{TU}"),
               EQ(f"\\tau_2 = ({rw[1]['r']})({rw[1]['F']})\\sin({rw[1]['th']}^\\circ) = {rw[1]['t']}{TU}")],
              diagram="d_four"),
        slide("e1c", "example", "Example 1: forces 3 and 4, and the net", 3,
              ("torques rounded to the nearest N·m, as the book does.", "which force does least? (F₄: short r, small angle.)",
               "add with signs."),
              [EQ(f"\\tau_3 = ({rw[2]['r']})({rw[2]['F']})\\sin({rw[2]['th']}^\\circ) = {rw[2]['t']}{TU}"),
               EQ(f"\\tau_4 = ({rw[3]['r']})({rw[3]['F']})\\sin({rw[3]['th']}^\\circ) = {rw[3]['t']}{TU}"),
               EQ(f"\\tau_{{\\mathrm{{net}}}} = {fo['sum']} = {fo['net']}{TU}", answer=True),
               T("Counterclockwise.")]),

        slide("e2a", "example", "Example 2: a flywheel", 2,
              ("the book's flywheel; all three forces act at the rim.", "which force gives no torque? (F₃: along "
               "the radius.)", "τ for each, then add."),
              [T(f"A flywheel of radius {fw['r']} m turns on a fixed axle."),
               T(f"$F_1$ = {fw['F1']} N at {fw['d1']}° from $\\vec{{r}}$; $F_2$ = {fw['F2']} N, at right angles, "
                 "clockwise;"),
               T(f"$F_3$ = {fw['F3']} N along a radius. Find the net torque.")], diagram="d_fly"),
        slide("e2b", "example", "Example 2: solution", 3,
              ("negative net: it turns clockwise.", "what if F₂ were removed? (+5 N·m, counterclockwise.)",
               "add with signs."),
              [EQ(f"\\tau_1 = ({fw['r']})({fw['F1']})\\sin {fw['d1']}^\\circ = {fw['t1']}{TU}"),
               EQ(f"\\tau_2 = -({fw['r']})({fw['F2']}) = {fw['t2']}{TU}"),
               EQ(f"\\tau_3 = {fw['t3']}\\;\\;(\\theta = 0)"),
               EQ(f"\\tau_{{\\mathrm{{net}}}} = {fw['t1']} + ({fw['t2']}) + {fw['t3']} = {fw['net']}{TU}", answer=True),
               T("Clockwise.")]),

        slide("y01", "example", "Your turn: a wrench", 2,
              ("our own exercise; the numbers are assumed.", "would pulling at 90° help? (Yes: sin 90° = 1.)",
               "rF sin θ, then r sin θ."),
              [T(f"You pull with {wr['F']} N on a {wr['r']} m wrench, at {wr['deg']}° to the handle."),
               T("Find the torque and the lever arm.")], diagram="d_lever"),
        slide("y02", "example", "Your turn: answer", 2,
              ("the lever arm is shorter than the handle.", f"what pull at 90° gives the same torque? ({wr['f90']} N.)",
               "τ = rF sin θ."),
              [EQ(f"\\tau = ({wr['r']})({wr['F']})({wr['sin']}) = {wr['t']}{TU}", answer=True),
               EQ(f"r_\\perp = ({wr['r']})({wr['sin']}) = {wr['arm']}\\;\\mathrm{{m}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: torque makes angular acceleration.", "what is the lever arm? (r sin θ.)", "rF sin θ, signed."),
              [T("$\\tau = rF\\sin\\theta = r_\\perp F$ (N·m)."), T("Counterclockwise +, clockwise −."),
               T("Net torque: add the signed torques.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "four forces and flywheel; the wrench exercise is ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    def arc(f) -> list | None:  # the angle the force makes with the nearer x-axis, when it is not on an axis
        a = f["deg"] % 360
        if a % 90 == 0:
            return None
        base = 180 if 90 < a < 270 else (0 if a < 90 else 360)
        return [base, f"${g(round(abs(a - base)))}^\\circ$"]
    forces = [[f["x"], f["y"], f["deg"], f"$F_{k}$", s, arc(f)] for k, (f, s) in enumerate(zip(raw, (1, -1, 1, 1)), 1)]
    ticks_x = sorted({f["x"] for f in raw if f["x"]})
    ticks_y = sorted({f["y"] for f in raw if f["y"]})
    return lesson(ID, TITLE,
                  ["Describe how the magnitude of a torque depends on the magnitude of the lever arm and the angle "
                   "the force vector makes with the lever arm.",
                   "Determine the sign (positive or negative) of a torque using the right-hand rule.",
                   "Calculate individual torques about a common axis and sum them to find the net torque."],
                  slides,
                  [claim("c_tau", "Torque about an axis: tau = r F sin(theta) = r_perp F, with r from the axis to "
                                  "the point of application and theta between r and F; unit N m."),
                   claim("c_sign", "Torque is the vector r x F; counterclockwise torques are positive and clockwise "
                                   "torques negative; in the plane tau = x F_y - y F_x."),
                   claim("c_net", "The net torque about an axis is the sum of the signed individual torques.")],
                  [drawing("d_lever", "lever_arm", "A force F at angle θ to the wrench r."),
                   drawing("d_perp", "lever_arm", "The lever arm: the perpendicular from O to the line of F.",
                           perp=True),
                   drawing("d_signs", "torque_signs", "Counterclockwise torque is positive, clockwise negative."),
                   drawing("d_four", "forces_xy", "Four forces on a body pinned at O (positions in metres).",
                           forces=forces, xticks=[[v, g(v)] for v in ticks_x], yticks=[[v, g(v)] for v in ticks_y]),
                   drawing("d_fly", "forces_xy", "The flywheel and the three forces at its rim.", circle=w["r"],
                           forces=[[w["r"], 0, w["deg1"], "$F_1$", 1, [0, f"${fw['d1']}^\\circ$"]],
                                   [-w["r"], 0, 90, "$F_2$", 1], [0, w["r"], 90, "$F_3$", -1]], arrow_in=0.8)])
