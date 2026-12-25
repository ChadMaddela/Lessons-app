"""5.2 Electric Charge (University Physics Vol. 2, 5.2). Our own words; the section has no worked examples, so the
examples and the exercise are ours, with values in assets/up2/data/ch05.json, and every number on a slide is
computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "05.02"
TITLE = "Electric Charge"


def balloon() -> dict:
    """Our example: a balloon gains n electrons; q = -ne."""
    o, e = data(5)["own"], data(5)["const"]["e"]
    return {"n": sci(o["rub_n"], 3), "e": sci(e, 4), "q": sci(-o["rub_n"] * e, 3)}


def rod() -> dict:
    """Our example: a glass rod has charge +q; it lost n = q/e electrons."""
    o, e = data(5)["own"], data(5)["const"]["e"]
    q = o["rod_q_uC"] * 1e-6
    return {"quC": sf(o["rod_q_uC"], 3), "q": sci(q, 3), "e": sci(e, 4), "n": sci(q / e, 3)}


def turn() -> dict:
    """Our exercise: an object has charge q < 0; it has |q|/e extra electrons."""
    o, e = data(5)["own"], data(5)["const"]["e"]
    q = o["y_q_nC"] * 1e-9
    return {"qnC": sf(o["y_q_nC"], 3), "q": sci(q, 3), "qa": sci(abs(q), 3), "e": sci(e, 4),
            "n": sci(abs(q) / e, 3)}


def pairs() -> dict:
    """Like charges repel (top row), unlike charges attract (bottom row)."""
    return {"items": [[0, 1.2, "+"], [2.4, 1.2, "+"], [0, -1.2, "+"], [2.4, -1.2, "-"]],
            "arrows": [[-0.4, 1.2, -1.4, 1.2, "red"], [2.8, 1.2, 3.8, 1.2, "red"],
                       [0.4, -1.2, 1.05, -1.2, "red"], [2.0, -1.2, 1.35, -1.2, "blue"]],
            "texts": [[1.2, 1.85, "repel", "grey"], [1.2, -0.55, "attract", "grey"]],
            "bounds": [-1.7, 4.1, -2.0, 2.3]}


def spec() -> dict:
    b, r, y, pr = balloon(), rod(), turn(), pairs()
    slides = [
        slide("s01", "intro", TITLE, 2, ("rub a balloon on your hair and it sticks to the wall.", "why does it "
              "stick? (It picked up charge.)", "rubbing moves charge from one thing to another."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("charge is a property of matter, like mass.", "have you felt a shock from a door knob? (Static "
               "charge.)", "two kinds of charge; like repel, unlike attract."),
              [T("Describe electric charge and its two kinds."),
               T("Explain the force between charges in words."),
               T("Count charge in units of the elementary charge $e$.")]),

        slide("k01", "concepts", "Two kinds of charge", 3,
              ("Franklin named them positive and negative; the names are only labels.", "two rubbed balloons: push "
               "or pull? (Push: same charge.)", "same sign pushes, opposite signs pull."),
              [T("Two kinds of charge: positive (+) and negative (−).", "c_kinds"),
               T("Like charges repel; unlike charges attract.", "c_kinds"),
               T("The force acts without contact and gets weaker with distance.", "c_kinds")],
              diagram="d_pairs"),
        slide("k02", "concepts", "The unit of charge", 2,
              ("the coulomb is a very large charge; everyday static charges are micro- or nanocoulombs.",
               "which particle has no charge? (The neutron.)", "the proton and electron have the same size of "
               "charge."),
              [T("SI unit of charge: the coulomb (C).", "c_e"),
               T("The elementary charge:", "c_e"),
               EQ(f"e = {b['e']}\\;\\mathrm{{C}}"),
               T("Proton: $+e$. Electron: $-e$. Neutron: $0$.", "c_e")]),
        slide("k03", "concepts", "Charge comes in whole units", 2,
              ("no object carries half an electron's charge.", "can an object have charge 1.5e? (No.)",
               "charge = a whole number times e."),
              [T("Charge is quantized: only whole multiples of $e$.", "c_quant"),
               EQ("q = ne, \\quad n = 0, \\pm 1, \\pm 2, \\ldots"),
               T("A negative object has extra electrons; a positive one is missing some.", "c_quant")]),
        slide("k04", "concepts", "Charge is conserved", 2,
              ("rubbing does not make charge; it moves electrons from one material to the other.", "the fur loses "
               "electrons: what sign is it now? (Positive.)", "what one side gains, the other loses."),
              [T("Charge is never made or destroyed, only moved.", "c_cons"),
               T("Rubbing moves electrons: the side that gains them becomes −, the other side +.", "c_cons"),
               T("The total charge stays the same.", "c_cons")]),
        slide("k05", "concepts", "Inside the atom", 2,
              ("almost all the mass is in the tiny nucleus; the electrons move around it.", "a neutral atom: how "
               "many electrons? (As many as protons.)", "neutral = equal + and −."),
              [T("Nucleus: protons (+) and neutrons (no charge).", "c_atom"),
               T("Electrons (−) move around the nucleus.", "c_atom"),
               T("Neutral atom: as many electrons as protons. An ion has gained or lost electrons.", "c_atom")]),

        slide("e1a", "example", "Example 1: a rubbed balloon", 1,
              ("our own example.", "what sign will the balloon have? (Negative.)", "extra electrons = negative."),
              [T(f"A balloon rubbed on hair gains ${b['n']}$ electrons."),
               T("Find its charge.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("each electron brings −e.", "is this a big charge? (Under a microcoulomb: small.)", "q = −ne."),
              [EQ(f"q = -ne = -({b['n']})({b['e']})"),
               EQ(f"q = {b['q']}\\;\\mathrm{{C}}", answer=True)]),
        slide("e2a", "example", "Example 2: a charged glass rod", 1,
              ("our own example.", "did the rod gain or lose electrons? (Lost.)", "positive = missing electrons."),
              [T(f"A glass rod has charge $+{r['quC']}$ μC."),
               T("How many electrons did it lose?")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("divide the charge by the charge of one electron.", "why is n so large? (e is tiny.)", "n = q/e."),
              [EQ(f"n = \\frac{{q}}{{e}} = \\frac{{{r['q']}}}{{{r['e']}}}"),
               EQ(f"n = {r['n']}\\;\\text{{electrons}}", answer=True)]),

        slide("y01", "example", "Your turn: extra electrons", 2,
              ("our own exercise.", "more or fewer electrons than protons? (More.)", "n = |q|/e."),
              [T(f"An object has charge $q = {y['qnC']}$ nC."),
               T("How many extra electrons does it carry?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("a nanocoulomb is still billions of electrons.", "could the answer be a fraction? (No.)",
               "divide by e."),
              [EQ(f"n = \\frac{{|q|}}{{e}} = \\frac{{{y['qa']}}}{{{y['e']}}}"),
               EQ(f"n = {y['n']}\\;\\text{{electrons}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("charge is the start of electricity.", "what are the two kinds? (+ and −.)", "like repel, unlike "
               "attract."),
              [T("Two kinds of charge: like charges repel, unlike charges attract."),
               T(f"Charge comes in whole multiples of $e = {b['e']}$ C."),
               T("Charge is conserved: it moves but is never made or destroyed.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the examples and the exercise are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the concept of electric charge.",
                   "Explain qualitatively the force electric charge creates."],
                  slides,
                  [claim("c_kinds", "There are two types of charge; like charges repel and unlike charges attract; "
                                    "the force acts at a distance and weakens with distance."),
                   claim("c_e", "The SI unit of charge is the coulomb; the elementary charge is e = 1.602 x 10^-19 "
                                "C; the proton carries +e and the electron -e."),
                   claim("c_quant", "Charge is quantized: every charge is a whole multiple of e."),
                   claim("c_cons", "Charge is conserved: it is never created or destroyed, only transferred."),
                   claim("c_atom", "An atom has a nucleus of protons and neutrons with electrons around it; a neutral "
                                   "atom has as many electrons as protons; an ion has gained or lost electrons.")],
                  [drawing("d_pairs", "e_charges", "Like charges repel; unlike charges attract.", **pr)])
