"""5.06 Newton's Third Law (OpenStax 5.5). Our own words and drawings. Book values come from
assets/up1/data/ch05.json; every number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "5.06"
TITLE = "Newton's Third Law"


def professor() -> dict:
    """The book's Examples 5.10 and 5.11: professor 65.0 kg pushes a 12.0 kg cart with 7.0 kg of equipment; her foot
    pushes back on the floor with 150 N; friction and drag total 24.0 N. System 1 = all three; system 2 = cart and
    equipment."""
    p = data(5)["professor"]
    m1 = p["m_p"] + p["m_c"] + p["m_e"]
    net1 = p["F_floor"] - p["f"]
    a = net1 / m1
    m2 = p["m_c"] + p["m_e"]
    net2 = m2 * float(sf(a, 2))
    return {"mp": sf(p["m_p"], 3), "mc": sf(p["m_c"], 3), "me": sf(p["m_e"], 2), "F": g(p["F_floor"]),
            "f": sf(p["f"], 3), "m1": sf(m1, 2), "net1": sf(net1, 3), "a": sf(a, 2), "m2": sf(m2, 3),
            "net2": sf(net2, 2), "Fp": sf(float(sf(net2, 2)) + p["f"], 2)}


def blocks() -> dict:
    """The book's Exercise 5.7: blocks of 2.0 and 6.0 kg in contact on a frictionless floor, 24 N pushes the first."""
    b = data(5)["blocks"]
    a = b["F"] / (b["m1"] + b["m2"])
    return {"m1": sf(b["m1"], 2), "m2": sf(b["m2"], 2), "F": g(b["F"]), "a": sf(a, 2), "F2": sf(b["m2"] * a, 2)}


