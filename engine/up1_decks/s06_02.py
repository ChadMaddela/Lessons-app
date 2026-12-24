"""6.02 Solving Problems with Newton's Laws, Part 1 (OpenStax 6.1). Our own words and drawings. Book values come
from assets/up1/data/ch06.json; every number on a slide is computed below. Up and right are positive."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "6.02"
TITLE = "Solving Problems with Newton's Laws (Part 1)"
G = data(6)["g"]


def traffic() -> dict:
    """The book's Example 6.1: 15.0 kg light, left wire 30 deg, right wire 45 deg above horizontal.
    T1 cos a1 = T2 cos a2;  T1 sin a1 + T2 sin a2 = m g."""
    t = data(6)["traffic"]
    a1, a2 = math.radians(t["a1"]), math.radians(t["a2"])
    w = t["m"] * G
    k = math.cos(a1) / math.cos(a2)  # T2 = k T1
    T1 = w / (math.sin(a1) + k * math.sin(a2))
    T2 = k * T1
    big = max(T1, T2, w)
    return {"m": sf(t["m"], 3), "a1": g(t["a1"]), "a2": g(t["a2"]), "w": sf(w, 3), "k": sf(k, 4),
            "c": sf(math.sin(a1) + k * math.sin(a2), 4), "T1": sf(T1, 3), "T2": sf(T2, 3),
            "fbd": [["$\\vec{T}_1$", 180 - t["a1"], T1 / big, "blue"], ["$\\vec{T}_2$", t["a2"], T2 / big, "blue"],
                    ["$\\vec{w}$", -90, w / big, "red"]]}


def elevator() -> dict:
    """The book's Example 6.3: 75.0 kg person on a scale; (a) a = 1.20 m/s^2 up; (b) steady 1 m/s up."""
    e = data(6)["elevator"]
    return {"m": sf(e["m"], 3), "a": sf(e["a"], 3), "v": g(e["v"]), "g": sf(G, 3), "Fa": sf(e["m"] * (G + e["a"]), 3),
            "Fb": sf(e["m"] * G, 3)}


def atwood() -> dict:
    """The book's Example 6.5: m1 = 2.00 kg, m2 = 4.00 kg over a light pulley; g = 9.8 in the book's working."""
    a_ = data(6)["atwood"]
    m1, m2, gg = a_["m1"], a_["m2"], a_["g"]
    a = (m2 - m1) * gg / (m1 + m2)
    return {"m1": sf(m1, 3), "m2": sf(m2, 3), "g": g(gg), "a": sf(a, 3), "T": sf(m1 * (gg + a), 3)}


def table_turn() -> dict:
    """The book's check 6.2: block m1 = 5.00 kg on a frictionless table, hanging m2 = 3.00 kg."""
    t = data(6)["table_turn"]
    m1, m2, gg = t["m1"], t["m2"], t["g"]
    return {"m1": sf(m1, 3), "m2": sf(m2, 3), "g": g(gg), "a": sf(m2 * gg / (m1 + m2), 3),
            "T": sf(m1 * m2 * gg / (m1 + m2), 3)}


