"""12.03 Examples of Static Equilibrium (OpenStax 12.2). Our own words and drawings; the forearm figure is reused
under CC BY 4.0 with credit. Every number on a slide is computed below, each answer checked with a second pivot."""

from __future__ import annotations

from engine.up1_decks.common import (claim, course, data, drawing, figure, finish, number, references,
                                     sf)

ID = "12.03"
TITLE = "Examples of Static Equilibrium"
G = 9.80  # m/s^2, as the book uses


def meter_stick() -> dict:
    """A uniform 1.00 m stick (0.150 kg) on a fulcrum at the 40 cm mark. 0.200 kg hangs at the 10 cm mark.
    What mass at the 90 cm mark balances it, and what does the fulcrum push with?"""
    m, m1, xs, x1, x2, xf = 0.150, 0.200, 0.50, 0.10, 0.90, 0.40
    # about the fulcrum, counterclockwise +: m1 left (+), stick and m2 right (-)
    m2 = (m1 * (xf - x1) - m * (xs - xf)) / (x2 - xf)
    fs = (m1 + m + m2) * G
    # check: pivot at the left end, the fulcrum force must come out the same
    fs_check = G * (m1 * x1 + m * xs + m2 * x2) / xf
    assert abs(fs - fs_check) < 1e-9
    return {"m": sf(m), "m1": sf(m1), "a1": sf(xf - x1, 2), "as": sf(xs - xf, 2), "a2": sf(x2 - xf, 2),
            "m2": sf(m2, 2), "m2g": sf(m2 * 1000, 2), "msum": sf(m1 + m + m2, 3), "fs": sf(fs), "xf": sf(xf, 2),
            "x1": sf(x1, 2), "xs": sf(xs, 2), "x2": sf(x2, 2)}


def forearm() -> dict:
    """The book's Example 12.4 numbers (50.0 lb ball; lever arms 1.5 in and 13.0 in along the forearm), in SI.
    The biceps pull T and the weight are vertical, so the same sin(angle) multiplies both lever arms and cancels."""
    u = data(12)["units"]
    w, r_t, r_w = 50.0 * u["lb_N"], 1.5 * u["in_m"], 13.0 * u["in_m"]
    t = w * r_w / r_t  # torques about the elbow
    f = t - w  # vertical forces: T up, w down, elbow force F down
    f_check = w * (r_w - r_t) / r_t  # torques about the biceps attachment
    assert abs(f - f_check) < 1e-9
    return {"w": sf(w, 4), "rt": sf(r_t * 100, 3), "rw": sf(r_w * 100, 3), "t": sf(t), "f": sf(f),
            "ratio": sf(r_w / r_t, 3)}


def ladder() -> dict:
    """Uniform 5.0 m ladder, 400 N, at 53 degrees to the floor, against a smooth wall (the book's Example 12.5)."""
    import math

    length, w, beta = 5.0, 400.0, 53.0
    s, c = math.sin(math.radians(beta)), math.cos(math.radians(beta))
    f_wall = w * c / (2 * s)  # torques about the foot of the ladder
    n, fr = w, f_wall  # vertical and horizontal force balance
    mu = fr / n
    # check: pivot at the top of the ladder
    assert abs(n * length * c - fr * length * s - w * length / 2 * c) < 1e-9
    return {"L": sf(length, 2), "w": sf(w), "beta": f"{beta:.0f}", "F": sf(f_wall), "N": sf(n), "f": sf(fr),
            "mu": sf(mu), "half": sf(length / 2, 2)}


def scaffold() -> dict:
    """Your turn (the book's Exercise 12.7): a 6.0 m, 70.0 kg uniform scaffold on two end ropes; a 50.0 kg person
    stands 1.5 m from the left end. Find both rope tensions."""
    length, ms, mp, xp = 6.0, 70.0, 50.0, 1.5
    t_r = G * (mp * xp + ms * length / 2) / length  # torques about the left rope
    t_l = (ms + mp) * G - t_r
    assert abs(t_l * length - G * (mp * (length - xp) + ms * length / 2)) < 1e-6  # about the right rope
    return {"L": sf(length, 2), "ms": sf(ms), "mp": sf(mp), "xp": sf(xp, 2), "half": sf(length / 2, 2),
            "wp": sf(mp * G), "ws": sf(ms * G), "tr": sf(t_r), "tl": sf(t_l), "wsum": sf((ms + mp) * G, 4),
            "xr": sf(length - xp, 2)}