def spec() -> dict:
    p, y = professor(), blocks()
    slides = [
        slide("s01", "intro", TITLE, 2, ("forces always come in pairs.", "push on a wall: does the wall push you? "
              "(Yes.)", "every push gets a push back."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the pair acts on two different bodies.", "why don't the pair cancel? (Different bodies.)",
               "pairs, on different bodies."),
              [T("State Newton's third law."), T("Identify force pairs."),
               T("Choose a system and use only its outside forces.")]),

        slide("k01", "concepts", "The third law", 3,
              ("if A pushes B, B pushes A back, equally and oppositely.", "a swimmer pushes the wall back: which way "
               "does she go? (Forward.)", "equal and opposite."),
              [EQ("\\vec{A}_{21} = -\\vec{A}_{12}"),
               T("$\\vec{A}_{21}$: the force by block 2 on block 1.", "c_law"),
               T("The two forces are equal in size and opposite in direction.", "c_law"),
               T("They act on different bodies, so they never cancel.", "c_pair")], diagram="d_pair"),
        slide("k02", "concepts", "Pairs all around us", 3,
              ("walking, driving and flying all use the third law.", "how does a rocket move in empty space? (It "
               "pushes gas back; the gas pushes it forward.)", "push back, go forward."),
              [T("A runner pushes the ground back; the ground pushes the runner forward.", "c_examples"),
               T("Car tyres push the road back; the road pushes the car forward.", "c_examples"),
               T("A rocket pushes gas back; the gas pushes the rocket forward.", "c_examples")]),
        slide("k03", "concepts", "Choose the system", 3,
              ("draw a boundary; only forces across it count.", "a push between two parts of one system: does it "
               "change the system's motion? (No, it is inside.)", "outside forces only."),
              [T("Outside forces cross the boundary of the system.", "c_sys"),
               T("Inside forces come in pairs and cancel.", "c_sys"),
               T("Never put both forces of a pair on one free-body diagram.", "c_sys")]),

        slide("e1a", "example", "Example 1: a professor and a cart", 2,
              ("the book's Example 5.10.", "what pushes the system forward? (The floor, reacting to her foot.)",
               "pick the whole group."),
              [T(f"A {p['mp']} kg professor pushes a {p['mc']} kg cart holding {p['me']} kg of equipment."),
               T(f"Her foot pushes back on the floor with {p['F']} N."),
               T(f"Friction and air drag on the cart total {p['f']} N."),
               T("Find the acceleration.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("system 1 is professor, cart and equipment.", "why don't her hands appear? (Inside force.)",
               "net force over total mass."),
              [T(f"The floor pushes the system forward with {p['F']} N."),
               EQ(f"F_{{net}} = {p['F']} - {p['f']} = {p['net1']}\\;\\mathrm{{N}}"),
               EQ(f"m = {p['mp']} + {p['mc']} + {p['me']} = {p['m1']}\\;\\mathrm{{kg}}"),
               EQ(f"a = \\frac{{{p['net1']}}}{{{p['m1']}}} = {p['a']}\\;\\mathrm{{m/s^2}}", answer=True)]),

        slide("e2a", "example", "Example 2: the force on the cart", 2,
              ("the book's Example 5.11: same motion, new system.", "is her push on the cart outside system 2? "
               "(Yes.)", "pick the cart and equipment."),
              [T("Now take the cart and equipment as the system."),
               T(f"They move with the same {p['a']} m/s²."),
               T("Find the force the professor exerts on the cart.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"much less than {p['F']} N: part of the floor's push speeds up the professor.",
               "why add friction? (Her push must beat it too.)", "net force = ma, then add friction."),
              [EQ(f"m = {p['mc']} + {p['me']} = {p['m2']}\\;\\mathrm{{kg}}"),
               EQ(f"F_{{net}} = ({p['m2']})({p['a']}) = {p['net2']}\\;\\mathrm{{N}}"),
               EQ(f"F_{{prof}} = {p['net2']} + {p['f']} = {p['Fp']}\\;\\mathrm{{N}}", answer=True)]),

        slide("y01", "example", "Your turn: blocks in contact", 2,
              ("the book's Exercise 5.7.", "do both blocks have the same acceleration? (Yes, together.)",
               "treat both as one system."),
              [T(f"Blocks of {y['m1']} kg and {y['m2']} kg touch on a frictionless floor."),
               T(f"A {y['F']} N force pushes the {y['m1']} kg block."),
               T(f"Find the acceleration, and the force on the {y['m2']} kg block.")], diagram="d_blocks"),
        slide("y02", "example", "Your turn: answers", 2,
              ("whole system first, then one block.", f"why is the force on the big block less than {y['F']} N? "
               "(Part of the push accelerates the small block.)", "system, then part."),
              [EQ(f"a = \\frac{{{y['F']}}}{{{y['m1']} + {y['m2']}}} = {y['a']}\\;\\mathrm{{m/s^2}}", answer=True),
               EQ(f"F = ({y['m2']})({y['a']}) = {y['F2']}\\;\\mathrm{{N}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: common forces.", "do a pair ever cancel? (No, different bodies.)", "equal and opposite."),
              [T("$\\vec{A}_{21} = -\\vec{A}_{12}$: by 2 on 1 equals minus by 1 on 2."), T("The pair acts on different bodies."),
               T("Choose a system; use only outside forces.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the professor is the book's "
               "Examples 5.10 and 5.11 and the blocks are its Exercise 5.7.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["State Newton's third law of motion.",
                   "Identify the action and reaction forces in different situations.",
                   "Apply Newton's third law to define systems and solve problems of motion."],
                  slides,
                  [claim("c_law", "If body A exerts a force on body B, B exerts an equal and opposite force on A."),
                   claim("c_pair", "The two forces of a pair act on different bodies and do not cancel."),
                   claim("c_examples", "Runners, cars and rockets move forward because the ground, road or exhaust "
                                       "pushes them forward in reaction."),
                   claim("c_sys", "Only external forces enter a system's free-body diagram; internal pairs cancel.")],
                  [drawing("d_pair", "contact", "Two blocks pulled apart to show the pair of contact forces.",
                           pairs=True),
                   drawing("d_blocks", "contact", "A push on the small block moves both blocks.",
                           left="$m_1$", right="$m_2$")])
