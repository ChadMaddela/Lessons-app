"""9.06 Conservation of Linear Momentum, part 2 (OpenStax 9.3). Our own words and drawings. Book values come from
assets/up1/data/ch09.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g

ID = "9.06"
TITLE = "Conservation of Linear Momentum (Part 2)"
G = data(9)["g"]
PU = "\\;\\mathrm{kg}\\cdot\\mathrm{m/s}"


def carts() -> dict:
    """The book's Example 1: carts of 675 g at 0.75 m/s and 500 g at 1.33 m/s, both to the right, stick together.
    v_f = (m1 v1 + m2 v2) / (m1 + m2)."""
    c = data(9)["carts"]
    m1, m2 = c["m1_g"] / 1000, c["m2_g"] / 1000
    p = m1 * c["v1"] + m2 * c["v2"]
    return {"m1": g(m1), "m2": g(m2), "v1": sf(c["v1"], 2), "v2": sf(c["v2"], 3), "M": g(round(m1 + m2, 6)),
            "m1g": g(c["m1_g"]), "m2g": g(c["m2_g"]), "p": sf(p, 3), "vf": sf(p / (m1 + m2), 3)}


def superball() -> dict:
    """The book's Example 2: a 0.25 kg ball dropped from 1.50 m bounces back to the same height, so p2 = -p1.
    Up is positive: p1 = -m v1, p2 = +m v1; dp = 2 m v1; Earth gets -dp; its dv = dp / M_E. The book rounds p
    before doubling (2.8 kg m/s, 4.7 x 10^-25 m/s)."""
    s = data(9)["superball"]
    v = math.sqrt(2 * G * s["h"])
    p = s["m"] * v
    return {"m": g(s["m"]), "h": sf(s["h"], 3), "g": g(G), "v": sf(v, 3), "p": sf(p, 3), "dp": sf(2 * p, 3),
            "E": sci(s["earth_m"], 3), "dvE": sci(2 * p / s["earth_m"], 3), "book": g(s["book_dp"]),
            "book_p": g(s["book_p"])}


def philae() -> dict:
    """The book's Philae example: the 96 kg lander hits comet 67P (1.0 x 10^13 kg) at 1.0 m/s and bounces up at
    0.38 m/s. dp = m (v2 - v1); the comet gets -dp; dv_c = -dp / M_c. The book rounds 132.48 up to 133."""
    p = data(9)["philae"]
    p1, p2 = -p["m"] * p["v1"], p["m"] * p["v2"]
    dp = p2 - p1
    return {"m": g(p["m"]), "v1": sf(p["v1"], 2), "v2": sf(p["v2"], 2), "Mc": sci(p["Mc"], 2), "p1": sf(p1, 2),
            "p2": sf(p2, 4), "dp": sf(dp, 3), "dp5": sf(dp, 5), "dvc": sci(dp / p["Mc"], 3), "book": g(p["book_dp"])}


def hockey() -> dict:
    """The book's Example 3: equal 15 g pucks; blue at 2.5 m/s to the left hits red at rest; red leaves at
    2.5 m/s to the left. With left negative: m v_b = m v_bf + m v_r, so v_bf = v_b - v_r."""
    h = data(9)["hockey1"]
    return {"m": g(h["m_g"]), "v": sf(h["v"], 2), "vbf": g(-h["v"] - (-h["v"]))}


def spec() -> dict:
    ca, sb, ph, hk = carts(), superball(), philae(), hockey()
    slides = [
        slide("s01", "intro", TITLE, 2, ("now we use conservation of momentum to solve problems.", "a ball bounces "
              "off the floor: whose momentum changes to balance it? (Earth's.)", "before = after."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one strategy, four examples.", "what must you check first? (That the system is closed.)",
               "p before = p after."),
              [T("Choose a closed system."), T("Write momentum before and after."),
               T("Solve for the unknown.")]),

        slide("k01", "concepts", "Strategy", 3,
              ("the same four steps every time.", "if friction acts, can we still use it? (Yes, if the collision is "
               "so short that friction's impulse is tiny.)", "pick a closed system; before = after."),
              [T("1. Choose a closed system.", "c_steps"),
               T("2. Write the total momentum before the event.", "c_steps"),
               T("3. Write the total momentum after.", "c_steps"),
               T("4. Set them equal and solve.", "c_steps"), EQ("\\vec{p}_f = \\vec{p}_i")]),
        slide("k02", "concepts", "Redefining the system", 3,
              ("a bouncing ball alone is not closed; ball plus Earth is.", "Earth gets the opposite change: does it "
               "move? (Yes, far too little to notice.)", "include what pushes."),
              [T("Not closed? Add the object exerting the outside force.", "c_redef"),
               EQ("\\Delta\\vec{p}_{\\mathrm{Earth}} = -\\Delta\\vec{p}_{\\mathrm{ball}}"),
               EQ("\\Delta\\vec{v}_E = \\frac{\\Delta\\vec{p}_E}{M_E}"),
               T("A change of velocity is not a velocity.", "c_redef")], diagram="d_bounce"),

        slide("e1a", "example", "Example 1: colliding carts", 2,
              ("the book's lab-cart example on a smooth track; the faster cart catches the slower one.",
               "faster or slower than the front cart was? (Faster than the front cart, slower than the back one.)",
               "stick together: one final velocity."),
              [T(f"A {ca['m1g']} g cart moves right at {ca['v1']} m/s; a {ca['m2g']} g cart moves right at "
                 f"{ca['v2']} m/s."),
               T("They collide and stick together."),
               T("Find their velocity just after.")], diagram="d_carts"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("closed: the track is smooth and level.", "if the second cart moved left, what sign could the answer "
               "have? (Either; work it out.)", "total p ÷ total m."),
              [EQ("m_1 v_1 + m_2 v_2 = (m_1 + m_2)\\,v_f"),
               EQ(f"v_f = \\frac{{({ca['m1']})({ca['v1']}) + ({ca['m2']})({ca['v2']})}}{{{ca['M']}}}"),
               EQ(f"v_f = {ca['vf']}\\;\\mathrm{{m/s}}", answer=True), T("To the right.")]),

        slide("e2a", "example", "Example 2: a bouncing ball", 2,
              ("the book's superball; no energy is lost in the bounce.", "the ball's momentum flips: what is its "
               "change? (Twice its size.)", "Δp = p₂ − p₁."),
              [T(f"A {sb['m']} kg ball is dropped from rest from {sb['h']} m and bounces back to the same height."),
               T("(a) Find the ball's change of momentum in the bounce."),
               T("(b) Find Earth's change of momentum and of velocity.")], diagram="d_bounce"),
        slide("e2b", "example", "Example 2: solution", 4,
              (f"up is positive; the book rounds p to {sb['book_p']} first and prints {sb['book']} kg·m/s.", "would a ball that stopped dead "
               "have a smaller Δp? (Yes, half.)", "flip the momentum; Earth takes the opposite."),
              [T("Up is positive."),
               EQ(f"v_1 = \\sqrt{{2gh}} = {sb['v']}\\;\\mathrm{{m/s}}, \\quad p_1 = ({sb['m']})(-{sb['v']}) = "
                  f"-{sb['p']}{PU}"),
               EQ(f"(a)\\;\\; \\Delta p = p_2 - p_1 = {sb['p']} - (-{sb['p']}) = {sb['dp']}{PU}", answer=True),
               EQ(f"(b)\\;\\; \\Delta p_E = -{sb['dp']}{PU}", answer=True),
               EQ(f"\\Delta v_E = \\frac{{-{sb['dp']}}}{{{sb['E']}}} = -{sb['dvE']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("e3a", "example", "Example 3: a lander on a comet", 2,
              ("the book's Philae example; up is positive.", "is the comet's change of speed noticeable? (No.)",
               "lander's Δp, then the comet's."),
              [T(f"A {ph['m']} kg lander hits a comet of mass ${ph['Mc']}$ kg at {ph['v1']} m/s."),
               T(f"It bounces up at {ph['v2']} m/s."),
               T("By how much did the comet's velocity change?")]),
        slide("e3b", "example", "Example 3: solution", 3,
              (f"Δp = {ph['dp5']}; the book rounds it to {ph['book']} kg·m/s.", "are the impulses on "
               "lander and comet equal? (Equal in size, opposite.)", "Δv = Δp/M."),
              [EQ(f"p_1 = ({ph['m']})(-{ph['v1']}) = {ph['p1']}, \\quad p_2 = ({ph['m']})({ph['v2']}) = {ph['p2']}"),
               EQ(f"\\Delta p = {ph['p2']} - ({ph['p1']}) = {ph['dp']}{PU}"),
               EQ(f"\\Delta v_c = -\\frac{{{ph['dp']}}}{{{ph['Mc']}}} = -{ph['dvc']}\\;\\mathrm{{m/s}}", answer=True)]),

        slide("y01", "example", "Your turn: two hockey pucks", 2,
              ("the book's first hockey example.", "guess: what does the blue puck do? (Stops.)", "before = after."),
              [T(f"Two identical {hk['m']} g pucks: blue moves left at {hk['v']} m/s and hits red, at rest."),
               T(f"After, red moves left at {hk['v']} m/s. Find blue's final velocity.")], diagram="d_pucks"),
        slide("y02", "example", "Your turn: answer", 2,
              ("take left as negative; the masses cancel.", "is this collision elastic? (Yes: K is the same.)",
               "it hands over all its momentum."),
              [EQ(f"m(-{hk['v']}) = m\\,v_{{bf}} + m(-{hk['v']})"),
               EQ(f"v_{{bf}} = {hk['vbf']}\\;\\mathrm{{m/s}}", answer=True), T("Blue stops; red carries on.")]),

        slide("z01", "close", "Summary", 2,
              ("next: types of collisions.", "first step? (Choose a closed system.)", "before = after."),
              [T("Closed system: $\\vec{p}_f = \\vec{p}_i$."), T("Not closed? Add the outside object."),
               T("Earth takes the opposite $\\Delta\\vec{p}$; its $\\Delta v$ is tiny.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's carts, "
               "superball and Philae lander, and its first hockey example.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the meaning of “conservation of momentum”.",
                   "Correctly identify if a system is, or is not, closed.",
                   "Define a system whose momentum is conserved.",
                   "Mathematically express conservation of momentum for a given system.",
                   "Calculate an unknown quantity using conservation of momentum."],
                  slides,
                  [claim("c_steps", "Strategy: identify a closed system, write the total momentum before and after, "
                                    "set them equal, and solve."),
                   claim("c_redef", "If a system is not closed, redefine it to include the object exerting the "
                                    "external force; then Delta p of one part is minus Delta p of the other.")],
                  [drawing("d_carts", "collide", "The faster cart catches the slower one; they stick together.",
                           rows=[["before", [["$m_2$", 0.25, "$\\vec{v}_2$", 1.33, 0.75], ["$m_1$", 0.7, "$\\vec{v}_1$", 0.75, 0.9]]],
                                 ["after", [["$m_2$", 0.4, "$\\vec{v}_f$", 1.0, 0.75], ["$m_1$", None, "", 0, 0.9]]]]),
                   drawing("d_bounce", "bounce", "The ball just before and just after the bounce: p₂ = −p₁."),
                   drawing("d_pucks", "collide", "Blue moves left toward red, which is at rest.",
                           rows=[["before", [["red", 0.3, "at rest", 0, 0.9], ["blue", 0.75, "", -1, 0.9]]]])])
