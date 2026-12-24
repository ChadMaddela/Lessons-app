"""7.02 Work (OpenStax 7.1). Our own words and drawings. Book values come from assets/up1/data/ch07.json;
every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "7.02"
TITLE = "Work"


def mower() -> dict:
    """The book's Example 1: 75.0 N at 35.0 deg below the horizontal over 25.0 m. W = F d cos(theta)."""
    m = data(7)["mower"]
    cs = math.cos(math.radians(m["deg"]))
    return {"F": sf(m["F"], 3), "deg": sf(m["deg"], 3), "d": sf(m["d"], 3), "cos": sf(cs, 3),
            "W": sci(m["F"] * m["d"] * cs, 3)}


def couch() -> dict:
    """The book's Example 2: N = 1 kN, mu = 0.6; A to B along 3 m then 1 m; back along the straight line.
    Friction's work is -mu N (path length); the work against friction round the loop is +mu N (total length)."""
    c = data(7)["couch"]
    f = c["mu"] * c["N_kN"]
    back = math.hypot(c["a"], c["b"])
    return {"N": g(c["N_kN"]), "mu": g(c["mu"]), "a": g(c["a"]), "b": g(c["b"]), "f": g(f),
            "W1": sf(f * (c["a"] + c["b"]), 2), "back": sf(back, 3), "loop": sf(c["a"] + c["b"] + back, 3),
            "W2": sf(f * (c["a"] + c["b"] + back), 2), "sq": g(c["a"] ** 2 + c["b"] ** 2)}


def book() -> dict:
    """The book's Example 3: a 20 N book lowered 1 m, then carried 3 m across. W_grav = -w (y_B - y_A)."""
    b = data(7)["book"]
    return {"w": g(b["w"]), "down": g(b["down"]), "across": g(b["across"]), "W": g(b["w"] * b["down"])}


def spring() -> dict:
    """The book's Example 5: 0.54 J stretches a spring 6 cm. k = 2W/x^2; then 6 cm to 12 cm.
    Also its exercise: compressed 6 cm, the spring force does -0.54 J (from equilibrium)."""
    s = data(7)["spring"]
    x1, x2 = s["x1_cm"] / 100, s["x2_cm"] / 100
    k = 2 * s["W"] / x1 ** 2
    W2 = 0.5 * k * (x2 ** 2 - x1 ** 2)
    return {"W": sf(s["W"], 2), "x1": g(s["x1_cm"]), "x2": g(s["x2_cm"]), "x1m": g(x1), "x2m": g(x2),
            "k": f"{k:.0f}", "kcm": g(round(k / 100, 6)), "W2": sf(W2, 3), "ratio": g(round(W2 / s["W"], 6))}


