"""5.7 Electric Field Lines (University Physics Vol. 2, 5.7). Our own words; the section has no worked examples,
so the line-counting example and exercise are ours, with values in assets/up2/data/ch05.json, and every number on a
slide is computed below. The field-line pictures are traced numerically from the charges."""

from __future__ import annotations

from engine.up2_decks.common import T, claim, data, drawing, lesson, slide
from engine.up2_decks.common import gnum as g

ID = "05.07"
TITLE = "Electric Field Lines"


def counting() -> dict:
    """Our example: n lines per unit charge; +3q and -q."""
    o = data(5)["own"]
    n, big = int(o["lines_per_q"]), int(o["lines_big"])
    return {"n": g(n), "big": g(big), "out": g(big * n), "end": g(n), "far": g(big * n - n)}


def turn() -> dict:
    """Our exercise: n lines per unit charge; +2q and -q (the extra lines go to infinity)."""
    o = data(5)["own"]
    n, two = int(o["lines_per_q"]), int(o["lines_two"])
    return {"n": g(n), "two": g(two), "out": g(two * n), "end": g(n), "far": g(two * n - n)}


def spec() -> dict:
    ct, ty = counting(), turn()
    n = int(data(5)["own"]["lines_per_q"])
    big, two = int(data(5)["own"]["lines_big"]), int(data(5)["own"]["lines_two"])
    slides = [
        slide("s01", "intro", TITLE, 2, ("arrows everywhere get messy; lines are a cleaner picture of a field.",
              "how would you draw wind on a map? (Lines with arrows.)", "lines show direction and strength."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("field lines are a drawing tool, not real objects.", "is there a field between the lines? (Yes.)",
               "a map of the field."),
              [T("Explain why we draw field lines."),
               T("State the rules for drawing them."),
               T("Sketch the field lines of a group of charges.")]),

        slide("k01", "concepts", "From arrows to lines", 3,
              ("at each point the line runs along the field.", "where are the lines closest? (Near the charge.)",
               "close lines = strong field."),
              [T("A field line runs along $\\vec{E}$ at every point; arrows show its direction.", "c_lines"),
               T("Where lines crowd together, the field is strong.", "c_lines"),
               T("The field exists between the lines too.", "c_lines")], diagram="d_one"),
        slide("k02", "concepts", "Rules for drawing field lines", 3,
              ("each rule follows from what the field does.", "why can't two lines cross? (E has one direction at "
               "a point.)", "start on +, end on −, never cross."),
              [T("Lines start on + charges and end on − charges (or at infinity).", "c_rules"),
               T("The number of lines is proportional to the size of the charge.", "c_rules"),
               T("Lines never cross.", "c_rules")]),
        slide("k03", "concepts", "A + and − pair (dipole)", 2,
              ("every line from the + charge ends on the − charge.", "which way do the arrows point? (From + to "
               "−.)", "lines curve from + to −."),
              [T("Equal and opposite charges: every line leaving + ends on −.", "c_rules"),
               T("The outer lines loop back from far outside the picture.", "c_rules"),
               T("The field is strongest between and near the charges.", "c_lines")], diagram="d_dipole"),
        slide("k04", "concepts", "Two equal + charges", 2,
              ("the lines push away from each other; none join the two charges.", "what is E at the midpoint? "
               "(Zero.)", "a gap in the middle."),
              [T("Two equal + charges: all lines go out to infinity.", "c_rules"),
               T("Midway between them the fields cancel: $E = 0$.", "c_lines")], diagram="d_pp"),
        slide("k05", "concepts", "Unequal charges", 2,
              ("the bigger charge has more lines.", "where do the extra lines go? (To infinity.)",
               "lines in proportion to charge."),
              [T(f"$+{big}q$ has {big} times as many lines as the $-q$ charge.", "c_rules"),
               T("Lines that cannot end on $-q$ go to infinity.", "c_rules")], diagram="d_big"),

        slide("e1a", "example", "Example 1: counting lines", 1,
              ("our own example, using the picture on the last slide.", "which charge has more lines? "
               f"(The +{big}q.)", "lines ∝ charge."),
              [T(f"A drawing uses {ct['n']} lines for a charge $q$."),
               T(f"How many lines leave $+{ct['big']}q$? How many end on $-q$? How many go to infinity?")]),
        slide("e1b", "example", "Example 1: solution", 2,
              ("multiply by the size of the charge; the rest leave.", f"what if the charges were +{big}q and "
               f"−{big}q? (All lines would end on the − charge.)", "leave − end = go far."),
              [T(f"Leave $+{ct['big']}q$: {ct['big']} × {ct['n']} = {ct['out']} lines."),
               T(f"End on $-q$: {ct['end']} lines."),
               T(f"Go to infinity: {ct['out']} − {ct['end']} = {ct['far']} lines.")], diagram="d_big"),

        slide("y01", "example", f"Your turn: +{two}q and −q", 2,
              ("our own exercise.", f"which charge has more lines? (The +{two}q.)", "lines ∝ charge."),
              [T(f"Same drawing scale: {ty['n']} lines for a charge $q$."),
               T(f"Charges $+{ty['two']}q$ and $-q$. How many lines leave $+{ty['two']}q$?"),
               T("How many end on $-q$, and how many go to infinity?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("the − charge can take only its share of lines; the rest leave.", f"what if the charges were "
               f"+{two}q and −{two}q? (None would go to infinity.)", "extra lines go far away."),
              [T(f"Leave $+{ty['two']}q$: {ty['two']} × {ty['n']} = {ty['out']} lines."),
               T(f"End on $-q$: {ty['end']} lines."),
               T(f"Go to infinity: {ty['out']} − {ty['end']} = {ty['far']} lines.")],
              diagram="d_turn"),

        slide("z01", "close", "Summary", 2,
              ("next: dipoles.", "can field lines cross? (No.)", "start +, end −, crowd = strong."),
              [T("Field lines run along $\\vec{E}$; crowded lines mean a strong field."),
               T("They start on + and end on − (or at infinity), and never cross."),
               T("The number of lines is proportional to the charge.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the example and the exercise are ours; the "
               "pictures are traced from the charges in code.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the purpose of an electric field diagram.",
                   "Describe the relationship between a vector diagram and a field line diagram.",
                   "Explain the rules for creating a field diagram and why these rules make physical sense.",
                   "Sketch the field of an arbitrary source charge."],
                  slides,
                  [claim("c_lines", "A field line is tangent to the field at each point; the density of lines is "
                                    "proportional to the field's magnitude; the field exists at every point, not "
                                    "only on the lines."),
                   claim("c_rules", "Field lines start on positive charges and end on negative charges or at "
                                    "infinity; the number of lines is proportional to the charge; lines never "
                                    "cross.")],
                  [drawing("d_one", "e_field_lines", "Field lines of a single + charge.", qs=[[0, 0, 1]], n=n,
                           names=[[0.55, -0.5, "$+q$"]]),
                   drawing("d_dipole", "e_field_lines", "A + and − pair: every line from + ends on −.",
                           qs=[[-1.2, 0, 1], [1.2, 0, -1]], n=n, names=[[-1.2, -0.55, "$+q$"], [1.2, -0.55, "$-q$"]]),
                   drawing("d_pp", "e_field_lines", "Two equal + charges: no line joins them.",
                           qs=[[-1.2, 0, 1], [1.2, 0, 1]], n=n, names=[[-1.2, -0.55, "$+q$"], [1.2, -0.55, "$+q$"]]),
                   drawing("d_big", "e_field_lines", f"+{big}q and −q: the extra lines go to infinity.",
                           qs=[[-1.2, 0, big], [1.2, 0, -1]], n=n, bounds=[-3.5, 3.5, -3, 3],
                           names=[[-1.2, -0.6, f"$+{big}q$"], [1.2, -0.6, "$-q$"]]),
                   drawing("d_turn", "e_field_lines", f"+{two}q and −q: the extra lines go to infinity.",
                           qs=[[-1.2, 0, two], [1.2, 0, -1]], n=n, bounds=[-3.5, 3.5, -3, 3],
                           names=[[-1.2, -0.6, f"$+{two}q$"], [1.2, -0.6, "$-q$"]])])
