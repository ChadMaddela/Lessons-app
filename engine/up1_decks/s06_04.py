"""6.04 Friction, Part 1 (OpenStax 6.2). Our own words and drawings. Book values come from
assets/up1/data/ch06.json; every number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "6.04"
TITLE = "Friction (Part 1)"
G = data(6)["g"]


def crate() -> dict:
    """The book's Example 6.10: 20.0 kg crate, mu_s = 0.700, mu_k = 0.600, pushes of 20.0, 30.0, 120.0, 180.0 N.
    Below f_s(max) static friction equals the push; above it the crate slides with f_k."""
    c = data(6)["crate"]
    N = c["m"] * G
    fs, fk = c["mus"] * N, c["muk"] * N
    rows = []
    for P in c["P"]:
        if P <= fs:
            rows.append((sf(P, 3), "static", sf(P, 3)))
        else:
            rows.append((sf(P, 4), "kinetic", sf(fk, 3)))
    Pm = c["P"][-1]
    xs = [0.0, fs, fs, Pm]
    ys = [0.0, fs, fk, fk]
    return {"m": sf(c["m"], 3), "mus": sf(c["mus"], 3), "muk": sf(c["muk"], 3), "N": sf(N, 3), "fs": sf(fs, 3),
            "fk": sf(fk, 3), "fk4": sf(fk, 4), "rows": rows, "Pm": sf(Pm, 4), "a": sf((Pm - fk) / c["m"], 3),
            "curve": [["static: f = P", xs[:2], ys[:2], "red", 1, "right"],
                      ["kinetic", xs[1:], ys[1:], "red", 2, "right"]],
            "xt": [[fs, sf(fs, 3)]], "yt": [[fs, sf(fs, 3)], [fk, sf(fk, 3)]]}


def text_crate() -> dict:
    """The book's text: a 100 kg crate with mu_s = 0.45 and mu_k = 0.30."""
    c = data(6)["crate_text"]
    w = c["m"] * G
    return {"m": g(c["m"]), "w": sf(w, 2), "mus": sf(c["mus"], 2), "muk": sf(c["muk"], 2), "fs": sf(c["mus"] * w, 2),
            "fk": sf(c["muk"] * w, 2)}


def block_turn() -> dict:
    """The book's Exercise 6.7: 1.0 kg block, mu_s = 0.50, mu_k = 0.40. Minimum push, then acceleration."""
    b = data(6)["block_turn"]
    N = b["m"] * G
    Pmin = b["mus"] * N
    return {"m": sf(b["m"], 2), "mus": sf(b["mus"], 2), "muk": sf(b["muk"], 2), "P": sf(Pmin, 2),
            "P3": sf(Pmin, 3), "fk": sf(b["muk"] * N, 3), "a": sf((Pmin - b["muk"] * N) / b["m"], 2)}


