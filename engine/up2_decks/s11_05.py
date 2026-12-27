"""11.5 Magnetic Force on a Current-Carrying Conductor (University Physics Vol. 2, 11.5). Our own words; the hanging
wire and the force-per-length examples are the book's, the exercise is ours, with values in
assets/up2/data/ch11.json, and every number on a slide is computed below. The book's hanging-wire line divides by g
where it multiplies; the value 0.39 A is right."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "11.05"
TITLE = "Magnetic Force on a Current-Carrying Conductor"


def hang() -> dict:
    """The book's example: the current that makes the magnetic force hold up the wire's weight."""
    p, k = data(11)["hang"], data(11)["const"]
    return {"L": sf(p["L"], 2), "Lcm": sf(p["L"] * 100, 2), "m": sf(p["m"], 2), "mg": sf(p["m"] * 1000, 2),
            "B": sf(p["B"], 2), "g": sf(k["g"], 2), "I": sf(p["m"] * k["g"] / (p["L"] * p["B"]), 2)}


def per_length() -> dict:
    """The book's example: a 5.0 A current along +y in 0.30 T along +x, then at 30 degrees from +x."""
    p = data(11)["wire"]
    between = 90.0 - p["angle"]
    return {"I": sf(p["I"], 2), "B": sf(p["B"], 2), "a": sf(p["angle"], 2), "bt": sf(between, 2),
            "Fa": sf(p["I"] * p["B"], 2), "Fb": sf(p["I"] * p["B"] * math.sin(math.radians(between)), 2)}


def turn() -> dict:
    o = data(11)["own"]
    f = o["wire_I"] * o["wire_L"] * o["wire_B"] * math.sin(math.radians(o["wire_angle"]))
    return {"L": sf(o["wire_L"], 2), "I": sf(o["wire_I"], 2), "B": sf(o["wire_B"], 2), "a": sf(o["wire_angle"], 2),
            "F": sf(f, 2)}


def spec() -> dict:
    hg, pl, ty = hang(), per_length(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a current is moving charge, so a wire in a field feels a force.",
              "what makes an electric motor turn? (Force on its wires.)", "current in B feels a push."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("same right-hand rule, with the current in place of v.", "what replaces q v for a wire? (I times "
               "length.)", "direction and size."),
              [T("Find the direction of the force on a wire in a field."),
               T("Calculate the size of that force.")]),

        slide("k01", "concepts", "Force on a wire", 3,
              ("add up q v cross B over every charge in the wire.", "wire parallel to B: force? (Zero.)",
               "I L cross B."),
              [T("A straight wire of length $l$ carrying $I$ in a uniform field:", "wire"),
               EQ("\\vec{F} = I\\vec{l}\\times\\vec{B}, \\qquad F = IlB\\sin\\theta"),
               T("$\\vec{l}$ points along the current; θ is the angle between the current and $\\vec{B}$.", "wire")],
              diagram="d_wire"),
        slide("k02", "concepts", "Direction and loops", 2,
              ("fingers along I, curl to B, thumb gives F.", "a closed loop in a uniform field: net force? "
               "(Zero.)", "right-hand rule again."),
              [T("Right hand: fingers along $I$, curl toward $\\vec{B}$; the thumb gives $\\vec{F}$.", "wire"),
               T("A closed loop in a uniform field feels no net force: the forces on opposite parts "
                 "cancel.", "loop")]),

        slide("e1a", "example", "Example 1: a floating wire", 1,
              ("the book's example: the magnetic force holds up the wire.", "which way must the force point? "
               "(Up.)", "magnetic force equals weight."),
              [T(f"A horizontal wire {hg['Lcm']} cm long with mass {hg['mg']} g hangs in a {hg['B']} T horizontal "
                 "field perpendicular to the wire."),
               T("What current removes the tension in its supports?")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("set the upward magnetic force equal to the weight.", "would a bigger current lift it? (Yes.)",
               "IlB = mg."),
              [EQ("IlB = mg \\;\\Rightarrow\\; I = \\frac{mg}{lB}"),
               EQ(f"I = \\frac{{({hg['m']})({hg['g']})}}{{({hg['L']})({hg['B']})}} = {hg['I']}\\;\\mathrm{{A}}",
                  answer=True)]),
        slide("e2a", "example", "Example 2: force per length", 1,
              ("the book's example.", "which case has the larger force? (The perpendicular one.)",
               "F/l = IB sin theta."),
              [T(f"A {pl['I']} A current runs along $+y$."),
               T(f"Find the force per metre for $B$ = {pl['B']} T (a) along $+x$, (b) at {pl['a']}° from $+x$ "
                 "toward $+y$.")]),
        slide("e2b", "example", "Example 2: solution", 3,
              ("the angle in the formula is between the current and B.", "direction of y cross x? (Minus z.)",
               "IB sin theta, then direction."),
              [EQ(f"(a)\\ \\frac{{F}}{{l}} = IB = ({pl['I']})({pl['B']}) = {pl['Fa']}\\;\\mathrm{{N/m}}, "
                  "\\ \\text{along } -z", answer=True),
               T(f"(b) The angle between $I$ and $\\vec{{B}}$ is now {pl['bt']}°.", "wire"),
               EQ(f"(b)\\ \\frac{{F}}{{l}} = IB\\sin {pl['bt']}^{{\\circ}} = {pl['Fb']}\\;\\mathrm{{N/m}}, "
                  "\\ \\text{along } -z", answer=True)]),

        slide("y01", "example", "Your turn: a wire at an angle", 2,
              ("our own exercise.", "which angle goes in the sine? (Between wire and field.)", "IlB sin theta."),
              [T(f"A {ty['L']} m wire carries {ty['I']} A at {ty['a']}° to a {ty['B']} T field."),
               T("Find the size of the force.")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("all in SI units already.", "largest possible force? (At ninety degrees.)", "IlB sin theta."),
              [EQ(f"F = IlB\\sin\\theta = ({ty['I']})({ty['L']})({ty['B']})\\sin {ty['a']}^{{\\circ}} = {ty['F']}"
                  "\\;\\mathrm{N}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the twist on a current loop, the idea behind motors.", "force on a closed loop in uniform B? "
               "(Zero.)", "F = I l cross B."),
              [T("$\\vec{F} = I\\vec{l}\\times\\vec{B}$; $F = IlB\\sin\\theta$."),
               T("Closed loop in uniform $\\vec{B}$: no net force.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 and 2 are the book's; the exercise "
               "is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Determine the direction in which a current-carrying wire experiences a force in an external "
                   "magnetic field.",
                   "Calculate the force on a current-carrying wire in an external magnetic field."],
                  slides,
                  [claim("wire", "A straight wire of length l carrying current I in a uniform field B feels F = I l x B, "
                                 "of size IlB sin(theta), with l along the current; the direction follows the right-hand "
                                 "rule."),
                   claim("loop", "A closed current loop in a uniform magnetic field feels no net force.")],
                  [drawing("d_wire", "m_field", "A wire carrying current I to the right in a field into the page; the "
                                                "force is upward.", mode="wire",
                           labels=["$\\vec{B}$ into page", "$I$", "$\\vec{F}$"])])