def spec() -> dict:
    mw, cc, bk, sp = mower(), couch(), book(), spring()
    slides = [
        slide("s01", "intro", TITLE, 2, ("in physics, work means a force moving something along.", "is holding a "
              "heavy bag still 'work' in physics? (No: nothing moves.)", "force times distance moved."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("work is a number (a scalar) with units of joules.", "can work be negative? (Yes.)",
               "force along the motion, times distance."),
              [T("Find the work done by a constant force."), T("Tell when work is positive, negative or zero."),
               T("Find the work done by friction, gravity and a spring.")]),

        slide("k01", "concepts", "Work by a force", 4,
              ("only the part of the force along the motion does work.", "push straight down on a sliding box: work? "
               "(Zero.)", "force along the path times the distance."),
              [EQ("W = \\vec{F}\\cdot\\vec{d} = Fd\\cos\\theta"),
               T("$\\theta$: the angle between the force and the displacement.", "c_work"),
               T("Unit: 1 joule (J) = 1 N·m.", "c_work"),
               T("For a changing force, add up small pieces: $W = \\int \\vec{F}\\cdot d\\vec{r}$.", "c_work")]),
        slide("k02", "concepts", "Positive, negative or zero", 3,
              ("the sign tells whether the force helps or resists the motion.", "a box slides and you pull back on it: "
               "sign of your work? (Negative.)", "helps: +; resists: −; sideways: 0."),
              [T("Force has a part along the motion: positive work.", "c_sign"),
               T("Force has a part against the motion: negative work.", "c_sign"),
               T("Force at right angles to the motion: zero work.", "c_sign"),
               T("So the normal force on a sliding object does no work.", "c_sign")]),
        slide("k03", "concepts", "Friction and gravity", 4,
              ("friction always takes away; gravity depends only on the change in height.", "carry a book across a "
               "level room: work by gravity? (Zero.)", "friction: path length; gravity: height change."),
              [EQ("W_{fr} = -f_k\\,\\ell, \\quad W_{grav} = -mg\\,(y_B - y_A)"),
               T("$\\ell$: the length of the path travelled.", "c_fric"),
               T("Gravity's work depends only on the start and end heights.", "c_grav"),
               T("Friction's work grows with every metre of the path.", "c_fric")]),
        slide("k04", "concepts", "Work by a spring", 3,
              ("the spring force changes as it stretches, so we integrate.", "stretch twice as far: how much work "
               "in total? (Four times; the extra is three times.)", "half k x squared."),
              [EQ("F_x = -kx"),
               EQ("W_{spring} = -\\tfrac{1}{2}k\\left(x_B^2 - x_A^2\\right)"),
               T("$x$ is measured from the relaxed length.", "c_spring"),
               T("The work you do on the spring is the opposite: $+\\tfrac{1}{2}k(x_B^2 - x_A^2)$.", "c_spring")],
              diagram="d_spring"),

        slide("e1a", "example", "Example 1: pushing a lawn mower", 2,
              ("the book's first example.", "does all of the push move the mower forward? (No: part pushes it "
               "down.)", "F d cos θ."),
              [T(f"You push a mower with {mw['F']} N at {mw['deg']}° below the horizontal."),
               T(f"It moves {mw['d']} m across level ground."),
               T("How much work do you do on it?")], diagram="d_mower"),
        slide("e1b", "example", "Example 1: solution", 2,
              ("the push and the motion are 35° apart.", "who does the work against the downward part? (The "
               "ground pushes back; no work.)", "F d cos θ."),
              [EQ("W = Fd\\cos\\theta"),
               EQ(f"W = ({mw['F']})({mw['d']})\\cos {mw['deg']}^\\circ = ({mw['F']})({mw['d']})({mw['cos']})"),
               EQ(f"W = {mw['W']}\\;\\mathrm{{J}}", answer=True)], diagram="d_mower"),

        slide("e2a", "example", "Example 2: moving a couch", 2,
              ("the book's second example; seen from above.", "does friction care about the path? (Yes: longer path, "
               "more work.)", "friction times path length."),
              [T(f"Normal force {cc['N']} kN, $\\mu_k$ = {cc['mu']}."),
               T(f"Path from A to B: {cc['a']} m along a wall, then {cc['b']} m away from it."),
               T("(a) Work done by friction from A to B?"),
               T("(b) Work done against friction to go there and straight back?")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("same start and end, but friction's work is not zero: it depends on the path.", "why is (b) not zero? "
               "(Friction resists both ways.)", "μN times the whole path."),
              [EQ(f"f_k = \\mu_k N = ({cc['mu']})({cc['N']}\\;\\mathrm{{kN}}) = {cc['f']}\\;\\mathrm{{kN}}"),
               EQ(f"(a)\\;\\; W_{{fr}} = -({cc['f']})({cc['a']} + {cc['b']}) = -{cc['W1']}\\;\\mathrm{{kJ}}",
                  answer=True),
               T(f"The straight way back is $\\sqrt{{{cc['a']}^2 + {cc['b']}^2}} = {cc['back']}$ m."),
               EQ("(b)\\;\\; W_{against} = +f_k\\,\\ell"),
               EQ(f"W_{{against}} = ({cc['f']})({cc['a']} + {cc['b']} + {cc['back']}) = {cc['W2']}\\;\\mathrm{{kJ}}",
                  answer=True)]),

        slide("e3a", "example", "Example 3: stretching a spring", 2,
              ("the book's spring example.", "will the second 6 cm need the same work as the first? (No: more.)",
               "½kx², twice."),
              [T(f"It takes {sp['W']} J to stretch a spring {sp['x1']} cm from its relaxed length."),
               T("(a) Find the spring constant $k$."),
               T(f"(b) How much more work stretches it from {sp['x1']} cm to {sp['x2']} cm?")], diagram="d_spring"),
        slide("e3b", "example", "Example 3: solution", 3,
              (f"work in metres: {sp['x1']} cm = {sp['x1m']} m. The book writes k = {sp['kcm']} N/cm, the same value.",
               "why three times the first? (The spring pulls harder further out.)", "½k(x_B² − x_A²)."),
              [EQ(f"(a)\\;\\; k = \\frac{{2W}}{{x^2}} = \\frac{{2({sp['W']})}}{{{sp['x1m']}^2}} = {sp['k']}\\;\\mathrm{{N/m}}",
                  answer=True),
               EQ(f"(b)\\;\\; W = \\tfrac{{1}}{{2}}({sp['k']})\\left({sp['x2m']}^2 - {sp['x1m']}^2\\right)"),
               EQ(f"W = {sp['W2']}\\;\\mathrm{{J}}", answer=True),
               T(f"That is {sp['ratio']} times the work for the first {sp['x1']} cm.")]),

        slide("y01", "example", "Your turn: lowering a book", 2,
              ("the book's shelf example.", "does carrying it across add any work by gravity? (No.)",
               "only the height change counts."),
              [T(f"A {bk['w']} N book is lowered {bk['down']} m from a shelf, then carried {bk['across']} m across "
                 "to a table at that lower height."),
               T("(a) Work done by gravity?"),
               T("(b) Then it goes straight back to the shelf. Total work by gravity?")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("down: gravity helps; across: nothing; up: gravity resists.", "why is (b) zero? (Back to the same "
               "height.)", "−mg(y_B − y_A)."),
              [EQ(f"(a)\\;\\; W = -({bk['w']})(-{bk['down']}) = {bk['W']}\\;\\mathrm{{J}}", answer=True),
               EQ("(b)\\;\\; W = 0", answer=True),
               T("Gravity's work depends only on the change in height.")]),

        slide("z01", "close", "Summary", 2,
              ("next: kinetic energy, the energy of motion.", "when is work zero? (Force at right angles, or no "
               "motion.)", "force along the motion, times distance."),
              [T("$W = Fd\\cos\\theta$, in joules."), T("Friction: $-f_k$ times the path length."),
               T("Gravity: $-mg\\,\\Delta y$, path does not matter."),
               T("Spring: $-\\tfrac{1}{2}k(x_B^2 - x_A^2)$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "mower, couch, spring and shelved book.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Represent the work done by any force.",
                   "Evaluate the work done for various forces."],
                  slides,
                  [claim("c_work", "Work is the dot product of force and displacement, W = F d cos(theta), in joules "
                                   "(N m); for a varying force it is a line integral."),
                   claim("c_sign", "Work is positive when the force has a component along the displacement, negative "
                                   "when opposite, and zero when perpendicular; the normal force does no work on a "
                                   "sliding particle."),
                   claim("c_grav", "Near Earth's surface W_grav = -m g (y_B - y_A), independent of the path."),
                   claim("c_fric", "Kinetic friction does work -f_k times the path length."),
                   claim("c_spring", "A spring does work -(1/2) k (x_B^2 - x_A^2), with x measured from equilibrium.")],
                  [drawing("d_mower", "fbd", f"The push on the mower (blue), {mw['deg']}° below the horizontal; the "
                           "mower moves to the right (grey: the displacement).",
                           forces=[["$\\vec{F}$", -float(data(7)["mower"]["deg"]), 1.0, "blue"],
                                   ["$\\vec{d}$", 0, 0.75, "grey"]],
                           axes=["", ""], arc=[-float(data(7)["mower"]["deg"]), 0, f"${mw['deg']}^\\circ$"]),
                   drawing("d_spring", "spring_block", "A stretched spring: x is measured from the relaxed length.",
                           stretch=0.8)])
