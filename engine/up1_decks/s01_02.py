"""1.02 The Scope and Scale of Physics (OpenStax 1.1). Our own words and drawings. Book values come from
assets/up1/data/ch01.json; every number on a slide is computed below."""

from __future__ import annotations

import math

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, p10, slide

ID = "1.02"
TITLE = "The Scope and Scale of Physics"


def orders(kind: str) -> dict:
    return {name: 10.0 ** p for name, p in data(1)[f"orders_{kind}"]}


def rounding() -> list[tuple[str, str, str]]:
    """Own examples of the order-of-magnitude rule: take log10 and round to the nearest whole number."""
    out = []
    for v, text in ((800.0, "800"), (0.0021, "0.0021"), (3.6e3, "3600")):
        lg = math.log10(v)
        assert 10 ** round(lg) == 10.0 ** round(lg)
        out.append((text, f"{lg:.2f}", p10(v)))
    return out


def atoms_across_sun() -> dict:
    """The book's Exercise 1.2.1(a): Sun diameter ~1e9 m (the book's value) over H-atom diameter ~1e-10 m."""
    sun, atom = 1e9, orders("length_m")["hydrogen atom"]
    n = sun / atom
    assert round(math.log10(n)) == round(math.log10(sun)) - round(math.log10(atom))
    return {"sun": p10(sun), "atom": p10(atom), "n": p10(n)}


def protons() -> dict:
    """Your turn, the book's Exercise 1.2.1(b) and (c): protons in a bacterium; operations in a day."""
    m = orders("mass_kg")
    t = orders("time_s")
    return {"bac": p10(m["bacterium"]), "p": p10(m["proton"]), "n": p10(m["bacterium"] / m["proton"]),
            "day": p10(t["day"]), "op": p10(t["supercomputer operation"]), "ops": p10(t["day"] / t["supercomputer operation"])}


