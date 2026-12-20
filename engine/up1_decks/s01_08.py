"""1.08 Solving Problems in Physics (OpenStax 1.7). Our own words. The section has no worked examples, so both
problems are our own; reference speeds come from the book's Table 3.1 (assets/up1/data/ch01.json). Every number on a
slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, lesson, sf, slide

ID = "1.08"
TITLE = "Solving Problems in Physics"


def car() -> dict:
    """Own: a bus covers 150 km in 2.00 h. Average speed in m/s, compared with the book's rural speed limit."""
    d_km, t_h = 150.0, 2.00
    v = d_km * 1000 / (t_h * 3600)
    limit = data(1)["speeds_m_s"]["rural speed limit"]
    assert v < limit
    return {"d": d_km, "t": f"{t_h:.2f}", "dkm": f"1.50 \\times 10^{{2}}", "ts": f"{t_h * 3600:.0f}",
            "v": sf(v, 3), "lim": limit}


def walk() -> dict:
    """Your turn (own): 3.00 km in 30.0 min; compare with the book's brisk walk."""
    d, t = 3.00, 30.0
    v = d * 1000 / (t * 60)
    ref = data(1)["speeds_m_s"]["brisk walk"]
    assert abs(v - ref) < 0.1
    return {"d": f"{d:.2f}", "t": f"{t:.1f}", "v": sf(v, 3), "ref": ref}


def spec() -> dict:
    c, w = car(), walk()
    sp = data(1)["speeds_m_s"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("students often stare at a problem and hunt for a formula.",
              "what do you do first when stuck? (Most say: find a formula.)", "plan first, then calculate."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 2,
              ("three stages used for every problem in this course.", "why plan before calculating? (Fewer errors.)",
               "strategy, solution, significance."),
              [T("Plan a strategy for a physics problem."), T("Find the numerical solution, with units."),
               T("Judge whether the answer makes sense.")]),

        slide("k01", "concepts", "Three stages", 3,
              ("every worked example in the book follows these three steps.",
               "which stage do students skip most? (Significance: checking.)", "plan, solve, check."),
              [T("Strategy: understand the problem and choose a plan.", "c_stages"),
               T("Solution: do the algebra and arithmetic, with units.", "c_stages"),
               T("Significance: check the answer and see what it tells you.", "c_stages")]),
        slide("k02", "concepts", "Strategy", 4,
              ("most of the thinking happens here, before any numbers.",
               "a car \"comes to a stop\": what do you know? (Final speed is zero.)", "picture, list, choose."),
              [T("Name the physics involved; draw a simple sketch with a positive direction.", "c_strat"),
               T("List the knowns, including hidden ones (\"starts from rest\" means $v_0 = 0$).", "c_strat"),
               T("List the unknowns; choose an equation with only one unknown.", "c_strat")]),
        slide("k03", "concepts", "Solution", 3,
              ("solve with letters first when you can, then put numbers in.",
               "why keep units in every line? (They catch mistakes.)", "units in every line."),
              [T("Rearrange the equation for the unknown.", "c_sol"),
               T("Substitute the knowns with their units.", "c_sol"),
               T("Carry the units through and round at the end.", "c_sol")]),
        slide("k04", "concepts", "Significance", 3,
              ("an answer is not finished until it is checked.",
               f"a person walking at {sp['sound in air']} m/s? (No: that is the speed of sound.)",
               "does it make sense?"),
              [T("Units: are they right for the quantity?", "c_sig"),
               T("Size and sign: compare with things you know.", "c_sig"),
               T(f"Known speeds: walk {sp['brisk walk']} m/s, cyclist {sp['cyclist']} m/s, sprinter "
                 f"{sp['sprinter']} m/s.", "c_sig")]),

        slide("e1a", "example", "Example 1: a bus trip", 1,
              ("our own example to show the three stages.", "what are the knowns? (Distance and time.)",
               "speed = distance ÷ time."),
              [T(f"A bus travels ${c['dkm']}$ km in {c['t']} h. Find its average speed in m/s."),
               T("Use 1 km = 1000 m and 1 h = 3600 s.")]),
        slide("e1b", "example", "Example 1: solution", 4,
              (f"strategy: average speed is distance over time; convert to m and s first. Significance: below the "
               f"rural speed limit of {c['lim']} m/s, so reasonable for a bus with stops.",
               "is the unit right? (m/s: a speed.)", "plan, solve, check."),
              [T("Strategy: $v = d/t$; change km to m and h to s."),
               T("Solution:"),
               EQ(f"v = \\frac{{{c['dkm']} \\times 1000\\;\\mathrm{{m}}}}{{{c['t']} \\times 3600\\;\\mathrm{{s}}}} = "
                  f"{c['v']}\\;\\mathrm{{m/s}}", answer=True),
               T(f"Significance: less than a rural speed limit ({c['lim']} m/s): sensible.")]),

        slide("y01", "example", "Your turn: a walk", 2,
              ("use all three stages and say them out loud.", "what would be a silly answer? (Faster than a car.)",
               "plan, solve, check."),
              [T(f"You walk {w['d']} km in {w['t']} min. Find your average speed in m/s and check it.")]),
        slide("y02", "example", "Your turn: answer", 2,
              (f"the book lists a brisk walk at {w['ref']} m/s, so the answer is sensible.",
               "which stage caught errors for you?", "plan, solve, check."),
              [EQ(f"v = \\frac{{{w['d']} \\times 1000\\;\\mathrm{{m}}}}{{{w['t']} \\times 60\\;\\mathrm{{s}}}} = "
                  f"{w['v']}\\;\\mathrm{{m/s}}", answer=True),
               T(f"Check: a brisk walk is about {w['ref']} m/s.")]),

        slide("z01", "close", "Summary", 2,
              ("next, chapter 2: vectors.", "name the three stages. (Strategy, solution, significance.)",
               "plan first."),
              [T("Strategy: sketch, knowns, unknowns, equation."), T("Solution: algebra first, units always."),
               T("Significance: units, size and sign make sense?")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); both problems are our own; reference speeds "
               "are from the book's Table 3.1.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."), layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the process for developing a problem-solving strategy.",
                   "Explain how to find the numerical solution to a problem.",
                   "Summarize the process for assessing the significance of the numerical solution."],
                  slides,
                  [claim("c_stages", "Problem solving has three stages: strategy, solution and significance."),
                   claim("c_strat", "Strategy: identify the principles, sketch, list knowns (including implied "
                                    "ones) and unknowns, and choose equations."),
                   claim("c_sol", "Solution: substitute knowns with units into the equations and carry the units "
                                  "through."),
                   claim("c_sig", "Significance: check units, and whether the size and sign are reasonable.")],
                  [])
