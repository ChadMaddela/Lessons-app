"""8.04 Conservation of Energy (OpenStax 8.3). Our own words and drawings. Book values come from
assets/up1/data/ch08.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "8.04"
TITLE = "Conservation of Energy"
G = data(8)["g"]


def pendulum() -> dict:
    """The book's Example 8.7: string 1.0 m, released from rest at 30 deg. h = L(1 - cos), v = sqrt(2 g h).
    Its exercise: the height where the speed is 0.81 m/s, from m g h0 = (1/2) m v^2 + m g h."""
    p = data(8)["pendulum"]
    cs = math.cos(math.radians(p["deg"]))
    h = p["L"] * (1 - cs)
    v = math.sqrt(2 * G * h)
    h2 = h - p["v_turn"] ** 2 / (2 * G)
    return {"L": sf(p["L"], 2), "deg": g(p["deg"]), "cos": sf(cs, 4), "h": sf(h, 3), "h4": sf(h, 4), "g": g(G),
            "v": sf(v, 3), "vt": sf(p["v_turn"], 2), "drop": sf(p["v_turn"] ** 2 / (2 * G), 3), "h2": sf(h2, 2)}


def panel() -> dict:
    """The book's Example 8.8: a 15 kg panel falls 1000 m and lands at 45 m/s. Energy lost = U_i - K_f.
    The book prints 130 kJ; its own inputs give 132 kJ."""
    p = data(8)["panel"]
    U = p["m"] * G * p["h"]
    K = 0.5 * p["m"] * p["v"] ** 2
    return {"m": g(p["m"]), "h": g(p["h"]), "v": g(p["v"]), "g": g(G), "U": sf(U / 1000, 3), "K": sf(K / 1000, 3),
            "lost": sf((U - K) / 1000, 3), "book": g(p["book_diss_kJ"]), "pc": sf(100 * (U - K) / U, 2)}


def spec() -> dict:
    pd, pn = pendulum(), panel()
    slides = [
        slide("s01", "intro", TITLE, 2, ("energy changes form but the total stays the same.", "a ball rolls down "
              "a smooth ramp: where does its speed come from? (Its lost height.)", "energy changes form."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("K + U stays fixed unless friction or drag act.", "what happens to energy lost to friction? (Heat.)",
               "before = after."),
              [T("State conservation of mechanical energy."), T("Include friction and drag when they act."),
               T("Use it to find speeds and heights.")]),

        slide("k01", "concepts", "Mechanical energy", 3,
              ("add kinetic and potential energy: that is E.", "a ball thrown up: at the top, which energy is "
               "largest? (Potential.)", "E = K + U."),
              [EQ("E = K + U"),
               T("Only conservative forces doing work: $E$ stays the same.", "c_cons"),
               EQ("K_A + U_A = K_B + U_B")]),
        slide("k02", "concepts", "With friction or drag", 3,
              ("non-conservative forces change E by the work they do.", "a sled slides to a stop: where did its K "
               "go? (Heat from friction.)", "W_nc = ΔE."),
              [EQ("W_{nc} = \\Delta E = \\Delta K + \\Delta U"),
               T("Friction and drag make $W_{nc}$ negative: energy goes to heat.", "c_nc"),
               T("A normal force from a fixed surface does no work.", "c_nc")]),
        slide("k03", "concepts", "Steps", 3,
              ("same pattern every time: pick two points and compare.", "do we need the time? (No.)",
               "before = after (+ losses)."),
              [T("1. Choose the system and the two points.", "c_steps"),
               T("2. List the forces; which do work?", "c_steps"),
               T("3. Choose the zero of each $U$.", "c_steps"),
               T("4. Write $K + U$ at both points (add $W_{nc}$ if needed); solve.", "c_steps")]),

        slide("e1a", "example", "Example 1: a pendulum", 2,
              ("the book's pendulum example.", "where is it fastest? (At the bottom.)", "height to speed."),
              [T(f"A small mass on a {pd['L']} m string is let go from rest at {pd['deg']}° from the vertical."),
               T("Find its speed at the lowest point.")], diagram="d_pend"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("the string's tension is at right angles to the motion, so it does no work.", "does the mass matter? "
               "(No, it cancels.)", "mgh = ½mv²."),
              [EQ("h = L(1 - \\cos\\theta)"),
               EQ(f"h = ({pd['L']})(1 - {pd['cos']}) = {pd['h4']}\\;\\mathrm{{m}}"),
               EQ("mgh = \\tfrac{1}{2}mv^2 \\;\\Rightarrow\\; v = \\sqrt{2gh}"),
               EQ(f"v = \\sqrt{{2({pd['g']})({pd['h4']})}} = {pd['v']}\\;\\mathrm{{m/s}}", answer=True)],
              diagram="d_pend"),

        slide("e2a", "example", "Example 2: a falling panel", 2,
              ("the book's air-resistance example.", "without air, how fast would it land? (Much faster.)",
               "energy lost = U before − K after."),
              [T(f"A {pn['m']} kg panel falls {pn['h']} m from a hovering helicopter."),
               T(f"It hits the ground at {pn['v']} m/s."),
               T("How much mechanical energy did air resistance take?")]),
        slide("e2b", "example", "Example 2: solution", 3,
              (f"the book rounds this to {pn['book']} kJ; its own numbers give {pn['lost']} kJ.", "what fraction was "
               f"lost? (About {pn['pc']}%.)", "U_i − K_f."),
              [T("Zero of $U$ at the ground; $K_i = 0$ (the helicopter hovers)."),
               EQ(f"U_i = mgh = ({pn['m']})({pn['g']})({pn['h']}) = {pn['U']}\\;\\mathrm{{kJ}}"),
               EQ(f"K_f = \\tfrac{{1}}{{2}}({pn['m']})({pn['v']})^2 = {pn['K']}\\;\\mathrm{{kJ}}"),
               EQ(f"E_{{\\mathrm{{lost}}}} = U_i - K_f = {pn['U']} - {pn['K']} = {pn['lost']}\\;\\mathrm{{kJ}}", answer=True)]),

        slide("y01", "example", "Your turn: the pendulum again", 2,
              ("the book's exercise.", f"half the top speed: is it halfway down? (No: K is a quarter.)",
               "same energy, two points."),
              [T(f"For the pendulum of Example 1, how high above the lowest point is the mass when its speed is "
                 f"{pd['vt']} m/s?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("energy at the release equals energy at that point.", "is it above or below halfway? (Above.)",
               "mgh₀ = ½mv² + mgh."),
              [T(f"$h_0$ = {pd['h']} m: the release height ($h$ in Example 1). $h$: the new height."),
               EQ("mgh_0 = \\tfrac{1}{2}mv^2 + mgh \\;\\Rightarrow\\; h = h_0 - \\frac{v^2}{2g}"),
               EQ(f"h = {pd['h']} -\\frac{{{pd['vt']}^2}}{{2({pd['g']})}} = {pd['h']} - {pd['drop']} = {pd['h2']}"
                  "\\;\\mathrm{m}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: potential energy graphs.", "when is E constant? (Only conservative forces do work.)",
               "before = after."),
              [T("$E = K + U$."), T("No friction or drag: $K_A + U_A = K_B + U_B$."),
               T("Otherwise: $W_{nc} = \\Delta E$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "pendulum and falling panel, and its pendulum exercise.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    deg = float(data(8)["pendulum"]["deg"])
    return lesson(ID, TITLE,
                  ["Formulate the principle of conservation of mechanical energy, with or without the presence of "
                   "non-conservative forces.",
                   "Use the conservation of mechanical energy to calculate various properties of simple systems."],
                  slides,
                  [claim("c_cons", "Mechanical energy E = K + U is constant when only conservative forces do work."),
                   claim("c_nc", "The work of non-conservative forces equals the change in mechanical energy, "
                                 "W_nc = Delta E."),
                   claim("c_steps", "Strategy: define the system, identify forces, choose the zero of potential "
                                    "energy, and equate K + U at the points of interest.")],
                  [drawing("d_pend", "pendulum", f"The pendulum released from rest at {pd['deg']}° from the "
                           "vertical (red), and at its lowest point; h is the drop.", theta=deg)])
