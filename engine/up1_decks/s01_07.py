"""1.07 Significant Figures (OpenStax 1.6). Our own words and drawing. Book values come from
assets/up1/data/ch01.json; every number on a slide, including each count of significant figures, is computed below."""

from __future__ import annotations

import math
from decimal import Decimal

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "1.07"
TITLE = "Significant Figures"


def count_sf(text: str) -> int:
    """Significant figures in a written number: leading zeros never count; trailing zeros count after a point."""
    digits = text.replace(".", "").lstrip("0")
    if "." not in text:
        digits = digits.rstrip("0") or "0"  # 1300: ambiguous, the zeros may be placeholders
    return len(digits)


def decimals(text: str) -> int:
    return len(text.split(".")[1]) if "." in text else 0


def apples() -> dict:
    """The book's Example 1.7.1: four weekly bag weights; the mean, the spread (half the range) and the percent."""
    w = data(1)["apples_lb"]
    mean = sum(w) / len(w)
    half = (max(w) - min(w)) / 2
    pct = half / round(mean, 1) * 100
    assert abs(max(w) - mean - half) < 0.05
    return {"w": ", ".join(f"{x:.1f}" for x in w), "mean": f"{mean:.1f}", "d": f"{half:.1f}", "pct": f"{pct:.1f}",
            "pct1": f"{pct:.0f}"}


def groceries() -> dict:
    """The book's in-text case: 7.56 kg - 6.052 kg + 13.7 kg; keep the fewest decimal places (one)."""
    g = data(1)["groceries_kg"]
    total = Decimal(g["bought"]) - Decimal(g["dropped"]) + Decimal(g["added"])
    places = min(decimals(g[k]) for k in g)
    return {"b": g["bought"], "d": g["dropped"], "a": g["added"], "raw": f"{total}", "places": places,
            "out": f"{total:.{places}f}"}


def circle() -> dict:
    """The book's case: A = pi r^2 with r = 1.2 m keeps two significant figures."""
    r = data(1)["circle_r_m"]
    a = math.pi * float(r) ** 2
    n = count_sf(r)
    return {"r": r, "raw": f"{a:.4f}", "n": n, "A": sf(a, n)}


def percents() -> dict:
    """The book's case: 4.00 m (2%) times 3.00 m (1%) gives 12.0 m^2 with 3%."""
    p = data(1)["area_percent"]
    area = p["a_m"] * p["b_m"]
    pct = p["a_pct"] + p["b_pct"]
    return {"a": f"{p['a_m']:.2f}", "ap": p["a_pct"], "b": f"{p['b_m']:.2f}", "bp": p["b_pct"], "A": f"{area:.1f}",
            "p": pct, "dA": f"{area * pct / 100:.1f}"}


def board() -> dict:
    """Your turn (own): a board 12.5 cm +/- 0.1 cm by 4.0 cm +/- 0.1 cm. Area, percent uncertainty, uncertainty."""
    a, da, b, db = "12.5", 0.1, "4.0", 0.1
    pa, pb = da / float(a) * 100, db / float(b) * 100
    area = float(a) * float(b)
    n = min(count_sf(a), count_sf(b))
    pct = pa + pb
    return {"a": a, "b": b, "d": f"{da:.1f}", "pa": f"{pa:.1f}", "pb": f"{pb:.1f}", "p": f"{pct:.1f}",
            "A": sci(area, n) if sf(area, n).endswith("0") and "." not in sf(area, n) else sf(area, n), "n": n, "dA": sf(area * pct / 100, 1)}


