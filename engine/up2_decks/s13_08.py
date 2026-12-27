"""13.8 Applications of Electromagnetic Induction (University Physics Vol. 2, 13.8). Our own words; the section is
descriptive, so the deck has no numbers; the reasoning exercise is ours."""

from __future__ import annotations

from engine.up2_decks.common import T, claim, lesson, slide

ID = "13.08"
TITLE = "Applications of Electromagnetic Induction"


def spec() -> dict:
    slides = [
        slide("s01", "intro", "Applications of\nElectromagnetic Induction", 2, ("induction is inside phones, cars, "
              "hospitals and guitars.", "where have you used induction today? (Charging, cards, speakers.)",
              "induction is everywhere."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("four short case studies.", "can a changing field read stored data? (Yes.)", "real devices."),
              [T("Explain how hard drives and graphics tablets use induction."),
               T("Explain how hybrid cars and magnetic brain stimulation use induction.")]),

        slide("k01", "concepts", "Reading data", 3,
              ("tiny magnetized regions pass under a coil and change its flux.", "why must the disk spin? (No change, "
               "no emf.)", "moving magnets, small emfs."),
              [T("Older hard drives: magnetized spots on a spinning disk pass a small coil; each change of flux gives "
                 "an emf pulse that is read as data. (Newer drives read with magnetoresistance; they still write "
                 "with a coil.)", "data"),
               T("Graphics tablet: coils in the pad and the pen sense each other by induction, giving the pen's "
                 "position.", "data")]),
        slide("k02", "concepts", "Cars and medicine", 3,
              ("the same machine can be a motor or a generator.", "where does braking energy go in a hybrid? (Back "
               "into the battery.)", "brake by generating."),
              [T("Hybrid and electric cars: when braking, the motor runs as a generator and recharges the battery "
                 "(regenerative braking).", "car"),
               T("Transcranial magnetic stimulation: a rapidly changing field from a coil induces currents in the "
                 "brain to treat some conditions.", "tms")]),

        slide("y01", "example", "Your turn: a guitar pickup", 2,
              ("our own reasoning exercise.", "what changes the flux? (The moving steel string.)",
               "moving string, changing flux."),
              [T("An electric guitar pickup is a coil around a small magnet, under a steel string."),
               T("Why does it give a voltage only while the string vibrates?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the vibrating string changes the field through the coil.", "would a nylon string work? (No: it is "
               "not magnetic.)", "no change, no emf."),
              [T("The magnetized steel string moves, so the flux through the coil changes and induces an emf.",
                 "data"),
               T("A still string gives a steady flux and therefore no emf (Faraday's law).", "data")]),

        slide("z01", "close", "Summary", 2,
              ("end of chapter 13.", "what do all these devices need? (A changing flux.)", "change makes emf."),
              [T("Data reading, tablets, regenerative braking and brain stimulation all use induction."),
               T("Each one relies on a changing flux.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the exercise is ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain how computer hard drives and graphic tablets operate using magnetic induction.",
                   "Explain how hybrid/electric vehicles and transcranial magnetic stimulation use magnetic induction "
                   "to their advantage."],
                  slides,
                  [claim("data", "Hard drives and pickups read changing flux from moving magnetized material as "
                                 "induced emf; graphics tablets locate the pen by induction between coils."),
                   claim("car", "In regenerative braking the motor of a hybrid or electric car acts as a generator and "
                                "recharges the battery."),
                   claim("tms", "Transcranial magnetic stimulation uses a rapidly changing magnetic field to induce "
                                "currents in the brain.")],
                  [])
