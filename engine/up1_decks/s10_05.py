"""10.5 Moment of Inertia and Rotational Kinetic Energy (OpenStax 10.5). Our own words and drawings. Book values
come from assets/up1/data/ch10.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "10.05"
TITLE = "Moment of Inertia and Rotational Kinetic Energy"
G = data(10)["g"]
IU = "\\;\\mathrm{kg}\\cdot\\mathrm{m}^2"


def washers() -> dict:
    """The book's Example 1: six 20 g washers 10 cm apart on a light 0.5 m rod, turning about its middle.
    I = sum m d^2; then without the two washers nearest the axis; K = I omega^2 / 2 at 5 rev/s."""
    w = data(10)["washers"]
    m = w["m_g"] / 1000
    xs = [i * w["spacing"] for i in range(w["n"])]
    ds = sorted({round(abs(x - w["axis"]), 9) for x in xs}, reverse=True)
    I6 = sum(m * (x - w["axis"]) ** 2 for x in xs)
    I4 = sum(m * (x - w["axis"]) ** 2 for x in xs if abs(x - w["axis"]) > min(ds) + 1e-9)
    om = w["rev_s"] * 2 * math.pi
    sq = " + ".join(f"({sf(d, 2)})^2" for d in ds)
    sq4 = " + ".join(f"({sf(d, 2)})^2" for d in ds[:-1])
    return {"n": g(w["n"]), "mg": g(w["m_g"]), "m": sf(m, 2), "cm": g(w["spacing"] * 100), "L": g(w["L"]),
            "sq": sq, "sq4": sq4, "I6": sf(I6, 2), "I4": sf(I4, 2), "rev": g(w["rev_s"]), "w": sf(om, 3),
            "K": sf(0.5 * I6 * om ** 2, 3), "xs": xs, "axis": w["axis"], "near": sf(min(ds) * 100, 1)}


def helicopter() -> dict:
    """The book's Example 2: four 4.00 m, 50.0 kg blades (thin rods about one end) at 300 rpm; the 1000 kg
    helicopter flies at 20.0 m/s. K_rot = I omega^2 / 2 with I = 4 (1/3) m L^2; K_tr = M v^2 / 2. The book prints
    I = 1067.0 (1066.7)."""
    h = data(10)["helicopter"]
    I = h["blades"] * h["m"] * h["L"] ** 2 / 3
    om = h["rpm"] * 2 * math.pi / 60
    KR, KT = 0.5 * I * om ** 2, 0.5 * h["M"] * h["v"] ** 2
    return {"n": g(h["blades"]), "L": sf(h["L"], 3), "m": sf(h["m"], 3), "M": g(h["M"]), "rpm": g(h["rpm"]),
            "v": sf(h["v"], 3), "I": sf(I, 4), "w": sf(om, 3), "KR": sci(KR, 3), "KT": sci(KT, 3),
            "ratio": sf(KT / KR, 3)}


def boomerang() -> dict:
    """The book's Example 3: a 1.0 kg boomerang (a rod, I = m L^2 / 12, L = 0.7 m) thrown at 30.0 m/s, 40.0 degrees
    up, spinning at 10.0 rev/s. Total K; highest point from the vertical speed (spin and sideways speed keep their
    energy). The book rounds I to 0.041 first (K_R = 80.93 J)."""
    b = data(10)["boomerang"]
    I = b["m"] * b["L"] ** 2 / 12
    om = b["rev_s"] * 2 * math.pi
    KR, KT = 0.5 * I * om ** 2, 0.5 * b["m"] * b["v"] ** 2
    vy = b["v"] * math.sin(math.radians(b["deg"]))
    return {"m": sf(b["m"], 2), "v": sf(b["v"], 3), "deg": sf(b["deg"], 3), "rev": sf(b["rev_s"], 3),
            "L": sf(b["L"], 1), "I": sf(I, 4), "w": sf(om, 4), "KR": sf(KR, 3), "KT": sf(KT, 3), "K": sf(KR + KT, 3),
            "vy": sf(vy, 4), "g": g(G), "h": sf(vy ** 2 / (2 * G), 3), "book": sf(b["book_KR"], 4)}


def submarine() -> dict:
    """The book's exercise: a propeller with I = 800.0 kg m^2 at 4.0 rev/s loses 50 000 J to the water; new rate
    from K_f = K_i - loss (the book prints no answer)."""
    s = data(10)["submarine"]
    w0 = s["rev_s"] * 2 * math.pi
    Ki = 0.5 * s["I"] * w0 ** 2
    Kf = Ki - s["lost"]
    w = math.sqrt(2 * Kf / s["I"])
    return {"I": sf(s["I"], 4), "rev": sf(s["rev_s"], 2), "lost": f"{s['lost']:,}".replace(",", "\\,"),
            "lost_t": f"{s['lost']:,}".replace(",", "\u202f"), "w0": sf(w0, 4), "Ki": sci(Ki, 3), "Kf": sci(Kf, 3), "w": sf(w, 3),
            "revf": sf(w / (2 * math.pi), 2)}


def spec() -> dict:
    wa, he, bo, su = washers(), helicopter(), boomerang(), submarine()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a turning wheel has kinetic energy even though it goes nowhere.",
              "a spinning grindstone: does it have kinetic energy? (Yes: every bit is moving.)",
              "spinning things store energy."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("a new quantity, I: how hard it is to spin something.", "is a long or a short rod harder to spin? "
               "(Long.)", "I is the rotation version of mass."),
              [T("Tell rotational from translational kinetic energy."),
               T("Define the moment of inertia."), T("Use energy conservation with rotation.")]),

        slide("k01", "concepts", "Kinetic energy of a turning body", 3,
              ("each bit moves at v = rω; add up all the ½mv².", "do all bits have the same speed? (No: "
               "farther out is faster.)", "add ½m(rω)² for every bit."),
              [EQ("K = \\sum_j \\tfrac{1}{2}m_j v_j^2 = \\sum_j \\tfrac{1}{2}m_j (r_j\\omega)^2"),
               EQ("K = \\tfrac{1}{2}\\Big(\\sum_j m_j r_j^2\\Big)\\omega^2"),
               T("ω is the same for every bit of a rigid body.", "c_k")]),
        slide("k02", "concepts", "Moment of inertia", 3,
              ("I says how the mass is spread around the axis.", "move mass farther out: I goes up or down? (Up, "
               "with the square of the distance.)", "mass far from the axis counts most."),
              [EQ("I = \\sum_j m_j r_j^2"),
               T("$r_j$: distance of mass $m_j$ from the axis (m).", "c_i"),
               T("Unit of $I$: kg·m².", "c_i"),
               T("Same body, different axis: different $I$.", "c_i")], diagram="d_rod6"),
        slide("k03", "concepts", "Rotational kinetic energy", 2,
              ("I plays the part of mass, ω the part of v.", "double ω: K? (Four times.)", "½Iω² like ½mv²."),
              [EQ("K = \\tfrac{1}{2}I\\omega^2 \\;\\leftrightarrow\\; K = \\tfrac{1}{2}mv^2"),
               T("$I \\leftrightarrow m$, $\\omega \\leftrightarrow v$.", "c_k"),
               T("Rolling or flying while spinning: add both kinds of $K$.", "c_k")]),
        slide("k04", "concepts", "Some common shapes", 3,
              ("from the book's table; 10.6 shows how to get them.", "hoop or disk of the same M and R: which is "
               "harder to spin? (The hoop: all its mass is at the rim.)", "look them up."),
              [EQ("\\mathrm{hoop}: MR^2, \\quad \\mathrm{solid}\\;\\mathrm{disk}: \\tfrac{1}{2}MR^2"),
               EQ("\\mathrm{rod}\\;(\\mathrm{centre}): \\tfrac{1}{12}ML^2, \\quad \\mathrm{rod}\\;(\\mathrm{end}): "
                  "\\tfrac{1}{3}ML^2"),
               EQ("\\mathrm{solid}\\;\\mathrm{sphere}: \\tfrac{2}{5}MR^2, \\quad \\mathrm{thin}\\;\\mathrm{shell}: "
                  "\\tfrac{2}{3}MR^2"),
               T("All about an axis through the centre unless stated.", "c_shapes")]),

        slide("e1a", "example", "Example 1: washers on a rod", 2,
              ("the book's washer example; the rod's own mass is ignored.", "which washers add most to I? (The "
               "outer ones.)", "add m d² for each."),
              [T(f"{wa['n']} washers of {wa['mg']} g sit {wa['cm']} cm apart on a light {wa['L']} m rod."),
               T("It turns about its middle."),
               T(f"(a) Find $I$. (b) Find $I$ without the two washers {wa['near']} cm from the axis."),
               T(f"(c) Find $K$ at {wa['rev']} rev/s.")], diagram="d_rod6"),
        slide("e1b", "example", "Example 1: solution", 4,
              ("two washers at each distance; distances in metres.", "why did removing two washers change I so "
               "little? (They were close to the axis.)", "Σmd², then ½Iω²."),
              [EQ(f"I = 2({wa['m']})[{wa['sq']}] = {wa['I6']}{IU}", answer=True),
               EQ(f"I' = 2({wa['m']})[{wa['sq4']}] = {wa['I4']}{IU}", answer=True),
               EQ(f"\\omega = ({wa['rev']})(2\\pi) = {wa['w']}\\;\\mathrm{{rad/s}}"),
               EQ(f"K = \\tfrac{{1}}{{2}}({wa['I6']})({wa['w']})^2 = {wa['K']}\\;\\mathrm{{J}}", answer=True)]),

        slide("e2a", "example", "Example 2: helicopter blades", 2,
              ("the book's rescue helicopter; each blade is a thin rod turning about one end.", "guess: more energy "
               "in the spin or in the flight? (The spin.)", "½Iω² against ½Mv²."),
              [T(f"{he['n']} blades, each {he['L']} m long and {he['m']} kg, turn at {he['rpm']} rpm."),
               T(f"The {he['M']} kg helicopter flies at {he['v']} m/s."),
               T("Compare the blades' rotational $K$ with the helicopter's translational $K$.")]),
        slide("e2b", "example", "Example 2: solution", 4,
              ("rod about one end: ⅓mL² each.", "why so much in the blades? (Long blades, fast spin.)",
               "both K, then their ratio."),
              [EQ(f"I = {he['n']}\\cdot\\tfrac{{1}}{{3}}({he['m']})({he['L']})^2 = {he['I']}{IU}"),
               EQ(f"\\omega = ({he['rpm']})\\frac{{2\\pi}}{{60}} = {he['w']}\\;\\mathrm{{rad/s}}"),
               EQ(f"K_R = \\tfrac{{1}}{{2}}({he['I']})({he['w']})^2 = {he['KR']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"K_T = \\tfrac{{1}}{{2}}({he['M']})({he['v']})^2 = {he['KT']}\\;\\mathrm{{J}}, \\quad "
                  f"\\frac{{K_T}}{{K_R}} = {he['ratio']}", answer=True)]),

        slide("e3a", "example", "Example 3: a boomerang", 2,
              ("the book's boomerang, treated as a rod; no air resistance.", "at the top, is all the K gone? (No: "
               "the spin and the sideways motion keep theirs.)", "total K, then the height."),
              [T(f"A {bo['m']} kg boomerang ({bo['L']} m long) leaves the hand at {bo['v']} m/s, {bo['deg']}° up."),
               T(f"It spins at {bo['rev']} rev/s; $I = \\tfrac{{1}}{{12}}mL^2$."),
               T("(a) Find its total kinetic energy. (b) How high does it rise?")]),
        slide("e3b", "example", "Example 3: solution", 3,
              (f"the book rounds I first and prints K_R = {bo['book']} J.", "why only the vertical speed for the "
               "height? (Only that part of K turns into U.)", "add both K; height from v_y."),
              [EQ(f"I = \\tfrac{{1}}{{12}}({bo['m']})({bo['L']})^2 = {bo['I']}{IU}"),
               EQ(f"\\omega = ({bo['rev']})(2\\pi) = {bo['w']}\\;\\mathrm{{rad/s}}"),
               EQ(f"K_R = \\tfrac{{1}}{{2}}I\\omega^2 = {bo['KR']}\\;\\mathrm{{J}}, \\quad K_T = \\tfrac{{1}}{{2}}mv^2 = {bo['KT']}\\;\\mathrm{{J}}"),
               EQ(f"K = {bo['KR']} + {bo['KT']} = {bo['K']}\\;\\mathrm{{J}}", answer=True)]),
        slide("e3c", "example", "Example 3: how high", 2,
              ("only the upward part of the speed lifts it.", "at the top, is v zero? (No: the sideways part stays.)",
               "v_y, then h = v_y²/2g."),
              [EQ(f"v_y = v\\sin\\theta = ({bo['v']})\\sin {bo['deg']}^\\circ = {bo['vy']}\\;\\mathrm{{m/s}}"),
               EQ(f"h = \\frac{{v_y^2}}{{2g}} = \\frac{{({bo['vy']})^2}}{{2({bo['g']})}} = {bo['h']}\\;\\mathrm{{m}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: a submarine propeller", 2,
              ("the book's exercise; it prints no answer.", f"will it still turn faster than 3 rev/s? (Yes, about {su['revf']} rev/s.)",
               "K_f = K_i − loss."),
              [T(f"A propeller with $I = {su['I']}{IU}$ turns at {su['rev']} rev/s when the engine stops."),
               T(f"Water drag takes {su['lost_t']} J from it. How fast does it turn then?")]),
        slide("y02", "example", "Your turn: answer", 3,
              (f"that is about {su['revf']} rev/s.", "where did the energy go? (Into the water.)", "K_f = K_i − loss."),
              [EQ(f"\\omega_i = ({su['rev']})(2\\pi) = {su['w0']}\\;\\mathrm{{rad/s}}"),
               EQ(f"K_i = \\tfrac{{1}}{{2}}({su['I']})({su['w0']})^2 = {su['Ki']}\\;\\mathrm{{J}}"),
               EQ(f"K_f = {su['Ki']} - {su['lost']} = {su['Kf']}\\;\\mathrm{{J}}"),
               EQ(f"\\omega = \\sqrt{{\\frac{{2K_f}}{{I}}}} = \\sqrt{{\\frac{{2({su['Kf']})}}{{{su['I']}}}}} = {su['w']}\\;\\mathrm{{rad/s}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: working out I for real shapes.", "what plays the part of mass? (I.)", "½Iω²."),
              [T("$I = \\sum m r^2$: mass far from the axis counts most."), T("$K = \\tfrac{1}{2}I\\omega^2$."),
               T("Spinning and moving: add both kinds of $K$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "washers, helicopter and boomerang; the exercise is the book's submarine propeller.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the differences between rotational and translational kinetic energy.",
                   "Define the physical concept of moment of inertia in terms of the mass distribution from the "
                   "rotational axis.",
                   "Explain how the moment of inertia of rigid bodies affects their rotational kinetic energy.",
                   "Use conservation of mechanical energy to analyze systems undergoing both rotation and "
                   "translation.",
                   "Calculate the angular velocity of a rotating system when there are energy losses due to "
                   "nonconservative forces."],
                  slides,
                  [claim("c_k", "A rigid body turning at omega has kinetic energy K = (1/2) I omega^2; I plays the "
                                "part of mass."),
                   claim("c_i", "The moment of inertia I = sum m_j r_j^2 (kg m^2) depends on how the mass is spread "
                                "about the chosen axis."),
                   claim("c_shapes", "Moments of inertia: hoop MR^2, solid disk MR^2/2, rod about centre ML^2/12, "
                                     "rod about end ML^2/3, solid sphere 2MR^2/5, thin spherical shell 2MR^2/3.")],
                  [drawing("d_rod6", "rod_axis", "Six washers on a light rod turning about its middle.",
                           length=1.0, axis=wa["axis"] / float(wa["L"]),
                           masses=[[x / float(wa["L"]), ""] for x in wa["xs"]],
                           ticks=[[x / float(wa["L"]), g(round(x * 100)) + (" cm" if x == wa["xs"][-1] else "")]
                                  for x in wa["xs"]])])
