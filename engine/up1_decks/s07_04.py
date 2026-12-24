"""7.04 Work-Energy Theorem (OpenStax 7.3). Our own words and drawings. Book values come from
assets/up1/data/ch07.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "7.04"
TITLE = "Work-Energy Theorem"


def bullet() -> dict:
    """The book's Example 2: a 2.60 g bullet at 335 m/s stops in eight boards 0.75 in thick (6 in, which the book
    takes as 0.152 m). F = (1/2) m v^2 / d. The book substitutes 2.66 g by mistake; 2.60 g gives its 960 N."""
    b = data(7)["bullet"]
    m = b["m_g"] / 1000
    inch = b["boards"] * b["board_in"]
    K = 0.5 * m * b["v"] ** 2
    return {"mg": sf(b["m_g"], 3), "m": sci(m, 3), "v": g(b["v"]), "n": g(b["boards"]), "t": g(b["board_in"]),
            "in": g(inch), "d": sf(b["book_d"], 3), "K": sf(K, 3), "F": sf(K / b["book_d"], 2),
            "bm": sf(b["book_m_g"], 3), "kg": sf(K / b["book_d"] / data(7)["g"], 2)}


def loop() -> dict:
    """The book's exercise: loop radius 15 cm, start 45 cm above the bottom; speed at the top (y = 2R):
    v^2 = 2 g (h - 2R). The book prints no answer."""
    lp = data(7)["loop"]
    R, h = lp["R_cm"] / 100, lp["h_cm"] / 100
    drop = h - 2 * R
    return {"R": g(lp["R_cm"]), "h": g(lp["h_cm"]), "Rm": g(R), "hm": g(h), "top": g(round(2 * R, 6)),
            "drop": g(round(drop, 6)), "g": g(lp["g"]), "v2": sf(2 * lp["g"] * drop, 3),
            "v": sf(math.sqrt(2 * lp["g"] * drop), 2), "min": g(round(2.5 * lp["R_cm"], 6))}


def spec() -> dict:
    bt, lp = bullet(), loop()
    slides = [
        slide("s01", "intro", TITLE, 2, ("the total work on an object equals its change in kinetic energy.", "push a "
              "cart and it speeds up: where did your work go? (Into its kinetic energy.)", "work changes speed."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one equation links forces and motion without time.", "do we need the acceleration? (No.)",
               "net work = change in K."),
              [T("Use the work-energy theorem to find a speed."),
               T("Use it to find a force from the motion.")]),

        slide("k01", "concepts", "The theorem", 4,
              ("add the work of every force; that total changes the kinetic energy.", "a car moves at steady speed: "
               "net work? (Zero.)", "net work = ΔK."),
              [EQ("W_{net} = K_B - K_A = \\tfrac{1}{2}mv_B^2 - \\tfrac{1}{2}mv_A^2"),
               T("$W_{net}$: the work done by all the forces together.", "c_wet"),
               T("Positive net work: it speeds up; negative: it slows down.", "c_wet"),
               T("It comes from Newton's second law.", "c_wet")]),
        slide("k02", "concepts", "Five steps", 3,
              ("the same habits as with forces.", "which forces do no work? (Those at right angles, like N.)",
               "list the works, add, set equal to ΔK."),
              [T("1. Draw a free-body diagram.", "c_steps"),
               T("2. Decide which forces do work, with signs.", "c_steps"),
               T("3. Add the works.", "c_steps"),
               T("4. Set the total equal to $\\Delta K$ and solve.", "c_steps"),
               T("5. Check signs, units and whether the answer is reasonable.", "c_steps")]),
        slide("k03", "concepts", "Sliding down a smooth slope", 3,
              ("the normal force does no work, so only gravity counts.", "does the shape of the slope matter? (No, "
               "only the drop.)", "drop in height sets the speed."),
              [EQ("mg\\,(y_A - y_B) = \\tfrac{1}{2}m\\left(v_B^2 - v_A^2\\right)"),
               T("The mass cancels; the drop $y_A - y_B$ gives the speed.", "c_slope"),
               T("This works for any smooth shape, even a curved one.", "c_slope")], diagram="d_slope"),

        slide("e1a", "example", "Example 1: a loop-the-loop", 2,
              ("the book's first example: a toy car on a smooth track.", "what must be true at the top? (The track "
               "still pushes: N > 0.)", "energy plus circular motion."),
              [T("A toy car starts from rest at height $h$ above the bottom of a loop of radius $R$."),
               T("The track is smooth. How high must $h$ be for the car to go all the way round?")]),
        slide("e1b", "example", "Example 1: solution", 4,
              ("at the top both N and mg point down, toward the centre. The book's energy line has the sign "
               "reversed; gravity does positive work going down.", "what if h is exactly 5R/2? (N would be zero at "
               "the top: the very limit.)", "speed from energy, then N > 0."),
              [EQ("mg\\,(h - 2R) = \\tfrac{1}{2}mv^2"),
               EQ("N + mg = \\frac{mv^2}{R} = \\frac{2mg(h - 2R)}{R}, \\quad N > 0"),
               EQ("\\frac{2mg(h - 2R)}{R} > mg"),
               EQ("h > \\tfrac{5}{2}R", answer=True)]),

        slide("e2a", "example", "Example 2: stopping a bullet", 2,
              ("the book's second example: wood stops a bullet.", "what happens to its kinetic energy? (The wood's "
               "force takes it all.)", "−F d = 0 − K."),
              [T(f"A {bt['mg']} g bullet at {bt['v']} m/s goes into {bt['n']} pine boards, each {bt['t']} in thick."),
               T("It stops just at the end. Find the average stopping force.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"{bt['in']} in is {bt['d']} m. The book substitutes {bt['bm']} g by mistake; {bt['mg']} g gives its "
               "answer.", f"is {bt['F']} N big? (About the weight of a {bt['kg']} kg person.)", "F = K/d."),
              [EQ(f"d = {bt['n']}({bt['t']}\\;\\mathrm{{in}}) = {bt['in']}\\;\\mathrm{{in}} = {bt['d']}\\;\\mathrm{{m}}"),
               EQ(f"K = \\tfrac{{1}}{{2}}mv^2 =\\tfrac{{1}}{{2}}({bt['m']})({bt['v']})^2 = {bt['K']}\\;\\mathrm{{J}}"),
               EQ(f"-F\\,d = 0 - K \\;\\Rightarrow\\; F = \\frac{{K}}{{d}}"),
               EQ(f"F = \\frac{{{bt['K']}}}{{{bt['d']}}} = {bt['F']}\\;\\mathrm{{N}}", answer=True)]),

        slide("y01", "example", "Your turn: the loop again", 2,
              ("the book's exercise after the loop example.", f"will it make it round? ({lp['h']} cm is more than "
               f"5R/2 = {lp['min']} cm, so yes.)", "drop to the top, then ½mv²."),
              [T(f"The loop has radius {lp['R']} cm. The car starts from rest {lp['h']} cm above the bottom."),
               T("How fast is it going at the top of the loop?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the top is 2R above the bottom.", "why only the drop to the top? (Gravity's work depends on height "
               "change.)", "v² = 2g × drop."),
              [EQ(f"h - 2R = {lp['hm']} - {lp['top']} = {lp['drop']}\\;\\mathrm{{m}}"),
               EQ(f"v^2 = 2({lp['g']})({lp['drop']}) = {lp['v2']}\\;\\mathrm{{m}}^2/\\mathrm{{s}}^2"),
               EQ(f"v = {lp['v']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: power, the rate of doing work.", "net work zero means what? (Speed unchanged.)",
               "net work = ΔK."),
              [T("$W_{net} = \\Delta K$."),
               T("Add the work of every force, with signs."),
               T("The normal force from a fixed surface does no work: it is at right angles to the motion.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "loop-the-loop and bullet, and its loop exercise.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Apply the work-energy theorem to find information about the motion of a particle, given the "
                   "forces acting on it.",
                   "Use the work-energy theorem to find information about the forces acting on a particle, given "
                   "information about its motion."],
                  slides,
                  [claim("c_wet", "The net work done on a particle equals its change in kinetic energy, "
                                  "W_net = K_B - K_A."),
                   claim("c_steps", "Problem-solving: free-body diagram, work of each force with sign, total, set "
                                    "equal to the change in kinetic energy, check."),
                   claim("c_slope", "On a frictionless surface of any shape, only gravity does work, so the final "
                                    "speed depends only on the drop in height.")],
                  [drawing("d_slope", "incline", "A block on a smooth slope: the normal force is at right angles to "
                           "the motion and does no work.", theta=30, angle_text="$\\theta$",
                           forces=[["$\\vec{w}$", "weight", 1.0, "red"], ["$\\vec{N}$", "normal", 0.85, "blue"]])])
