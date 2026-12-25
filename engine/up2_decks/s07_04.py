"""7.4 Calculations of Electric Potential (University Physics Vol. 2, 7.4). Our own words; the small sphere, the
Van de Graaff and the dipole examples are the book's (its dipole text says 3.0 uC, but its figure and solution use
3.0 nC, as here), the ring example and the exercise are ours, with values in assets/up2/data/ch07.json, and every
number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "07.04"
TITLE = "Calculations of Electric Potential"


def small() -> dict:
    """The book's example 1 and its exercise: V = kq/r outside and at the surface of a small sphere."""
    c, s = data(7)["const"], data(7)["small_sphere"]
    q = s["q_nC"] * 1e-9
    return {"qn": sf(abs(s["q_nC"]), 3), "q": sci(q, 3), "r": sf(s["r"], 3), "rc": sf(s["r"] * 100, 3),
            "R": sci(s["R"], 3), "Rmm": sf(s["R"] * 1000, 3), "k": sci(c["k"], 3), "V": sf(c["k"] * q / s["r"], 3),
            "VR": sf(c["k"] * q / s["R"], 3)}


def vdg() -> dict:
    """The book's example 2: q = rV/k on a Van de Graaff sphere."""
    c, v = data(7)["const"], data(7)["vdg"]
    return {"D": sf(2 * v["r"] * 100, 3), "r": sf(v["r"], 3), "V": sci(v["V"], 3), "Vk": sf(v["V"] / 1e3, 3),
            "k": sci(c["k"], 3), "q": sci(v["r"] * v["V"] / c["k"], 3)}


def dip() -> dict:
    """The book's example 3: +q at z = +d/2, -q at z = -d/2; V = kq(1/r+ - 1/r-) at three points."""
    c, p = data(7)["const"], data(7)["dipole"]
    q, h = p["q_nC"] * 1e-9, p["d"] / 2
    out = {"qn": sf(p["q_nC"], 2), "q": sci(q, 2), "d": sf(p["d"] * 100, 2), "k": sci(c["k"], 3), "pts": []}
    for x, z in p["points"]:
        rp, rm = math.hypot(x, z - h), math.hypot(x, z + h)
        out["pts"].append({"x": sf(x * 100, 2) if x else "0", "z": sf(z * 100, 2), "rp": sf(rp, 2),
                           "rm": sf(rm, 2), "V": sci(c["k"] * q * (1 / rp - 1 / rm), 2)})
    return out


def ring() -> dict:
    """Our example: V = kQ / sqrt(z^2 + R^2) on the axis of a ring."""
    c, o = data(7)["const"], data(7)["own"]
    q, r, z = o["ring_Q_nC"] * 1e-9, o["ring_R"], o["ring_z"]
    return {"Qn": sf(o["ring_Q_nC"], 3), "Q": sci(q, 3), "R": sf(r, 3), "z": sf(z, 3), "k": sci(c["k"], 3),
            "V": sf(c["k"] * q / math.hypot(z, r), 3)}


def turn() -> dict:
    """Our exercise: potential at the midpoint between two charges; potentials add as numbers."""
    c, o = data(7)["const"], data(7)["own"]
    q1, q2, half = o["mid_q1_nC"] * 1e-9, o["mid_q2_nC"] * 1e-9, o["mid_d"] / 2
    return {"q1": sf(o["mid_q1_nC"], 3), "q2": sf(abs(o["mid_q2_nC"]), 3), "d": sf(o["mid_d"], 3),
            "h": sf(half, 3), "k": sci(c["k"], 3), "q1s": sci(q1, 3), "q2s": sci(q2, 3),
            "V1": sf(c["k"] * q1 / half, 3), "V2": sf(c["k"] * q2 / half, 3),
            "V": sf(c["k"] * (q1 + q2) / half, 3)}


def points() -> dict:
    """The dipole of example 3 in cm: z up, x right."""
    return {"items": [[0, 2, "+", "$+q$", "right"], [0, -2, "-", "$-q$", "right"],
                      [0, 1, "", "$a$", "left"], [0, -5, "", "$b$", "left"], [3, 2, "", "$c$", "right"]],
            "dashed": [[0, -5.8, 0, 3.4]],
            "texts": [[-0.9, 3.2, "$z$", "grey"]],
            "bounds": [-2.6, 4.6, -6.0, 3.6]}


