"""5.08 Drawing Free-Body Diagrams (OpenStax 5.7). Our own words and drawings. Book values come from
assets/up1/data/ch05.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "5.08"
TITLE = "Drawing Free-Body Diagrams"


def sled() -> dict:
    """The book's Figure 5.8.1 sled (15 kg, pulled at 30 deg) with our own pull P = 40.0 N; g = 9.80 m/s^2.
    No vertical acceleration: N + P sin(th) - mg = 0."""
    s = data(5)["pull_sled_own"]
    th = math.radians(s["deg"])
    px, py = s["P"] * math.cos(th), s["P"] * math.sin(th)
    w = s["m"] * s["g"]
    return {"m": g(s["m"]), "P": sf(s["P"], 3), "deg": g(s["deg"]), "g": sf(s["g"], 3), "px": sf(px, 3),
            "py": sf(py, 3), "w": sf(w, 3), "N": sf(w - py, 3)}


def spec() -> dict:
    s = sled()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a good free-body diagram is half the solution.", "what goes on a free-body "
              "diagram? (Only the forces on the object.)", "picture the forces first."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("four steps, every time.", "one diagram for two objects? (No, one each.)", "four steps."),
              [T("Follow the four steps to draw a free-body diagram."),
               T("Split forces into components."),
               T("Draw one diagram per object, with third-law pairs on different diagrams.")]),

        slide("k01", "concepts", "Four steps", 4,
              ("same four steps for every problem.", "do we draw the acceleration on the diagram? (No, beside it.)",
               "dot, arrows, parts, one each."),
              [T("1. Draw the object as a dot; circle it if that helps.", "c_steps"),
               T("2. Draw every force on it: weight, normal, friction, tension, spring, pushes.", "c_steps"),
               T("Friction points against the motion, or the slide it would make.", "c_out"),
               T("3. If useful, replace forces by their x and y parts.", "c_steps"),
               T("4. Two or more objects: one diagram each.", "c_steps")]),
        slide("k02", "concepts", "What to leave out", 3,
              ("only forces on the object belong.", "the box pushes down on the table: on the box's diagram? (No.)",
               "on it, not by it."),
              [T("Not the net force: it is the result, not a new force.", "c_out"),
               T("Not the forces the object exerts on other things.", "c_out"),
               T("Never both forces of a third-law pair.", "c_out"),
]),
        slide("k03", "concepts", "First or second law?", 2,
              ("after the diagram, ask whether it accelerates.", "a lamp hanging still: which law? (The first.)",
               "still or steady: zero; else ma."),
              [T("At rest or constant velocity: $\\sum\\vec{F} = 0$.", "c_which"),
               T("Accelerating: $\\sum\\vec{F} = m\\vec{a}$.", "c_which"),
               T("On a slope, tilt the axes along and across the slope.", "c_which")]),

        slide("e1a", "example", "Example 1: pulling a sled", 2,
              ("the book's sled with our own pull of 40.0 N.", "does the rope help hold the sled up? (Yes, a bit.)",
               "dot, three forces."),
              [T(f"A {s['m']} kg sled is pulled across flat snow by a rope."),
               T(f"The rope pulls with {s['P']} N at {s['deg']}° above the horizontal; ignore friction."),
               T("Draw the free-body diagram; find the normal force.")]),
        slide("e1b", "example", "Example 1: solution", 4,
              ("split P; the vertical parts balance.", "is N equal to the weight? (No, less.)", "split, then balance."),
              [EQ(f"P_x = {s['P']}\\cos {s['deg']}^\\circ = {s['px']}\\;\\mathrm{{N}}"),
               EQ(f"P_y = {s['P']}\\sin {s['deg']}^\\circ = {s['py']}\\;\\mathrm{{N}}"),
               EQ(f"N + P_y - mg = 0 \\;\\Rightarrow\\; N = {s['w']} - {s['py']}"),
               EQ(f"N = {s['N']}\\;\\mathrm{{N}}", answer=True)], diagram="d_sled"),

        slide("e2a", "example", "Example 2: two blocks in contact", 2,
              ("the book's second worked example here.", "how many diagrams? (Two.)", "one diagram each."),
              [T("A force $\\vec{F}$ pushes block 1, which pushes block 2."),
               T("Draw a free-body diagram for each block."),
               T("Show the forces between them.")], diagram="d_contact"),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the contact forces are a third-law pair, on different blocks.", "which block feels F? (Only block 1.)",
               "pair split across two diagrams."),
              [T("Block 1: $\\vec{F}$, the push $\\vec{A}_{21}$ from block 2, weight, normal force."),
               T("Block 2: the push $\\vec{A}_{12}$ from block 1, weight, normal force."),
               EQ("\\vec{A}_{21} = -\\vec{A}_{12}")], diagram="d_pairs_fbd"),

        slide("e3a", "example", "Example 3: a block, a pulley, a hanging block", 2,
              ("the book's third worked example here.", "same tension on both blocks? (Yes: one light string, smooth pulley.)",
               "one diagram each."),
              [T("Block 1 sits on a table; a string over a pulley holds hanging block 2."),
               T("Draw a free-body diagram for each block.")], diagram="d_tp"),
        slide("e3b", "example", "Example 3: solution", 3,
              ("the tension pulls block 1 sideways and block 2 up.", "do the blocks have the same size of "
               "acceleration? (Yes, if the string stays tight.)", "tension on both."),
              [T("Block 1: weight $m_1g$ down, normal $N$ up, tension $T$ toward the pulley."),
               T("Block 2: weight $m_2g$ down, tension $T$ up."),
               T("The same $T$ acts on both blocks.")], diagram="d_tp_fbd"),

        slide("y01", "example", "Your turn: two carts on a hill", 2,
              ("the book's exercise at the end of the section.", "which axes? (Along each ramp.)", "one each."),
              [T("Two carts sit on the two slopes of a hill."),
               T("A rope over a pulley at the top joins them."),
               T("Ignore friction. Draw a free-body diagram for each cart, with axes along its ramp.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("each cart has three forces.", "why tilt each axis? (So only the weight needs splitting.)",
               "weight, normal, tension."),
              [T("Each cart: weight down, normal force out of its ramp, tension up its ramp."),
               T("Split the weight: $mg\\sin\\theta$ along the ramp, $mg\\cos\\theta$ into it."),
               T("The same tension pulls both carts.")], diagram="d_cart"),

        slide("z01", "close", "Summary", 2,
              ("next chapter: using Newton's laws with friction and circles.", "what never goes on one diagram? (Both "
               "forces of a pair.)", "four steps."),
              [T("Dot, every force on it, components, one diagram per object."),
               T("Leave out the net force and forces the object exerts."),
               T("Then use $\\sum\\vec{F} = 0$ or $\\sum\\vec{F} = m\\vec{a}$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the sled is the book's figure with "
               "our own pull; Examples 2 and 3 and the carts are the book's.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the rules for drawing a free-body diagram.",
                   "Construct free-body diagrams for different situations."],
                  slides,
                  [claim("c_steps", "Draw the object as a point, add every external force, resolve into components "
                                    "if useful, and draw a separate diagram for each object."),
                   claim("c_out", "A free-body diagram leaves out the net force, forces the object exerts, and never "
                                  "shows both forces of an action-reaction pair; friction opposes motion."),
                   claim("c_which", "Use the first law if the object is in equilibrium and the second law if it "
                                    "accelerates.")],
                  [drawing("d_sled", "fbd", "The sled: rope pull at an angle, normal force and weight.",
                           forces=[["$\\vec{P}$", data(5)["pull_sled_own"]["deg"], 0.4, "blue"],
                                   ["$\\vec{N}$", 90, 0.75, "blue"], ["$\\vec{w}$", -90, 0.95, "red"]],
                           axes=["$x$", "$y$"]),
                   drawing("d_contact", "contact", "A push on block 1 moves both blocks."),
                   drawing("d_pairs", "contact", "The blocks drawn apart: the contact forces are a pair.", pairs=True),
                   drawing("d_tp", "table_pulley", "Block 1 on a table, tied over a pulley to hanging block 2."),
                   drawing("d_tp_fbd", "fbd_pair", "Free-body diagrams: block 1 (left) and block 2 (right).",
                           left=[["$\\vec{N}$", 90, 0.8, "blue"], ["$m_1\\vec{g}$", -90, 0.8, "red"],
                                 ["$\\vec{T}$", 0, 0.6, "blue"]],
                           right=[["$\\vec{T}$", 90, 0.6, "blue"], ["$m_2\\vec{g}$", -90, 0.9, "red"]],
                           names=["1", "2"]),
                   drawing("d_pairs_fbd", "fbd_pair", "Free-body diagrams: block 1 (left) and block 2 (right).",
                           left=[["$\\vec{F}$", 0, 0.9, "red"], ["$\\vec{A}_{21}$", 180, 0.6, "blue"],
                                 ["$\\vec{N}_1$", 90, 0.6, "blue"], ["$\\vec{w}_1$", -90, 0.6, "red"]],
                           right=[["$\\vec{A}_{12}$", 0, 0.6, "blue"], ["$\\vec{N}_2$", 90, 0.9, "blue"],
                                  ["$\\vec{w}_2$", -90, 0.9, "red"]], names=["1", "2"]),
                   drawing("d_cart", "incline", "One cart on its ramp: weight, normal force and tension.",
                           theta=30, angle_text="$\\theta$",
                           forces=[["$\\vec{w}$", "weight", 1.0, "red"], ["$\\vec{N}$", "normal", 0.85, "blue"],
                                   ["$\\vec{T}$", "up", 0.7, "blue"]])])
