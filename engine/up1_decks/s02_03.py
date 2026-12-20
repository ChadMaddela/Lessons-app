"""2.03 Scalars and Vectors, part 2 (OpenStax 2.1). Our own words and drawings. Book values come from
assets/up1/data/ch02.json; every number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks import vec
from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide

ID = "2.03"
TITLE = "Scalars and Vectors (Part 2)"


def ladybug() -> dict:
    """The book's Example 2.3.1: five moves along a leaning stick, u-hat pointing toward the floor."""
    lb = data(2)["ladybug"]
    moves = lb["moves_cm"]
    total = sum(moves)
    end = lb["start_cm"] + total
    terms = " ".join(f"{'+' if m > 0 else '-'} {abs(m)}" for m in moves).lstrip("+ ")
    return {"start": lb["start_cm"], "list": ", ".join(f"{m:+d}" for m in moves), "terms": terms,
            "D": f"{total:d}", "end": f"{end:d}"}


def construct() -> dict:
    """The book's Example 2.3.2: A = 10.0 cm at 35 deg, B = 7.0 cm at -110 deg. The book reads R = A + B off a
    scale drawing (about 5.8 cm, about 0 deg); we also compute it, which a drawing can only approximate."""
    v = data(2)["abc"]
    a, b = vec.polar(*v["A"]), vec.polar(*v["B"])
    r = vec.add(a, b)
    return {"A": sf(v["A"][0], 3), "tA": v["A"][1], "B": sf(v["B"][0], 2), "tB": v["B"][1],
            "R": sf(vec.mag(r), 2), "tR": f"{vec.angle(r):.0f}", "plot": [["$\\vec{A}$", *a, "blue", 1.0],
                                                                         ["$\\vec{B}$", *b, "blue", -1.0]]}


def diver() -> dict:
    """Your turn, the book's Exercise 2.2: 20 m in, 6 m farther, 10 m back; positive = out of the tunnel."""
    legs = data(2)["diver_m"]
    dist = sum(abs(x) for x in legs)
    inside = sum(legs)
    return {"a": legs[0], "b": legs[1], "c": abs(legs[2]), "dist": dist, "in": inside, "D": -inside}


