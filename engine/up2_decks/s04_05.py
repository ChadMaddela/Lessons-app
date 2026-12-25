"""4.5 Statements of the Second Law of Thermodynamics (University Physics Vol. 2, 4.5). Our own words and drawings;
the perfect-engine example is the book's (no numbers); the exercise is ours, with values in
assets/up2/data/ch04.json, and every number on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up2_decks.common import gnum as g

ID = "04.05"
TITLE = "Statements of the Second Law of Thermodynamics"


def claim_check() -> dict:
    """Our exercise: an inventor's engine takes Q_h and gives out W = Q_h with Q_c = 0, so e = 1."""
    o = data(4)["own"]
    return {"Qh": g(o["engine_Qh"]), "e": g(o["engine_Qh"] / o["engine_Qh"]), "Qc": g(o["engine_Qc"]),
            "W": g(o["engine_Qh"] - o["engine_Qc"]), "e2": sf((o["engine_Qh"] - o["engine_Qc"]) / o["engine_Qh"], 3)}


def spec() -> dict:
    cc = claim_check()
    slides = [
        slide("s01", "intro", TITLE, 2, ("why can't a ship run on the heat in the ocean, with no exhaust at all?",
              "the ocean holds a huge amount of energy; what is missing? (A colder place to dump heat.)",
              "you need a cold side."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("two statements that look different but are equivalent.", "which one is about engines? (Kelvin.)",
               "Kelvin and Clausius."),
              [T("State the second law in the Kelvin and Clausius forms."),
               T("Explain why the two forms are equivalent.")]),

        slide("k01", "concepts", "Kelvin statement", 3,
              ("no engine can turn heat from one source completely into work: some heat must go to a colder place.",
               "what would e be for such an engine? (1.)", "Q_c can never be zero."),
              [T("It is impossible to turn heat from a single source completely into work, with no other effect.",
                 "c_kelvin"),
               T("So every engine has $Q_c > 0$: its efficiency is below 1.", "c_kelvin")], diagram="d_perfect_engine"),
        slide("k02", "concepts", "Clausius statement", 3,
              ("a refrigerator always needs work: heat will not move from cold to hot by itself.", "what would K_R be "
               "for a fridge with W = 0? (Infinite.)", "W can never be zero."),
              [T("Heat never flows on its own from a colder object to a hotter one.", "c_clausius"),
               T("So every refrigerator needs $W > 0$.", "c_clausius")], diagram="d_perfect_fridge"),
        slide("k03", "concepts", "The two statements are the same", 3,
              ("join a perfect fridge to a real engine: together they would be a perfect engine. So breaking one "
               "statement breaks the other.", "if someone builds a perfect fridge, what else could they build? "
               "(A perfect engine.)", "break one, break both."),
              [T("A perfect refrigerator + a real engine = a perfect engine.", "c_same"),
               T("A perfect engine + a real refrigerator = a perfect refrigerator.", "c_same"),
               T("So the Kelvin and Clausius statements stand or fall together.", "c_same")]),
        slide("k04", "concepts", "Reversible engines are best", 2,
              ("the book shows this with the same pairing trick.", "do two reversible engines between the same "
               "reservoirs differ in efficiency? (No.)", "reversible = the limit."),
              [T("No engine between two reservoirs beats a reversible engine.", "c_best"),
               T("All reversible engines between the same two reservoirs have the same efficiency.", "c_best")]),

        slide("e1a", "example", "Example 1: perfect devices", 2,
              ("the book's example.", "what would a perfect engine's Q_c be? (Zero.)", "put Q_c = 0 and W = 0."),
              [T("What is the efficiency of a perfect heat engine?"),
               T("What is the coefficient of performance of a perfect refrigerator?")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("both values are forbidden by the second law.", "is a fridge with a large K_R forbidden? (No: only W = 0 "
               "is.)", "e = 1 and K_R → ∞ are impossible."),
              [EQ("Q_c = 0:\\quad e = 1 - \\frac{Q_c}{Q_h} = 1", answer=True),
               EQ("W = 0:\\quad K_R = \\frac{Q_c}{W} \\to \\infty", answer=True),
               T("Both break the second law.")]),

        slide("y01", "example", "Your turn: check a claim", 2,
              ("our own exercise.", "which statement does it break? (Kelvin.)", "look at Q_c."),
              [T(f"An inventor says an engine takes {cc['Qh']} J per cycle from a hot reservoir"),
               T(f"and gives out {cc['Qh']} J of work, with no heat to a cold reservoir. Possible?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("a real engine with the same Q_h must reject some heat.", "what would a believable claim look like? "
               "(Some Q_c, e below 1.)", "Q_c = 0 is forbidden."),
              [EQ(f"e = \\frac{{W}}{{Q_h}} = \\frac{{{cc['Qh']}}}{{{cc['Qh']}}} = {cc['e']}"),
               T("No: $Q_c = 0$ breaks the Kelvin statement."),
               T(f"Believable: $Q_c$ = {cc['Qc']} J, $W$ = {cc['W']} J, $e$ = {cc['e2']}.")]),

        slide("z01", "close", "Summary", 2,
              ("next: the Carnot cycle, the best possible engine.", "what does Kelvin forbid? (e = 1.)",
               "no perfect engine, no perfect fridge."),
              [T("Kelvin: no engine turns heat from one source fully into work."),
               T("Clausius: heat never flows on its own from cold to hot."),
               T("The two are equivalent; reversible engines are the most efficient.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); example 1 is the book's; the "
               "exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Contrast the second law of thermodynamics statements according to Kelvin and Clausius "
                   "formulations.",
                   "Interpret the second law of thermodynamics via irreversibility."],
                  slides,
                  [claim("c_kelvin", "Kelvin statement: it is impossible to convert the heat from a single source into "
                                     "work without any other effect."),
                   claim("c_clausius", "Clausius statement: heat never flows spontaneously from a colder object to a "
                                       "hotter object."),
                   claim("c_same", "A perfect refrigerator combined with a real engine would make a perfect engine, so "
                                   "the Kelvin and Clausius statements are equivalent."),
                   claim("c_best", "No engine between two reservoirs is more efficient than a reversible one, and all "
                                   "reversible engines between the same reservoirs have the same efficiency.")],
                  [drawing("d_perfect_engine", "reservoirs", "A perfect engine (impossible): all of Q_h becomes W.",
                           qc="$Q_c = 0$?", device="perfect\nengine"),
                   drawing("d_perfect_fridge", "reservoirs", "A perfect refrigerator (impossible): no work needed.",
                           mode="fridge", work="$W = 0$?", device="perfect\nfridge")])
