"""10.8 Newton's Second Law for Rotation (OpenStax 10.8). Our own words and drawings. Book values come from
assets/up1/data/ch10.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "10.08"
TITLE = "Newton's Second Law for Rotation"
TU = "\\;\\mathrm{N}\\cdot\\mathrm{m}"
IU = "\\;\\mathrm{kg}\\cdot\\mathrm{m}^2"


def merry() -> dict:
    """The book's Example 1: a father pushes with 250 N at the edge, at right angles to the radius, of a 1.50 m
    merry-go-round (a uniform disk). The book states 200.0 kg but solves with 50.0 kg (its answers 6.67 and
    4.44 rad/s^2 need 50.0 kg); 50.0 kg is used. (b) An 18.0 kg child sits 1.25 m from the centre."""
    m = data(10)["merry_push"]
    I0 = 0.5 * m["M"] * m["R"] ** 2
    tau = m["R"] * m["F"]
    Ic = m["mc"] * m["rc"] ** 2
    a1, a2 = tau / I0, tau / (I0 + Ic)
    return {"F": g(m["F"]), "M": sf(m["M"], 3), "stated": sf(m["book_M_stated"], 4), "R": sf(m["R"], 3),
            "mc": sf(m["mc"], 3), "rc": sf(m["rc"], 3), "I0": sf(I0, 4), "tau": g(tau), "Ic": sf(Ic, 4),
            "I": sf(I0 + Ic, 4), "a1": sf(a1, 3), "a2": sf(a2, 3), "t": sf(m["t"], 3), "w1": sf(a1 * m["t"], 3),
            "w2": sf(a2 * m["t"], 3), "drop": g(round(100 * (1 - a2 / a1)))}


def fan() -> dict:
    """The book's exercise: jet fan blades, I = 30.0 kg m^2, from rest to 20 rev/s in 10 s, then from 20 rev/s
    to rest in 20 s. tau = I alpha with alpha = d omega / dt (the book prints no answer)."""
    f = data(10)["jet_fan"]
    w = f["rev_s"] * 2 * math.pi
    a_up, a_dn = w / f["t_up"], -w / f["t_down"]
    return {"I": sf(f["I"], 3), "rev": g(f["rev_s"]), "tu": g(f["t_up"]), "td": g(f["t_down"]), "w": sf(w, 4),
            "au": sf(a_up, 4), "ad": sf(a_dn, 4), "tu_": sf(f["I"] * a_up, 3), "td_": sf(f["I"] * a_dn, 3)}


def spec() -> dict:
    mg, fa = merry(), fan()
    slides = [
        slide("s01", "intro", TITLE, 2, ("torque is to rotation what force is to straight-line motion.",
              "push a heavy and a light door equally: which turns up faster? (The light one.)",
              "τ = Iα, like F = ma."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("from the torques to the angular acceleration.", "what plays the part of mass? (I.)", "τ = Iα."),
              [T("Find α from the torques on a body turning about a fixed axis."),
               T("Explain how a larger I changes α for the same torque.")]),

        slide("k01", "concepts", "One particle", 3,
              ("a small mass on a light rod, pushed along its path.", "multiply both sides by r: what appears? "
               "(Torque on the left, mr² on the right.)", "τ = (mr²)α."),
              [EQ("F = ma_t = mr\\alpha"),
               EQ("rF = mr^2\\alpha \\;\\Rightarrow\\; \\tau = I\\alpha, \\quad I = mr^2"),
               T("The push must be along the path (at right angles to $r$).", "c_one")], diagram="d_one"),
        slide("k02", "concepts", "A rigid body", 3,
              ("add the same idea over every bit of the body.", "two torques in opposite directions: which sets "
               "α? (Their sum.)", "net torque = Iα."),
              [EQ("\\sum_i \\tau_i = I\\alpha"),
               T("Torques and $I$ about the same axis.", "c_law"),
               T("Counterclockwise +: $\\alpha$ has the sign of the net torque.", "c_law")]),
        slide("k03", "concepts", "Steps", 2,
              ("the same habits as with F = ma.", "where do you put the pivot? (On the axis.)", "sketch, torques, τ = Iα."),
              [T("1) Sketch; mark the axis. 2) Choose the system.", "c_law"),
               T("3) Draw the forces. 4) Find each torque about the axis.", "c_law"),
               T("5) $\\sum\\tau = I\\alpha$. 6) Is the answer sensible?", "c_law")]),
        slide("k04", "concepts", "More I, less α", 2,
              ("same torque, more rotational inertia: slower spin-up.", "a child climbs on: easier or harder to "
               "spin up? (Harder.)", "α = τ / I."),
              [EQ("\\alpha = \\frac{\\sum\\tau}{I}"),
               T("Mass far from the axis raises $I$ the most.", "c_more")]),

        slide("e1a", "example", "Example 1: pushing a merry-go-round", 2,
              (f"the book's example; its statement says {mg['stated']} kg but its solution uses {mg['M']} kg, "
               "which we use.", "where should the father push? (At the edge, straight along it.)", "τ = RF; I = ½MR²."),
              [T(f"A father pushes with {mg['F']} N at the edge of a merry-go-round, at right angles to the radius."),
               T(f"It is a uniform disk: {mg['M']} kg, radius {mg['R']} m."),
               T(f"Find α (a) when empty, (b) with an {mg['mc']} kg child {mg['rc']} m from the centre.")],
              diagram="d_push"),
        slide("e1b", "example", "Example 1: empty", 3,
              (f"after {mg['t']} s it would turn at {mg['w1']} rad/s.", "why sin θ = 1? (He pushes at right angles.)",
               "α = τ/I."),
              [EQ(f"I = \\tfrac{{1}}{{2}}MR^2 = \\tfrac{{1}}{{2}}({mg['M']})({mg['R']})^2 = {mg['I0']}{IU}"),
               EQ(f"\\tau = RF = ({mg['R']})({mg['F']}) = {mg['tau']}{TU}"),
               EQ(f"\\alpha = \\frac{{{mg['tau']}}}{{{mg['I0']}}} = {mg['a1']}\\;\\mathrm{{rad/s}}^2", answer=True)],
              diagram="d_push"),
        slide("e1c", "example", "Example 1: with the child", 3,
              (f"α drops by about {mg['drop']}%; after {mg['t']} s, ω = {mg['w2']} rad/s.", "same push: why less α? "
               "(Bigger I.)", "add the child's mr²."),
              [EQ(f"I_c = mr^2 = ({mg['mc']})({mg['rc']})^2 = {mg['Ic']}{IU}"),
               EQ(f"I = {mg['I0']} + {mg['Ic']} = {mg['I']}{IU}"),
               EQ(f"\\alpha = \\frac{{{mg['tau']}}}{{{mg['I']}}} = {mg['a2']}\\;\\mathrm{{rad/s}}^2", answer=True)]),

        slide("y01", "example", "Your turn: a jet engine fan", 2,
              ("the book's exercise; it prints no answer.", "which torque is bigger, speeding up or slowing down? "
               "(Speeding up: same Δω in less time.)", "α first, then τ = Iα."),
              [T(f"Fan blades have $I = {fa['I']}{IU}$."),
               T(f"(a) What torque takes them from rest to {fa['rev']} rev/s in {fa['tu']} s?"),
               T(f"(b) What torque stops them from {fa['rev']} rev/s in {fa['td']} s?")]),
        slide("y02", "example", "Your turn: answer", 3,
              ("the negative torque acts against the spin.", f"how many rad/s is "
               f"{fa['rev']} rev/s? ({fa['w']}.)", "τ = Iα."),
              [EQ(f"\\omega = ({fa['rev']})(2\\pi) = {fa['w']}\\;\\mathrm{{rad/s}}"),
               EQ(f"(a)\\;\\; \\alpha = \\frac{{{fa['w']} - 0}}{{{fa['tu']}}} = {fa['au']}\\;\\mathrm{{rad/s}}^2, \\quad "
                  f"\\tau = ({fa['I']})({fa['au']}) = {fa['tu_']}{TU}", answer=True),
               EQ(f"(b)\\;\\; \\alpha = \\frac{{0 - {fa['w']}}}{{{fa['td']}}} = {fa['ad']}\\;\\mathrm{{rad/s}}^2, \\quad "
                  f"\\tau = ({fa['I']})({fa['ad']}) = {fa['td_']}{TU}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: work and power in rotation.", "what is the rotation version of F = ma? (Στ = Iα.)", "τ = Iα."),
              [T("$\\sum\\tau = I\\alpha$ about a fixed axis."), T("Same torque, larger $I$: smaller α."),
               T("Torques and $I$ about the same axis.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example is the book's "
               "merry-go-round; the exercise is the book's jet fan.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Calculate the torques on rotating systems about a fixed axis to find the angular acceleration.",
                   "Explain how changes in the moment of inertia of a rotating system affect angular acceleration "
                   "with a fixed applied torque."],
                  slides,
                  [claim("c_one", "For a particle pushed along its circular path, rF = m r^2 alpha, so tau = I "
                                  "alpha with I = m r^2."),
                   claim("c_law", "Newton's second law for rotation about a fixed axis: the sum of the torques "
                                  "equals I alpha, torques and I taken about the same axis."),
                   claim("c_more", "For a fixed torque, a larger moment of inertia gives a smaller angular "
                                   "acceleration.")],
                  [drawing("d_one", "spinner", "A small mass on a light rod, pushed along its path.", disk=False,
                           points=[[1.0, 0, "$m$"]], force=[0, "$\\vec{F}$"], radius="$r$", radius_deg=0),
                   drawing("d_push", "spinner", "The push is at the edge, at right angles to the radius.",
                           force=[0, "$\\vec{F}$"], radius="$R$", radius_deg=0)])
