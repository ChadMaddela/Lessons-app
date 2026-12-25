"""5.3 Conductors, Insulators, and Charging by Induction (University Physics Vol. 2, 5.3). Our own words; the
section has no worked examples, so the copper example is ours, with values in assets/up2/data/ch05.json, and every
number on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "05.03"
TITLE = "Conductors, Insulators, and Charging by Induction"


def copper() -> dict:
    """Our example: one free electron per copper atom; N = (m/M) N_A, total charge N e."""
    o, e = data(5)["own"], data(5)["const"]["e"]
    n = o["cu_m_g"] / o["cu_M"] * o["NA"]
    return {"m": sf(o["cu_m_g"], 3), "M": sf(o["cu_M"], 3), "NA": sci(o["NA"], 3), "N": sci(n, 3),
            "e": sci(e, 4), "Q": sci(n * e, 3), "Nfull": sci(n, 4)}


def spec() -> dict:
    cu = copper()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a charged comb picks up bits of paper that have no charge.", "how can it "
              "pull on something neutral? (The paper's charges shift.)", "charge can move inside some materials."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("metal wires carry charge; the rubber around them does not.", "why is a plug's cord covered in "
               "plastic? (To keep the current in the wire, away from your hand.)", "conductors let charge move; insulators do not."),
              [T("Explain what conductors and insulators are."),
               T("Compare conductors and insulators."),
               T("Describe charging by induction.")]),

        slide("k01", "concepts", "Conductors and insulators", 3,
              ("in a metal each atom gives up one or two outer electrons that wander through the whole piece.",
               "is your body a conductor? (Yes, a fair one.)", "free electrons = conductor."),
              [T("Conductor: outer electrons move freely (metals such as copper).", "c_cond"),
               T("Insulator: electrons stay bound to their atoms (rubber, glass, plastic).", "c_cond"),
               T("Charge put on an insulator stays where it is put.", "c_cond")]),
        slide("k02", "concepts", "Polarization", 3,
              ("the sphere stays neutral overall; its charges only move apart.", "why is the sphere pulled toward "
               "the rod? (The unlike charge is nearer.)", "near side unlike, far side like."),
              [T("A charged rod pulls unlike charge to the near side of a neutral metal sphere.", "c_polar"),
               T("Like charge is pushed to the far side; the total stays zero.", "c_polar"),
               T("The near charge is closer, so the pull wins.", "c_polar")], diagram="d_polar"),
        slide("k03", "concepts", "Insulators polarize too", 2,
              ("charges in an insulator cannot travel, but each molecule stretches a little.", "will a charged "
               "rod attract a neutral piece of paper? (Yes.)", "any charged object attracts a neutral one."),
              [T("In an insulator each molecule stretches a little: its + and − shift apart.", "c_polar"),
               T("Some molecules, like water, are already lopsided (polar).", "c_polar"),
               T("So a charged object attracts any neutral object.", "c_polar")]),
        slide("k04", "concepts", "Induction: two spheres", 2,
              ("the rod never touches the spheres.", "which sphere gets the electrons? (The near one.)",
               "electrons move toward a + rod."),
              [T("Two metal spheres touch; a + rod is brought near.", "c_induct"),
               T("Electrons move to the near sphere; the far sphere is left +.", "c_induct")], diagram="d_pair"),
        slide("k05", "concepts", "Induction: pull them apart", 2,
              ("separate the spheres first, then take the rod away.", "what if the rod is removed first? (The "
               "charges flow back.)", "equal and opposite charges."),
              [T("Separate the spheres, then remove the rod.", "c_induct"),
               T("Near sphere: −. Far sphere: +. Equal amounts.", "c_induct"),
               T("The rod keeps its own charge.", "c_induct")], diagram="d_apart"),
        slide("k06", "concepts", "Induction by grounding", 2,
              ("the ground is a huge supply of electrons.", "which way do electrons flow? (Up, toward the + rod.)",
               "ground gives or takes electrons."),
              [T("Connect the sphere to the ground while the rod is near.", "c_ground"),
               T("Electrons flow up from the ground, pulled by the + rod.", "c_ground")], diagram="d_ground"),
        slide("k07", "concepts", "Break the ground", 2,
              ("order matters: break the ground, then move the rod.", "what charge is left? (Negative.)",
               "opposite to the rod."),
              [T("Break the ground wire, then remove the rod.", "c_ground"),
               T("The extra electrons spread out: the sphere is left −.", "c_ground"),
               T("Induction gives a charge opposite to the rod's.", "c_ground")], diagram="d_after"),

        slide("e1a", "example", "Example 1: free electrons in copper", 2,
              ("our own example: one free electron per copper atom.", "how many atoms in a mole? (Avogadro's "
               "number.)", "moles times N_A."),
              [T(f"A {cu['m']} g piece of copper has one free electron per atom."),
               T(f"Molar mass {cu['M']} g/mol; $N_A = {cu['NA']}$ /mol."),
               T("How many free electrons? What is their total charge?")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("a huge charge, but the protons cancel it exactly.", "why don't we feel it? (The copper is "
               "neutral.)", "lots of free charge, zero net charge."),
              [EQ(f"N = \\frac{{m}}{{M}}N_A = \\frac{{{cu['m']}}}{{{cu['M']}}}({cu['NA']}) = {cu['N']}"),
               EQ(f"Q = Ne = ({cu['Nfull']})({cu['e']})"),
               EQ(f"Q = {cu['Q']}\\;\\mathrm{{C}}", answer=True)]),

        slide("y01", "example", "Your turn: a negative rod", 2,
              ("our own exercise: the same grounding steps with a negative rod.", "which way do electrons flow "
               "now? (Down, to the ground.)", "the rod pushes electrons away."),
              [T("A − rod is held near a grounded metal sphere."),
               T("The ground is broken, then the rod is removed."),
               T("What charge is left on the sphere?")], diagram="d_neg_setup"),
        slide("y02", "example", "Your turn: answer", 2,
              ("opposite to the rod again.", "what if the ground is never broken? (No charge left.)",
               "electrons leave: positive."),
              [T("The − rod pushes electrons down into the ground."),
               T("Breaking the ground traps the shortage."),
               T("The sphere is left positive (+).")], diagram="d_neg"),

        slide("z01", "close", "Summary", 2,
              ("next: how big the force between charges is.", "conductor or insulator: copper? (Conductor.)",
               "induction charges without touching."),
              [T("Conductors have free electrons; insulators do not."),
               T("A charged object polarizes a neutral one and attracts it."),
               T("Induction leaves a charge opposite to the rod's.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the example and the exercise are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain what a conductor is.",
                   "Explain what an insulator is.",
                   "List the differences and similarities between conductors and insulators.",
                   "Describe the process of charging by induction."],
                  slides,
                  [claim("c_cond", "Conductors have loosely bound outer electrons that move freely; insulators have "
                                   "no free electrons, so charge stays in place."),
                   claim("c_polar", "A charged object shifts charge in a neutral object (polarization); the nearer "
                                    "unlike charge makes the net force attractive."),
                   claim("c_induct", "Charging by induction: two touching spheres near a charged rod are separated, "
                                     "leaving equal and opposite charges; the rod keeps its charge."),
                   claim("c_ground", "Charging by grounding: the sphere is grounded while the rod is near, the ground "
                                     "is broken, then the rod is removed, leaving a charge opposite to the rod's.")],
                  [drawing("d_polar", "e_induction", "A + rod polarizes a neutral metal sphere.", stage="polarize"),
                   drawing("d_pair", "e_induction", "Electrons move to the near sphere.", stage="pair"),
                   drawing("d_apart", "e_induction", "The separated spheres keep equal and opposite charges.",
                           stage="apart"),
                   drawing("d_ground", "e_induction", "Grounded sphere: electrons flow up from the ground.",
                           stage="ground"),
                   drawing("d_after", "e_induction", "Ground broken, rod removed: the sphere is left negative.",
                           stage="after"),
                   drawing("d_neg_setup", "e_induction", "A − rod near a grounded sphere.", stage="grounded",
                           rod="-"),
                   drawing("d_neg", "e_induction", "A − rod near a grounded sphere.", stage="ground", rod="-",
                           flow="electrons", flow2="to ground")])