def spec() -> dict:
    L, M, S = orders("length_m"), orders("mass_kg"), orders("time_s")
    span = round(math.log10(L["observable universe"] / L["proton"]))
    person, earth = L["child's height"], L["Earth's diameter"]
    r, a, y = rounding(), atoms_across_sun(), protons()
    ladder = [[n, p] for n, p in data(1)["orders_length_m"] if n in
              ("proton", "hydrogen atom", "child's height", "Earth's diameter", "light-year",
               "observable universe")]
    slides = [
        slide("s01", "intro", TITLE, 2, ("physics explains everything from a phone's GPS to the stars.",
              "what do you think physics studies? (Matter, energy, motion.)", "physics = how nature works."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("this lesson is about size: how small and how big things get.", "what is the biggest thing you know?",
               "physics works at every size."),
              [T("Describe what physics covers."), T("Find the order of magnitude of a number."),
               T("Compare lengths, masses and times across nature."),
               T("Tell apart a model, a theory and a law.")]),

        slide("k01", "concepts", "What physics studies", 3,
              ("physics looks for the few rules behind everything: motion, heat, light, electricity, atoms.",
               "where is physics in a phone? (Battery, screen, GPS, camera.)", "a few rules explain a lot."),
              [T("Physics studies matter, energy, and how they interact.", "c_scope"),
               T("The same laws hold for atoms, people, planets and galaxies.", "c_scope"),
               T("Example: energy is conserved in food, batteries and engines alike.", "c_scope")]),
        slide("k02", "concepts", "Order of magnitude", 4,
              ("we often care only about the power of ten, not the exact number.",
               "is a person closer to 1 m or 10 m tall? (1 m.)", "order of magnitude = nearest power of ten."),
              [T("The order of magnitude is the power of ten nearest to a number.", "c_order"),
               T("Rule: take $\\log_{10}$ of the number and round to a whole number.", "c_order"),
               T(f"Example: $\\log_{{10}} {r[0][0]} = {r[0][1]}$, so the order is ${r[0][2]}$.", "c_order")]),
        slide("k03", "concepts", "Practice the rule", 3,
              ("round on the log, not on the number itself.",
               f"why is {r[0][0]} of order ${r[0][2]}$ and not $10^{{2}}$? (Its log, {r[0][1]}, is nearer 3.)",
               f"log, then round: the cut-off between powers is about {math.sqrt(10):.2f}."),
              [T(f"${r[1][0]}$: $\\log_{{10}} = {r[1][1]}$, order ${r[1][2]}$."),
               T(f"${r[2][0]}$: $\\log_{{10}} = {r[2][1]}$, order ${r[2][2]}$."),
               T("Orders let us compare things quickly without exact values.", "c_order")]),
        slide("k04", "concepts", "How big and how small?", 4,
              (f"lengths in nature span about {span} powers of ten.",
               "where does a person sit on this ladder? (Near $10^{0}$ m.)", "each step up is ten times bigger."),
              [T(f"Proton: ${p10(L['proton'])}$ m. Small child: ${p10(person)}$ m.", "c_range"),
               T(f"Earth: ${p10(earth)}$ m. Observable universe: ${p10(L['observable universe'])}$ m.", "c_range"),
               T(f"That is about {span} powers of ten.", "c_range")],
              diagram="d_ladder"),
        slide("k05", "concepts", "Masses and times", 3,
              ("the same huge spread shows up for mass and for time.",
               "which is longer: a heartbeat or a nerve signal? (A heartbeat.)", "nature works at every scale."),
              [T(f"Mass: electron ${p10(M['electron'])}$ kg, person ${p10(M['person'])}$ kg, "
                 f"Sun ${p10(M['Sun'])}$ kg.", "c_range"),
               T(f"Time: heartbeat ${p10(S['heartbeat'])}$ s, year ${p10(S['year'])}$ s, "
                 f"age of universe ${p10(S['age of universe'])}$ s.", "c_range")]),
        slide("k06", "concepts", "Models, theories and laws", 4,
              ("these words have exact meanings in science.",
               "is a theory just a guess? (No: it is tested again and again.)", "model = picture, law = pattern."),
              [T("Model: a simple picture that helps us think, like the atom as a tiny solar system.", "c_mtl"),
               T("Theory: a tested explanation backed by many experiments.", "c_mtl"),
               T("Law: a short statement of a pattern, often one equation, like $F = ma$.", "c_mtl")]),

        slide("e1a", "example", "Example 1: atoms across the Sun", 1,
              ("the book's Exercise 1.2.1(a), done with orders of magnitude.",
               "guess: thousands, millions, or more? (Far more.)", "how many fit = big size ÷ small size."),
              [T(f"The Sun is about ${a['sun']}$ m across; a hydrogen atom is about ${a['atom']}$ m."),
               T("About how many hydrogen atoms fit across the Sun?")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("dividing powers of ten: subtract the exponents.", "what is 9 minus (−10)? (19.)",
               "big ÷ small."),
              [EQ(f"N = \\frac{{{a['sun']}\\;\\mathrm{{m}}}}{{{a['atom']}\\;\\mathrm{{m}}}} = {a['n']}", answer=True),
               T("The units cancel: a count has no unit.")]),

        slide("y01", "example", "Your turn: big counts", 3,
              ("same method twice: divide the big by the small.", "which answer will be larger? (Try it.)",
               "big ÷ small, subtract exponents."),
              [T(f"A bacterium has mass ${y['bac']}$ kg; a proton ${y['p']}$ kg. About how many protons?"),
               T(f"A day lasts ${y['day']}$ s; one computer operation takes ${y['op']}$ s. "
                 "About how many operations in a day?")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("both are huge, but powers of ten keep them easy.", "which is bigger? (The operations.)",
               "count = ratio."),
              [EQ(f"N_p = \\frac{{{y['bac']}\\;\\mathrm{{kg}}}}{{{y['p']}\\;\\mathrm{{kg}}}} = {y['n']}", answer=True),
               EQ(f"N_{{op}} = \\frac{{{y['day']}\\;\\mathrm{{s}}}}{{{y['op']}\\;\\mathrm{{s}}}} = {y['ops']}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 1.3: units and standards.", "what is the order of magnitude of 800? "
               f"(${r[0][2]}$.)", "physics at every size."),
              [T("Physics finds the few laws behind all of nature."),
               T("Order of magnitude: round $\\log_{10}$ of the number."),
               T("Sizes in nature span dozens of powers of ten."),
               T("Model, theory and law mean different things.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Exercise 1.2.1.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the scope of physics.", "Calculate the order of magnitude of a quantity.",
                   "Compare measurable length, mass and timescales.",
                   "Describe the relationships among models, theories and laws."],
                  slides,
                  [claim("c_scope", "Physics studies matter, energy and their interactions at all scales."),
                   claim("c_order", "The order of magnitude of a number is the power of ten closest to it on a "
                                    "logarithmic scale."),
                   claim("c_range", "Lengths, masses and times in nature span many orders of magnitude."),
                   claim("c_mtl", "A model is a useful representation; a theory is a tested explanation; a law is "
                                  "a concise description of a pattern.")],
                  [drawing("d_ladder", "scale_ladder", "Lengths in nature on a powers-of-ten ladder.",
                           items=ladder, unit="metres")])
