"""11.2 Magnetism and Its Historical Discoveries (University Physics Vol. 2, 11.2). Our own words; the section has
no numbers or worked examples, so the deck is concepts with a short reasoning exercise of our own."""

from __future__ import annotations

from engine.up2_decks.common import T, claim, drawing, lesson, slide

ID = "11.02"
TITLE = "Magnetism and Its Historical Discoveries"


def spec() -> dict:
    slides = [
        slide("s01", "intro", TITLE, 2, ("magnets have been known for thousands of years; today they run motors, "
              "scanners and computers.", "where have you seen a magnet today? (Fridge, speaker, phone.)",
              "magnets push and pull."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("first the basic behaviour of magnets, then where we use them.", "do magnets attract every metal? "
               "(No: mainly iron, nickel, cobalt.)", "poles and uses."),
              [T("Explain attraction and repulsion between magnets."),
               T("Describe early and modern uses of magnetism.")]),

        slide("k01", "concepts", "Poles", 3,
              ("every magnet has a north and a south pole; like poles repel, unlike attract.", "two north poles "
               "face each other: push or pull? (Push.)", "like repel, unlike attract."),
              [T("Every magnet has a north (N) pole and a south (S) pole.", "poles"),
               T("Like poles repel; unlike poles attract.", "poles"),
               T("The field lines leave N and enter S.", "poles")], diagram="d_bar"),
        slide("k02", "concepts", "No single poles", 2,
              ("cut a magnet and each piece is a whole magnet with both poles.", "can you get a north pole alone? "
               "(No one has.)", "always in pairs."),
              [T("Cutting a magnet gives two smaller magnets, each with N and S.", "monopole"),
               T("An isolated pole (a monopole) has never been found.", "monopole")]),
        slide("k03", "concepts", "Earth is a magnet", 3,
              ("a compass is a small magnet that lines up with Earth's field.", "the N end of a compass points "
               "north: what pole is up there? (A magnetic south pole.)", "unlike poles attract."),
              [T("A compass needle's N pole points to geographic north.", "earth"),
               T("So near the geographic North Pole there is a magnetic south pole.", "earth")]),
        slide("k04", "concepts", "Uses", 2,
              ("magnetism moved from navigation to modern technology.", "which use did people have first? (The "
               "compass.)", "compass to computer."),
              [T("Early: the compass for navigation.", "uses"),
               T("Now: motors, generators, MRI scanners, speakers.", "uses"),
               T("Hard drives read data with giant magnetoresistance: a small field change gives a large change "
                 "in resistance.", "uses")]),

        slide("y01", "example", "Your turn: think it through", 2,
              ("our own reasoning exercise; no numbers.", "what does each piece look like? (A full magnet.)",
               "use the pole rules."),
              [T("(a) A bar magnet is cut in half. Describe the two pieces."),
               T("(b) The two cut faces are brought together again. Do they attract or repel?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the cut faces carry opposite poles.", "what if you turned one piece round? (Like poles meet: "
               "repel.)", "N meets S."),
              [T("(a) Each piece is a whole magnet with its own N and S poles.", "monopole"),
               T("(b) The cut faces are opposite poles, so they attract.", "poles")]),

        slide("z01", "close", "Summary", 2,
              ("next: the magnetic field and the force on a moving charge.", "like poles? (Repel.)",
               "poles come in pairs."),
              [T("Like poles repel; unlike poles attract."),
               T("Poles always come in N-S pairs."),
               T("Earth's geographic north holds a magnetic south pole.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the exercise is ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain attraction and repulsion by magnets.",
                   "Describe the historical and contemporary applications of magnetism."],
                  slides,
                  [claim("poles", "Every magnet has a north and a south pole; like poles repel and unlike poles "
                                  "attract; outside a magnet the field lines run from N to S."),
                   claim("monopole", "Cutting a magnet gives smaller magnets each with both poles; isolated magnetic "
                                     "poles have not been found."),
                   claim("earth", "A compass needle's north pole points to geographic north, so Earth's magnetic pole "
                                  "near the geographic North Pole is physically a south pole."),
                   claim("uses", "Magnetism is used in compasses, motors, generators, MRI and speakers; hard drives use "
                                 "giant magnetoresistance, a large resistance change from a small field change.")],
                  [drawing("d_bar", "m_field", "A bar magnet and its field lines, leaving N and entering S.",
                           mode="bar")])
