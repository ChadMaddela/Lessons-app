"""13.4 Motional Emf (University Physics Vol. 2, 13.4). Our own words; the tethered conductor and the short-rod
exercise are the book's, the rails and spinning rod are ours, with values in assets/up2/data/ch13.json, and every
number on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "13.04"
TITLE = "Motional Emf"


def tether() -> dict:
    p = data(13)["tether"]
    return {"l": sf(p["l"] / 1000, 3), "ls": sci(p["l"], 3), "v": sf(p["v"] / 1000, 3), "vs": sci(p["v"], 3),
            "B": sci(p["B"], 3), "emf": sci(p["B"] * p["l"] * p["v"], 3)}


def rails() -> dict:
    """Our example: a rod pulled along rails joined by a resistor."""
    o = data(13)["own"]
    B, l, v, R = o["slide_B"], o["slide_l"], o["slide_v"], o["slide_R"]
    emf = B * l * v
    i = emf / R
    return {"B": sf(B, 2), "l": sf(l, 2), "v": sf(v, 2), "R": sf(R, 2), "emf": sf(emf, 2), "I": sf(i, 2),
            "F": sf(i * l * B, 2), "P": sf(i * i * R, 2), "Fv": sf(i * l * B * v, 2)}


def spin() -> dict:
    o = data(13)["own"]
    return {"B": sf(o["spin_B"], 2), "l": sf(o["spin_l"], 2), "w": sf(o["spin_w"], 2),
            "emf": sf(0.5 * o["spin_B"] * o["spin_w"] * o["spin_l"] ** 2, 2)}


def rod() -> dict:
    p = data(13)["rod"]
    return {"l": sf(p["l"] * 100, 2), "ls": sf(p["l"], 2), "v": sf(p["v"], 2), "B": sf(p["B"], 2),
            "emf": sf(p["B"] * p["l"] * p["v"], 2)}


def spec() -> dict:
    th, rl, sp, rd = tether(), rails(), spin(), rod()
    slides = [
        slide("s01", "intro", TITLE, 2, ("moving a wire through a field makes an emf, even when the field is steady.",
              "can you make a voltage by just moving a wire near a magnet? (Yes.)", "move the wire, get an emf."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("one formula for a moving rod, one for a spinning rod.", "does the speed matter? (Yes: faster, more "
               "emf.)", "B l v."),
              [T("Find the emf in a rod moving through a magnetic field."),
               T("Find the current, the force needed and the power in a sliding-rod circuit.")]),

        slide("k01", "concepts", "A rod on rails", 3,
              ("the loop's area grows as the rod moves, so the flux grows.", "what happens if the rod stops? (No "
               "emf.)", "length times speed times field."),
              [EQ("\\varepsilon = Blv, \\qquad I = \\frac{Blv}{R}"),
               T("$l$: rod length between the rails; $v$: speed, perpendicular to the field B and to the rod.", "rod"),
               T("Lenz: the current makes a force $IlB$ that opposes the motion.", "rod"),
               T("Run the other way, a current pushes the rod: that is a rail gun.", "rod")], diagram="d_rails"),
        slide("k02", "concepts", "A spinning rod", 2,
              ("points far from the pivot move faster; the average speed is half the tip speed.", "where does the rod "
               "move fastest? (At the tip.)", "half B omega l squared."),
              [EQ("\\varepsilon = \\tfrac{1}{2}B\\omega l^2"),
               T("A rod of length $l$ turning at ω about one end, in a field along the axis of turning.", "spin"),
               T("Speed grows from zero at the pivot to $\\omega l$ at the tip; the average is $\\omega l/2$, so "
                 "$\\varepsilon = Bl(\\omega l/2)$.", "spin")]),

        slide("e1a", "example", "Example 1: a wire in orbit", 1,
              ("the book's example: a long conductor hanging from a satellite.", "is Earth's field strong? (No, but "
               "the wire is long and fast.)", "huge l and v."),
              [T(f"A {th['l']} km conductor moves at {th['v']} km/s through Earth's field, "
                 f"${th['B']}$ T; the conductor, its velocity and the field are mutually perpendicular."),
               T("Find the emf between its ends.")]),
        slide("e1b", "example", "Example 1: solution", 1,
              ("convert kilometres to metres first.", "could this power something? (Yes, it has been tried.)",
               "B l v."),
              [EQ(f"\\varepsilon = Blv = ({th['B']})({th['ls']})({th['vs']}) = {th['emf']}\\;\\mathrm{{V}}",
                  answer=True)]),
        slide("e2a", "example", "Example 2: rod on rails", 1,
              ("our own example.", "which way does the current run in the rod? (Up, in the picture.)",
               "emf, current, force."),
              [T(f"A {rl['l']} m rod slides at {rl['v']} m/s on rails joined by a {rl['R']} Ω resistor, in a "
                 f"{rl['B']} T field into the page."),
               T("Find the emf, the current, the force needed to keep it moving and the power.")],
              diagram="d_rails"),
        slide("e2b", "example", "Example 2: solution", 3,
              ("your pulling power becomes heat in the resistor: energy is conserved.", "what if you let go? (The "
               "rod slows down.)", "power in equals power out."),
              [EQ(f"\\varepsilon = Blv = ({rl['B']})({rl['l']})({rl['v']}) = {rl['emf']}\\;\\mathrm{{V}}, \\qquad "
                  f"I = \\frac{{{rl['emf']}}}{{{rl['R']}}} = {rl['I']}\\;\\mathrm{{A}}", answer=True),
               EQ(f"F = IlB = ({rl['I']})({rl['l']})({rl['B']}) = {rl['F']}\\;\\mathrm{{N}}", answer=True),
               EQ(f"P = Fv = ({rl['F']})({rl['v']}) = {rl['Fv']}\\;\\mathrm{{W}}", answer=True),
               EQ(f"\\text{{check: }} I^2 R = ({rl['I']}^2)({rl['R']}) = {rl['P']}\\;\\mathrm{{W}}")]),
        slide("e3a", "example", "Example 3: a spinning rod", 1,
              ("our own example.", "which formula? (Half B omega l squared.)", "spinning, not sliding."),
              [T(f"A {sp['l']} m rod turns at {sp['w']} rad/s about one end, in a {sp['B']} T field along the "
                 "turning axis. Find the emf between its ends.")]),
        slide("e3b", "example", "Example 3: solution", 1,
              ("use the average speed, half the tip speed.", "and twice as long? (Four times the emf.)",
               "half B omega l squared."),
              [EQ(f"\\varepsilon = \\tfrac{{1}}{{2}}B\\omega l^2 = \\tfrac{{1}}{{2}}({sp['B']})({sp['w']})"
                  f"({sp['l']})^2 = {sp['emf']}\\;\\mathrm{{V}}", answer=True)]),

        slide("y01", "example", "Your turn: a short rod", 1,
              ("the book's exercise.", "which formula? (B l v.)", "one line."),
              [T(f"A {rd['l']} cm rod moves at {rd['v']} m/s perpendicular to a {rd['B']} T field. Find the emf.")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("centimetres to metres.", "and at half the speed? (Half the emf.)", "B l v."),
              [EQ(f"\\varepsilon = Blv = ({rd['B']})({rd['ls']})({rd['v']}) = {rd['emf']}\\;\\mathrm{{V}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: the electric field that a changing flux creates.", "emf of a sliding rod? (B l v.)",
               "moving conductors make emf."),
              [T("Sliding rod: $\\varepsilon = Blv$; the induced current's force opposes the motion."),
               T("Spinning rod: $\\varepsilon = \\frac{1}{2}B\\omega l^2$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); example 1 and the exercise are the book's; "
               "examples 2 and 3 are ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Determine the magnitude of an induced emf in a wire moving at a constant speed through a magnetic "
                   "field.",
                   "Discuss examples that use motional emf, such as a rail gun and a tethered satellite."],
                  slides,
                  [claim("rod", "A rod of length l moving at speed v perpendicular to B has emf B l v; the induced "
                                "current I gives a force I l B opposing the motion; a current driven through the rod "
                                "pushes it instead (rail gun)."),
                   claim("spin", "A rod of length l turning at omega about one end in a field along the axis has emf "
                                 "B omega l^2 / 2, since the average speed along it is omega l / 2.")],
                  [drawing("d_rails", "m_induct", "A rod sliding right on rails joined by a resistor, in a field into "
                                                  "the page; the induced current runs up the rod.", mode="rails",
                           labels=["$\\vec{B}$", "$\\vec{v}$", "$l$", "$R$", "$I$"])])
