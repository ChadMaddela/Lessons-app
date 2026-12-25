"""5.8 Electric Dipoles (University Physics Vol. 2, 5.8). Our own words; the section has no worked examples, so the
examples and the exercise are ours, with values in assets/up2/data/ch05.json, and every number on a slide is computed
below. The book writes the torque with the symbol r; we use tau. The far field kp/z^3 is the book's 5.5 result on the
line through the middle of the dipole, at right angles to it."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "05.08"
TITLE = "Electric Dipoles"


def torque() -> dict:
    """Our example: p = q d; tau = p E sin(theta)."""
    o = data(5)["own"]
    q, dd = o["dip_q_nC"] * 1e-9, o["dip_d_mm"] * 1e-3
    p = q * dd
    tau = p * o["dip_E"] * math.sin(math.radians(o["dip_angle"]))
    return {"qn": sf(o["dip_q_nC"], 3), "dm": sf(o["dip_d_mm"], 3), "q": sci(q, 3), "d": sci(dd, 3),
            "p": sci(p, 3), "E": sci(o["dip_E"], 3), "th": g(o["dip_angle"]), "tau": sci(tau, 3),
            "max": sci(p * o["dip_E"], 3)}


def far() -> dict:
    """Our example: field of the same dipole far away on its middle line, E = k p / z^3."""
    c, o = data(5)["const"], data(5)["own"]
    p = o["dip_q_nC"] * 1e-9 * o["dip_d_mm"] * 1e-3
    return {"p": sci(p, 3), "z": sf(o["dip_z"], 3), "k": sci(c["k"], 3),
            "E": sf(c["k"] * p / o["dip_z"] ** 3, 3)}


def spec() -> dict:
    tq, fr = torque(), far()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a water molecule has a + end and a − end.", "what happens to a compass in "
              "a magnetic field? (It turns to line up.)", "a dipole turns to line up with E."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("dipoles explain why water dissolves salt and how microwave ovens heat food.", "what is a dipole? "
               "(A + and − pair.)", "equal and opposite charges a small distance apart."),
              [T("Describe permanent and induced dipoles."),
               T("Find a dipole moment."),
               T("Find the torque on a dipole in a field.")]),

        slide("k01", "concepts", "The dipole moment", 2,
              ("p measures how strong the pair is: more charge or more separation, bigger p.", "which way does p "
               "point? (From − to +.)", "p = qd."),
              [T("Charges $+q$ and $-q$ a distance $d$ apart.", "c_moment"),
               EQ("\\vec{p} = q\\vec{d}"),
               T("$\\vec{d}$ points from $-q$ to $+q$. Units: C·m.", "c_moment")]),
        slide("k02", "concepts", "A dipole in a uniform field", 3,
              ("the two forces are equal and opposite, so the dipole does not move off, but it turns.", "when is "
               "the torque zero? (When p lines up with E.)", "no push, only a twist."),
              [T("The forces on $+q$ and $-q$ cancel: no net force.", "c_torque"),
               T("They twist the dipole toward the field:", "c_torque"),
               EQ("\\vec{\\tau} = \\vec{p} \\times \\vec{E}, \\quad \\tau = pE\\sin\\theta"),
               T("$\\theta$: angle between $\\vec{p}$ and $\\vec{E}$.", "c_torque")],
              diagram="d_dipole"),
        slide("k03", "concepts", "Induced dipoles", 2,
              ("a field pulls the nucleus one way and the electron cloud the other.", "does the induced dipole line "
               "up with E? (Yes.)", "a field can make a dipole."),
              [T("Permanent dipole: the molecule is lopsided anyway (water).", "c_induced"),
               T("Induced dipole: a field stretches a neutral atom into a dipole.", "c_induced"),
               T("Both kinds tend to line up with the field.", "c_induced")]),
        slide("k04", "concepts", "The field of a dipole", 2,
              ("from the electric field section: on the middle line, far away.", "faster or slower fall-off than a point charge? "
               "(Faster.)", "falls off as 1/z³."),
              [T("At distance $z$ on its middle line (at right angles to $\\vec{d}$), with $z \\gg d$:", "c_far"),
               EQ("E \\approx k\\frac{p}{z^3}\\;\\text{(opposite to }\\vec{p}\\text{)}"),
               T("Near a dipole in a field: total field = outside field + dipole's field.", "c_far")]),

        slide("e1a", "example", "Example 1: torque on a dipole", 1,
              ("our own example.", "will it turn toward the field or away? (Toward.)", "first p, then τ."),
              [T(f"Charges $\\pm{tq['qn']}$ nC are {tq['dm']} mm apart."),
               T(f"The dipole makes {tq['th']}° with a field of ${tq['E']}$ N/C."),
               T("Find the dipole moment and the torque.")], diagram="d_dipole"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("convert nC and mm to C and m.", "what angle gives the biggest torque? (Ninety degrees.)",
               "p = qd, τ = pE sin θ."),
              [EQ(f"p = qd = ({tq['q']})({tq['d']}) = {tq['p']}\\;\\mathrm{{C}}\\cdot\\mathrm{{m}}"),
               EQ(f"\\tau = pE\\sin\\theta = ({tq['p']})({tq['E']})\\sin {tq['th']}^\\circ"),
               EQ(f"\\tau = {tq['tau']}\\;\\mathrm{{N}}\\cdot\\mathrm{{m}}", answer=True)]),
        slide("e2a", "example", "Example 2: the dipole's own field", 1,
              ("our own example, same dipole.", "is z much bigger than d? (Yes.)", "kp/z³."),
              [T(f"Find the field of the dipole in example 1 at {fr['z']} m from it, on its middle line.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("cube the distance.", "at twice the distance? (An eighth.)", "fast fall-off."),
              [EQ(f"E = k\\frac{{p}}{{z^3}} = \\frac{{({fr['k']})({fr['p']})}}{{({fr['z']})^3}}"),
               EQ(f"E = {fr['E']}\\;\\mathrm{{N/C}}\\;\\text{{(opposite to }}\\vec{{p}}\\text{{)}}", answer=True)]),

        slide("y01", "example", "Your turn: biggest and smallest torque", 2,
              ("our own exercise, same dipole and field.", "at what angle is the torque largest? (Ninety "
               "degrees.)", "sin θ decides."),
              [T("For the dipole in example 1, find the largest torque."),
               T("At what angle is the torque zero?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the dipole settles where the torque is zero, lined up with E.", "is there a second zero? (Yes, "
               "pointing exactly against E, but it is unstable.)", "τ = pE at most."),
              [T("Largest torque at $\\theta = 90^\\circ$ ($\\sin\\theta = 1$):"),
               EQ(f"\\tau_{{\\mathrm{{max}}}} = pE = ({tq['p']})({tq['E']}) = {tq['max']}\\;\\mathrm{{N}}\\cdot\\mathrm{{m}}",
                  answer=True),
               T("Zero torque at $\\theta = 0$ (stable) and $\\theta = 180^\\circ$ (unstable).")]),

        slide("z01", "close", "Summary", 2,
              ("end of chapter 5.", "what does a field do to a dipole? (Turns it.)", "p = qd, τ = pE sin θ."),
              [T("Dipole moment $\\vec{p} = q\\vec{d}$, from − to +, in C·m."),
               T("Uniform field: no net force, torque $\\tau = pE\\sin\\theta$."),
               T("A field also induces dipoles; dipoles line up with the field.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the examples and the exercise are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe a permanent dipole.",
                   "Describe an induced dipole.",
                   "Define and calculate an electric dipole moment.",
                   "Explain the physical meaning of the dipole moment."],
                  slides,
                  [claim("c_moment", "The dipole moment is p = q d, with d pointing from -q to +q."),
                   claim("c_torque", "In a uniform field the net force on a dipole is zero and the torque is "
                                     "tau = p x E."),
                   claim("c_induced", "A field induces a dipole in a neutral atom; permanent and induced dipoles "
                                      "align with the external field."),
                   claim("c_far", "Far from a dipole its field is E = (1/4 pi eps0) p / z^3; the total field is the "
                                  "external field plus the dipole's field.")],
                  [drawing("d_dipole", "e_dipole", "A dipole tilted in a uniform field: equal and opposite forces turn "
                           "it.", angle=float(data(5)["own"]["dip_angle"]))])
