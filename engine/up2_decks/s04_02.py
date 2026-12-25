"""4.2 Reversible and Irreversible Processes (University Physics Vol. 2, 4.2). Our own words; the section has no
worked example, so the example and exercise are ours, with values in assets/up2/data/ch04.json, and every number on
a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up2_decks.common import gnum as g

ID = "04.02"
TITLE = "Reversible and Irreversible Processes"


def free() -> dict:
    """Our example: free expansion of an ideal gas into vacuum to k times its volume: Q = W = 0, Delta E = 0,
    T unchanged, p = p0 / k."""
    o = data(4)["own"]
    return {"n": sf(o["free_n"], 3), "T": g(o["free_T"]), "k": g(o["free_ratio"]), "p0": sci(o["free_p0"], 3),
            "p": sci(o["free_p0"] / o["free_ratio"], 3)}


def spec() -> dict:
    fr = free()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a dropped egg never jumps back together; a hot drink never gets hotter on "
              "its own.", "can you name a process that only runs one way? (Ice melting in a warm room.)",
              "nature has a direction."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("this chapter is about why processes go one way.", "is energy lost when an egg breaks? (No: it "
               "spreads out.)", "reversible vs irreversible."),
              [T("Tell reversible from irreversible processes."),
               T("State the second law in terms of heat flow.")]),

        slide("k01", "concepts", "Reversible processes", 3,
              ("a reversible process can be run backward so that the system and its surroundings both return "
               "exactly to where they started.", "what does it need? (No friction, very slow, tiny temperature "
               "differences.)", "an ideal, never quite reached."),
              [T("Reversible: system and surroundings can both be returned exactly to their start.", "c_rev"),
               T("It must be quasi-static, with no friction or other losses.", "c_rev"),
               T("Real processes only come close.", "c_rev")]),
        slide("k02", "concepts", "Irreversible processes", 3,
              ("friction, heat flow across a temperature difference and free expansion all run one way only.",
               "a car brakes to a stop: can the warm brakes push it back up to speed? (No.)", "one way only."),
              [T("Irreversible: cannot be undone without some change left in the surroundings.", "c_irrev"),
               T("Examples: friction, heat flowing from hot to cold, a gas rushing into a vacuum.", "c_irrev"),
               T("Every real process is irreversible.", "c_irrev")]),
        slide("k03", "concepts", "The second law: heat flow", 3,
              ("this is the Clausius form of the second law; we meet other forms later in the chapter.",
               "how does a fridge get away with it? (It is not spontaneous: it uses work.)", "hot → cold on its own."),
              [T("Heat never flows on its own from a colder object to a hotter one.", "c_clausius"),
               T("This is one statement of the second law of thermodynamics.", "c_clausius"),
               T("It sets the direction of natural processes.", "c_clausius")]),

        slide("e1a", "example", "Example 1: a free expansion", 2,
              ("our own example. A partition holds the gas on one side; the other side is empty. The partition is "
               "removed.", "does the gas cool? (Not an ideal gas: no work, no heat.)", "Q = W = 0."),
              [T(f"{fr['n']} mol of an ideal gas at {fr['T']} K and ${fr['p0']}$ Pa fills half of an insulated box."),
               T("The other half is empty. The wall between them is removed."),
               T("Find $Q$, $W$, $\\Delta E_{\\mathrm{int}}$, and the final $T$ and $p$.")], diagram="d_free"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("nothing pushes back, so no work; the box is insulated, so no heat. The gas will never go back into "
               "one half by itself.", "is this reversible? (No.)", "same T, half the pressure."),
              [T("Insulated: $Q = 0$. Nothing to push on: $W = 0$."),
               EQ("\\Delta E_{\\mathrm{int}} = Q - W = 0"),
               T(f"Ideal gas, so $T$ stays at {fr['T']} K."),
               EQ(f"p = \\frac{{p_0}}{{{fr['k']}}} = \\frac{{{fr['p0']}}}{{{fr['k']}}} = {fr['p']}\\;\\mathrm{{Pa}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: one way or both?", 2,
              ("our own exercise.", "which one is closest to reversible? (The slow, frictionless piston.)",
               "look for friction, heat flow across ΔT, or rushing gas."),
              [T("Reversible or irreversible?"),
               T("(a) Ice melting in a glass of warm water."),
               T("(b) Gas compressed very slowly by a frictionless piston, kept at constant $T$."),
               T("(c) A sliding box stopped by friction.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("only (b) is close to reversible.", "why is (a) irreversible? (Heat flows across a temperature "
               "difference.)", "(a) and (c) are one-way."),
              [T("(a) Irreversible: heat flows from warm water to colder ice."),
               T("(b) Nearly reversible: slow, no friction, no temperature difference."),
               T("(c) Irreversible: friction turns motion into internal energy.")]),

        slide("z01", "close", "Summary", 2,
              ("next: heat engines, which turn heat into work.", "which way does heat flow by itself? (Hot to cold.)",
               "real processes are irreversible."),
              [T("Reversible: can be undone exactly; an ideal limit."),
               T("Irreversible: friction, heat flow across $\\Delta T$, free expansion."),
               T("Second law (Clausius): heat never flows on its own from cold to hot.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the example and the exercise are "
               "ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define reversible and irreversible processes.",
                   "State the second law of thermodynamics via an irreversible process."],
                  slides,
                  [claim("c_rev", "A reversible process can be reversed so that system and environment both return to "
                                  "their initial states; it must be quasi-static and free of losses."),
                   claim("c_irrev", "Irreversible processes, such as friction, heat flow across a finite temperature "
                                    "difference and free expansion, cannot be undone without a change elsewhere."),
                   claim("c_clausius", "Second law (Clausius): heat never flows spontaneously from a colder object to "
                                       "a hotter object.")],
                  [drawing("d_free", "gas_box", "Gas in one half of an insulated box; the other half is empty.",
                           labels="left: gas; right: vacuum", piston=False, half=True, n=24)])