def spec() -> dict:
    lb, cs, dv = ladybug(), construct(), diver()
    slides = [
        slide("s01", "intro", TITLE, 2, ("walk 3 blocks east, then 4 blocks north: how far are you from the start?",
              "is it 7 blocks? (No: 5 in a straight line.)", "directions change how vectors add."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("drawing methods first; the number method comes in section 2.4.", "why draw before calculating? "
               "(To see the answer.)", "draw, then add."),
              [T("Add and subtract vectors in a plane by drawing them."),
               T("Use the tail-to-head and parallelogram rules.")]),

        slide("k01", "concepts", "Tail to head", 4,
              ("put the tail of the second arrow on the head of the first.",
               "where does the sum start and end? (First tail to last head.)", "chain the arrows."),
              [T("Place each vector's tail on the previous vector's head.", "c_tth"),
               T("The resultant runs from the first tail to the last head.", "c_tth"),
               T("Its length is not simply $A + B$ unless they point the same way.", "c_tth")],
              diagram="d_abr"),
        slide("k02", "concepts", "The parallelogram rule", 3,
              ("same answer, drawn from a common starting point.",
               "what is the other diagonal? ($\\vec{A} - \\vec{B}$.)", "two diagonals: sum and difference."),
              [T("Draw $\\vec{A}$ and $\\vec{B}$ from the same point; complete the parallelogram.", "c_para"),
               T("The diagonal from that point is the sum.", "c_para"),
               T("The other diagonal is $\\vec{A} - \\vec{B}$.", "c_para")], diagram="d_para"),
        slide("k03", "concepts", "Rules of vector addition", 3,
              ("the order you add in never changes the result.", "why does that help? (Add in any order.)",
               "order does not matter."),
              [EQ("\\vec{A} + \\vec{B} = \\vec{B} + \\vec{A}"),
               EQ("\\left(\\vec{A} + \\vec{B}\\right) + \\vec{C} = \\vec{A} + \\left(\\vec{B} + \\vec{C}\\right)"),
               T("Subtracting means adding the negative: $\\vec{A} - \\vec{B} = \\vec{A} + (-\\vec{B})$.", "c_rules")]),
        slide("k04", "concepts", "Drawing to scale", 2,
              ("with a ruler and protractor you can measure the resultant.",
               "what limits a drawing? (How carefully you draw and read it.)", "good for a rough answer."),
              [T("Choose a scale, e.g. 1 cm on paper = 1 km.", "c_scale"),
               T("Measure the resultant's length and angle.", "c_scale"),
               T("Drawings are quick but only roughly accurate.", "c_scale")]),

        slide("e1a", "example", "Example 1: a ladybug", 1,
              ("the book's Example 2.3.1.", "which moves are negative? (Toward the top.)",
               "add signed numbers."),
              [T(f"A ladybug starts at the {lb['start']} cm mark of a stick leaning on a wall; the 200 cm end is on the floor."),
               T("$\\hat{u}$ points down the stick, toward the floor."),
               T(f"Its moves, in cm along $\\hat{{u}}$: {lb['list']}. Find its displacement and final mark.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("one line, so the vectors add like signed numbers.", "what does the minus sign mean? "
               "(Net move up the stick.)", "add the signs."),
              [EQ(f"\\vec{{D}} = ({lb['terms']})\\;\\mathrm{{cm}}\\;\\hat{{u}} = {lb['D']}\\;\\mathrm{{cm}}\\;\\hat{{u}}",
                  answer=True),
               T(f"It ends at the {lb['start']} + ({lb['D']}) = {lb['end']} cm mark.")]),
        slide("e2a", "example", "Example 2: drawing a sum", 1,
              ("the book's Example 2.3.2, part (a).", "guess the direction of the sum before drawing.",
               "tail to head."),
              [T(f"$\\vec{{A}}$ = {cs['A']} cm at {cs['tA']}°; $\\vec{{B}}$ = {cs['B']} cm at {cs['tB']}°."),
               T("Angles are measured counterclockwise from the +x axis."),
               T("Find $\\vec{R} = \\vec{A} + \\vec{B}$ by drawing.")], diagram="d_abr"),
        slide("e2b", "example", "Example 2: solution", 2,
              ("the book reads about 5.8 cm, close to 0°, from its scale drawing. Computing gives the exact value; "
               "drawings are only approximate.", "how close was the drawing?", "draw for a rough answer."),
              [T("Chain $\\vec{B}$ onto the head of $\\vec{A}$; draw from the first tail to the last head."),
               EQ(f"R \\approx {cs['R']}\\;\\mathrm{{cm}}, \\quad \\theta_R \\approx {cs['tR']}^\\circ", answer=True),
               T("(Computed; a careful drawing gives about the same.)")], diagram="d_abr"),

        slide("y01", "example", "Your turn: a cave diver", 2,
              ("the book's Exercise 2.2.", "positive direction? (Out of the tunnel.)", "distance vs displacement."),
              [T(f"A diver swims {dv['a']} m into a tunnel, {dv['b']} m farther in, then {dv['c']} m back out."),
               T("Find the distance swum and the displacement (+ = out of the tunnel).")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("distance adds sizes; displacement adds signed values.", "which is bigger? (Distance.)",
               "distance ≥ |displacement|."),
              [T(f"Distance: {dv['a']} + {dv['b']} + {dv['c']} = {dv['dist']} m."),
               EQ(f"\\vec{{D}} = {dv['D']}\\;\\mathrm{{m}} \\;(\\text{{{dv['in']} m inside the tunnel}})", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 2.4: components, the number method.", "what does the parallelogram's other diagonal "
               "give? ($\\vec{A} - \\vec{B}$.)", "draw tail to head."),
              [T("Tail to head: resultant from the first tail to the last head."),
               T("Parallelogram: diagonals give the sum and the difference."),
               T("Order of adding does not matter."), T("Drawings give rough answers.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); Examples 1-2 are the book's "
               "Examples 2.3.1-2.3.2.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Construct sums and differences of vectors in a plane by drawing.",
                   "Use the tail-to-head and parallelogram rules."],
                  slides,
                  [claim("c_tth", "In the tail-to-head method the resultant goes from the tail of the first vector "
                                  "to the head of the last."),
                   claim("c_para", "In the parallelogram rule one diagonal is A + B and the other is A - B."),
                   claim("c_rules", "Vector addition is commutative and associative; subtraction adds the negative."),
                   claim("c_scale", "Graphical solutions use a ruler and protractor and are approximate.")],
                  [drawing("d_abr", "vector_plot", "A and B tail to head; R from the first tail to the last head.",
                           vecs=cs["plot"], mode="chain", resultant=["$\\vec{R}$", "red", -1.0], axes=["$x$", "$y$"]),
                   drawing("d_para", "parallelogram", "The parallelogram rule: the diagonals are A + B and A - B.")])
