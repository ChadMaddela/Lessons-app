"""11.7 The Hall Effect (University Physics Vol. 2, 11.7). Our own words; the velocity selector, the silver ribbon and
the copper Hall probe (used as the exercise) are the book's, with values in assets/up2/data/ch11.json, and every number
on a slide is computed below. The book writes m = 0.1 x 10^-31 kg in the selector; the electron mass is used."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "11.07"
TITLE = "The Hall Effect"


def selector() -> dict:
    """The book's velocity selector for electrons: speed, acceleration with E off, radius."""
    p, k = data(11)["selector"], data(11)["const"]
    v = p["E"] / p["B"]
    return {"B": sf(p["B"] * 1000, 2), "Bs": sci(p["B"], 2), "E": sci(p["E"], 2), "v": sci(v, 2),
            "e": sci(k["e"], 4), "me": sci(k["me"], 3), "a": sci(k["e"] * v * p["B"] / k["me"], 2),
            "r": sci(k["me"] * v / (k["e"] * p["B"]), 2)}


def silver() -> dict:
    """The book's silver ribbon: Hall voltage V = IB/(n e t), t the thickness along B."""
    p, k = data(11)["silver"], data(11)["const"]
    t = p["t_cm"] / 100
    return {"w": sf(p["w_cm"], 2), "t": sf(p["t_cm"], 2), "ts": sci(t, 2), "I": sf(p["I"], 3), "B": sf(p["B"], 2),
            "n": sci(p["n"], 2), "e": sci(k["e"], 4), "V": sci(p["I"] * p["B"] / (p["n"] * k["e"] * t), 2)}


def probe() -> dict:
    """The book's exercise: the field a copper Hall probe reads from two Hall voltages, B = V n e t / I."""
    p, k = data(11)["probe"], data(11)["const"]
    t = p["t_cm"] / 100
    bs = [v * 1e-6 * p["n"] * k["e"] * t / p["I"] for v in p["V_uV"]]
    return {"n": sci(p["n"], 2), "w": sf(p["w_cm"], 2), "t": sf(p["t_cm"], 2), "ts": sci(t, 2), "I": sf(p["I"], 2),
            "V1": sf(p["V_uV"][0], 2), "V2": sf(p["V_uV"][1], 2), "B1": sf(bs[0], 2), "B2": sf(bs[1], 2),
            "e": sci(k["e"], 4)}