def spec() -> dict:
    ap, gr, ci, pc, bd = apples(), groceries(), circle(), percents(), board()
    zs = [(t, count_sf(t)) for t in ("0.053", "10.053")]
    slides = [
        slide("s01", "intro", TITLE, 2, ("a calculator shows 4.523893...; how many of those digits are real?",
              "would you trust 8 digits from a ruler? (No.)", "write only digits you can trust."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("every measurement has some doubt; we learn to show how much.", "is any measurement exact? (No.)",
               "show how sure you are."),
              [T("Round a result to the right number of significant figures."),
               T("Tell apart accuracy, precision, uncertainty and discrepancy."),
               T("Find the percent uncertainty of a measurement and of a result.")]),

        slide("k01", "concepts", "Accuracy and precision", 4,
              ("accuracy: close to the true value. Precision: repeated results agree with each other.",
               "can you be precise but wrong? (Yes: right side picture.)", "accurate = on target; precise = tight."),
              [T("Accuracy: how close a measurement is to the accepted value.", "c_acc"),
               T("Precision: how closely repeated measurements agree.", "c_acc"),
               T("You can have one without the other.", "c_acc")], diagram="d_targets"),
        slide("k02", "concepts", "Uncertainty and discrepancy", 3,
              ("uncertainty describes precision; discrepancy describes accuracy.",
               "what makes a measurement uncertain? (The tool, the person, the object.)", "± shows the doubt."),
              [T("Write a measurement as $A \\pm \\delta A$; $\\delta A$ is the uncertainty.", "c_unc"),
               T("Discrepancy: measured value minus accepted value.", "c_unc"),
               T("Causes: limits of the tool, skill of the user, irregular objects.", "c_unc")]),
        slide("k03", "concepts", "Percent uncertainty", 3,
              ("percent uncertainty compares the doubt with the size of the value.",
               "is ±1 cm big? (On 2 cm, yes; on 100 m, no.)", "doubt ÷ value × 100."),
              [EQ("\\text{percent uncertainty} = \\frac{\\delta A}{A} \\times 100\\%"),
               T("When you multiply or divide, add the percent uncertainties.", "c_pct"),
               T(f"{pc['a']} m (±{pc['ap']}%) × {pc['b']} m (±{pc['bp']}%) = {pc['A']} m² (±{pc['p']}%), "
                 f"that is ±{pc['dA']} m².", "c_pct")]),
        slide("k04", "concepts", "Counting significant figures", 4,
              ("the last digit written is the first one you are unsure of.",
               "is 1300 two or four figures? (Unclear: write it in powers of ten.)", "zeros at the front never count."),
              [T(f"All non-zero digits count; zeros between them count: {zs[1][0]} has {zs[1][1]}.", "c_count"),
               T(f"Leading zeros do not: {zs[0][0]} has {zs[0][1]}.", "c_count"),
               T("Trailing zeros are unclear (1300): use $1.3 \\times 10^{3}$ or $1.300 \\times 10^{3}$.", "c_count")]),
        slide("k05", "concepts", "Rules for calculations", 4,
              (f"multiplying: area of a circle with r = {ci['r']} m gives {ci['raw']} m² on a calculator, but only "
               f"{ci['n']} figures count.", "which rule is for adding? (Fewest decimal places.)",
               "× ÷ figures; + − decimal places."),
              [T("Multiply or divide: keep the fewest significant figures.", "c_rules"),
               T(f"$A = \\pi r^2$ with $r = {ci['r']}$ m gives $A = {ci['A']}$ m².", "c_rules"),
               T("Add or subtract: keep the fewest decimal places.", "c_rules"),
               T("Exact numbers (the 2 in $2\\pi r$) do not limit the answer.", "c_rules")]),

        slide("e1a", "example", "Example 1: a bag of apples", 1,
              ("the book's Example 1.7.1.", "what do we need first? (Average and spread.)",
               "doubt ÷ value × 100."),
              [T(f"A \"5 lb\" bag of apples weighs {ap['w']} lb in four different weeks (the book's example uses pounds)."),
               T(f"The weight is ${ap['mean']} \\pm {ap['d']}$ lb. Find the percent uncertainty.")]),
        slide("e1b", "example", "Example 1: solution", 2,
              (f"the spread is half the range of the four weights: ±{ap['d']} lb.",
               "does the unit survive? (No: percent is unitless.)", "small spread, small percent."),
              [EQ(f"\\frac{{{ap['d']}\\;\\mathrm{{lb}}}}{{{ap['mean']}\\;\\mathrm{{lb}}}} \\times 100\\% = "
                  f"{ap['pct']}\\% \\approx {ap['pct1']}\\%", answer=True),
               T(f"So the bag weighs {ap['mean']} lb ± {ap['pct1']}%.")]),
        slide("e2a", "example", "Example 2: adding masses", 1,
              ("the book's grocery example.", "which number has the fewest decimal places?",
               "line up the decimal points."),
              [T(f"You buy {gr['b']} kg of potatoes, give away {gr['d']} kg, then buy {gr['a']} kg more."),
               T("How much do you have, to the right precision?")]),
        slide("e2b", "example", "Example 2: solution", 2,
              (f"{gr['a']} kg is known only to {gr['places']} decimal place, so the answer can be no better.",
               "why not keep all the digits? (They are not trustworthy.)", "fewest decimal places wins."),
              [EQ(f"{gr['b']} - {gr['d']} + {gr['a']} = {gr['raw']}\\;\\mathrm{{kg}}"),
               EQ(f"m = {gr['out']}\\;\\mathrm{{kg}}", answer=True)]),

        slide("y01", "example", "Your turn: area of a board", 3,
              ("multiply, then two uncertainty questions.", "which rule gives the figures? (Fewest figures.)",
               "multiply, add percents."),
              [T(f"A board is {bd['a']} cm ± {bd['d']} cm long and {bd['b']} cm ± {bd['d']} cm wide."),
               T("Find its area with the right figures, the percent uncertainty and the uncertainty in cm².")]),
        slide("y02", "example", "Your turn: answers", 2,
              (f"percents: {bd['pa']}% and {bd['pb']}%; {bd['b']} has {bd['n']} figures.",
               "which measurement causes most of the doubt? (The width.)", "percents add."),
              [EQ(f"A = {bd['a']} \\times {bd['b']} = {bd['A']}\\;\\mathrm{{cm^2}}", answer=True),
               T(f"{bd['d']}/{bd['a']} = {bd['pa']}%; {bd['d']}/{bd['b']} = {bd['pb']}%."),
               EQ(f"{bd['pa']}\\% + {bd['pb']}\\% = {bd['p']}\\%, \\quad \\delta A \\approx {bd['dA']}\\;"
                  "\\mathrm{cm^2}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 1.8: a method for solving problems.", "accurate or precise: which is \"on target\"? "
               "(Accurate.)", "write only digits you trust."),
              [T("Accuracy: near the accepted value. Precision: repeatable."),
               T("Percent uncertainty $= \\delta A / A \\times 100\\%$; add percents when multiplying."),
               T("× and ÷: fewest significant figures."), T("+ and −: fewest decimal places.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawing are our own, from the LibreTexts copy (CC BY 4.0); Examples 1-2 are the book's "
               "Example 1.7.1 and its grocery example.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Determine the correct number of significant figures for the result of a computation.",
                   "Describe the relationship between accuracy, precision, uncertainty and discrepancy.",
                   "Calculate the percent uncertainty of a measurement.",
                   "Determine the uncertainty of the result of a computation."],
                  slides,
                  [claim("c_acc", "Accuracy is closeness to the accepted value; precision is agreement among "
                                  "repeated measurements."),
                   claim("c_unc", "Uncertainty quantifies precision; discrepancy (measured minus accepted value) "
                                  "quantifies accuracy."),
                   claim("c_pct", "Percent uncertainty is dA/A x 100%; for products and quotients the percent "
                                  "uncertainties add."),
                   claim("c_count", "Zeros are significant except when they serve only as placeholders."),
                   claim("c_rules", "Multiplication and division keep the fewest significant figures; addition and "
                                    "subtraction keep the fewest decimal places; exact numbers do not limit.")],
                  [drawing("d_targets", "targets", "Accurate but not precise, and precise but not accurate.")])
