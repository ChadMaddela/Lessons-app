"""15.5 Pendulums (OpenStax 15.5). Our own words and drawings. Book values come from assets/up1/data/ch15.json
(the clock pendulum under "own" is ours); every number on a slide is computed below. The book's beam example
puts the pivot-to-centre-of-mass distance into I = M L^2 / 3 and gets a beam four times too long; the correct
length is computed here and the book's value is named in the notes."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "15.05"
TITLE = "Pendulums"
TU = "\\;\\mathrm{N}\\cdot\\mathrm{m}"


def small() -> dict:
    """How close sin(theta) is to theta (in radians) at the book's 15 degree limit."""
    deg = data(15)["small_angle_deg"]
    th = math.radians(deg)
    return {"deg": g(deg), "th": sf(th, 3), "sin": sf(math.sin(th), 3), "pc": sf(100 * (th - math.sin(th)) /
                                                                               math.sin(th), 2)}


def measure_g() -> dict:
    """The book's example: L = 75.000 cm, T = 1.7357 s; g = 4 pi^2 L / T^2 (the book: 9.8281 m/s^2)."""
    p = data(15)["pendulum_g"]
    L = p["L_cm"] / 100
    return {"Lcm": f"{p['L_cm']:.3f}", "L": f"{L:.5f}", "T": f"{p['T']:.4f}", "g": sf(4 * math.pi ** 2 * L / p["T"] ** 2, 5)}


def beam() -> dict:
    """The book's example: a uniform beam swinging about one end at 0.50 Hz. I = M H^2 / 3 about the end, the
    centre of mass is H / 2 from the pivot, so T = 2 pi sqrt(2 H / 3 g) and H = 3 g T^2 / (8 pi^2). The mass
    (100 t) cancels. The book prints 2.98 m and 5.96 m."""
    b = data(15)["beam"]
    G = data(15)["g"]
    T_ = 1 / b["f"]
    H = 3 * G * T_ ** 2 / (8 * math.pi ** 2)
    assert abs(2 * math.pi * math.sqrt((H ** 2 / 3) / (G * H / 2)) - T_) < 1e-12
    return {"f": sf(b["f"], 2), "mt": g(b["m_t"]), "mkg": sci(b["m_t"] * 1000, 3), "T": sf(T_, 2), "g": sf(G, 3), "H": sf(H, 3),
            "bookH": sf(b["book_H"], 3), "bookL": sf(b["book_L"], 3), "ratio": g(round(b["book_H"] / H))}


def torsion() -> dict:
    """The book's example: a 0.30 m, 4.00 kg rod hung at its centre, period 0.50 s. I = M L^2 / 12;
    kappa = I (2 pi / T)^2 (the book rounds 4.737 to 4.73). Our follow-up: the wire's torque at 10 degrees."""
    t = data(15)["torsion"]
    I = t["m"] * t["L"] ** 2 / 12
    w = 2 * math.pi / t["T"]
    kap = I * w ** 2
    th = math.radians(t["deg"])
    return {"L": sf(t["L"], 2), "m": sf(t["m"], 3), "T": sf(t["T"], 2), "I": sf(I, 3), "w": sf(w, 4),
            "k": sf(kap, 3), "k4": sf(kap, 4), "book": sf(t["book_kappa"], 3), "deg": g(t["deg"]), "th": sf(th, 4),
            "tau": sf(kap * th, 3)}


def clock() -> dict:
    """Our own: the length of a pendulum with a 2.00 s period, L = g (T / 2 pi)^2. The book's exercise: bobs of
    10 kg and 100 kg at 12 degrees have the same period (T has no m)."""
    T_ = data(15)["own"]["clock_T"]
    G = data(15)["g"]
    tb = data(15)["two_bobs"]
    return {"T": sf(T_, 3), "g": sf(G, 3), "L": sf(G * (T_ / (2 * math.pi)) ** 2, 3), "m1": g(tb["m1"]),
            "m2": g(tb["m2"]), "deg": g(tb["deg"])}