def spec() -> dict:
    sl, ag, pr = selector(), silver(), probe()
    slides = [
        slide("s01", "intro", TITLE, 2, ("in a field, moving charges in a conductor are pushed to one side, making a "
              "small sideways voltage.", "how could a phone sense direction? (A Hall sensor.)",
              "sideways push, sideways voltage."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("electric and magnetic forces can balance.", "what if they balance exactly? (No deflection.)",
               "balance of forces."),
              [T("Explain how crossed fields select one speed."),
               T("Explain the Hall effect and what it tells us about charge carriers.")]),

        slide("k01", "concepts", "Velocity selector", 3,
              ("crossed E and B push a charge in opposite directions; only one speed passes straight.",
               "slower particles bend which way? (Toward the electric force.)", "qE = qvB."),
              [T("With $\\vec{E}$ and $\\vec{B}$ crossed, the forces cancel for one speed:", "selector"),
               EQ("qE = qvB \\;\\Rightarrow\\; v = \\frac{E}{B}"),
               T("Faster or slower charges are deflected.", "selector")]),
        slide("k02", "concepts", "Hall effect", 3,
              ("charges pile up on one edge until their electric field balances the magnetic force.",
               "which edge do the electrons reach here? (The top.)", "pile-up until balance."),
              [T("Carriers drifting at $v_d$ are pushed sideways until $eE = ev_dB$ ($E$: the Hall electric "
                 "field).", "hall"),
               EQ("V = Blv_d = \\frac{IB}{net}"),
               T("$l$: strip width; $t$: thickness along $\\vec{B}$; $n$: carriers per m³.", "hall")],
              diagram="d_hall"),
        slide("k03", "concepts", "Uses", 2,
              ("the sign of V shows the sign of the carriers; its size measures B.", "how do we know current in metals "
               "is electrons? (The Hall voltage sign.)", "sign and size."),
              [T("The sign of the Hall voltage shows whether carriers are negative or positive.", "uses"),
               T("A Hall probe measures $B$ from $V$; it also gives $n$.", "uses")]),

        slide("e1a", "example", "Example 1: velocity selector", 1,
              ("the book's example, for electrons.", "what happens when E is switched off? (A circle.)",
               "v = E/B, then circle."),
              [T(f"Electrons ($m_e$ = ${sl['me']}$ kg) pass through crossed fields $B$ = {sl['B']} mT and "
                 f"$E$ = ${sl['E']}$ N/C."),
               T("Find (a) the speed that passes straight, (b) the acceleration if $E$ is switched off, "
                 "(c) the radius of the circle.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("milliteslas into teslas first.", "is that acceleration huge? (Yes: the electron is very light.)",
               "v, then a, then r."),
              [EQ(f"v = \\frac{{E}}{{B}} = \\frac{{{sl['E']}}}{{{sl['Bs']}}} = {sl['v']}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"a = \\frac{{evB}}{{m_e}} = \\frac{{({sl['e']})({sl['v']})({sl['Bs']})}}{{{sl['me']}}} = {sl['a']}"
                  "\\;\\mathrm{m/s^2}", answer=True),
               EQ(f"r = \\frac{{m_ev}}{{eB}} = {sl['r']}\\;\\mathrm{{m}}", answer=True)]),
        slide("e2a", "example", "Example 2: silver ribbon", 1,
              ("the book's example.", "big or small voltage? (Tiny: many carriers.)", "V = IB/(net)."),
              [T(f"A silver ribbon {ag['w']} cm wide and {ag['t']} cm thick carries {ag['I']} A in a {ag['B']} T "
                 "field perpendicular to its flat face."),
               T(f"$n$ = ${ag['n']}$ electrons per m³. Find the Hall voltage.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("only the thickness along B appears; the width cancels.", "why so small? (n is enormous.)",
               "IB over net."),
              [EQ(f"V = \\frac{{IB}}{{net}} = \\frac{{({ag['I']})({ag['B']})}}{{({ag['n']})({ag['e']})({ag['ts']})}} = "
                  f"{ag['V']}\\;\\mathrm{{V}}", answer=True)]),

        slide("y01", "example", "Your turn: a Hall probe", 2,
              ("the book's exercise: run the formula backward.", "which quantity is unknown now? (B.)",
               "B = V n e t / I."),
              [T(f"A copper strip ($n$ = ${pr['n']}$ m⁻³) is {pr['w']} cm wide and {pr['t']} cm thick and carries "
                 f"{pr['I']} A, with $B$ perpendicular to its flat face."),
               T(f"Find $B$ when the Hall voltage is (a) {pr['V1']} μV, (b) {pr['V2']} μV.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("microvolts into volts, centimetres into metres.", "does B grow with V? (Yes, in proportion.)",
               "solve for B."),
              [EQ(f"B = \\frac{{Vnet}}{{I}} = \\frac{{({pr['V1']}\\times 10^{{-6}})({pr['n']})({pr['e']})({pr['ts']})}}"
                  f"{{{pr['I']}}}"),
               EQ(f"(a)\\ B = {pr['B1']}\\;\\mathrm{{T}}, \\qquad (b)\\ B = {pr['B2']}\\;\\mathrm{{T}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: mass spectrometers and cyclotrons.", "speed through crossed fields? (E over B.)",
               "v = E/B; V = IB/(net)."),
              [T("Crossed fields pass only $v = E/B$."),
               T("Hall voltage $V = IB/(net)$: its sign shows the carriers, its size measures $B$.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the examples and the exercise are the book's.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain a scenario where the magnetic and electric fields are crossed and their forces balance "
                   "each other as a charged particle moves through a velocity selector.",
                   "Compare how charge carriers move in a conductive material and explain how this relates to the "
                   "Hall effect."],
                  slides,
                  [claim("selector", "With crossed electric and magnetic fields the forces on a charge cancel for "
                                     "v = E/B; other speeds are deflected."),
                   claim("hall", "In a conductor carrying current across a magnetic field, carriers are pushed sideways "
                                 "until the Hall field balances the magnetic force, giving V = B l v_d = IB/(net)."),
                   claim("uses", "The sign of the Hall voltage shows the sign of the charge carriers; its size measures "
                                 "the field (Hall probe) and the carrier density.")],
                  [drawing("d_hall", "m_field", "A strip carrying I in a field into the page; electrons are pushed to the "
                                                "top edge, giving the Hall voltage.", mode="hall",
                           labels=["$\\vec{B}$ into page", "$I$", "$v_d$", "$V$"])])