def spec() -> dict:
    sm, vd, dp, rg, ty, pt = small(), vdg(), dip(), ring(), turn(), points()
    pa, pb, pc = dp["pts"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("potential is a plain number, not an arrow, so adding potentials is "
              "easy.", "which is easier to add, numbers or arrows? (Numbers.)", "add potentials like money."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("same steps as fields in chapter 5, but no directions.", "what sign does V have near a − charge? "
               "(Negative.)", "V = kq/r, then add."),
              [T("Find the potential of a point charge."),
               T("Add the potentials of several charges."),
               T("Find the potential of a dipole and of a ring of charge.")]),

        slide("k01", "concepts", "Potential of a point charge", 3,
              ("V falls off as 1/r, slower than E, which falls as 1/r².", "is V negative near a − charge? (Yes.)",
               "V = kq/r, sign from q."),
              [EQ("V = k\\frac{q}{r}"),
               T("$V = 0$ very far away; the sign of $V$ is the sign of $q$.", "c_point"),
               T("A charged metal sphere acts like a point charge at its centre (outside it).", "c_point")]),
        slide("k02", "concepts", "Several charges", 3,
              ("each charge adds its own kq/r; no directions to worry about.", "+q and −q at equal distances: "
               "V? (Zero.)", "add the numbers, with signs."),
              [EQ("V_P = k\\sum_i \\frac{q_i}{r_i}"),
               T("$r_i$: distance from charge $q_i$ to the point $P$.", "c_sum"),
               T("Add with signs; no vector parts.", "c_sum")]),
        slide("k03", "concepts", "A dipole", 3,
              ("+q and −q a distance d apart; p = qd points from − to +.", "where is V zero? (Everywhere halfway "
               "between: the middle plane.)", "+ side positive, − side negative."),
              [EQ("V_P = k\\left(\\frac{q}{r_+} - \\frac{q}{r_-}\\right)"),
               T("Far away ($r \\gg d$): $V = kp\\cos\\theta/r^2$, with $p = qd$.", "c_dip"),
               T("$r_+$, $r_-$: distances from $+q$ and $-q$ to $P$; $d$: their separation.", "c_dip"),
               T("$r$, $\\theta$: distance and angle of $P$ from the dipole's centre and $\\vec{p}$.", "c_dip")]),
        slide("k04", "concepts", "Spread-out charge", 3,
              ("cut the charge into small pieces, each like a point charge, and add.", "on a ring's axis, is every "
               "piece the same distance from P? (Yes.)", "add kdq/r."),
              [EQ("V_P = k\\int\\frac{dq}{r}"),
               T("Ring of charge $Q$, radius $R$: every piece is $r = \\sqrt{z^2 + R^2}$ from $P$.", "c_ring"),
               EQ("V = \\frac{kQ}{\\sqrt{z^2 + R^2}}")], diagram="d_ring"),

        slide("e1a", "example", "Example 1: a small charged sphere", 1,
              ("the book's example.", "will V be negative? (Yes: negative charge.)", "like a point charge."),
              [T(f"A small metal sphere of radius {sm['Rmm']} mm carries −{sm['qn']} nC."),
               T(f"Find the potential {sm['rc']} cm from its centre.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("treat the sphere as a point charge at its centre.", "at the surface, ten times closer, more or less? "
               "(Ten times more negative.)", "kq/r."),
              [EQ(f"V = k\\frac{{q}}{{r}} = \\frac{{({sm['k']})({sm['q']})}}{{{sm['r']}}}"),
               EQ(f"V = {sm['V']}\\;\\mathrm{{V}}", answer=True),
               T(f"At its surface ($r = {sm['R']}$ m): $V = {sm['VR']}$ V.")]),
        slide("e2a", "example", "Example 2: a Van de Graaff", 1,
              ("the book's example: a classroom charge machine.", "is the charge large or small? (Small: "
               "microcoulombs.)", "solve kq/r for q."),
              [T(f"A Van de Graaff sphere is {vd['D']} cm across and sits at {vd['Vk']} kV."),
               T("How much charge does it hold?")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("rearrange V = kq/r.", "why so little charge for so many volts? (k is huge.)", "q = rV/k."),
              [EQ(f"q = \\frac{{rV}}{{k}} = \\frac{{({vd['r']})({vd['V']})}}{{{vd['k']}}}"),
               EQ(f"q = {vd['q']}\\;\\mathrm{{C}}", answer=True)]),
        slide("e3a", "example", "Example 3: a dipole", 2,
              ("the book's example.", "which point is nearer −q? (b.)", "distances first."),
              [T(f"$+{dp['qn']}$ nC and $-{dp['qn']}$ nC sit {dp['d']} cm apart on the $z$-axis."),
               T(f"Find $V$ at (x, z) in cm: $a$ ({pa['x']}, {pa['z']}), $b$ ({pb['x']}, {pb['z']}), "
                 f"$c$ ({pc['x']}, {pc['z']}).")], diagram="d_dipole"),
        slide("e3b", "example", "Example 3: solution", 3,
              ("same formula three times; only the distances change.", "why is b negative? (Nearer −q.)",
               "kq(1/r₊ − 1/r₋)."),
              [EQ(f"V_a = ({dp['k']})({dp['q']})\\left(\\frac{{1}}{{{pa['rp']}}} - \\frac{{1}}{{{pa['rm']}}}"
                  f"\\right) = {pa['V']}\\;\\mathrm{{V}}", answer=True),
               EQ(f"V_b = ({dp['k']})({dp['q']})\\left(\\frac{{1}}{{{pb['rp']}}} - \\frac{{1}}{{{pb['rm']}}}"
                  f"\\right) = {pb['V']}\\;\\mathrm{{V}}", answer=True),
               EQ(f"V_c = ({dp['k']})({dp['q']})\\left(\\frac{{1}}{{{pc['rp']}}} - \\frac{{1}}{{{pc['rm']}}}"
                  f"\\right) = {pc['V']}\\;\\mathrm{{V}}", answer=True)]),
        slide("e4a", "example", "Example 4: a ring", 1,
              ("our own example.", "does every piece of the ring sit at the same distance from P? (Yes.)",
               "kQ/√(z² + R²)."),
              [T(f"A ring of radius {rg['R']} m carries {rg['Qn']} nC."),
               T(f"Find $V$ on its axis, {rg['z']} m from its centre.")]),
        slide("e4b", "example", "Example 4: solution", 2,
              ("every piece is the same distance away, so it is just kQ over that distance.", "at the centre "
               "(z = 0)? (kQ/R.)", "one distance for all."),
              [EQ(f"V = \\frac{{kQ}}{{\\sqrt{{z^2 + R^2}}}} = \\frac{{({rg['k']})({rg['Q']})}}"
                  f"{{\\sqrt{{({rg['z']})^2 + ({rg['R']})^2}}}}"),
               EQ(f"V = {rg['V']}\\;\\mathrm{{V}}", answer=True)]),

        slide("y01", "example", "Your turn: halfway between", 2,
              ("our own exercise.", "will V be + or −? (Negative: the − charge is bigger.)", "add with signs."),
              [T(f"+{ty['q1']} nC and −{ty['q2']} nC are {ty['d']} m apart."),
               T("Find the potential at the point halfway between them.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("each charge is half the distance away.", "is E zero there too? (No: E is a vector and both parts "
               "point the same way.)", "add numbers, with signs."),
              [EQ(f"V = k\\frac{{q_1 + q_2}}{{r}} = \\frac{{({ty['k']})({ty['q1s']} + ({ty['q2s']}))}}{{{ty['h']}}}"),
               EQ(f"V = {ty['V']}\\;\\mathrm{{V}}", answer=True),
               T(f"Each charge is {ty['h']} m from the midpoint.")]),

        slide("z01", "close", "Summary", 2,
              ("next: getting E back from V.", "how do potentials add? (As numbers, with signs.)",
               "V = kq/r, then add."),
              [T("Point charge: $V = kq/r$; several: add with signs."),
               T("Dipole far away: $V = kp\\cos\\theta/r^2$."),
               T("Spread-out charge: $V = k\\int dq/r$; ring: $kQ/\\sqrt{z^2 + R^2}$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 to 3 are the book's; example 4 "
               "and the exercise are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Calculate the potential due to a point charge.",
                   "Calculate the potential of a system of multiple point charges.",
                   "Describe an electric dipole.",
                   "Define dipole moment.",
                   "Calculate the potential of a continuous charge distribution."],
                  slides,
                  [claim("c_point", "The potential of a point charge is V = kq/r, zero at infinity; outside a "
                                    "charged sphere it is as if the charge were at the centre."),
                   claim("c_sum", "The potential of several charges is the scalar sum of k qi / ri."),
                   claim("c_dip", "A dipole has V = k(q/r+ - q/r-); far away V = k p cos(theta) / r^2 with p = qd."),
                   claim("c_ring", "For a continuous distribution V = k integral of dq / r; on the axis of a ring "
                                   "V = kQ / sqrt(z^2 + R^2).")],
                  [drawing("d_ring", "e_distribution", "A ring of charge: every piece is the same distance from P.",
                           kind="ring", size="$R$", arrows=False, distance="$r$"),
                   drawing("d_dipole", "e_charges", "Example 3: the dipole on the z-axis and the points a, b, c.",
                           **pt)])
