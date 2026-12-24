"""11.3 Angular Momentum (OpenStax 11.3). Our own words and drawings. Book values come from
assets/up1/data/ch11.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "11.03"
TITLE = "Angular Momentum"
LU = "\\;\\mathrm{kg}\\cdot\\mathrm{m}^2\\mathrm{/s}"
TU = "\\;\\mathrm{N}\\cdot\\mathrm{m}"
IU = "\\;\\mathrm{kg}\\cdot\\mathrm{m}^2"


def _vec(v: float, unit: str) -> str:
    """A z-component as a signed multiple of k-hat, e.g. -7.5 x 10^8 k."""
    return f"({sci(v, 2)}\\,\\hat{{k}}){unit}"


def meteor() -> dict:
    """The book's Example 1: a 15.0 kg meteor at (25 km, 25 km) falls straight down (-j) at 2.0 km/s with an
    acceleration of 2.0 m/s^2 along -j. l = r x p = x p_y k; tau = r x F = x F_y k."""
    mt = data(11)["meteor"]
    x, y = mt["x_km"] * 1e3, mt["y_km"] * 1e3
    py = mt["m"] * mt["vy_kms"] * 1e3
    Fy = mt["m"] * mt["ay"]
    return {"x": g(mt["x_km"]), "y": g(mt["y_km"]), "m": sf(mt["m"], 3), "v": sf(abs(mt["vy_kms"]), 2),
            "a": sf(abs(mt["ay"]), 2), "xm": sci(x, 2), "py": sci(py, 2), "Fy": sf(Fy, 2),
            "l": _vec(x * py, LU), "tau": _vec(x * Fy, TU)}


def three() -> dict:
    """The book's Example 2: three particles in the xy-plane. l_z = x p_y - y p_x and tau_z = x F_y - y F_x for
    each; the totals are the sums (the book misprints three directions, see the data note)."""
    ps = data(11)["three"]
    rows = []
    for p in ps:
        px, py = p["m"] * p["vx"], p["m"] * p["vy"]
        rows.append({"x": g(p["x"]), "y": g(p["y"]), "m": g(p["m"]), "px": g(px), "py": g(py),
                     "Fx": g(p["Fx"]), "Fy": g(p["Fy"]),
                     "l": g(p["x"] * py - p["y"] * px), "t": g(p["x"] * p["Fy"] - p["y"] * p["Fx"]),
                     "v": f"{g(p['vx'])}\\hat{{i}}" if p["vx"] else f"{g(p['vy'])}\\hat{{j}}",
                     "F": f"{g(p['Fx'])}\\hat{{i}}" if p["Fx"] else f"{g(p['Fy'])}\\hat{{j}}"})
    L = sum(p["x"] * p["m"] * p["vy"] - p["y"] * p["m"] * p["vx"] for p in ps)
    tau = sum(p["x"] * p["Fy"] - p["y"] * p["Fx"] for p in ps)
    return {"rows": rows, "L": g(L), "tau": g(tau), "pts": ps}


def arm() -> dict:
    """The book's Example 3: a robot arm, a uniform 1.0 m, 2.0 kg rod turning about one end, with 1.0 kg forceps at
    the far end, reaches omega = 0.1 pi rad/s. (a) L; (b) L holding a 1.5 kg rock in the forceps; (c) the torque to
    reach omega from rest in 0.1 s without the rock. Our exercise: the same torque with the rock."""
    a = data(11)["robot_arm"]
    I_rod = a["m_arm"] * a["L"] ** 2 / 3
    I1 = I_rod + a["m_tool"] * a["L"] ** 2
    I2 = I1 + a["m_rock"] * a["L"] ** 2
    k = a["w_over_pi"]
    w = k * math.pi
    return {"L": sf(a["L"], 2), "ma": sf(a["m_arm"], 2), "mt": sf(a["m_tool"], 2), "mr": sf(a["m_rock"], 2),
            "k": g(k), "t": g(a["t"]), "Irod": sf(I_rod, 4), "I1": sf(I1, 4), "I2": sf(I2, 4),
            "L1k": sf(I1 * k, 4), "L2k": sf(I2 * k, 4), "L1": sf(I1 * w, 3), "L2": sf(I2 * w, 3),
            "t1k": sf(I1 * k / a["t"], 4), "t1": sf(I1 * w / a["t"], 3),
            "t2k": sf(I2 * k / a["t"], 4), "t2": sf(I2 * w / a["t"], 3)}


def spec() -> dict:
    mt, th, ar = meteor(), three(), arm()
    r1, r2, r3 = th["rows"]
    pts = th["pts"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("the turning partner of momentum.", "a spinning skater pulls in the "
              "arms: what happens? (Spins faster.)", "angular momentum = turning momentum."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("l for a particle, L for many particles and for a rigid body.", "what is p for a particle? (mv.)",
               "l = r × p."),
              [T("Find the angular momentum of a particle as a vector."),
               T("Add the angular momenta and torques of several particles."),
               T("Use $L = I\\omega$ for a rigid body on a fixed axis.")]),

        slide("k01", "concepts", "One particle", 3,
              ("measured about a chosen point O; change O and l changes.", "a particle moves straight at O: what is "
               "l? (Zero: sin φ = 0.)", "l = r × p, right-hand rule."),
              [EQ("\\vec{l} = \\vec{r} \\times \\vec{p}, \\quad l = rp\\sin\\varphi"),
               T("$\\vec{r}$: origin to particle; φ: angle from $\\vec{r}$ to $\\vec{p}$.", "c_def"),
               T("$x$ right, $y$ up, $+z$ ($\\hat{k}$) out of the page (right-hand rule).", "c_def"),
               T("Unit: $\\mathrm{kg}\\cdot\\mathrm{m}^2\\mathrm{/s}$.", "c_def")], diagram="d_one"),
        slide("k02", "concepts", "Torque changes l", 2,
              ("just as force changes momentum.", "no torque: what happens to l? (It stays the same.)",
               "dl/dt = τ."),
              [EQ("\\frac{d\\vec{l}}{dt} = \\sum\\vec{\\tau}, \\quad \\vec{\\tau} = \\vec{r}\\times\\vec{F}"),
               T("Like $d\\vec{p}/dt = \\sum\\vec{F}$.", "c_rate")]),
        slide("k03", "concepts", "Many particles", 2,
              ("add the l of each particle as vectors.", "do internal torques change L? (No: they cancel in pairs.)",
               "total L, total torque."),
              [EQ("\\vec{L} = \\sum_i \\vec{l}_i, \\quad \\frac{d\\vec{L}}{dt} = \\sum\\vec{\\tau}_{\\mathrm{ext}}"),
               T("In a plane: $l_z = xp_y - yp_x$, $\\tau_z = xF_y - yF_x$.", "c_sum"),
               T("$+z$ ($\\hat{k}$) out of the page: + counterclockwise, − clockwise.", "c_sum")]),
        slide("k04", "concepts", "A rigid body on a fixed axis", 2,
              ("every bit turns with the same ω.", "what is the turning partner of p = mv? (L = Iω.)", "L = Iω."),
              [EQ("L = I\\omega, \\quad \\frac{dL}{dt} = I\\alpha = \\sum\\tau"),
               T("$\\vec{L}$ points along the axis (right-hand rule).", "c_rigid")]),

        slide("e1a", "example", "Example 1: a falling meteor", 2,
              ("the book's example; the origin is where the observer stands.", "which way does r × p point here? "
               "(Into −z, by the right-hand rule.)", "only x times p_y survives."),
              [T(f"A {mt['m']} kg meteor at $(x, y) = ({mt['x']}, {mt['y']})$ km falls straight down at "
                 f"{mt['v']} km/s."),
               T(f"It speeds up at {mt['a']} m/s², straight down. Find $\\vec{{l}}$ and $\\vec{{\\tau}}$ about the origin.")],
              diagram="d_meteor"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("p has only a y part, so y does not enter.", "τ points the same way as l: does l grow or shrink? "
               "(It grows: the meteor speeds up.)", "l_z = x p_y; τ_z = x F_y."),
              [EQ(f"x = {mt['x']}\\;\\mathrm{{km}} = {mt['xm']}\\;\\mathrm{{m}}"),
               EQ(f"p_y = ({mt['m']})(-{mt['v']}\\times 10^3) = {mt['py']}\\;\\mathrm{{kg}}\\cdot\\mathrm{{m/s}}"),
               EQ(f"\\vec{{l}} = x p_y\\,\\hat{{k}} = ({mt['xm']})({mt['py']})\\,\\hat{{k}} = {mt['l']}", answer=True),
               EQ(f"F_y = ma_y = ({mt['m']})(-{mt['a']}) = {mt['Fy']}\\;\\mathrm{{N}}"),
               EQ(f"\\vec{{\\tau}} = x F_y\\,\\hat{{k}} = ({mt['xm']})({mt['Fy']})\\,\\hat{{k}} = {mt['tau']}",
                  answer=True)]),
        slide("e2a", "example", "Example 2: three particles", 2,
              ("the book's example; positions in m, masses in kg, v in m/s, F in N.", "which particle moves "
               "straight up? (Particle 1.)", "find each l and τ, then add."),
              [T(f"1: $({r1['x']}, {r1['y']})$, {r1['m']} kg, $\\vec{{v}} = {r1['v']}$, $\\vec{{F}} = {r1['F']}$"),
               T(f"2: $({r2['x']}, {r2['y']})$, {r2['m']} kg, $\\vec{{v}} = {r2['v']}$, $\\vec{{F}} = {r2['F']}$"),
               T(f"3: $({r3['x']}, {r3['y']})$, {r3['m']} kg, $\\vec{{v}} = {r3['v']}$, $\\vec{{F}} = {r3['F']}$"),
               T("Find the total $\\vec{L}$ and the total $\\vec{\\tau}$ about the origin.")], diagram="d_three"),
        slide("e2b", "example", "Example 2: angular momentum", 3,
              ("each line: x p_y minus y p_x.", "which particle gives a positive l? (Particle 3.)",
               "add the k parts."),
              [EQ(f"l_1 = ({r1['x']})({r1['py']}) - ({r1['y']})({r1['px']}) = {r1['l']}"),
               EQ(f"l_2 = ({r2['x']})({r2['py']}) - ({r2['y']})({r2['px']}) = {r2['l']}"),
               EQ(f"l_3 = ({r3['x']})({r3['py']}) - ({r3['y']})({r3['px']}) = {r3['l']}"),
               EQ(f"\\vec{{L}} = {th['L']}{LU}\\;\\hat{{k}}", answer=True)]),
        slide("e2c", "example", "Example 2: torque", 3,
              ("the same pattern with F in place of p.", f"positive total torque, L_z = {th['L']}: what happens? (L_z rises toward 0: "
               "L gets smaller at first.)", "τ_z = xF_y − yF_x."),
              [EQ(f"\\tau_1 = ({r1['x']})({r1['Fy']}) - ({r1['y']})({r1['Fx']}) = {r1['t']}"),
               EQ(f"\\tau_2 = ({r2['x']})({r2['Fy']}) - ({r2['y']})({r2['Fx']}) = {r2['t']}"),
               EQ(f"\\tau_3 = ({r3['x']})({r3['Fy']}) - ({r3['y']})({r3['Fx']}) = {r3['t']}"),
               EQ(f"\\vec{{\\tau}} = {th['tau']}{TU}\\;\\hat{{k}}", answer=True)]),
        slide("e3a", "example", "Example 3: a robot arm", 2,
              ("the book's example; the arm turns about one end.", "what is I of a rod about its end? (⅓ML².)",
               "add the point masses at the end."),
              [T(f"A uniform arm, {ar['L']} m and {ar['ma']} kg, turns about one end; {ar['mt']} kg forceps sit "
                 "at the far end."),
               T(f"It reaches $\\omega = {ar['k']}\\pi$ rad/s. Find $L$, (a) empty, (b) holding a {ar['mr']} kg "
                 "rock."),
               T(f"(c) What torque takes it from rest to this ω in {ar['t']} s, empty?")], diagram="d_arm"),
        slide("e3b", "example", "Example 3: solution", 3,
              (f"in numbers: {ar['L1']} and {ar['L2']} kg·m²/s; {ar['t1']} N·m.", "why is L bigger with the rock? "
               "(Bigger I, same ω.)", "L = Iω; τ = ΔL/Δt."),
              [EQ(f"I = \\tfrac{{1}}{{3}}({ar['ma']})({ar['L']})^2 + ({ar['mt']})({ar['L']})^2 = {ar['I1']}{IU}"),
               EQ(f"(a)\\;\\; L = ({ar['I1']})({ar['k']}\\pi) = {ar['L1k']}\\pi = {ar['L1']}{LU}", answer=True),
               EQ(f"(b)\\;\\; I = {ar['I1']} + ({ar['mr']})({ar['L']})^2 = {ar['I2']}, \\quad L = {ar['L2k']}\\pi = "
                  f"{ar['L2']}{LU}", answer=True),
               EQ(f"(c)\\;\\; \\tau = \\frac{{\\Delta L}}{{\\Delta t}} = \\frac{{{ar['L1k']}\\pi}}{{{ar['t']}}} = "
                  f"{ar['t1k']}\\pi = {ar['t1']}{TU}", answer=True)]),

        slide("y01", "example", "Your turn: the arm with the rock", 2,
              ("our follow-up to the book's example.", "more or less torque than when empty? (More: bigger I.)",
               "τ = ΔL/Δt."),
              [T(f"The same arm holds the {ar['mr']} kg rock."),
               T(f"What torque takes it from rest to $\\omega = {ar['k']}\\pi$ rad/s in {ar['t']} s?")]),
        slide("y02", "example", "Your turn: answer", 2,
              (f"in numbers: {ar['t2']} N·m.", "by what factor did τ grow? (The same factor as I.)", "τ = IΔω/Δt."),
              [EQ(f"\\tau = \\frac{{({ar['I2']})({ar['k']}\\pi)}}{{{ar['t']}}} = {ar['t2k']}\\pi = {ar['t2']}{TU}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: when no torque acts, L stays the same.", "what changes l? (Torque.)", "l = r × p; L = Iω."),
              [T("$\\vec{l} = \\vec{r}\\times\\vec{p}$, about a chosen origin."),
               T("$d\\vec{L}/dt = \\sum\\vec{\\tau}_{\\mathrm{ext}}$."),
               T("Rigid body, fixed axis: $L = I\\omega$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "meteor, three particles and robot arm; the exercise is our follow-up.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the vector nature of angular momentum.",
                   "Find the total angular momentum and torque about an origin of a system of particles.",
                   "Calculate the angular momentum of a rigid body rotating about a fixed axis.",
                   "Calculate the torque on a rigid body rotating about a fixed axis."],
                  slides,
                  [claim("c_def", "The angular momentum of a particle about an origin is l = r x p, magnitude "
                                  "r p sin(phi); unit kg m^2/s."),
                   claim("c_rate", "The rate of change of a particle's angular momentum equals the net torque on "
                                   "it, as dp/dt equals the net force."),
                   claim("c_sum", "The angular momentum of a system is the vector sum of the particles' angular "
                                  "momenta; only external torques change it. In a plane l_z = x p_y - y p_x."),
                   claim("c_rigid", "For a rigid body about a fixed axis, L = I omega along the axis and "
                                    "dL/dt = I alpha = net torque.")],
                  [drawing("d_one", "forces_xy", "Angular momentum of a particle about the origin O.",
                           forces=[[2.0, 1.2, 100, "$\\vec{p}$", 1, [math.degrees(math.atan2(1.2, 2.0)), "$\\varphi$"]]],
                           rays="$\\vec{r}$"),
                   drawing("d_meteor", "forces_xy", "The meteor falls straight down.",
                           forces=[[25, 25, -90, "$\\vec{p}$", -1]], rays="$\\vec{r}$",
                           xticks=[[25, "25 km"]], yticks=[[25, "25 km"]]),
                   drawing("d_three", "forces_xy", "Three particles and their momenta.",
                           forces=[[p["x"], p["y"], 90 if p["vy"] else 0, f"$\\vec{{p}}_{i + 1}$", 1]
                                   for i, p in enumerate(pts)], arrow_in=0.8,
                           xticks=[[v, g(v)] for v in sorted({p["x"] for p in pts})],
                           yticks=[[v, g(v)] for v in sorted({p["y"] for p in pts})]),
                   drawing("d_arm", "rod_axis", "The arm turns about one end; the forceps (and the rock) sit at "
                                                "the far end.", length=1.0, axis=0.0,
                           masses=[[1.0, "forceps"]], axis_label="axis")])
