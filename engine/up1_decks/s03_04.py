"""3.04 Average and Instantaneous Acceleration (OpenStax 3.4). Our own words and drawings. Book values come from
assets/up1/data/ch03.json; every number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide
from engine.up1_decks.common import gnum as g, minus as u

ID = "3.04"
TITLE = "Average and Instantaneous Acceleration"


def horse() -> dict:
    """The book's Example 3.5: from rest to 15.0 m/s due west in 1.80 s, east positive."""
    h = data(3)["horse"]
    a = (h["v_m_s"] - 0) / h["t_s"]
    return {"v": sf(h["v_m_s"], 3), "vw": sf(abs(h["v_m_s"]), 3), "t": sf(h["t_s"], 3), "a": sf(a, 3),
            "aw": sf(abs(a), 3)}


def poly() -> dict:
    """The book's Example 3.6: v(t) = 20 t - 5 t^2 m/s, so a(t) = 20 - 10 t m/s^2."""
    p = data(3)["accel_poly"]
    A, B = p["A"], p["B"]
    v = lambda t: A * t + B * t ** 2  # noqa: E731
    a = lambda t: A + 2 * B * t  # noqa: E731
    rows = []
    for t in p["times"]:
        vi, ai = v(t), a(t)
        if vi * ai > 0:
            what = "speeding up"
        elif ai == 0:
            what = "largest positive velocity; neither speeding up nor slowing down"
        else:
            what = "slowing down"
        rows.append((g(t), g(vi), g(ai), what))
    ts = [i * 0.05 for i in range(0, 101)]
    pts = [[t, v(t), "", "blue"] for t in p["times"]]
    return {"v": f"{g(A)}t - {g(abs(B))}t^2", "a": f"{g(A)} - {g(2 * abs(B))}t", "rows": rows,
            "curve": [["", ts, [v(t) for t in ts], "red"]], "pts": pts,
            "xt": [[t, g(t)] for t in range(1, 6)], "yt": [[v(2), g(v(2))], [v(5), u(g(v(5)))]]}


def protons() -> dict:
    """The book's Exercise 3.3: protons from rest to 2.0e7 m/s in 1e-4 s."""
    p = data(3)["protons"]
    return {"v": sci(p["v_m_s"], 2), "t": sci(p["t_s"], 2), "a": sci(p["v_m_s"] / p["t_s"], 2)}


