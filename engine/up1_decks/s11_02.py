"""11.2 Rolling Motion (OpenStax 11.2). Our own words and drawings. Book values come from
assets/up1/data/ch11.json; every result on a slide is computed below (SymPy for the symbolic ones)."""

from __future__ import annotations

import math

import sympy as sp

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "11.02"
TITLE = "Rolling Motion"

m, G, th, R, mu, a, al, f, h, v = sp.symbols("m g theta R mu_k a alpha f h v", positive=True)
I = sp.Symbol("I_{\\mathrm{CM}}", positive=True)


def _tex(expr) -> str:
    return sp.latex(expr).replace("\\left(\\theta \\right)", "\\theta").replace("{\\theta}", "\\theta")


def rolling() -> dict:
    """Rolling without slipping down a slope: m g sin(theta) - f = m a, f R = I alpha, a = R alpha. Then the solid
    cylinder (the book's Example 1, I = m R^2 / 2) and the friction it needs, mu_s >= f / (m g cos theta)."""
    sol = sp.solve([m * G * sp.sin(th) - f - m * a, f * R - I * al, a - R * al], [a, al, f], dict=True)[0]
    general = sp.simplify(sol[a])
    cyl = {k: sp.simplify(sol[k].subs(I, m * R ** 2 / 2)) for k in (a, al, f)}
    mus = sp.simplify(cyl[f] / (m * G * sp.cos(th)))
    mus_general = sp.simplify(sol[f] / (m * G * sp.cos(th)))
    assert sp.simplify(mus - sp.tan(th) / 3) == 0
    assert sp.simplify(mus_general - sp.tan(th) / (1 + m * R ** 2 / I)) == 0
    assert sp.simplify(general - m * G * sp.sin(th) / (m + I / R ** 2)) == 0
    disp = {"a_cyl": 2 * G * sp.sin(th) / 3, "al_cyl": 2 * G * sp.sin(th) / (3 * R), "f_cyl": m * G * sp.sin(th) / 3}
    for k, v in disp.items():
        assert sp.simplify(cyl[{"a_cyl": a, "al_cyl": al, "f_cyl": f}[k]] - v) == 0
    return {"a": "\\frac{mg\\sin\\theta}{m + I_{\\mathrm{CM}}/R^2}", "a_cyl": "\\tfrac{2}{3}g\\sin\\theta", "al_cyl": "\\frac{2g\\sin\\theta}{3R}",
            "f_cyl": "\\tfrac{1}{3}mg\\sin\\theta",
            "mus": _tex(mus), "f_gen": _tex(sp.simplify(sol[f]))}


def slipping() -> dict:
    """The book's Example 2: the solid cylinder slips; kinetic friction mu_k m g cos(theta) acts up the slope.
    m a = m g sin(theta) - mu_k m g cos(theta); I alpha = mu_k m g cos(theta) R with I = m R^2 / 2."""
    fk = mu * m * G * sp.cos(th)
    acc = sp.simplify((m * G * sp.sin(th) - fk) / m)
    alpha = sp.simplify(fk * R / (m * R ** 2 / 2))
    assert sp.simplify(acc - G * (sp.sin(th) - mu * sp.cos(th))) == 0
    return {"a": "g(\\sin\\theta - \\mu_k\\cos\\theta)", "al": _tex(alpha)}


def rover() -> dict:
    """The book's Example 3: a Mars rover wheel (thin-walled hollow cylinder, I = m r^2) rolls from rest down a
    hill h = 25.0 m high, g = 3.71 m/s^2. Energy: m g h = (1/2) m v^2 + (1/2) I (v/r)^2, so v = sqrt(g h)."""
    r = data(11)["rover"]
    vsol = sp.solve(sp.Eq(m * G * h, m * v ** 2 / 2 + (m * R ** 2) * (v / R) ** 2 / 2), v)[0]
    assert sp.simplify(vsol - sp.sqrt(G * h)) == 0
    vv = math.sqrt(r["g_mars"] * r["h"])
    return {"r": sf(r["r"], 2), "m": sf(r["m"], 2), "h": sf(r["h"], 3), "gm": sf(r["g_mars"], 3),
            "gh": sf(r["g_mars"] * r["h"], 4), "v": sf(vv, 3), "book": sf(r["book_v"], 3)}


