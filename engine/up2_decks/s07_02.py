"""7.2 Electric Potential Energy (University Physics Vol. 2, 7.2). Our own words; examples 1 and 2 (a charge pushed
away from another) and the four-charge square are the book's, the exercise is ours, with values in
assets/up2/data/ch07.json, and every number on a slide is computed below. The square uses the book's
k = 9.0e9, as its printed answers do."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "07.02"
TITLE = "Electric Potential Energy"


def push() -> dict:
    """The book's examples 1-2: Q pushed from r1 to r2 by q; W = kqQ(1/r1 - 1/r2) = K, and v from K."""
    c, p = data(7)["const"], data(7)["ke"]
    q, Q, r1, r2 = p["q_nC"] * 1e-9, p["Q_nC"] * 1e-9, p["r1"], p["r2"]
    w = c["k"] * q * Q * (1 / r1 - 1 / r2)
    m = p["m_ug"] * 1e-9
    return {"q": sf(p["q_nC"], 2), "Q": sf(p["Q_nC"], 2), "r1": sf(r1 * 100, 2), "r2": sf(r2 * 100, 2),
            "k": sci(c["k"], 3), "qs": sci(q, 2), "Qs": sci(Q, 2), "r1m": sf(r1, 2), "r2m": sf(r2, 2),
            "W": sci(w, 2), "dU": sci(-w, 2), "m": sf(p["m_ug"], 3), "ms": sci(m, 3),
            "v": sf(math.sqrt(2 * w / m), 2), "U2": sci(c["k"] * q * Q / r2, 2)}


def square() -> dict:
    """The book's example 3: four charges brought one at a time to the corners of a square."""
    s = data(7)["square"]
    k, a = s["k"], s["a_cm"] / 100
    q = [v * 1e-6 for v in s["q_uC"]]
    d = a * math.sqrt(2)
    w2 = k * q[0] * q[1] / a
    w3 = k * q[2] * (q[0] / d + q[1] / a)
    w4 = k * q[3] * (q[0] / a + q[1] / d + q[2] / a)
    return {"q": [sf(v, 2) for v in s["q_uC"]], "a": sf(s["a_cm"], 2), "k": sci(k, 2), "am": sf(a, 2),
            "W2": sf(w2, 2), "W3": sf(w3, 3), "W4": sf(w4, 3), "W": sf(w2 + w3 + w4, 3)}


def turn() -> dict:
    """Our exercise: U = k q1 q2 / r for an unlike pair."""
    c, o = data(7)["const"], data(7)["own"]
    q1, q2, r = o["pair_q1_uC"] * 1e-6, o["pair_q2_uC"] * 1e-6, o["pair_r"]
    return {"q1": sf(o["pair_q1_uC"], 3), "q2": sf(abs(o["pair_q2_uC"]), 3), "r": sf(r, 3), "k": sci(c["k"], 3),
            "q1s": sci(q1, 3), "q2s": sci(q2, 3), "U": sf(c["k"] * q1 * q2 / r, 3)}


def corners() -> dict:
    """The square of example 3 (side 1, world units): q1 top left, q2 top right, q3 bottom right, q4 bottom left."""
    q = square()["q"]
    return {"items": [[0, 1, "+", f"$q_1 = {q[0]}$ μC", "above"], [1, 1, "+", f"$q_2 = {q[1]}$ μC", "above"],
                      [1, 0, "+", f"$q_3 = {q[2]}$ μC", "below"], [0, 0, "+", f"$q_4 = {q[3]}$ μC", "below"]],
            "dashed": [[0, 0, 1, 0], [1, 0, 1, 1], [1, 1, 0, 1], [0, 1, 0, 0]],
            "texts": [[1.35, 0.5, f"{square()['a']} cm", "grey"]],
            "bounds": [-0.9, 1.9, -0.75, 1.75]}