def spec() -> dict:
    h, p, y = horse(), poly(), protons()
    acc = data(3)["accels_m_s2"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("acceleration is how fast velocity changes: speeding up, slowing down or "
              "turning.", "is a car braking accelerating? (Yes: its velocity is changing.)", "change of velocity."),
              layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("same idea as velocity, one level up.", "velocity is the slope of x(t); acceleration is the slope of? "
               "(v(t).)", "slope of velocity."),
              [T("Calculate the average acceleration between two times."),
               T("Find the acceleration at an instant from $v(t)$."),
               T("Read the acceleration from a velocity graph."),
               T("Tell speeding up from slowing down using signs.")]),

        slide("k01", "concepts", "Average acceleration", 3,
              ("change in velocity divided by the time it took.", "unit? (m/s per s = m/s².)",
               "velocity change ÷ time."),
              [EQ("\\bar{a} = \\frac{\\Delta v}{\\Delta t} = \\frac{v_f - v_0}{t_f - t_0}"),
               T("Unit: m/s².", "c_aavg"),
               T("It points the way the velocity changed, which may not be the way of motion.", "c_aavg")]),
        slide("k02", "concepts", "Instantaneous acceleration", 3,
              ("same limit idea as velocity: the slope of the v–t graph.",
               "where is the acceleration zero on this graph? (At the top.)", "slope of the velocity graph."),
              [EQ("a(t) = \\frac{dv}{dt}"),
               T("It is the slope of the $v$–$t$ graph at that instant.", "c_ainst"),
               T("At the top of the curve the slope, and so $a$, is zero.", "c_ainst")], diagram="d_v"),
        slide("k03", "concepts", "Speeding up or slowing down?", 4,
              ("compare the signs of v and a, not the sign of a alone.",
               "negative a and negative v: speeding up or slowing? (Speeding up.)", "same sign = faster."),
              [T("$v$ and $a$ have the same sign: speeding up.", "c_sign"),
               T("$v$ and $a$ have opposite signs: slowing down.", "c_sign"),
               T("A negative acceleration alone does not mean slowing down.", "c_sign")]),
        slide("k04", "concepts", "How big are accelerations?", 2,
              ("everyday accelerations are a few m/s²; impacts are huge but short.",
               "which is bigger, a cheetah or free fall? (Free fall.)", "compare to 9.8."),
              [T("Typical sizes (m/s²):", "c_table"),
               *[T(f"{name}: {val:,}" if val >= 1000 else f"{name}: {g(val)}", level=1) for name, val in acc]]),

        slide("e1a", "example", "Example 1: a racehorse leaves the gate", 2,
              ("the book's Example 3.5; east is positive.", "what sign will the answer have? (Negative: west.)",
               "signs from directions."),
              [T(f"A racehorse goes from rest to {h['vw']} m/s due west in {h['t']} s."),
               T("Find its average acceleration (east positive).")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("the minus sign means the acceleration points west, the same way the horse runs: it speeds up.",
               "is the horse slowing down? (No: v and a have the same sign.)", "Δv ÷ Δt with signs."),
              [EQ(f"\\bar{{a}} = \\frac{{{h['v']} - 0}}{{{h['t']}}} = {h['a']}\\;\\mathrm{{m/s^2}}", answer=True),
               T(f"That is {h['aw']} m/s² due west.")]),

        slide("e2a", "example", "Example 2: acceleration from v(t)", 2,
              ("the book's Example 3.6.", "use the slope rule on v(t).", "differentiate v."),
              [EQ(f"v(t) = {p['v']}\\;\\mathrm{{m/s}}"),
               T("Find $a(t)$, then $v$ and $a$ at "
                 + ", ".join(f"{r[0]}" for r in p["rows"][:-1]) + f" and {p['rows'][-1][0]} s."),
               T("Is the particle speeding up or slowing down at each time?")], diagram="d_v"),
        slide("e2b", "example", "Example 2: solution", 4,
              ("compare the signs of v and a at each time.",
               "at the last time v and a are both negative: what happens? (Speeds up backward.)", "signs decide."),
              [EQ(f"a(t) = {p['a']}\\;\\mathrm{{m/s^2}}"),
               T("($v$ in m/s, $a$ in m/s².)"),
               *[T(f"$t = {t}$ s: $v = {vi}$, $a = {ai}$: {what}.") for t, vi, ai, what in p["rows"]]]),

        slide("y01", "example", "Your turn: fast protons", 2,
              ("the book's Exercise 3.3.", "will the answer be large? (Very.)", "Δv ÷ Δt."),
              [T(f"Protons go from rest to ${y['v']}$ m/s in ${y['t']}$ s."),
               T("Find their average acceleration.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("powers of ten: divide by 10⁻⁴ means multiply by 10⁴.", "compare with free fall. (Far bigger.)",
               "Δv ÷ Δt."),
              [EQ(f"\\bar{{a}} = \\frac{{{y['v']}\\;\\mathrm{{m/s}}}}{{{y['t']}\\;\\mathrm{{s}}}} = {y['a']}"
                  "\\;\\mathrm{m/s^2}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next, section 3.5: motion with constant acceleration.",
               "what is a on a v–t graph? (The slope.)", "slope of velocity."),
              [T("Average acceleration: $\\Delta v / \\Delta t$, in m/s²."),
               T("Instantaneous acceleration: $dv/dt$, the slope of $v(t)$."),
               T("Same signs: speeding up. Opposite signs: slowing down.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "Examples 3.5 and 3.6, the sizes are from its Table 3.2, and the protons are its Exercise 3.3.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Calculate the average acceleration between two points in time.",
                   "Calculate the instantaneous acceleration given the functional form of velocity.",
                   "Explain the vector nature of instantaneous acceleration and velocity.",
                   "Explain the difference between average acceleration and instantaneous acceleration.",
                   "Find instantaneous acceleration at a specified time on a graph of velocity versus time."],
                  slides,
                  [claim("c_aavg", "Average acceleration is the change in velocity divided by elapsed time, in the "
                                   "direction of the change in velocity."),
                   claim("c_ainst", "Instantaneous acceleration is dv/dt, the slope of the velocity-time graph."),
                   claim("c_sign", "An object speeds up when velocity and acceleration have the same sign and slows "
                                   "down when they have opposite signs."),
                   claim("c_table", "Typical accelerations span many powers of ten, from trains to struck baseballs.")],
                  [drawing("d_v", "graph", "The velocity rises, peaks, then falls below zero.",
                           curves=p["curve"], points=p["pts"], xlabel="$t$ (s)", ylabel="$v$ (m/s)",
                           xticks=p["xt"], yticks=p["yt"])])