def spec() -> dict:
    c, tc, y = crate(), text_crate(), block_turn()
    tab = data(6)["mu_table"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("friction lets us walk, drive and hold things; it also wastes energy.",
              "why is a heavy box harder to start than to keep moving? (Static friction is bigger.)",
              "surfaces resist sliding."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("two kinds of friction, two formulas.", "which is bigger, static or kinetic? (Usually static.)",
               "μN."),
              [T("Describe friction and where it comes from."), T("Tell static friction from kinetic friction."),
               T("Use $f_s \\le \\mu_sN$ and $f_k = \\mu_kN$.")]),

        slide("k01", "concepts", "What friction is", 3,
              ("rough high spots and sticking molecules resist sliding.", "does friction point along or across the "
               "surface? (Along it.)", "surfaces grip."),
              [T("Friction acts along the contact surface, against sliding.", "c_fric"),
               T("Static friction: surfaces not sliding relative to each other.", "c_kinds"),
               T("Kinetic friction: surfaces sliding.", "c_kinds"),
               T("It comes from rough spots and from molecules sticking.", "c_fric")]),
        slide("k02", "concepts", "The two formulas", 4,
              ("static friction matches the push, up to a limit; kinetic friction is fixed.", "push a heavy box "
               "gently: how big is the friction? (Equal to your push.)", "up to a limit, then fixed."),
              [EQ("f_s \\le \\mu_s N, \\quad f_s(\\mathrm{max}) = \\mu_s N"),
               EQ("f_k = \\mu_k N"),
               T("Static friction grows to match the push, up to its limit.", "c_static"),
               T("Once sliding, friction drops to $\\mu_kN$.", "c_static"),
               T("Graph: the crate of Example 1.")], diagram="d_graph"),
        slide("k03", "concepts", "Typical coefficients", 3,
              ("μ has no units and is usually between 0 and 1.", "which pair is the most slippery here? "
               "(Teflon on steel.)", "a property of the pair of surfaces."),
              [T("μ has no units; it depends on both surfaces.", "c_mu"),
               *[T(f"{row[0]}: $\\mu_s = {row[1]}$, $\\mu_k = {row[2]}$", "c_mu") for row in tab]]),

        slide("e1a", "example", "Example 1: a crate on a floor", 2,
              ("the book's Example 6.10.", "which push will move it? (Only one above the limit.)",
               "find the limit first."),
              [T(f"A {c['m']} kg crate rests on a floor: $\\mu_s = {c['mus']}$, $\\mu_k = {c['muk']}$."),
               T(f"Horizontal pushes of {', '.join(r[0] for r in c['rows'][:-1])} and {c['rows'][-1][0]} N are "
                 "tried in turn."),
               T("Find the friction force each time.")]),
        slide("e1b", "example", "Example 1: solution", 4,
              ("compare each push with the limit.", f"what if the push is exactly {c['fs']} N? (On the edge of "
               "slipping.)", "below the limit, friction = push."),
              [EQ(f"N = mg = {c['N']}\\;\\mathrm{{N}}"),
               EQ(f"f_s(\\mathrm{{max}}) = ({c['mus']})({c['N']}) = {c['fs']}\\;\\mathrm{{N}}"),
               T(f"Pushes of {', '.join(r[0] for r in c['rows'] if r[1] == 'static')} N are below {c['fs']} N: "
                 "the crate stays put and $f_s$ equals the push."),
               *[T(f"A push of {r[0]} N is above the limit: it slides.") for r in c["rows"] if r[1] == "kinetic"],
               EQ(f"f_k = ({c['muk']})({c['N']}) = {c['fk']}\\;\\mathrm{{N}}", answer=True)]),
        slide("e1c", "example", "Example 1: the sliding case", 2,
              (f"keep f_k = {c['fk4']} N unrounded so the answer is good to three figures.", "why not use μ_s here? (It is sliding.)", "push minus kinetic friction."),
              [EQ(f"a = \\frac{{{c['Pm']} - {c['fk4']}}}{{{c['m']}}} = {c['a']}\\;\\mathrm{{m/s^2}}", answer=True),
               T("Friction now stays the same, however hard you push.")]),

        slide("e2a", "example", "Example 2: a heavier crate", 2,
              ("numbers from the book's text.", "which is bigger, the force to start or to keep it going? (To "
               "start.)", "μN twice."),
              [T(f"A {tc['m']} kg crate: $\\mu_s = {tc['mus']}$, $\\mu_k = {tc['muk']}$."),
               T("How hard must you push to start it, and to keep it sliding steadily?")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("steady sliding means zero net force, so the push equals kinetic friction.", "why is it easier once "
               "moving? (μ_k < μ_s.)", "start: μ_sN; keep: μ_kN."),
              [EQ(f"w = N = {tc['w']}\\;\\mathrm{{N}}"),
               T("To start it:"),
               EQ(f"\\mu_sN = ({tc['mus']})({tc['w']}) = {tc['fs']}\\;\\mathrm{{N}}", answer=True),
               T("To keep it sliding steadily:"),
               EQ(f"\\mu_kN = ({tc['muk']})({tc['w']}) = {tc['fk']}\\;\\mathrm{{N}}", answer=True)]),

        slide("y01", "example", "Your turn: start a block", 2,
              ("the book's Exercise 6.7.", "once it starts, which μ applies? (μ_k.)", "limit, then slide."),
              [T(f"A {y['m']} kg block rests on a floor: $\\mu_s = {y['mus']}$, $\\mu_k = {y['muk']}$."),
               T("(a) What is the smallest horizontal push that moves it?"),
               T("(b) What is its acceleration under that push?")]),
        slide("y02", "example", "Your turn: answers", 2,
              ("the push just beats static friction; then only kinetic friction resists.", "why does it accelerate? "
               "(Kinetic friction is smaller.)", "limit, then slide."),
              [EQ(f"(a)\\;\\; P = \\mu_s mg = {y['P']}\\;\\mathrm{{N}}", answer=True),
               EQ(f"(b)\\;\\; a = \\frac{{{y['P3']} - {y['fk']}}}{{{y['m']}}} = {y['a']}\\;\\mathrm{{m/s^2}}",
                  answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: friction on slopes and in moving trucks.", "what sets kinetic friction? (μ_k and N.)", "μN."),
              [T("Static friction matches the push up to $\\mu_sN$."), T("Kinetic friction is $\\mu_kN$."),
               T("Usually $\\mu_k < \\mu_s$: easier to keep moving than to start.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the coefficients are from the "
               "book's Table 6.1, the crate is its Example 6.10, the block its Exercise 6.7.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Describe the general characteristics of friction.",
                   "List the various types of friction.",
                   "Calculate the magnitudes of static and kinetic frictional forces."],
                  slides,
                  [claim("c_fric", "Friction acts parallel to the contact surfaces and opposes relative motion; it "
                                   "comes from surface roughness and molecular adhesion."),
                   claim("c_kinds", "Static friction acts between surfaces at rest relative to each other; kinetic "
                                    "friction acts between sliding surfaces."),
                   claim("c_static", "Static friction matches the applied force up to mu_s N; kinetic friction is "
                                     "mu_k N."),
                   claim("c_mu", "Friction coefficients are unitless and depend on both surfaces (book Table 6.1).")],
                  [drawing("d_graph", "graph", "Friction against push for the crate: it matches the push, then drops "
                           "to the kinetic value.", curves=c["curve"], xlabel="$P$ (N)",
                           ylabel="$f$ (N)", xticks=c["xt"], yticks=c["yt"], dashed=[[0, float(c['fs']), float(c['fs']), float(c['fs'])]])])