def spec() -> dict:
    sm, mg, bm, to, cl = small(), measure_g(), beam(), torsion(), clock()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a swing, a clock, a crane's hook: all are pendulums.", "what decides how "
              "fast a swing goes back and forth? (Its length.)", "a pendulum's period depends on L and g."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("three kinds: simple, physical and torsional.", "which do you think has a longer period, a short or a "
               "long swing? (Long.)", "every pendulum: restoring torque ⇒ SHM."),
              [T("State the forces on a simple pendulum."),
               T("Find its angular frequency, frequency and period from $L$ and $g$."),
               T("Find the period of a physical pendulum."),
               T("Find the period of a torsional pendulum.")]),

        slide("k01", "concepts", "The simple pendulum", 3,
              ("a small bob on a light string. Tension pulls along the string; only part of the weight pulls along "
               "the swing.", "which force pulls the bob back to the bottom? (mg sin θ.)", "restoring force = −mg sin θ."),
              [T("A small bob of mass $m$ on a light string of length $L$.", "c_simple"),
               T("Tension $F_T$ and $mg\\cos\\theta$ act along the string.", "c_simple"),
               T("Along the arc: $F = -mg\\sin\\theta$, back toward the bottom.", "c_simple")], diagram="d_forces"),
        slide("k02", "concepts", "Small angles", 3,
              (f"at {sm['deg']}°, θ = {sm['th']} rad and sin θ = {sm['sin']}: {sm['pc']} % apart.",
               "is sin θ ≈ θ true for big angles? (No.)", "small θ: sin θ ≈ θ ⇒ SHM."),
              [T("For small angles (θ in radians), $\\sin\\theta \\approx \\theta$.", "c_small"),
               T(f"At {sm['deg']}°: θ = {sm['th']} rad, $\\sin\\theta$ = {sm['sin']}.", "c_small"),
               EQ("s = L\\theta: \\; mL\\frac{d^2\\theta}{dt^2} = -mg\\sin\\theta \\approx -mg\\,\\theta"),
               EQ("\\frac{d^2\\theta}{dt^2} = -\\frac{g}{L}\\,\\theta"),
               T("Same form as $a = -\\omega^2 x$: SHM.", "c_small")]),
        slide("k03", "concepts", "The period of a simple pendulum", 3,
              ("read ω off the equation.", "does a heavier bob swing slower? (No: m is not in T.)",
               "T = 2π√(L/g)."),
              [EQ("\\omega = \\sqrt{\\frac{g}{L}}, \\qquad T = 2\\pi\\sqrt{\\frac{L}{g}}"),
               T("$T$ depends only on $L$ and $g$.", "c_period"),
               T("Not on the mass, and not on the amplitude (if small).", "c_period")]),

        slide("e1a", "example", "Example 1: measuring g", 2,
              ("the book's example: a pendulum is a simple way to measure g.", "what do we measure? (L and T.)",
               "solve T = 2π√(L/g) for g."),
              [T(f"A pendulum {mg['Lcm']} cm long has a period of {mg['T']} s."),
               T("Find the acceleration due to gravity.")], diagram="d_forces"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("square both sides, then solve for g.", "why keep so many digits? (L and T are measured very "
               "precisely.)", "g = 4π²L/T²."),
              [EQ(f"L = {mg['Lcm']}\\;\\mathrm{{cm}} = {mg['L']}\\;\\mathrm{{m}}"),
               EQ("T = 2\\pi\\sqrt{\\frac{L}{g}} \\;\\Rightarrow\\; g = \\frac{4\\pi^2 L}{T^2}"),
               EQ(f"g = \\frac{{4\\pi^2({mg['L']})}}{{({mg['T']})^2}} = {mg['g']}\\;\\mathrm{{m/s}}^2", answer=True)]),

        slide("k04", "concepts", "The physical pendulum", 3,
              ("any rigid body swinging on a pivot. L is from the pivot to the centre of mass.", "what replaces mL² "
               "of the simple pendulum? (The body's own I.)", "T = 2π√(I/(MgL))."),
              [T("A rigid body swings about a pivot $O$; $L$ = pivot to CM.", "c_phys"),
               EQ("\\tau = -MgL\\sin\\theta \\approx -MgL\\,\\theta"),
               EQ("\\omega = \\sqrt{\\frac{MgL}{I}}, \\qquad T = 2\\pi\\sqrt{\\frac{I}{MgL}}"),
               T("$I$ is about the pivot.", "c_phys")], diagram="d_phys"),
        slide("e2a", "example", "Example 2: a swinging beam", 2,
              ("the book's example: a tall building's sway, modelled as a uniform beam swinging about one end.",
               "do we need the mass? (No: it cancels.)", "I about the end, L to the middle."),
              [T(f"A uniform beam of mass {bm['mt']} t (${bm['mkg']}$ kg) swings about one end, at {bm['f']} Hz."),
               T("Model it as a physical pendulum."),
               T(f"How long is the beam? Use $g$ = {bm['g']} m/s².")]),
        slide("e2b", "example", "Example 2: solution", 4,
              (f"the book gets {bm['bookH']} m: it put the pivot-to-CM distance into ⅓ML², which needs the full "
               f"length. Its answer is {bm['ratio']} times too long.", "where is the CM of a uniform beam? (Halfway.)",
               "I = ⅓MH², L = H/2."),
              [EQ("I = \\tfrac{1}{3}MH^2, \\quad L = \\tfrac{H}{2}: \\quad \\frac{I}{MgL} = "
                  "\\frac{MH^2/3}{MgH/2} = \\frac{2H}{3g}"),
               EQ(f"T = \\frac{{1}}{{f}} = \\frac{{1}}{{{bm['f']}}} = {bm['T']}\\;\\mathrm{{s}}"),
               EQ(f"H = \\frac{{3gT^2}}{{8\\pi^2}} = \\frac{{3({bm['g']})({bm['T']})^2}}{{8\\pi^2}} = "
                  f"{bm['H']}\\;\\mathrm{{m}}", answer=True)]),

        slide("k05", "concepts", "The torsional pendulum", 3,
              ("a body hung on a wire twists back and forth; the twisted wire pulls back.", "a stiffer wire: faster "
               "or slower? (Faster.)", "τ = −κθ ⇒ T = 2π√(I/κ)."),
              [T("Twist the wire by θ: it pushes back with a torque.", "c_tors"),
               EQ("\\tau = -\\kappa\\,\\theta"),
               T("κ: the torsion constant of the wire (N·m/rad).", "c_tors"),
               EQ("T = 2\\pi\\sqrt{\\frac{I}{\\kappa}}")], diagram="d_tors"),
        slide("e3a", "example", "Example 3: a rod on a wire", 2,
              ("the book's example; we add part (b).", "I of a rod about its centre? (ML²/12.)", "I, then κ."),
              [T(f"A rod of length ℓ = {to['L']} m and mass {to['m']} kg hangs from a wire at its centre."),
               T(f"It twists back and forth with a period of {to['T']} s."),
               T("(a) Find the torsion constant κ of the wire."),
               T(f"(b) Find the wire's torque when the rod is turned {to['deg']}°.")], diagram="d_tors"),
        slide("e3b", "example", "Example 3: solution", 4,
              (f"the book rounds κ to {to['book']}; to three figures it is {to['k']}. Part (b) is ours.",
               "why change degrees to radians? (τ = −κθ needs radians.)", "κ = I(2π/T)²."),
              [EQ(f"I = \\tfrac{{1}}{{12}}M\\ell^2 = \\tfrac{{1}}{{12}}({to['m']})({to['L']})^2 = {to['I']}\\;"
                  f"\\mathrm{{kg}}\\cdot\\mathrm{{m}}^2"),
               EQ(f"\\kappa = I\\left(\\frac{{2\\pi}}{{T}}\\right)^2 = ({to['I']})({to['w']})^2 = {to['k']}{TU}/\\mathrm{{rad}}",
                  answer=True),
               EQ(f"|\\tau| = \\kappa\\theta = ({to['k4']})({to['th']}) = {to['tau']}{TU}", answer=True)]),

        slide("y01", "example", "Your turn: pendulums", 2,
              ("(a) is ours; (b) is the book's question, which prints no answer.", "which letter is missing from "
               "T = 2π√(L/g)? (m.)", "solve for L; look for m."),
              [T(f"(a) A clock pendulum has a period of {cl['T']} s. How long is it? Use $g$ = {cl['g']} m/s²."),
               T(f"(b) Two pendulums of the same length have bobs of {cl['m1']} kg and {cl['m2']} kg."),
               T(f"Both start at {cl['deg']}°. Which has the longer period?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the mass cancels: heavier bobs need more force, and get it.", "does the small angle matter? "
               "(Yes: it keeps the motion SHM.)", "L = g(T/2π)²; T has no m."),
              [EQ(f"L = g\\left(\\frac{{T}}{{2\\pi}}\\right)^2 = ({cl['g']})\\left(\\frac{{{cl['T']}}}{{2\\pi}}"
                  f"\\right)^2 = {cl['L']}\\;\\mathrm{{m}}", answer=True),
               T("(b) Neither: $T = 2\\pi\\sqrt{L/g}$ has no mass in it. Same period.")]),

        slide("z01", "close", "Summary", 2,
              ("next: damped oscillations.", "which pendulum uses a wire's twist? (Torsional.)",
               "restoring torque ∝ θ ⇒ SHM."),
              [T("Simple: $T = 2\\pi\\sqrt{L/g}$ (small angles)."),
               T("Physical: $T = 2\\pi\\sqrt{I/(MgL)}$, $L$ = pivot to CM."),
               T("Torsional: $T = 2\\pi\\sqrt{I/\\kappa}$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's, "
               "the beam's length corrected; the clock is ours; (b) is the book's exercise.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["State the forces that act on a simple pendulum.",
                   "Determine the angular frequency, frequency, and period of a simple pendulum in terms of the "
                   "length of the pendulum and the acceleration due to gravity.",
                   "Define the period for a physical pendulum.",
                   "Define the period for a torsional pendulum."],
                  slides,
                  [claim("c_simple", "On a simple pendulum the restoring force along the arc is -mg sin(theta); the "
                                     "tension and mg cos(theta) act along the string."),
                   claim("c_small", "For small angles sin(theta) is about theta in radians, so "
                                    "d^2 theta/dt^2 = -(g/L) theta and the motion is SHM."),
                   claim("c_period", "The period of a simple pendulum, T = 2 pi sqrt(L/g), depends only on its length "
                                     "and g, not on the mass or (for small angles) the amplitude."),
                   claim("c_phys", "A physical pendulum has T = 2 pi sqrt(I/(mgL)), with L the distance from the "
                                   "pivot to the centre of mass and I about the pivot."),
                   claim("c_tors", "A torsional pendulum has restoring torque tau = -kappa theta and period "
                                   "T = 2 pi sqrt(I/kappa).")],
                  [drawing("d_forces", "pendulum_forces", "The forces on the bob of a simple pendulum."),
                   drawing("d_phys", "physical_pendulum", "A physical pendulum: a rigid body swinging about a pivot O."),
                   drawing("d_tors", "torsion", "A torsional pendulum: a rod twisting on a wire.")])
