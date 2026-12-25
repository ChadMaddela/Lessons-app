"""9.2 Electrical Current (University Physics Vol. 2, 9.2). Our own words; the truck battery and solar cell examples
are the book's, the exercise is ours, with values in assets/up2/data/ch09.json, and every number on a slide is
computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "09.02"
TITLE = "Electrical Current"


def truck() -> dict:
    """The book's truck battery: average current, then the time for one coulomb."""
    p = data(9)["truck"]
    i = p["Q"] / p["t"]
    return {"Q": sf(p["Q"], 3), "t": sf(p["t"], 3), "I": sf(i, 3), "q1": sf(p["q1"], 3), "t1": sf(p["q1"] / i * 1000, 3)}


def solar() -> dict:
    """The book's exercise: a calculator's solar cell at 0.300 mA."""
    p = data(9)["solar"]
    t = p["q1"] / (p["I_mA"] / 1000)
    return {"I": sf(p["I_mA"], 3), "q1": sf(p["q1"], 3), "t": sci(t, 3), "min": sf(t / 60, 3)}


def turn() -> dict:
    """Our exercise: a phone charger; charge delivered and the number of electrons."""
    o, e = data(9)["own"], data(9)["const"]["e"]
    q = o["chg_I"] * o["chg_min"] * 60
    return {"I": sf(o["chg_I"], 3), "min": sf(o["chg_min"], 3), "s": sf(o["chg_min"] * 60, 3), "Q": sci(q, 3),
            "e": sci(e, 3), "N": sci(q / e, 3)}


def spec() -> dict:
    tr, so, ty = truck(), solar(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("so far charges sat still; now they move through wires.", "what moves in "
              "a wire when a lamp is on? (Electrons.)", "charge on the move."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("current is how much charge passes per second.", "what is the unit? (The ampere.)",
               "charge per second."),
              [T("Describe an electrical current."),
               T("Define the ampere."),
               T("Explain which way current flows.")]),

        slide("k01", "concepts", "Current", 3,
              ("count the charge crossing a cut through the wire each second.", "if twice the charge passes in "
               "the same time? (Twice the current.)", "charge over time."),
              [T("Current $I$ is the rate at which charge passes through an area.", "current"),
               EQ("I_{\\text{ave}} = \\frac{\\Delta Q}{\\Delta t}, \\qquad I = \\frac{dQ}{dt}"),
               T("Unit: ampere, $1\\ \\mathrm{A} = 1\\ \\mathrm{C/s}$.", "current")]),
        slide("k02", "concepts", "Direction of current", 3,
              ("by habit we follow positive charge; in metals the electrons really go the other way.", "which way "
               "do the electrons move in the wire? (From minus to plus.)", "current: plus to minus."),
              [T("A circuit is a closed path from the + terminal back to the − terminal.", "direction"),
               T("Conventional current: the way positive charge would move, + to − outside the battery.",
                 "direction"),
               T("In a metal, electrons move the opposite way.", "direction")], diagram="d_loop"),

        slide("e1a", "example", "Example 1: truck battery", 1,
              ("the book's example: starting an engine needs a big current.", "guess: more or less than one "
               "hundred amperes? (More.)", "Q over t."),
              [T(f"A truck battery moves {tr['Q']} C in {tr['t']} s while starting the engine."),
               T("Find the average current, and the time for 1.00 C to flow.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("divide; then turn the formula round for time.", "is one coulomb a lot of charge? (Yes, but this "
               "current moves it fast.)", "t is Q over I."),
              [EQ(f"I = \\frac{{\\Delta Q}}{{\\Delta t}} = \\frac{{{tr['Q']}}}{{{tr['t']}}} = {tr['I']}\\;\\mathrm{{A}}",
                  answer=True),
               EQ(f"\\Delta t = \\frac{{\\Delta Q}}{{I}} = \\frac{{{tr['q1']}}}{{{tr['I']}}} = {tr['t1']}\\;\\mathrm{{ms}}",
                  answer=True)]),
        slide("e2a", "example", "Example 2: a solar cell", 1,
              ("the book's exercise: a tiny current for comparison.", "longer or shorter than the truck? "
               "(Far longer.)", "same formula."),
              [T(f"A calculator's solar cell gives {so['I']} mA."),
               T(f"How long does {so['q1']} C take to flow?")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("turn milliamperes into amperes first.", "could this start a car? (No: far too small.)",
               "mA to A first."),
              [EQ(f"\\Delta t = \\frac{{{so['q1']}}}{{{so['I']}\\times 10^{{-3}}}} = {so['t']}\\;\\mathrm{{s}} "
                  f"\\approx {so['min']}\\;\\mathrm{{min}}", answer=True)]),

        slide("y01", "example", "Your turn: phone charger", 2,
              ("our own exercise.", "what do you do with the minutes first? (Turn them into seconds.)",
               "Q is I t; N is Q over e."),
              [T(f"A charger gives {ty['I']} A for {ty['min']} min."),
               T(f"Find the charge delivered, and the number of electrons ($e = {ty['e']}$ C).")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("an enormous number of electrons, each with a tiny charge.", "why so many? (Each carries very "
               "little charge.)", "I t, then divide by e."),
              [EQ(f"\\Delta t = {ty['min']}\\;\\mathrm{{min}} = {ty['s']}\\;\\mathrm{{s}}"),
               EQ(f"Q = I\\,\\Delta t = ({ty['I']})({ty['s']}) = {ty['Q']}\\;\\mathrm{{C}}", answer=True),
               EQ(f"N = \\frac{{Q}}{{e}} = {ty['N']}\\ \\text{{electrons}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: how the electrons actually move inside a metal.", "what is one ampere? (One coulomb per "
               "second.)", "current is charge per time."),
              [T("$I = \\Delta Q/\\Delta t$; $1\\ \\mathrm{A} = 1\\ \\mathrm{C/s}$."),
               T("Conventional current flows + to −; electrons move the other way.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 and 2 are the book's; the "
               "exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe an electrical current.", "Define the unit of electrical current.",
                   "Explain the direction of current flow."],
                  slides,
                  [claim("current", "Electrical current is the rate of flow of charge, I = dQ/dt; one ampere is one "
                                    "coulomb per second."),
                   claim("direction", "Conventional current is the direction positive charge would flow, from the "
                                      "positive to the negative terminal outside the source; electrons in a metal "
                                      "move the opposite way.")],
                  [drawing("d_loop", "e_circuit", "A battery driving current I clockwise through a resistor R.",
                           mode="resistor", labels=["$R$", "$I$"], battery="$V$")])
