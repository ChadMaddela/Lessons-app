"""11.4 Conservation of Angular Momentum (OpenStax 11.4). Our own words and drawings. Book values come from
assets/up1/data/ch11.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "11.04"
TITLE = "Conservation of Angular Momentum"
IU = "\\;\\mathrm{kg}\\cdot\\mathrm{m}^2"
LU = "\\;\\mathrm{kg}\\cdot\\mathrm{m}^2\\mathrm{/s}"


def flywheels() -> dict:
    """The book's Example 1: a flywheel at 600 rpm is coupled to a second, at rest, with three times its I.
    L is kept: I w0 = 4 I w; K_f / K_i = (4 I w^2) / (I w0^2) = 1/4."""
    f = data(11)["flywheels"]
    n = 1 + f["ratio"]
    w = f["rpm"] / n
    keep = (n * (1 / n) ** 2)
    return {"rpm": g(f["rpm"]), "k": g(f["ratio"]), "n": g(n), "w": g(w), "wr": sf(w * 2 * math.pi / 60, 3),
            "keep": f"\\tfrac{{1}}{{{g(round(1 / keep))}}}", "lost": g(round(100 * (1 - keep)))}


def gymnast() -> dict:
    """The book's Example 2: an 80.0 kg gymnast, a 1.8 m rod turning about its centre at 1.0 rev/s, tucks into a
    0.9 m rod. Her centre of mass falls from 3.0 m to 1.8 m. I = m L^2 / 12; w_f = (I_0 / I_f) w_0; fall time from
    h = g t^2 / 2 (the book rounds 0.495 s to 0.5 s); turns = w_f t."""
    gy = data(11)["gymnast"]
    G = data(11)["g"]
    I0, If = gy["m"] * gy["L0"] ** 2 / 12, gy["m"] * gy["Lf"] ** 2 / 12
    wf = I0 / If * gy["rev_s"]
    dh = gy["h0"] - gy["hf"]
    t = math.sqrt(2 * dh / G)
    return {"m": sf(gy["m"], 3), "L0": sf(gy["L0"], 2), "Lf": sf(gy["Lf"], 1), "w0": sf(gy["rev_s"], 2),
            "h0": sf(gy["h0"], 2), "hf": sf(gy["hf"], 2), "dh": sf(dh, 2), "g": g(G), "I0": sf(I0, 3),
            "If": sf(If, 2), "wf": sf(wf, 2), "t": sf(t, 3), "turns": sf(wf * t, 3), "whole": g(round(wf * t)), "near": "Almost" if wf * t < round(wf * t) else "About", "book_t": g(gy["book_t"])}


def bullet() -> dict:
    """The book's Example 3: a 2.0 g bullet at 500.0 m/s hits the rim of a 3.2 kg, 0.5 m disk along a tangent
    and stays in it. L_i = m v R; I_f = (m + M/2) R^2; w = L_i / I_f (the book prints R for R^2 and rounds 1.25 to
    1.2 rad/s)."""
    b = data(11)["bullet"]
    m = b["m_g"] / 1000
    Li = m * b["v"] * b["R"]
    If = (m + b["M"] / 2) * b["R"] ** 2
    K0, K1 = 0.5 * m * b["v"] ** 2, 0.5 * If * (Li / If) ** 2
    return {"mg": sf(b["m_g"], 2), "m": sf(m, 2), "v": sf(b["v"], 4), "M": sf(b["M"], 2), "R": g(b["R"]),
            "Li": sf(Li, 2), "half": sf(b["M"] / 2, 2), "mM": sf(m + b["M"] / 2, 4), "If": sf(If, 4),
            "w": sf(Li / If, 3), "book": sf(b["book_w"], 2), "K0": g(round(K0)), "K1": sf(K1, 2)}


def merry() -> dict:
    """The book's exercise: a merry-go-round at 4.0 rev/min; children climb on and I grows by 25%. L is kept:
    w_f = w_0 / 1.25 (the book prints no answer)."""
    mc = data(11)["merry_change"]
    k = 1 + mc["I_up"]
    return {"w0": sf(mc["rpm"], 2), "pct": g(round(100 * mc["I_up"])), "k": sf(k, 3), "w": sf(mc["rpm"] / k, 2)}


def spec() -> dict:
    fl, gy, bu, mg = flywheels(), gymnast(), bullet(), merry()
    slides = [
        slide("s01", "intro", "Conservation of\nAngular Momentum", 2, ("a skater spins faster with the arms pulled in.", "what is pushing her to "
              "spin faster? (Nothing: L stays the same, I gets smaller.)", "no torque, L stays the same."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one rule: no outside torque, L does not change.", "what is L for a rigid body? (Iω.)",
               "I_i ω_i = I_f ω_f."),
              [T("Use conservation of $L$ to find ω when $I$ changes."),
               T("Explain why the kinetic energy can change while $L$ stays the same.")]),

        slide("k01", "concepts", "When L is conserved", 3,
              ("like momentum: no outside force, p stays; no outside torque, L stays.", "do the forces between "
               "parts of the system count? (No: their torques cancel.)", "Στ_ext = 0 ⇒ L constant."),
              [EQ("\\frac{d\\vec{L}}{dt} = \\sum\\vec{\\tau}_{\\mathrm{ext}} = 0 \\;\\Rightarrow\\; "
                  "\\vec{L} = \\mathrm{constant}"),
               EQ("I_i\\,\\omega_i = I_f\\,\\omega_f"),
               T("Holds whatever happens inside the system.", "c_cons")]),
        slide("k02", "concepts", "Changing I", 3,
              ("pull mass in: I falls, so ω rises.", "the skater stretches her arms out again: what happens? "
               "(She slows down.)", "smaller I, faster spin."),
              [EQ("\\omega_f = \\frac{I_i}{I_f}\\,\\omega_i"),
               T("Mass moved toward the axis: $I$ smaller, ω larger.", "c_change")]),
        slide("k03", "concepts", "Kinetic energy can change", 3,
              ("L is kept but K is not: pulling the arms in takes work by her muscles.", "when two wheels lock "
               "together, where does K go? (Heat, sound.)", "L kept; K need not be."),
              [EQ("K = \\frac{L^2}{2I} \\;\\Rightarrow\\; \\frac{K_f}{K_i} = \\frac{I_i}{I_f}"),
               T("Smaller $I$: more $K$ (inside work adds it).", "c_energy"),
               T("Bodies that lock together: $K$ is lost.", "c_energy")]),

        slide("e1a", "example", "Example 1: two flywheels", 2,
              ("the book's coupled flywheels; the coupling force is inside the system.", "will the pair turn faster "
               "or slower than 600 rpm? (Slower.)", "L before = L after."),
              [T(f"A flywheel turns at {fl['rpm']} rpm. A second flywheel, at rest, has {fl['k']} times its $I$."),
               T("They are coupled and turn together on a frictionless shaft (no outside torque)."),
               T("Find ω, and the share of $K$ lost.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              (f"in rad/s: {fl['wr']}.", "why is energy lost? (The two wheels rub until they turn together.)",
               "L kept; K is not."),
              [EQ(f"I\\omega_0 = ({fl['n']}I)\\,\\omega \\;\\Rightarrow\\; \\omega = \\frac{{{fl['rpm']}}}{{{fl['n']}}} = "
                  f"{fl['w']}\\;\\mathrm{{rpm}}", answer=True),
               EQ(f"\\frac{{K_f}}{{K_i}} = \\frac{{({fl['n']}I)\\,\\omega^2}}{{I\\omega_0^2}} = {fl['n']}\\left(\\frac{{\\omega}}{{\\omega_0}}\\right)^2 = "
                  f"{fl['n']}\\left(\\frac{{1}}{{{fl['n']}}}\\right)^2 = {fl['keep']}"),
               T(f"So {fl['lost']}% of the kinetic energy is lost.")]),

        slide("e2a", "example", "Example 2: a gymnast's dismount", 2,
              ("the book's gymnast, treated as a thin rod turning about its centre.", "what is I for a rod about "
               "its centre? (mL²/12.)", "I_i ω_i = I_f ω_f, then time of fall."),
              [T(f"An {gy['m']} kg gymnast, modelled as a {gy['L0']} m rod turning about its centre, spins at "
                 f"{gy['w0']} rev/s."),
               T(f"She tucks into a {gy['Lf']} m rod. (a) Find her new ω."),
               T(f"(b) Her centre of mass falls from {gy['h0']} m to {gy['hf']} m. How many turns can she make?")]),
        slide("e2b", "example", "Example 2: tucking in", 3,
              ("half the length: a quarter of the I, four times the spin.", "why can we keep rev/s here? (Both sides "
               "use the same unit.)", "ω_f = (I_i/I_f)ω_i."),
              [EQ(f"I_i = \\tfrac{{1}}{{12}}({gy['m']})({gy['L0']})^2 = {gy['I0']}{IU}"),
               EQ(f"I_f = \\tfrac{{1}}{{12}}({gy['m']})({gy['Lf']})^2 = {gy['If']}{IU}"),
               EQ(f"(a)\\;\\; \\omega_f = \\frac{{{gy['I0']}}}{{{gy['If']}}}({gy['w0']}) = {gy['wf']}\\;\\mathrm{{rev/s}}",
                  answer=True)]),
        slide("e2c", "example", "Example 2: the fall", 3,
              (f"the book rounds the time to {gy['book_t']} s.", "does the spin change the fall? (No: the fall is "
               "free fall of the centre of mass.)", "time of fall × spin rate."),
              [EQ(f"\\Delta h = {gy['h0']} - {gy['hf']} = {gy['dh']}\\;\\mathrm{{m}}"),
               EQ(f"t = \\sqrt{{\\frac{{2\\Delta h}}{{g}}}} = \\sqrt{{\\frac{{2({gy['dh']})}}{{{gy['g']}}}}} = "
                  f"{gy['t']}\\;\\mathrm{{s}}"),
               EQ(f"(b)\\;\\; ({gy['wf']})({gy['t']}) = {gy['turns']}\\;\\mathrm{{turns}}", answer=True),
               T(f"{gy['near']} {gy['whole']} full turns before she lands (she starts the drop with no "
                 "vertical speed).")]),

        slide("e3a", "example", "Example 3: a bullet hits a disk", 2,
              ("the book's example; the axle force gives no torque about the axle.", "is momentum p kept? (No: the "
               "axle pushes. L about the axle is.)", "L of the bullet = L of bullet + disk."),
              [T(f"A {bu['mg']} g bullet at {bu['v']} m/s hits the rim of a disk along a tangent and stays in it."),
               T(f"The disk ({bu['M']} kg, radius {bu['R']} m) was at rest on a fixed axle."),
               T("Find the disk's angular velocity.")], diagram="d_bullet"),
        slide("e3b", "example", "Example 3: solution", 3,
              (f"the book prints {bu['book']} rad/s; K drops from {bu['K0']} J to {bu['K1']} J.", "where is the "
               "bullet at the end? (At the rim, at distance R.)", "mvR = Iω."),
              [EQ(f"L_i = mvR = ({bu['m']})({bu['v']})({bu['R']}) = {bu['Li']}{LU}"),
               EQ(f"I_f = \\left(m + \\tfrac{{1}}{{2}}M\\right)R^2 = ({bu['m']} + {bu['half']})({bu['R']})^2 = ({bu['mM']})({bu['R']})^2 = {bu['If']}{IU}"),
               EQ(f"\\omega = \\frac{{L_i}}{{I_f}} = \\frac{{{bu['Li']}}}{{{bu['If']}}} = {bu['w']}\\;\\mathrm{{rad/s}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: a merry-go-round", 2,
              ("the book's exercise; it prints no answer.", "more I: faster or slower? (Slower.)",
               "I_i ω_i = I_f ω_f."),
              [T(f"A merry-go-round turns freely at {mg['w0']} rpm."),
               T(f"Children climb on and its $I$ grows by {mg['pct']}%. Find the new rate.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("no outside torque: L is kept.", f"what is I_f/I_i? ({mg['k']}.)", "ω_f = ω_i I_i/I_f."),
              [EQ(f"I_f = {mg['k']}\\,I_i"),
               EQ(f"\\omega_f = \\frac{{{mg['w0']}}}{{{mg['k']}}} = {mg['w']}\\;\\mathrm{{rpm}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: spinning tops and gyroscopes.", "when is L kept? (No outside torque.)", "I_i ω_i = I_f ω_f."),
              [T("No outside torque: $\\vec{L}$ is constant."), T("$I_i\\omega_i = I_f\\omega_f$."),
               T("$K$ can rise (inside work) or fall (locking together).")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "flywheels, gymnast and bullet; the exercise is the book's merry-go-round.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Use conservation of angular momentum to find the angular velocity of a system whose moment of "
                   "inertia changes.",
                   "Explain how the rotational kinetic energy changes when both the moment of inertia and the "
                   "angular velocity change."],
                  slides,
                  [claim("c_cons", "When the net external torque on a system is zero, its angular momentum is "
                                   "constant: I_i omega_i = I_f omega_f."),
                   claim("c_change", "If the mass moves toward the axis, I decreases and omega increases so that "
                                     "I omega stays constant."),
                   claim("c_energy", "With L constant, K = L^2 / (2I): K grows when I shrinks (internal work) and "
                                     "is lost when bodies lock together.")],
                  [drawing("d_bullet", "bullet_disk", "The bullet strikes the rim along a tangent.",
                           bullet="$m,\\ v$", disk="$M$", radius="$R$")])