def geometry() -> dict:
    """Example 1: q fixed at the origin; Q moves from r1 to r2 along the x-axis."""
    p = push()
    return {"items": [[0, 0, "+", "$q$", "below"], [1.0, 0, "+", "$Q$ at $r_1$", "below"],
                      [1.5, 0, "", "$r_2$", "below"]],
            "arrows": [[1.12, 0.35, 1.5, 0.35, "red", "", "above"]],
            "texts": [[0.75, -0.62, f"$r_1$ = {p['r1']} cm, $r_2$ = {p['r2']} cm", "grey"]],
            "bounds": [-0.4, 2.0, -0.8, 0.8]}


def spec() -> dict:
    pu, sq, ty, co, ge = push(), square(), turn(), corners(), geometry()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a ball held up high has stored energy; a charge held near another "
              "charge has stored energy too.", "what happens when you let go of two like charges? (They fly "
              "apart.)", "stored energy from position."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("this links forces from chapter 5 to energy.", "why use energy instead of force? (Energy is a "
               "number, not a vector.)", "work in, energy stored."),
              [T("Find the work done by the electric force."),
               T("Find the electric potential energy of two charges."),
               T("Find the energy needed to assemble several charges.")]),

        slide("k01", "concepts", "Work and potential energy", 3,
              ("the electric force is like gravity: the work it does depends only on the start and end.",
               "if the field does positive work, does U go up or down? (Down.)", "work by the field = − change "
               "in U."),
              [EQ("W = -\\Delta U"),
               T("$W$: work done by the electric force; $U$: electric potential energy (J).", "c_work"),
               T("The work depends only on where the charge starts and ends, not the path.", "c_work")]),
        slide("k02", "concepts", "Potential energy of two charges", 3,
              ("we set U = 0 when the charges are very far apart.", "two unlike charges: is U + or −? "
               "(Negative.)", "like charges +, unlike −."),
              [EQ("U = k\\frac{qQ}{r}"),
               T("$r$: distance between the charges; $U = 0$ when they are very far apart.", "c_pair"),
               T("$k = 8.99\\times 10^{9}$ N·m²/C².", "c_pair"),
               T("Like charges: $U > 0$. Unlike charges: $U < 0$.", "c_pair")]),
        slide("k03", "concepts", "Several charges", 2,
              ("bring the charges in one at a time and add the work for each new pair.", "how many pairs do "
               "four charges make? (Six.)", "add over every pair once."),
              [T("Bring the charges in one at a time from far away.", "c_many"),
               T("Each new charge adds $kq_iq_j/r_{ij}$ for every charge already there.", "c_many"),
               T("Total energy: the sum over every pair, counted once.", "c_many")]),

        slide("e1a", "example", "Example 1: a charge pushed away", 1,
              ("the book's example.", "does Q speed up or slow down? (Speeds up: they repel.)",
               "work done = kinetic energy gained."),
              [T(f"$q = +{pu['q']}$ nC is fixed. $Q = +{pu['Q']}$ nC starts at rest {pu['r1']} cm away."),
               T(f"How much work does $q$ do on $Q$ as $Q$ moves to {pu['r2']} cm?")], diagram="d_geo"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("the work done by the field becomes kinetic energy of Q.", "where did the energy come from? "
               "(The stored potential energy.)", "work = drop in U."),
              [EQ(f"W = kqQ\\left(\\frac{{1}}{{r_1}} - \\frac{{1}}{{r_2}}\\right) = ({pu['k']})({pu['qs']})"
                  f"({pu['Qs']})\\left(\\frac{{1}}{{{pu['r1m']}}} - \\frac{{1}}{{{pu['r2m']}}}\\right)"),
               EQ(f"W = {pu['W']}\\;\\mathrm{{J}}", answer=True),
               EQ(f"\\Delta U = -W = {pu['dU']}\\;\\mathrm{{J}}")]),
        slide("e1c", "example", "Example 1: how fast?", 2,
              ("the book's follow-up.", "would a heavier Q go faster? (No, slower.)", "½mv² = W."),
              [T(f"If $Q$ has mass {pu['m']} μg, how fast is it moving at {pu['r2']} cm?"),
               EQ(f"v = \\sqrt{{\\frac{{2W}}{{m}}}} = \\sqrt{{\\frac{{2({pu['W']})}}{{{pu['ms']}}}}}"),
               EQ(f"v = {pu['v']}\\;\\mathrm{{m/s}}", answer=True)]),
        slide("e2a", "example", "Example 2: four charges on a square", 2,
              ("the book's example; it rounds k to two figures.", "is the total + or −? (Positive: all like "
               "charges.)", "one charge at a time."),
              [T(f"Charges of {sq['q'][0]}, {sq['q'][1]}, {sq['q'][2]} and {sq['q'][3]} μC go on the corners of "
                 f"a {sq['a']} cm square."),
               T("How much work does it take to bring them in from far away?")], diagram="d_square"),
        slide("e2b", "example", "Example 2: solution", 2,
              ("the first charge is free: nothing is there yet.", "which pair is farthest apart? (The "
               "diagonal ones.)", "add the steps."),
              [T(f"First charge: no work. Book's $k = {sq['k']}$; side $a$ = {sq['am']} m; diagonal $\\sqrt{{2}}a$."),
               EQ(f"W_2 = k\\frac{{q_1q_2}}{{a}} = {sq['W2']}\\;\\mathrm{{J}}"),
               EQ(f"W_3 = kq_3\\left(\\frac{{q_1}}{{\\sqrt{{2}}a}} + \\frac{{q_2}}{{a}}\\right) = {sq['W3']}"
                  "\\;\\mathrm{J}")]),
        slide("e2c", "example", "Example 2: solution (continued)", 2,
              ("the last charge feels all three already there.", "why is the fourth step the biggest? (Three "
               "charges push back.)", "add the steps."),
              [EQ(f"W_4 = kq_4\\left(\\frac{{q_1}}{{a}} + \\frac{{q_2}}{{\\sqrt{{2}}a}} + \\frac{{q_3}}{{a}}"
                  f"\\right) = {sq['W4']}\\;\\mathrm{{J}}"),
               EQ(f"W_{{\\mathrm{{total}}}} = {sq['W2']} + {sq['W3']} + {sq['W4']} = {sq['W']}\\;\\mathrm{{J}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: an unlike pair", 2,
              ("our own exercise.", "will the sign be + or −? (Negative: unlike charges.)", "kqQ/r with signs."),
              [T(f"Charges of +{ty['q1']} μC and −{ty['q2']} μC are {ty['r']} m apart."),
               T("Find their potential energy. What does the sign mean?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("negative U means you must add energy to pull them apart.", "what would it be if both were +? "
               "(The same size, positive.)", "negative = bound together."),
              [EQ(f"U = k\\frac{{q_1q_2}}{{r}} = \\frac{{({ty['k']})({ty['q1s']})({ty['q2s']})}}{{{ty['r']}}}"),
               EQ(f"U = {ty['U']}\\;\\mathrm{{J}}", answer=True),
               T("Negative: work must be done to pull them apart.")]),

        slide("z01", "close", "Summary", 2,
              ("next: potential, energy per charge.", "unlike charges: sign of U? (Negative.)",
               "U = kqQ/r."),
              [T("Work by the electric force: $W = -\\Delta U$, any path."),
               T("Two charges: $U = kqQ/r$, zero when far apart."),
               T("Many charges: add $kq_iq_j/r_{ij}$ over every pair once.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 and 2 are the book's; the "
               "exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define the work done by an electric force.",
                   "Define electric potential energy.",
                   "Apply work and potential energy in systems with electric charges."],
                  slides,
                  [claim("c_work", "The work done by the electric force equals minus the change in electric "
                                   "potential energy and is independent of path."),
                   claim("c_pair", "Two point charges have U = kqQ/r, taking U = 0 at infinite separation; U is "
                                   "positive for like charges and negative for unlike charges."),
                   claim("c_many", "The energy to assemble point charges is the sum of k qi qj / rij over all "
                                   "pairs.")],
                  [drawing("d_geo", "e_charges", "Example 1 (not to scale): q fixed; Q pushed from r1 to r2.", **ge),
                   drawing("d_square", "e_charges", "Example 2: four charges on the corners of a square.", **co)])
