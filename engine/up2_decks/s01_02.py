"""1.2 Temperature and Thermal Equilibrium (University Physics Vol. 2, 1.2). Our own words and drawings. The
section has no worked example; ours uses an assumed reading from assets/up2/data/ch01.json ("own")."""

from __future__ import annotations

from engine.up2_decks.common import T, claim, data, drawing, lesson, slide
from engine.up2_decks.common import gnum as g

ID = "01.02"
TITLE = "Temperature and Thermal Equilibrium"


def spec() -> dict:
    ch = data(1)
    n = g(ch["system"]["molecules_exp"])
    cup = g(ch["own"]["cup_C"])
    slides = [
        slide("s01", "intro", TITLE, 2, ("leave a hot coffee on the table: it cools to room temperature and stops "
              "there.", "why does it stop cooling? (It has reached the room's temperature.)",
              "things in contact end up at one temperature."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("three ideas: temperature, heat flow, equilibrium.", "is heat the same as temperature? (No.)",
               "temperature measures; heat flows."),
              [T("Describe what temperature is."),
               T("Explain thermal equilibrium."),
               T("State the zeroth law of thermodynamics.")]),

        slide("k01", "concepts", "What temperature is", 3,
              ("we define temperature by how we measure it: with a thermometer.", "in a hot gas, do the molecules move "
               "faster or slower? (Faster.)", "hotter = molecules move faster."),
              [T("Temperature is what a thermometer reads.", "c_temp"),
               T("It goes up with the average kinetic energy of the molecules.", "c_temp"),
               T(f"Any everyday object holds about $10^{{{n}}}$ molecules: we see only their average.", "c_temp")]),
        slide("k02", "concepts", "Heat flows from hot to cold", 3,
              ("heat is energy moving because of a temperature difference; an object does not 'contain' heat.",
               "does heat ever flow by itself from cold to hot? (No.)", "heat = energy on the move."),
              [T("Heat: energy moving because of a temperature difference.", "c_heat"),
               T("It flows from the hotter object to the colder one.", "c_heat"),
               T("The hot one cools, the cold one warms, until the flow stops.", "c_heat")], diagram="d_contact"),
        slide("k03", "concepts", "Thermal equilibrium", 2,
              ("once the temperatures are equal, energy still jiggles back and forth, but no net energy moves.",
               "two objects in equilibrium: what is equal? (Their temperatures.)", "equilibrium = same temperature."),
              [T("Thermal equilibrium: in contact, no net energy flows.", "c_eq"),
               T("Objects in thermal equilibrium have the same temperature.", "c_eq"),
               T("This is why a thermometer works: it comes to the temperature of what it touches.", "c_eq")]),
        slide("k04", "concepts", "The zeroth law", 3,
              ("C plays the part of a thermometer: it can compare A and B without them touching.", "why is it called "
               "the zeroth law? (It was named after the first and second laws, but comes before them.)",
               "same as C ⇒ same as each other."),
              [T("If A is in equilibrium with C, and B is in equilibrium with C,", "c_zeroth"),
               T("then A and B are in equilibrium with each other.", "c_zeroth"),
               T("So temperature is a property every object has.", "c_zeroth")], diagram="d_zeroth"),

        slide("e1a", "example", "Example: two cups", 2,
              ("our own example of the zeroth law.", "what plays the part of C? (The thermometer.)",
               "compare with a thermometer."),
              [T(f"A thermometer reads {cup} °C in cup A and {cup} °C in cup B."),
               T("The cups are put side by side, touching."),
               T("Does heat flow from one cup to the other?")]),
        slide("e1b", "example", "Example: answer", 2,
              ("the readings say A and B are each in equilibrium with the thermometer.", "what if B read lower? "
               "(Heat would flow from A to B.)", "same reading ⇒ no net flow."),
              [T("Each cup is in equilibrium with the thermometer (C).", "c_zeroth"),
               T("By the zeroth law, A and B are in equilibrium with each other.", "c_zeroth"),
               T("So no net heat flows between them.", "c_eq")]),

        slide("y01", "example", "Your turn: two spoons", 2,
              ("a classic puzzle; take answers before the reveal.", "what does your hand really sense? (How fast it "
               "loses heat.)", "feel is not temperature."),
              [T("A metal spoon and a wooden spoon have been in the same drawer all night."),
               T("The metal one feels colder. Is it at a lower temperature?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("both are in equilibrium with the drawer's air, so both have its temperature.", "which takes heat "
               "from your hand faster? (Metal.)", "same T, different heat flow."),
              [T("No: both are in equilibrium with the drawer, so they have the same temperature.", "c_eq"),
               T("Metal carries heat away from your hand faster, so it feels colder.", "c_heat")]),

        slide("z01", "close", "Summary", 2,
              ("next: how thermometers and temperature scales work.", "what flows: heat or temperature? (Heat.)",
               "heat flows until temperatures match."),
              [T("Temperature: what a thermometer reads; it tracks molecular motion."),
               T("Heat flows from hot to cold until the temperatures are equal."),
               T("Zeroth law: equal to C ⇒ equal to each other.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the section has no worked "
               "example, so the example and the exercise are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define temperature and describe it qualitatively.",
                   "Explain thermal equilibrium.",
                   "Explain the zeroth law of thermodynamics."],
                  slides,
                  [claim("c_temp", "Temperature is operationally defined as what a thermometer measures; it is "
                                   "proportional to the average translational kinetic energy of the molecules."),
                   claim("c_heat", "Heat transfer is the movement of energy from one place or material to another "
                                   "because of a temperature difference; it flows from hotter to colder."),
                   claim("c_eq", "Two objects in thermal equilibrium exchange no net energy and have the same "
                                 "temperature."),
                   claim("c_zeroth", "Zeroth law: if A is in thermal equilibrium with B, and B with C, then A is in "
                                     "thermal equilibrium with C.")],
                  [drawing("d_contact", "thermal_contact", "Heat flows from the hot block to the cold one until both "
                                                   "reach the same temperature.", after="same $T$"),
                   drawing("d_zeroth", "zeroth", "A and B are each in equilibrium with C, so they are in equilibrium "
                                                 "with each other.")])
