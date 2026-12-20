"""5.02 Forces (OpenStax 5.1). Our own words and drawings. Book values come from assets/up1/data/ch05.json; every
number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks import vec
from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "5.02"
TITLE = "Forces"


def pair(key: str, sides=(-1.0, -1.0)) -> dict:
    """Net force of two forces given as components (N)."""
    f = data(5)[key]
    a, b = tuple(f["F1"]), tuple(f["F2"])
    n = vec.add(a, b)
    return {"F1": vec.vtex(a, dp=1, unit="N"), "F2": vec.vtex(b, dp=1, unit="N"), "net": vec.vtex(n, dp=1, unit="N"),
            "nx": sf(n[0], 3 if abs(n[0]) >= 10 else 2), "ny": sf(n[1], 3 if abs(n[1]) >= 10 else 2), "mag": sf(vec.mag(n), 3),
            "ang": sf(vec.angle(n), 3),
            "plot": [["$\\vec{F}_1$", *a, "blue", sides[0]], ["$\\vec{F}_2$", *b, "blue", sides[1]]]}


def spec() -> dict:
    s, t, y = pair("skaters"), pair("two_forces", (1.0, 1.0)), pair("turn_forces_own")
    sk = data(5)["skaters"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("a force is a push or a pull; this chapter explains how forces change motion.",
              "name a push and a pull you did today. (Door, bag.)", "push or pull."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("forces are vectors, so chapter 2 tools apply.", "what does a vector have? (Size and direction.)",
               "add forces like arrows."),
              [T("Tell kinematics from dynamics."), T("Treat force as a vector."),
               T("Find the net force on an object."), T("Draw a simple free-body diagram.")]),

        slide("k01", "concepts", "What a force is", 3,
              ("kinematics says how things move; dynamics says why.", "is gravity a contact force? (No, it acts at "
               "a distance.)", "push or pull, with a direction."),
              [T("Kinematics describes motion; dynamics explains its cause.", "c_dyn"),
               T("A force is a push or a pull, with a size and a direction.", "c_vec"),
               T("Contact forces need touching: a hand, a rope, a floor.", "c_kind"),
               T("Field forces act at a distance: gravity, magnetism.", "c_kind")]),
        slide("k02", "concepts", "Net force", 3,
              ("add all the forces on one object as vectors.", "two equal pulls in opposite directions: net force? "
               "(Zero.)", "add the arrows."),
              [EQ("\\vec{F}_{net} = \\sum\\vec{F} = \\vec{F}_1 + \\vec{F}_2 + \\cdots"),
               EQ("F_{net} = \\sqrt{F_x^2 + F_y^2}, \\quad \\theta = \\tan^{-1}\\frac{F_y}{F_x}"),
               T("Use components: add the x parts, then the y parts.", "c_net")]),
        slide("k03", "concepts", "Free-body diagrams", 3,
              ("draw only the object and the forces on it.", "do we draw the force the box puts on the table? (No.)",
               "object as a dot, forces as arrows."),
              [T("Draw the object as a dot at the origin.", "c_fbd"),
               T("Draw every outside force on it as an arrow from the dot.", "c_fbd"),
               T("Leave out the net force and forces the object exerts.", "c_fbd"),
               T("A box at rest on a table: weight down, normal force up.", "c_fbd")], diagram="d_box"),
        slide("k04", "concepts", "The newton", 2,
              ("a stretched spring gives a standard force; a spring scale uses this.", "about how heavy is a small "
               "apple? (About 1 N.)", "1 N gives 1 kg an acceleration of 1 m/s²."),
              [EQ("1\\;\\mathrm{N} = 1\\;\\mathrm{kg}\\cdot\\mathrm{m/s^2}"),
               T("A spring stretched a set amount gives a standard force.", "c_unit"),
               T("A small apple weighs about 1 N.", "c_unit")]),

        slide("e1a", "example", "Example 1: two skaters push a third", 2,
              ("the book's skater example; the two pushes are at 90°.", "will the net force be 70 N? (No: they are "
               "at right angles.)", "add as vectors."),
              [T(f"One skater pushes with {sf(sk['F1'][0], 3)} N along x."),
               T(f"The other pushes with {sf(sk['F2'][1], 3)} N along y."),
               T("Find the net force on the third skater.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("components first, then size and angle.", "is it closer to x or to y? (y, the bigger push.)",
               "Pythagoras."),
              [EQ(f"\\vec{{F}}_{{net}} = {s['net']}"),
               EQ(f"F_{{net}} = \\sqrt{{{s['nx']}^2 + {s['ny']}^2}} = {s['mag']}\\;\\mathrm{{N}}", answer=True),
               EQ(f"\\theta = \\tan^{{-1}}\\frac{{{s['ny']}}}{{{s['nx']}}} = {s['ang']}^\\circ", answer=True),
               T("The angle is measured from the +x axis.")], diagram="d_sk"),

        slide("e2a", "example", "Example 2: two forces in components", 2,
              ("the book's second case.", "which parts do we add? (x with x, y with y.)", "add parts."),
              [EQ(f"\\vec{{F}}_1 = {t['F1']}"), EQ(f"\\vec{{F}}_2 = {t['F2']}"),
               T("Find the net force, its size and its direction.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("same steps as before.", "which quadrant? (First: both parts positive.)", "add parts, then size."),
              [EQ(f"\\vec{{F}}_{{net}} = {t['net']}", answer=True),
               EQ(f"F_{{net}} = \\sqrt{{{t['nx']}^2 + {t['ny']}^2}} = {t['mag']}\\;\\mathrm{{N}}", answer=True),
               EQ(f"\\theta = {t['ang']}^\\circ", answer=True)], diagram="d_two"),

        slide("y01", "example", "Your turn: net force", 2,
              ("our own numbers.", "what is the x part of the net force? (Add the x parts.)", "add parts."),
              [EQ(f"\\vec{{F}}_1 = {y['F1']}"), EQ(f"\\vec{{F}}_2 = {y['F2']}"),
               T("Find the net force, its size and its direction.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("equal parts give 45°.", f"why {y['ang']}°? (Equal x and y parts.)", "add parts, then size."),
              [EQ(f"\\vec{{F}}_{{net}} = {y['net']}", answer=True),
               EQ(f"F_{{net}} = {y['mag']}\\;\\mathrm{{N}}, \\quad \\theta = {y['ang']}^\\circ", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: Newton's first law.", "what is the net force? (The vector sum of all forces.)",
               "forces are arrows; add them."),
              [T("A force is a push or a pull, and a vector."),
               T("Net force = vector sum of all outside forces."),
               T("A free-body diagram shows only the forces on the object.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the skaters and the two-force "
               "case are the book's; the last practice uses our own numbers.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Distinguish between kinematics and dynamics.",
                   "Understand the definition of force.",
                   "Identify simple free-body diagrams.",
                   "Define the SI unit for force, the newton.",
                   "Describe force as a vector."],
                  slides,
                  [claim("c_dyn", "Kinematics describes motion; dynamics studies how forces cause motion."),
                   claim("c_vec", "A force is a push or a pull with magnitude and direction: a vector."),
                   claim("c_kind", "Contact forces need contact; field forces such as gravity act at a distance."),
                   claim("c_net", "The net force is the vector sum of all the external forces on an object."),
                   claim("c_fbd", "A free-body diagram shows the object as a point with all external forces on it."),
                   claim("c_unit", "One newton gives a 1 kg mass an acceleration of 1 m/s^2; a small apple weighs "
                                   "about 1 N.")],
                  [drawing("d_box", "fbd", "Free-body diagram of a box at rest on a table.",
                           forces=[["$\\vec{N}$", 90, 0.8, "blue"], ["$\\vec{w}$", -90, 0.8, "red"]], body="block"),
                   drawing("d_sk", "vector_plot", "The two pushes added tail to head give the net force.",
                           vecs=s["plot"], mode="chain", resultant=["$\\vec{F}_{net}$", "red", 1.0], axes=["x", "y"]),
                   drawing("d_two", "vector_plot", "The two forces added tail to head give the net force.",
                           vecs=t["plot"], mode="chain", resultant=["$\\vec{F}_{net}$", "red", -1.0, 0.4],
                           axes=["x", "y"])])