def check() -> dict:
    """The book's exercise: a hollow cylinder on a 60 degree slope with mu_s = 0.6. Rolling without slipping
    needs mu_s >= tan(theta) / (1 + m r^2 / I): 1/2 tan(theta) for a thin hoop, 1/3 tan(theta) for a solid one.
    The book prints no answer."""
    c = data(11)["roll_check"]
    t = math.tan(math.radians(c["deg"]))
    need_h, need_s = t / 2, t / 3
    return {"deg": g(c["deg"]), "mu": sf(c["mu_s"], 1), "tan": sf(t, 4), "nh": sf(need_h, 3), "ns": sf(need_s, 3),
            "hollow_rolls": need_h <= c["mu_s"], "solid_rolls": need_s <= c["mu_s"]}


def spec() -> dict:
    ro, sl, rv, ck = rolling(), slipping(), rover(), check()
    hv = "rolls" if ck["hollow_rolls"] else "slips"
    sv = "rolls" if ck["solid_rolls"] else "slips"
    slides = [
        slide("s01", "intro", TITLE, 2, ("wheels, balls and cans: they spin and move at once.",
              "a car tyre: which point touches the road? (The bottom one.)", "rolling = turning + moving."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("three tools: the link v = Rω, Newton's laws, and energy.", "which tool needs no forces? (Energy.)",
               "roll without slipping, or slip."),
              [T("Link the moving and turning quantities of a rolling body."),
               T("Find a and α when a body rolls or slips down a slope."),
               T("Find the friction a body needs to roll without slipping."),
               T("Use energy to find the speed of a rolling body.")]),

        slide("k01", "concepts", "Rolling without slipping", 3,
              ("the contact point does not slide on the ground: for an instant it is at rest.", "how fast does the "
               "top of the wheel move? (Twice the centre's speed.)", "one turn moves the wheel one circumference."),
              [EQ("v_{\\mathrm{CM}} = R\\omega, \\quad a_{\\mathrm{CM}} = R\\alpha"),
               EQ("d_{\\mathrm{CM}} = R\\theta"),
               T("The contact point $P$ is at rest; the top moves at $2v_{\\mathrm{CM}}$.", "c_link")],
              diagram="d_wheel"),
        slide("k02", "concepts", "Rolling down a slope", 3,
              ("friction acts up the slope at the contact point; it makes the body turn.", "which force gives a "
               "torque about the centre? (Friction only.)", "three equations, three unknowns."),
              [T("Down the slope is +."),
               EQ("mg\\sin\\theta - f_s = ma_{\\mathrm{CM}}"),
               EQ("f_s R = I_{\\mathrm{CM}}\\,\\alpha, \\quad a_{\\mathrm{CM}} = R\\alpha")],
              diagram="d_slope"),
        slide("k02b", "concepts", "Solving for the acceleration", 2,
              ("put α = a/R into the torque equation, then into the force equation.", "bigger I: a larger or "
               "smaller? (Smaller.)", "friction from torque, then a."),
              [EQ("f_s = \\frac{I_{\\mathrm{CM}}\\,\\alpha}{R} = I_{\\mathrm{CM}}\\frac{a_{\\mathrm{CM}}}{R^2}"),
               EQ("mg\\sin\\theta - I_{\\mathrm{CM}}\\frac{a_{\\mathrm{CM}}}{R^2} = ma_{\\mathrm{CM}}"),
               EQ(f"a_{{\\mathrm{{CM}}}} = {ro['a']}")]),
        slide("k03", "concepts", "The friction it needs", 2,
              ("static friction has a top limit, μ_s N; if it needs more, the body slips.", "steeper slope: more "
               "or less friction needed? (More.)", "enough friction, or it slips."),
              [EQ("f_s \\le \\mu_s N = \\mu_s mg\\cos\\theta"),
               EQ("\\mu_s \\ge \\frac{\\tan\\theta}{1 + mR^2/I_{\\mathrm{CM}}}"),
               T("Static friction does no work: $P$ does not move.", "c_nowork")]),
        slide("k04", "concepts", "Rolling with slipping", 2,
              ("now kinetic friction, μ_k N, acts; v and Rω are no longer equal.", "is the link v = Rω still true? "
               "(No.)", "kinetic friction, two separate equations."),
              [EQ("ma_{\\mathrm{CM}} = mg\\sin\\theta - \\mu_k mg\\cos\\theta"),
               EQ("I_{\\mathrm{CM}}\\,\\alpha = (\\mu_k mg\\cos\\theta)R"),
               T("Kinetic friction does work: some energy becomes heat.", "c_slip")]),
        slide("k05", "concepts", "Energy of a rolling body", 3,
              ("moving energy plus turning energy; no energy is lost if it does not slip.", "a ball rolls down: "
               "where does mgh go? (Into both kinds of kinetic energy.)", "mgh = ½mv² + ½Iω²."),
              [EQ("K = \\tfrac{1}{2}mv_{\\mathrm{CM}}^2 + \\tfrac{1}{2}I_{\\mathrm{CM}}\\,\\omega^2"),
               EQ("mgh = \\tfrac{1}{2}mv_{\\mathrm{CM}}^2 + \\tfrac{1}{2}I_{\\mathrm{CM}}\\,\\omega^2, \\quad "
                  "\\omega = \\frac{v_{\\mathrm{CM}}}{R}"),
               T("Use it when the body rolls without slipping.", "c_energy")]),

        slide("e1a", "example", "Example 1: a solid cylinder", 2,
              ("the book's example; everything stays in symbols.", "what is I for a solid cylinder? (½mR².)",
               "put I = ½mR² into the slope result."),
              [T("A solid cylinder rolls without slipping down a slope at angle θ."),
               T("Find $a_{\\mathrm{CM}}$, $\\alpha$ and the smallest $\\mu_s$ that lets it roll.")],
              diagram="d_slope"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("the mass and the radius cancel out of a: every solid cylinder gets the same a.", "is a smaller than "
               "g sin θ? (Yes, two thirds of it.)", "some of the energy goes into turning."),
              [EQ(f"I_{{\\mathrm{{CM}}}} = \\tfrac{{1}}{{2}}mR^2: \\quad a_{{\\mathrm{{CM}}}} = "
                  f"\\frac{{mg\\sin\\theta}}{{m + \\tfrac{{1}}{{2}}m}} = {ro['a_cyl']}", answer=True),
               EQ(f"\\alpha = \\frac{{a_{{\\mathrm{{CM}}}}}}{{R}} = {ro['al_cyl']}", answer=True),
               EQ(f"f_s = I_{{\\mathrm{{CM}}}}\\frac{{a_{{\\mathrm{{CM}}}}}}{{R^2}} = \\tfrac{{1}}{{2}}m"
                  f"\\left(\\tfrac{{2}}{{3}}g\\sin\\theta\\right) = {ro['f_cyl']}"),
               EQ(f"\\mu_s \\ge \\frac{{f_s}}{{mg\\cos\\theta}} = {ro['mus']}", answer=True)]),
        slide("e2", "example", "Example 2: it slips", 3,
              ("the same cylinder on a slope too steep or too slick: it slips.", "does α depend on the slope "
               "through sin θ or cos θ? (cos θ, through N.)", "kinetic friction: a and α found separately."),
              [T("The solid cylinder now slips; the coefficient is $\\mu_k$."),
               EQ(f"a_{{\\mathrm{{CM}}}} = {sl['a']}", answer=True),
               EQ(f"\\alpha = \\frac{{(\\mu_k mg\\cos\\theta)R}}{{\\tfrac{{1}}{{2}}mR^2}} = {sl['al']}", answer=True),
               T("It slips when $\\mu_s < \\tfrac{1}{3}\\tan\\theta$ (Example 1).")]),
        slide("e3a", "example", "Example 3: a Mars rover wheel", 2,
              ("the book's example; treat the wheel as a thin-walled hollow cylinder.", "what is I for a thin "
               "hollow cylinder? (mR².)", "energy: no forces needed."),
              [T(f"A rover wheel, radius {rv['r']} m and mass {rv['m']} kg, rolls without slipping from rest."),
               T(f"It goes down a hill {rv['h']} m high on Mars, $g = {rv['gm']}\\;\\mathrm{{m/s}}^2$."),
               T("Find its speed at the bottom.")], diagram="d_hill"),
        slide("e3b", "example", "Example 3: solution", 3,
              (f"the mass and the radius cancel; the book gets {rv['book']} m/s too.", "why does it matter that it "
               "rolls? (Half the energy goes into turning.)", "mgh = mv² for a hoop."),
              [T("Thin-walled hollow cylinder: $I_{\\mathrm{CM}} = mR^2$."),
               EQ("mgh = \\tfrac{1}{2}mv^2 + \\tfrac{1}{2}(mR^2)\\left(\\frac{v}{R}\\right)^2"),
               EQ("mgh = \\tfrac{1}{2}mv^2 + \\tfrac{1}{2}mv^2 = mv^2"),
               EQ(f"v = \\sqrt{{gh}} = \\sqrt{{({rv['gm']})({rv['h']})}} = \\sqrt{{{rv['gh']}}} = "
                  f"{rv['v']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("y01", "example", "Your turn: roll or slip?", 2,
              ("the book's exercise; it prints no answer.", "what do you compare? (The μ_s needed with "
               f"{ck['mu']}.)", "need ≤ have: it rolls."),
              [T(f"A hollow (thin-walled) cylinder is on a {ck['deg']}° slope with $\\mu_s = {ck['mu']}$."),
               T("Does it roll without slipping? What about a solid cylinder?")]),
        slide("y02", "example", "Your turn: answer", 3,
              (f"the hollow one {hv}; the solid one {sv}.", "why does the solid one need less friction? (Smaller "
               "I/mR², so less of the weight goes into turning.)", "compare the needed μ_s with the real one."),
              [EQ("1 + \\frac{mR^2}{I_{\\mathrm{CM}}}:\\;\\; \\mathrm{hollow}\\;(I_{\\mathrm{CM}} = mR^2) = 2, \\;\\; "
                  "\\mathrm{solid}\\;(I_{\\mathrm{CM}} = \\tfrac{1}{2}mR^2) = 3"),
               EQ(f"\\tan {ck['deg']}^\\circ = {ck['tan']}"),
               EQ(f"\\mathrm{{hollow}}:\\; \\mu_s \\ge \\tfrac{{1}}{{2}}\\tan\\theta = {ck['nh']}", answer=True),
               EQ(f"\\mathrm{{solid}}:\\; \\mu_s \\ge \\tfrac{{1}}{{3}}\\tan\\theta = {ck['ns']}", answer=True),
               T(f"With $\\mu_s = {ck['mu']}$: the hollow cylinder {hv}, the solid one {sv}.")]),

        slide("z01", "close", "Summary", 2,
              ("next: angular momentum.", "what links v and ω? (v = Rω.)", "rolling = turning + moving."),
              [T("No slipping: $v_{\\mathrm{CM}} = R\\omega$, $a_{\\mathrm{CM}} = R\\alpha$."),
               T("Slope: $a_{\\mathrm{CM}} = mg\\sin\\theta / (m + I_{\\mathrm{CM}}/R^2)$."),
               T("No slipping: energy is kept; slipping: kinetic friction."),
               T("$mgh = \\tfrac{1}{2}mv^2 + \\tfrac{1}{2}I\\omega^2$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "cylinder and rover; the exercise is the book's hollow cylinder.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe rolling without slipping and how its moving and turning quantities are linked.",
                   "Find the linear and angular accelerations in rolling with and without slipping.",
                   "Find the static friction needed for rolling without slipping.",
                   "Use conservation of energy for rolling motion."],
                  slides,
                  [claim("c_link", "In rolling without slipping the contact point is instantaneously at rest, "
                                   "v_CM = R omega, a_CM = R alpha and d_CM = R theta; the top moves at 2 v_CM."),
                   claim("c_nowork", "Rolling without slipping needs f_s <= mu_s N; static friction does no work "
                                     "because the contact point does not move."),
                   claim("c_slip", "When a body slips, kinetic friction mu_k N acts and v_CM is not R omega; "
                                   "kinetic friction turns some energy into heat."),
                   claim("c_energy", "For rolling without slipping, mechanical energy is conserved: the drop in "
                                     "potential energy goes into translational and rotational kinetic energy.")],
                  [drawing("d_wheel", "rolling_wheel", "A wheel rolling without slipping: the contact point P is at "
                                                       "rest."),
                   drawing("d_slope", "incline_roll", "A body rolling down a slope: weight, normal force and static "
                                                      "friction.", theta=30, angle_text="$\\theta$"),
                   drawing("d_hill", "incline_roll", "The wheel starts from rest at height h.", theta=30,
                           forces=False, height="$h$", angle_text=" ")])
