"""7.7 Applications of Electrostatics (University Physics Vol. 2, 7.7). Our own words; the section has no worked
examples, so the ink-jet example and the dust exercise are ours, with values in assets/up2/data/ch07.json, and
every number on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, slide

ID = "07.07"
TITLE = "Applications of Electrostatics"


def ink() -> dict:
    """Our example: F = |q|E on a charged ink drop, a = F/m."""
    o = data(7)["own"]
    f = abs(o["ink_q"]) * o["ink_E"]
    return {"m": sci(o["ink_m"], 3), "q": sci(abs(o["ink_q"]), 3), "qs": sci(o["ink_q"], 3), "E": sci(o["ink_E"], 3), "F": sci(f, 3),
            "a": sci(f / o["ink_m"], 3)}


def dust() -> dict:
    """Our exercise: a dust grain carrying n extra electrons in a precipitator field; F = n e E."""
    c, o = data(7)["const"], data(7)["own"]
    q = o["dust_n"] * c["e"]
    return {"n": f"{o['dust_n']}", "e": sci(c["e"], 3), "q": sci(q, 3), "E": sci(o["dust_E"], 3),
            "F": sci(q * o["dust_E"], 3)}


def jet() -> dict:
    """An ink drop (negative) falling between deflecting plates: pulled toward the + plate."""
    return {"items": [[0, 0, "-", "drop", "right"]],
            "arrows": [[0, 0.3, 0, -1.2, "grey", "$\\vec{v}$", "right"], [-0.3, 0, -1.3, 0, "red", "$\\vec{F}$",
                                                                           "above"]],
            "dashed": [[-2, -1.6, -2, 1.6], [2, -1.6, 2, 1.6]],
            "texts": [[-2, 1.95, "+ plate", "red"], [2, 1.95, "− plate", "blue"]],
            "bounds": [-2.8, 2.8, -1.9, 2.3]}


def spec() -> dict:
    ik, du, jt = ink(), dust(), jet()
    slides = [
        slide("s01", "intro", TITLE, 2, ("photocopiers, printers and smokestack cleaners all push charges around "
              "with electric fields.", "what machine near you uses static electricity? (A printer or copier.)",
              "fields steer charged things."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("each machine is F = qE and Newton's second law.", "what does a field do to a charge? (Pushes it.)",
               "charge it, then push it."),
              [T("Describe how a few machines use electrostatics."),
               T("Find the force and acceleration on a charged particle in a field.")]),

        slide("k01", "concepts", "Van de Graaff generator", 3,
              ("a moving belt carries charge up into a metal dome, which collects it on its outside.", "why does "
               "the charge go to the outside of the dome? (Conductors keep charge on the outer surface.)",
               "belt carries charge up; dome stores it."),
              [T("A belt carries charge into a hollow metal dome.", "c_vdg"),
               T("The charge moves to the dome's outer surface, so more can be added.", "c_vdg"),
               T("Very high voltages; used in physics research and classrooms.", "c_vdg")]),
        slide("k02", "concepts", "Photocopiers and laser printers", 3,
              ("a drum holds charge only where the image is; toner sticks there.", "why does toner stick? (It is "
               "attracted to the charged parts.)", "charge the image, dust with toner, press on paper."),
              [T("A light-sensitive drum is charged; light removes charge where the page is white.", "c_copy"),
               T("Toner sticks to the charged parts and is pressed onto paper.", "c_copy"),
               T("A laser printer writes the image on the drum with a laser.", "c_copy")]),
        slide("k03", "concepts", "Ink-jet printers", 2,
              ("tiny ink drops are charged, then steered by plates.", "what decides where a drop lands? (Its "
               "charge and the field.)", "charge each drop, then steer it."),
              [T("Each ink drop gets a charge.", "c_ink"),
               T("Plates steer it with $F = qE$.", "c_ink")], diagram="d_jet"),
        slide("k04", "concepts", "Smokestack precipitators", 2,
              ("smoke particles are charged, then pulled onto collecting plates.", "why charge the smoke first? "
               "(A field only pushes charged things.)", "charge the dust, collect it."),
              [T("Particles in smoke are given a charge.", "c_prec"),
               T("Charged plates pull them out of the gas; most of the dust is removed.", "c_prec")]),

        slide("e1a", "example", "Example 1: steering an ink drop", 1,
              ("our own example.", "is the acceleration large? (Very.)", "F = qE, then a = F/m."),
              [T(f"An ink drop of mass ${ik['m']}$ kg carries ${ik['qs']}$ C."),
               T(f"Between the plates $E = {ik['E']}$ N/C. Find the force and the acceleration.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("the drop is tiny, so even a small force gives a large acceleration.", "which way is the force on "
               "a − drop? (Toward the + plate.)", "F = qE, a = F/m."),
              [EQ(f"F = |q|E = ({ik['q']})({ik['E']}) = {ik['F']}\\;\\mathrm{{N}}", answer=True),
               EQ(f"a = \\frac{{F}}{{m}} = \\frac{{{ik['F']}}}{{{ik['m']}}} = {ik['a']}\\;\\mathrm{{m/s^2}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: a dust grain", 2,
              ("our own exercise.", "charge of one electron? (e, the elementary charge.)", "n e, then times E."),
              [T(f"A dust grain in a precipitator carries {du['n']} extra electrons."),
               T(f"The field is $E = {du['E']}$ N/C. Find the force on the grain.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("count the charge first.", "toward which plate? (The + plate.)", "q = ne, F = qE."),
              [EQ(f"q = -ne = -({du['n']})({du['e']}) = -{du['q']}\\;\\mathrm{{C}}"),
               EQ(f"F = |q|E = ({du['q']})({du['E']}) = {du['F']}\\;\\mathrm{{N}}", answer=True),
               T("Toward the + plate (opposite to $\\vec{E}$).")]),

        slide("z01", "close", "Summary", 2,
              ("end of chapter 7.", "first step in every machine? (Give the particles a charge.)",
               "charge, then push with a field."),
              [T("Van de Graaff: charge piles up on the outside of a metal dome."),
               T("Copiers, printers, precipitators: charge particles, then move them with $F = qE$."),
               T("Acceleration: $a = qE/m$.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the example and the exercise are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Name several real-world applications of the study of electrostatics.",
                   "Relate Newton's second law to the electric force on charged particles."],
                  slides,
                  [claim("c_vdg", "A Van de Graaff generator carries charge on a belt into a hollow conducting "
                                  "sphere, where it moves to the outer surface, giving very high voltages."),
                   claim("c_copy", "Xerography and laser printing charge a photoconducting drum, remove charge with "
                                   "light, and transfer attracted toner to paper."),
                   claim("c_ink", "Ink-jet printers charge ink drops and deflect them with charged plates."),
                   claim("c_prec", "Electrostatic precipitators charge smoke particles and collect them on charged "
                                   "plates, removing most of them.")],
                  [drawing("d_jet", "e_charges", "A charged ink drop falling between two plates is pulled toward the "
                           "+ plate.", **jt)])