def spec() -> dict:
    tl, el, at, y = traffic(), elevator(), atwood(), table_turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("now we use Newton's laws to solve real problems, step by step.", "what is "
              "the first thing to draw? (A free-body diagram.)", "a recipe for force problems."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one strategy for every problem in this chapter.", "what does 'equilibrium' mean? (Zero net force.)",
               "five steps."),
              [T("Follow a five-step strategy for force problems."), T("Solve equilibrium problems with components."),
               T("Find apparent weight in an elevator."), T("Solve problems with connected objects.")]),

        slide("k01", "concepts", "A five-step strategy", 4,
              ("the same steps every time make hard problems routine.", "why choose the system first? (It decides "
               "which forces are outside.)", "list, sketch, diagram, solve, check."),
              [T("1. List what is given and what is asked.", "c_steps"),
               T("2. Sketch the situation.", "c_steps"),
               T("3. Choose the system; draw its free-body diagram.", "c_steps"),
               T("4. Write $\\sum F_x = ma_x$ and $\\sum F_y = ma_y$; solve.", "c_steps"),
               T("5. Check: units, size, direction.", "c_steps")]),
        slide("k02", "concepts", "Equilibrium in two directions", 3,
              ("zero acceleration means both sums are zero.", "two unknown tensions: how many equations? (Two: x "
               "and y.)", "both sums zero."),
              [EQ("\\sum F_x = 0, \\quad \\sum F_y = 0"),
               T("Split each force into x and y parts.", "c_eq"),
               T("Two equations solve for two unknowns.", "c_eq")]),
        slide("k03", "concepts", "Apparent weight", 3,
              ("a scale reads the force it pushes up with, not your true weight.", "in an elevator speeding up "
               "upward, do you feel heavier? (Yes.)", "the scale reads its push."),
              [T("A scale reads how hard it pushes up on you.", "c_scale"),
               T("Accelerating up: it reads more than $mg$.", "c_scale"),
               T("Accelerating down: less; in free fall, zero.", "c_scale"),
               T("At constant velocity it reads your true weight.", "c_scale")]),
        slide("k04", "concepts", "Connected objects", 3,
              ("a light string over a smooth pulley has one tension and one size of acceleration.", "is the tension "
               "equal to the falling mass's weight while it accelerates? (No, less.)", "one string, one T, one a."),
              [T("A light string over a smooth pulley has the same tension throughout.", "c_string"),
               T("Objects tied together share the same size of acceleration.", "c_string"),
               T("Write Newton's second law for each object, then solve together.", "c_string")]),

        slide("e1a", "example", "Example 1: a traffic light on two wires", 2,
              ("the book's Example 6.1.", "which wire pulls harder? (The steeper one.)", "x and y both balance."),
              [T(f"A {tl['m']} kg traffic light hangs from two wires."),
               T(f"The left wire is {tl['a1']}° above the horizontal; the right wire is {tl['a2']}°."),
               T("Find the tension in each wire.")], diagram="d_light"),
        slide("e1b", "example", "Example 1: solution", 4,
              ("x gives the ratio of tensions; y then gives the size.", "do the tensions add up to the weight? (No: "
               "only their vertical parts do.)", "x, then y."),
              [EQ(f"x:\\; T_1\\cos {tl['a1']}^\\circ = T_2\\cos {tl['a2']}^\\circ"),
               EQ(f"T_2 = {tl['k']}T_1"),
               EQ(f"y:\\; T_1\\sin {tl['a1']}^\\circ + T_2\\sin {tl['a2']}^\\circ = mg"),
               EQ(f"mg = {tl['w']}\\;\\mathrm{{N}}"),
               EQ(f"{tl['c']}\\,T_1 = {tl['w']}"),
               EQ(f"T_1 = {tl['T1']}\\;\\mathrm{{N}}, \\quad T_2 = {tl['T2']}\\;\\mathrm{{N}}", answer=True)],
              diagram="d_light"),

        slide("e2a", "example", "Example 2: a scale in an elevator", 2,
              ("the book's Example 6.3.", "will (b) read more than (a)? (No, less.)", "scale push minus weight = ma."),
              [T(f"A {el['m']} kg person stands on a scale in an elevator."),
               T(f"(a) The elevator speeds up upward at {el['a']} m/s²."),
               T(f"(b) It moves upward at a steady {el['v']} m/s."),
               T("What does the scale read in each case?")], diagram="d_scale"),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the scale must push harder than gravity to speed the person up.", "what would it read in free fall? "
               "(Zero.)", "F = m(g + a)."),
              [EQ("F_s - mg = ma \\;\\Rightarrow\\; F_s = m(g + a)"),
               EQ(f"(a)\\;\\; F_s = ({el['m']})({el['g']} + {el['a']})"),
               EQ(f"F_s = {el['Fa']}\\;\\mathrm{{N}}", answer=True),
               EQ(f"(b)\\;\\; a = 0: \\; F_s = {el['Fb']}\\;\\mathrm{{N}}", answer=True),
               T("At steady speed the scale shows the true weight.")], diagram="d_scale"),

        slide("e3a", "example", "Example 3: an Atwood machine", 2,
              ("the book's Example 6.5: two masses over one pulley.", "which way does it move? (The heavier side "
               "goes down.)", "one string, two equations."),
              [T(f"$m_1 = {at['m1']}$ kg and $m_2 = {at['m2']}$ kg hang over a light, smooth pulley."),
               T("They are released from rest."),
               T("Find the acceleration and the tension.")], diagram="d_atwood"),
        slide("e3b", "example", "Example 3: solution", 4,
              (f"take up as positive for m₁ and down as positive for m₂; the book uses g = {at['g']}.",
               "is T between the two weights? (Yes.)", "difference over total."),
              [T("Positive: up for $m_1$, down for $m_2$."),
               EQ("T - m_1g = m_1a, \\quad m_2g - T = m_2a"),
               EQ(f"a = \\frac{{m_2 - m_1}}{{m_1 + m_2}}\\,g = {at['a']}\\;\\mathrm{{m/s^2}}", answer=True),
               EQ(f"T = m_1(g + a) = {at['T']}\\;\\mathrm{{N}}", answer=True)], diagram="d_atwood"),

        slide("y01", "example", "Your turn: a block pulled off a table", 2,
              ("the book's check after Example 6.4; the table has no friction.", "which mass drives the motion? "
               "(Only the hanging one.)", "two equations."),
              [T(f"A {y['m1']} kg block on a smooth table is tied over a pulley to a hanging {y['m2']} kg block."),
               T("Find the acceleration and the tension.")], diagram="d_tp"),
        slide("y02", "example", "Your turn: answers", 2,
              ("the hanging weight speeds up both blocks.", "why is T less than m₂g? (m₂ is accelerating down.)",
               "hanging weight over total mass."),
              [EQ(f"a = \\frac{{m_2}}{{m_1 + m_2}}\\,g = {y['a']}\\;\\mathrm{{m/s^2}}", answer=True),
               EQ(f"T = \\frac{{m_1m_2}}{{m_1 + m_2}}\\,g = {y['T']}\\;\\mathrm{{N}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: forces with kinematics and calculus.", "what does a scale measure? (Its upward push.)",
               "the five steps."),
              [T("List, sketch, free-body diagram, Newton's law per axis, check."),
               T("Equilibrium: both sums zero."), T("Scale reading = $m(g + a)$, $a$ positive upward."),
               T("Connected objects: one tension, one acceleration.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 6.1, 6.3 and 6.5, and the practice is its check after Example 6.4.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Identify the forces on a system and draw its free-body diagram.",
                   "Use a problem-solving strategy with Newton's laws.",
                   "Solve problems involving equilibrium, apparent weight and connected objects."],
                  slides,
                  [claim("c_steps", "A strategy: list givens, sketch, choose the system and draw its free-body "
                                    "diagram, apply Newton's second law per axis, check the answer."),
                   claim("c_eq", "In equilibrium the sums of the x and y force components are each zero."),
                   claim("c_scale", "A scale reads the force it exerts; it reads more than the weight when accelerating "
                                    "up, less when accelerating down, and the weight at constant velocity."),
                   claim("c_string", "A light string over a frictionless pulley has the same tension throughout, and "
                                     "the connected objects share the same magnitude of acceleration.")],
                  [drawing("d_light", "fbd", "The traffic light: two wire tensions and the weight (lengths to scale).",
                           forces=tl["fbd"], axes=["$x$", "$y$"]),
                   drawing("d_scale", "fbd", "The person: the scale pushes up, gravity pulls down.",
                           forces=[["$\\vec{F}_s$", 90, 0.9, "blue"], ["$\\vec{w}$", -90, 0.8, "red"]],
                           accel=[90, "$\\vec{a}$"]),
                   drawing("d_tp", "table_pulley", "A block on a smooth table tied over a pulley to a hanging block."),
                   drawing("d_atwood", "atwood", "An Atwood machine: two masses over one pulley; the arrows mark "
                           "the positive direction for each.", arrows=["$+$", "$+$"])])
