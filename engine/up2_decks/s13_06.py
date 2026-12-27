"""13.6 Eddy Currents (University Physics Vol. 2, 13.6). Our own words; the section is descriptive, so the deck has
no numbers; the reasoning exercise is ours."""

from __future__ import annotations

from engine.up2_decks.common import T, claim, lesson, slide

ID = "13.06"
TITLE = "Eddy Currents"


def spec() -> dict:
    slides = [
        slide("s01", "intro", TITLE, 2, ("currents swirl inside solid metal when the flux through it changes.",
              "why does a magnet slow down near a copper plate? (Swirling currents push back.)",
              "swirls of current in metal."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("where they come from, where they help, where they hurt.", "are eddy currents good or bad? "
               "(Both.)", "cause, uses, problems."),
              [T("Explain how eddy currents form in a metal."),
               T("Describe where eddy currents are useful and where they waste energy.")]),

        slide("k01", "concepts", "What they are", 3,
              ("a solid metal is like many small loops; changing flux drives a current in each.", "which way do they "
               "push? (Against the motion, by Lenz's law.)", "many small loops."),
              [T("When the flux through a piece of metal changes, the induced E drives loops of current inside it.",
                 "eddy"),
               T("By Lenz's law they oppose the change: a metal moving into, out of or through a non-uniform field "
                 "is slowed (magnetic damping).", "eddy")]),
        slide("k02", "concepts", "Where they help", 2,
              ("damping without touching.", "name one place you meet them. (Induction cooktops, train brakes.)",
               "brakes, detectors, cooking."),
              [T("Brakes on trains and roller coasters, and damping in balances.", "uses"),
               T("Metal detectors, coin and recycling sorters, induction cooktops.", "uses")]),
        slide("k03", "concepts", "Where they hurt", 2,
              ("in motors and transformers they turn energy into heat.", "how do engineers stop them? (Thin, "
               "insulated layers.)", "cut the loops."),
              [T("In motor and transformer cores they heat the iron and waste energy.", "loss"),
               T("Fix: build the core from thin insulated sheets (laminations) or slotted plates, which break up the "
                 "loops.", "loss")]),

        slide("y01", "example", "Your turn: two swinging plates", 2,
              ("our own reasoning exercise.", "which plate has room for large current loops? (The solid one.)",
               "think about the loops."),
              [T("A solid copper plate and a copper plate with deep slots swing on pendulums through the gap of a "
                 "strong magnet."),
               T("Which one stops quickly, and why?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the slots cut the paths, so the currents are small.", "what would plastic do? (Swing freely: no "
               "currents.)", "no loops, no braking."),
              [T("The solid plate stops quickly: large eddy currents oppose its motion.", "eddy"),
               T("The slotted plate swings on: the slots break the current loops, so the braking is weak.", "loss")]),

        slide("z01", "close", "Summary", 2,
              ("next: generators and back emf.", "what do eddy currents oppose? (The change in flux.)",
               "useful brakes, wasted heat."),
              [T("Changing flux in metal drives eddy currents that oppose the change."),
               T("Useful for braking, detecting and heating; laminations cut losses in cores.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the exercise is ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how eddy currents are created in metals.",
                   "Describe situations where eddy currents are beneficial and where they are not helpful."],
                  slides,
                  [claim("eddy", "A changing flux through a metal induces loops of current (eddy currents) that, by "
                                 "Lenz's law, oppose the change, damping the motion."),
                   claim("uses", "Eddy currents are used in magnetic brakes, damping, metal detectors, sorting and "
                                 "induction cooking."),
                   claim("loss", "In motor and transformer cores eddy currents waste energy as heat; laminated or "
                                 "slotted cores break up the current loops.")],
                  [])
