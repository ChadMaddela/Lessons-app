"""5.03 Newton's First Law (OpenStax 5.2). Our own words and drawings. Book values come from
assets/up1/data/ch05.json; every number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks import vec
from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "5.03"
TITLE = "Newton's First Law"


def balance() -> dict:
    """The balancing force for the book's two skaters (5.2): the negative of the resultant."""
    f = data(5)["skaters"]
    r = vec.add(tuple(f["F1"]), tuple(f["F2"]))
    b = vec.mul(-1, r)
    return {"R": vec.vtex(r, dp=1, unit="N"), "B": vec.vtex(b, dp=1, unit="N"), "mag": sf(vec.mag(r), 3),
            "ang": sf(vec.angle(r), 3), "bang": sf(vec.angle(r) + 180, 4),
            "plot": [["$\\vec{F}_1$", *f["F1"], "blue", -1.0], ["$\\vec{F}_2$", *f["F2"], "blue", -1.0],
                     ["$-\\vec{F}_R$", *b, "red", -1.0]]}


def spec() -> dict:
    b = balance()
    car = data(5)["car_kmh"]
    crate = data(5)["crate_own"]["push"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("a puck on ice slides a long way; with no friction it would never stop.",
              "why does a rolling ball stop? (Friction and air.)", "things keep doing what they are doing."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one law, three ideas: inertia, frames, equilibrium.", "what is inertia? (Resistance to change.)",
               "no net force, no change."),
              [T("State Newton's first law."), T("Explain inertia and how mass measures it."),
               T("Say what an inertial frame is."), T("Spot static and dynamic equilibrium.")]),

        slide("k01", "concepts", "The first law", 3,
              ("a body keeps its velocity unless a net outside force acts.", "a hockey puck slides on ice: what "
               "slows it? (A little friction.)", "no push, no change."),
              [T("A body at rest stays at rest.", "c_law"),
               T("A moving body keeps a constant velocity.", "c_law"),
               T("Both hold unless a net outside force acts.", "c_law"),
               EQ("\\vec{F}_{net} = 0 \\;\\Rightarrow\\; \\vec{v} = \\mathrm{constant}")]),
        slide("k02", "concepts", "Inertia and mass", 3,
              ("inertia is how hard it is to change an object's motion; mass measures it.", "which is harder to "
               "push from rest, a bike or a car? (The car.)", "more mass, more inertia."),
              [T("Inertia: a body resists changes to its motion.", "c_inertia"),
               T("Mass measures inertia; the first law is the law of inertia.", "c_inertia"),
               T("Weight is the pull of gravity; it is not the same as mass.", "c_inertia")]),
        slide("k03", "concepts", "Inertial frames", 3,
              ("the law holds only in frames that are not accelerating.", "in a bus that brakes, a ball rolls forward "
               "with no push. Why? (The bus frame is accelerating.)", "a non-accelerating viewpoint."),
              [T("An inertial frame is one where the first law holds.", "c_frame"),
               T("A frame moving at constant velocity relative to it is also inertial.", "c_frame"),
               T("An accelerating frame is not inertial.", "c_frame"),
               T("The Earth is close enough for most problems.", "c_frame")]),
        slide("k04", "concepts", "Equilibrium", 2,
              ("balanced forces mean no acceleration, at rest or moving.", "a car on cruise control on a straight "
               "road: equilibrium? (Yes, dynamic.)", "balanced forces."),
              [T("Equilibrium: the net force is zero.", "c_eq"),
               T("Static equilibrium: at rest.", "c_eq"),
               T("Dynamic equilibrium: moving at constant velocity.", "c_eq")]),

        slide("e1a", "example", "Example 1: when does the law apply?", 2,
              ("the book's Example 5.1.", "is a moving car in equilibrium? (It can be.)", "check the velocity."),
              [T("(a) A car is parked outside a house."),
               T(f"(b) A car moves down a straight street at a steady {g(car)} km/h."),
               T("Does the first law apply in each case?")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("constant velocity, including zero, means zero net force.", "in (b), which forces balance? (Engine "
               "drive and friction.)", "steady means balanced."),
              [T("(a) Yes: the velocity is zero and stays zero; net force 0 N."),
               T("Static equilibrium.", None, 1),
               T("(b) Yes: the velocity is constant; net force 0 N."),
               T("The forward drive equals the friction: dynamic equilibrium.", None, 1)]),

        slide("e2a", "example", "Example 2: a balancing force", 2,
              ("use the two skaters of section 5.2.", "what force would stop the third skater accelerating? "
               "(One equal and opposite to the net force.)", "cancel the net force."),
              [EQ(f"\\vec{{F}}_R = {b['R']}"),
               T(f"That is {b['mag']} N at {b['ang']}°."),
               T("What one extra force puts the skater in equilibrium?")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("add the negative of the resultant.", "what is the net force now? (Zero.)", "same size, opposite way."),
              [EQ(f"-\\vec{{F}}_R = {b['B']}", answer=True),
               T(f"Size {b['mag']} N, at {b['bang']}° from +x."),
               T("The three forces now add to zero.")], diagram="d_bal"),

        slide("y01", "example", "Your turn: a crate at steady speed", 2,
              ("our own numbers.", "is a net force needed to keep it moving? (No.)", "steady means balanced."),
              [T(f"You push a crate across a floor with {g(crate)} N."),
               T("It moves at a constant velocity."),
               T("How big is the friction force on the crate?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("constant velocity means zero net force.", "what if you push harder? (It speeds up.)", "balanced."),
              [EQ(f"f = {g(crate)}\\;\\mathrm{{N}}", answer=True),
               T("It points opposite to the motion.")]),

        slide("z01", "close", "Summary", 2,
              ("next: Newton's second law, when forces do not balance.", "what does zero net force mean? (Constant "
               "velocity.)", "no net force, no change."),
              [T("No net force: the velocity stays the same."), T("Mass measures inertia."),
               T("The law holds in inertial frames."), T("Equilibrium can be static or dynamic.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the car is the book's Example 5.1 "
               "and the skaters are from section 5.2; the crate uses our own numbers.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe Newton's first law of motion.",
                   "Recognize friction as an external force.",
                   "Define inertia.",
                   "Identify inertial reference frames.",
                   "Calculate equilibrium for a system."],
                  slides,
                  [claim("c_law", "A body at rest stays at rest and a moving body keeps a constant velocity unless a "
                                  "net external force acts on it."),
                   claim("c_inertia", "Inertia is resistance to a change in motion; mass measures it."),
                   claim("c_frame", "An inertial frame is one in which the first law holds; frames moving at constant "
                                    "velocity relative to it are also inertial."),
                   claim("c_eq", "Equilibrium means zero net force: static if at rest, dynamic if moving at constant "
                                 "velocity.")],
                  [drawing("d_bal", "vector_plot", "The two pushes and the balancing force close the triangle.",
                           vecs=b["plot"], mode="chain", axes=["x", "y"])])