def spec() -> dict:
    s, a, lad, sc = meter_stick(), forearm(), ladder(), scaffold()
    slides = [
        {"id": "s01", "section": "intro", "layout": "title", "title": TITLE, "minutes": 2,
         "notes": "• Discuss: last time, the two conditions. Today we use them on real objects.\n"
                  "• Ask: what are the two conditions? (Forces balance; torques balance.)\n"
                  "• Simply: same rules, three new pictures."},
        {"id": "s02", "section": "intro", "layout": "content", "title": "What you will be able to do", "minutes": 2,
         "body": [{"text": "Follow five steps to solve any static problem."},
                  {"text": "Balance a stick on a fulcrum and find the support force."},
                  {"text": "Find the muscle force in a forearm holding a ball."},
                  {"text": "Find the friction a ladder needs so it does not slip."}],
         "notes": "• Discuss: three worked examples and one for you to try.\n"
                  "• Ask: which looks hardest?\n"
                  "• Simply: every one uses the same five steps."},

        {"id": "k01", "section": "concepts", "layout": "content", "title": "Five steps for static problems",
         "minutes": 4,
         "body": [{"text": "1. Name the body, list every force on it, and what is asked.", "claim": "c_steps"},
                  {"text": "2. Draw the free-body diagram; pick axes and a pivot.", "claim": "c_steps"},
                  {"text": "3. Write $\\sum F_x = 0$, $\\sum F_y = 0$, $\\sum \\tau = 0$.", "claim": "c_steps"},
                  {"text": "4. Solve: as many equations as unknowns.", "claim": "c_steps"},
                  {"text": "5. Check: units, size, and a second pivot.", "claim": "c_steps"}],
         "notes": "• Discuss: write these five on the board and point to them in each example.\n"
                  "• Ask: which step gives the equations? (Step 3.)\n"
                  "• Simply: list, draw, write, solve, check."},
        {"id": "k02", "section": "concepts", "layout": "content", "title": "Tips that save time", "minutes": 3,
         "body": [{"text": "Put the pivot where an unknown force acts: it drops out.", "claim": "c_pivot"},
                  {"text": "Unknown direction? Guess. A minus sign means the other way.", "claim": "c_guess"},
                  {"text": "A uniform body’s weight acts at its middle.", "claim": "c_uniform"}],
         "notes": "• Discuss: each tip appears in today’s examples.\n"
                  "• Ask: where does the weight of a uniform plank act? (At its middle.)\n"
                  "• Simply: smart pivot, brave guesses, weight in the middle."},

        {"id": "e1a", "section": "example", "layout": "content_diagram", "title": "Example 1: balance a metre stick",
         "diagram": "d_stick", "minutes": 3,
         "body": [{"text": f"A uniform 1.00 m stick ({s['m']} kg) rests on a fulcrum at the {s['xf']} m mark."},
                  {"text": f"A {s['m1']} kg mass hangs at the {s['x1']} m mark."},
                  {"text": f"What mass $m_2$ at the {s['x2']} m mark balances it? What does the fulcrum push with?"}],
         "notes": "• Discuss: adapted from the book’s Example 12.3, with our own numbers.\n"
                  "• Ask: which forces act on the stick? (Three weights down, fulcrum up.)\n"
                  "• Simply: a seesaw with three loads."},
        {"id": "e1b", "section": "example", "layout": "content_diagram", "title": "Example 1: torques about the fulcrum",
         "diagram": "d_stick_fbd", "minutes": 4,
         "body": [{"text": "Pivot at the fulcrum: its force drops out. Counterclockwise positive:"},
                  {"eq": f"m_1 g\\,({s['a1']}) - m g\\,({s['as']}) - m_2 g\\,({s['a2']}) = 0"},
                  {"text": "Divide by $g$ and solve:"},
                  {"eq": f"m_2 = \\frac{{{s['m1']}({s['a1']}) - {s['m']}({s['as']})}}{{{s['a2']}}}"},
                  {"eq": f"m_2 = {s['m2']}\\;\\mathrm{{kg}}", "answer": True}],
         "notes": "• Discuss: lever arms are measured from the fulcrum, not from the end of the stick.\n"
                  "• Ask: why does the stick’s own weight turn clockwise? (Its middle is right of the fulcrum.)\n"
                  f"• Simply: {s['m2g']} g balances it."},
        {"id": "e1c", "section": "example", "layout": "content", "title": "Example 1: the fulcrum force, and a check",
         "minutes": 3,
         "body": [{"text": "Vertical forces: the fulcrum holds up all three weights."},
                  {"eq": f"F_S = (m_1 + m + m_2)\\,g = ({s['msum']})(9.80) = {s['fs']}\\;\\mathrm{{N}}",
                   "answer": True},
                  {"text": "Check: torques about the left end give the same $F_S$."}],
         "notes": "• Discuss: about the left end, F_S now has a lever arm; solve for it and compare.\n"
                  "• Ask: why can we not find F_S from torques about the fulcrum? (Its lever arm is zero there.)\n"
                  "• Simply: forces give the support; torques give the balance."},

        {"id": "e2a", "section": "example", "layout": "content_diagram", "title": "Example 2: forces in the forearm",
         "diagram": "d_forearm", "minutes": 3,
         "body": [{"text": f"A hand holds a ball of weight {a['w']} N (50.0 lb)."},
                  {"text": f"The biceps pulls straight up, {a['rt']} cm from the elbow E."},
                  {"text": f"The ball is {a['rw']} cm from E, along the forearm."},
                  {"text": "Find the biceps pull $T$ and the elbow force $F$. Ignore the forearm’s weight."}],
         "notes": "• Discuss: the book’s Example 12.4, converted to SI by code (1 lb = 4.448 N, 1 in = 2.54 cm).\n"
                  "• Ask: which force is nearer the elbow? (The biceps, by far.)\n"
                  "• Simply: a short lever arm needs a big force."},
        {"id": "e2b", "section": "example", "layout": "content_diagram", "title": "Example 2: torques about the elbow",
         "diagram": "d_forearm_fbd", "minutes": 4,
         "body": [{"text": "Pivot at the elbow: $F$ drops out."},
                  {"eq": "T\\,r_T - w\\,r_w = 0"},
                  {"eq": f"T = w\\,\\frac{{r_w}}{{r_T}} = {a['w']} \\times {a['ratio']} = {a['t']}\\;\\mathrm{{N}}",
                   "answer": True}],
         "notes": "• Discuss: the forearm tilts at 60°, but T and w are both vertical, so the same sin 60° multiplies "
                  "both lever arms and cancels.\n"
                  f"• Ask: how many times the ball’s weight is the biceps pull? (r_w / r_T = {a['ratio']}.)\n"
                  "• Simply: muscles work at short lever arms, so they pull very hard."},
        {"id": "e2c", "section": "example", "layout": "content", "title": "Example 2: the elbow force, and a check",
         "minutes": 3,
         "body": [{"text": "Vertical forces, with $F$ guessed downward:"},
                  {"eq": "T - w - F = 0"},
                  {"eq": f"F = T - w = {a['f']}\\;\\mathrm{{N}}\\ \\text{{(down)}}", "answer": True},
                  {"text": "Check: torques about the biceps point give the same $F$."}],
         "notes": "• Discuss: F came out positive, so the guess (down) was right.\n"
                  "• Ask: is the elbow pushed down or pulled up? (The upper arm pushes the forearm down.)\n"
                  "• Simply: the joint carries almost the whole muscle pull."},

        {"id": "e3a", "section": "example", "layout": "content_diagram", "title": "Example 3: a ladder against a wall",
         "diagram": "d_ladder", "minutes": 3,
         "body": [{"text": f"A uniform {lad['L']} m ladder weighs {lad['w']} N."},
                  {"text": f"It leans at $\\beta = {lad['beta']}^\\circ$ to the floor against a smooth wall."},
                  {"text": "Find the wall force, the floor forces, and the least friction coefficient "
                           "that stops it slipping."}],
         "notes": "• Discuss: the book’s Example 12.5. Smooth wall: the wall can only push straight out.\n"
                  "• Ask: which force stops the foot sliding away from the wall? (Floor friction f.)\n"
                  "• Simply: four forces: wall, floor up, floor friction, weight."},
        {"id": "e3b", "section": "example", "layout": "content", "title": "Example 3: torques about the foot",
         "minutes": 4,
         "body": [{"text": "Pivot at the foot: $N$ and $f$ drop out."},
                  {"eq": "F\\,L\\sin\\beta - w\\,\\frac{L}{2}\\cos\\beta = 0"},
                  {"eq": f"F = \\frac{{w}}{{2\\tan\\beta}} = {lad['F']}\\;\\mathrm{{N}}", "answer": True},
                  {"text": f"Forces: $N = w = {lad['N']}$ N; $f = F = {lad['f']}$ N."}],
         "notes": "• Discuss: lever arms are the perpendicular distances: L sin β for F, (L/2) cos β for w.\n"
                  "• Ask: why is N equal to w? (They are the only vertical forces.)\n"
                  "• Simply: L cancels, so the ladder’s length does not matter here."},
        {"id": "e3c", "section": "example", "layout": "content", "title": "Example 3: will it slip?", "minutes": 3,
         "body": [{"text": "Static friction can be at most $\\mu_s N$, so we need:", "claim": "c_friction"},
                  {"eq": f"\\mu_s \\ge \\frac{{f}}{{N}} = \\frac{{{lad['f']}}}{{{lad['N']}}} = {lad['mu']}",
                   "answer": True},
                  {"text": "Check: torques about the top give the same $f$."}],
         "notes": "• Discuss: a floor with a smaller μs lets the ladder slip.\n"
                  "• Ask: does a steeper ladder need more or less friction? (Less: tan β grows, F shrinks.)\n"
                  "• Simply: steeper is safer."},

        {"id": "y01", "section": "example", "layout": "content_diagram", "title": "Your turn: a scaffold",
         "diagram": "d_scaffold", "minutes": 4,
         "body": [{"text": f"A uniform {sc['L']} m scaffold ({sc['ms']} kg) hangs from a rope at each end."},
                  {"text": f"A {sc['mp']} kg painter stands {sc['xp']} m from the left end."},
                  {"text": "Find the tension in each rope. Use $g = 9.80$ m/s²."}],
         "notes": "• Discuss: the book’s Exercise 12.7. Give three minutes.\n"
                  "• Ask: which rope do you think pulls harder? (The left; the painter is nearer it.)\n"
                  "• Simply: pivot on one rope, find the other."},
        {"id": "y02", "section": "example", "layout": "content", "title": "Your turn: answer", "minutes": 3,
         "body": [{"text": "Torques about the left rope:"},
                  {"eq": f"T_R({sc['L']}) - {sc['wp']}({sc['xp']}) - {sc['ws']}({sc['half']}) = 0"},
                  {"eq": f"T_R = {sc['tr']}\\;\\mathrm{{N}}", "answer": True},
                  {"text": "Torques about the right rope:"},
                  {"eq": f"T_L({sc['L']}) - {sc['wp']}({sc['xr']}) - {sc['ws']}({sc['half']}) = 0"},
                  {"eq": f"T_L = {sc['tl']}\\;\\mathrm{{N}}", "answer": True}],
         "notes": "• Discuss: pivot on each rope in turn; each pivot removes one unknown.\n"
                  f"• Ask: how would you check? (T_L + T_R should equal the total weight, {sc['wsum']} N.)\n"
                  "• Simply: the rope nearer the painter carries more."},

        {"id": "z01", "section": "close", "layout": "summary", "title": "Summary", "minutes": 2,
         "body": [{"text": "List, draw, write, solve, check."},
                  {"text": "Pivot on an unknown force to remove it."},
                  {"text": "Short lever arms mean big forces (muscles, joints)."},
                  {"text": "A ladder needs floor friction; steeper needs less."}],
         "notes": "• Ask: in which example did a guessed direction matter? (The elbow force.)\n"
                  "• Discuss: next, section 12.4: bodies that stretch and squash.\n"
                  "• Simply: one method, many objects."},
        {"id": "z02", "section": "close", "layout": "references", "title": "References", "minutes": 1,
         "notes": "• Discuss: text and drawings are our own, from the LibreTexts copy (CC BY 4.0). The forearm figure "
                  "is reused with credit; examples are adapted from Examples 12.3 to 12.5 and Exercise 12.7.\n"
                  "• Simply: anyone may reuse this book if they credit it."},
    ]
    return finish({
        "schema_version": 1, "spec_version": 1, "course": course(), "week": 12, "tag": f"Section {number(ID)}",
        "title": TITLE, "minutes": 0,
        "outcomes": ["Use the five-step method.", "Balance a stick on a fulcrum.", "Find muscle and joint forces.",
                     "Find the friction a ladder needs."],
        "sections": [{"id": "intro", "title": "Title and outcomes", "minutes": 0},
                     {"id": "concepts", "title": "Method", "minutes": 0},
                     {"id": "example", "title": "Worked examples and practice", "minutes": 0},
                     {"id": "close", "title": "Summary and references", "minutes": 0}],
        "slides": slides,
        "claims": [
            claim("c_steps", "Static equilibrium problems: identify forces, draw the free-body diagram with axes and "
                             "pivot, write the force and torque equations, solve, check."),
            claim("c_pivot", "Choosing the pivot at an unknown force removes it from the torque equation."),
            claim("c_guess", "An unknown force may be drawn in an assumed direction; a negative result means the "
                             "opposite direction."),
            claim("c_uniform", "The weight of a uniform body acts at its geometric centre."),
            claim("c_friction", "Static friction can be no larger than mu_s times the normal force."),
        ],
        "diagrams": [
            drawing("d_stick", "beam_loads",
                    f"A metre stick on a fulcrum at {s['xf']} m with a mass at {s['x1']} m and an unknown mass at "
                    f"{s['x2']} m.",
                    length=1.0, fulcrum=0.40,
                    loads=[[0.10, "down", "$m_1 g$"], [0.50, "down", "$m g$"], [0.90, "down", "$m_2 g$"]],
                    dims=[[0.0, 0.40, "0.40 m"], [0.40, 1.0, "0.60 m"]]),
            drawing("d_stick_fbd", "beam_loads",
                    "Free-body diagram of the stick: fulcrum force up at the pivot, three weights down.",
                    length=1.0, pivot=0.40,
                    loads=[[0.10, "down", "$m_1 g$"], [0.40, "up", "$F_S$"], [0.50, "down", "$m g$"],
                           [0.90, "down", "$m_2 g$"]],
                    dims=[[0.10, 0.40, f"{s['a1']} m"], [0.40, 0.50, f"{s['as']} m"],
                          [0.40, 0.90, f"{s['a2']} m"]]),
            figure("d_forearm", ID, "forearm.png",
                   "A forearm holding a ball: the biceps pulls up 1.5 in from the elbow E; the ball is 13.0 in "
                   "from E; the forearm is at 60 degrees.", "12.3.3"),
            drawing("d_forearm_fbd", "beam_loads",
                    "The forearm as a beam: elbow force F down at the elbow, biceps pull T up near it, ball weight "
                    "w down at the hand.",
                    length=float(a["rw"]), hinge=0.0, pivot=0.0,
                    loads=[[0.0, "down", "$F$"], [float(a["rt"]), "up", "$T$"], [float(a["rw"]), "down", "$w$"]],
                    dims=[[0.0, float(a["rt"]), "$r_T$"], [0.0, float(a["rw"]), f"$r_w = {a['rw']}$ cm"]],
                    left_label="E"),
            drawing("d_ladder", "ladder",
                    f"A ladder at {lad['beta']} degrees against a smooth wall: wall push F, floor normal N, floor "
                    "friction f, weight w at the middle.", angle=float(lad["beta"])),
            drawing("d_scaffold", "beam_loads",
                    f"A {sc['L']} m scaffold on two end ropes with a painter {sc['xp']} m from the left end.",
                    length=6.0,
                    loads=[[0.0, "up", "$T_L$"], [1.5, "down", "painter"], [3.0, "down", "scaffold"],
                           [6.0, "up", "$T_R$"]],
                    dims=[[0.0, 1.5, f"{sc['xp']} m"], [0.0, 6.0, f"{sc['L']} m"]]),
        ],
        "references": references(ID),
    })
