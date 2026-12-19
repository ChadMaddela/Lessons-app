"""12.02 Conditions for Static Equilibrium (OpenStax 12.1). Our own words and drawings; two book figures reused
under CC BY 4.0 with credit. Every number on a slide is computed below."""

from __future__ import annotations

from engine.up1_decks.common import claim, course, drawing, figure, finish, number, references

ID = "12.02"
TITLE = "Conditions for Static Equilibrium"


def f2(v: float) -> str:
    return f"{v:.2f}"


def car_example() -> dict:
    """Where is the car's centre of gravity? (Adapted from the book's Example 12.1.) Wheelbase d; the front axle
    carries the share `front` of the weight. Solved with two pivots; the two answers must agree."""
    d, front = 2.50, 0.52
    rear = 1 - front
    # pivot at the CG: + x * rear*w (counterclockwise) - (d - x) * front*w (clockwise) = 0
    x = front * d / (front + rear)
    # pivot at the front axle: + d * rear*w - (d - x) * w = 0
    x_check = d - rear * d
    assert abs(x - x_check) < 1e-9, "the two pivots must give the same centre of gravity"
    return {"d": d, "x": x, "ds": f2(d), "front": f2(front), "rear": f2(rear), "sum": f2(front + rear),
            "front_pct": f"{front * 100:.0f}", "rear_pct": f"{rear * 100:.0f}", "xs": f2(x), "d_minus_x": f2(d - x),
            "rear_d": f2(rear * d)}


def seesaw() -> dict:
    """Your turn: where must the lighter child sit so the seesaw balances?"""
    w_a, r_a, w_b = 300.0, 1.50, 200.0
    r_b = w_a * r_a / w_b  # clockwise and counterclockwise torques about the pivot are equal
    return {"wa": f"{w_a:.0f}", "ra": f2(r_a), "wb": f"{w_b:.0f}", "rb": f2(r_b), "tq": f"{w_a * r_a:.0f}"}


def spec() -> dict:
    c, s = car_example(), seesaw()
    slides = [
        {"id": "s01", "section": "intro", "layout": "title", "title": TITLE, "minutes": 2,
         "notes": "• Discuss: today we ask when a solid object stays perfectly still.\n"
                  "• Ask: name something around you that is not moving. What holds it up?\n"
                  "• Simply: still means two things: it does not slide and it does not spin."},
        {"id": "s02", "section": "intro", "layout": "content", "title": "What you will be able to do", "minutes": 3,
         "body": [{"text": "State the two conditions for a body to stay at rest."},
                  {"text": "Say whether a torque (a turning effect) is positive or negative."},
                  {"text": "Explain why any point can be the pivot for the turning balance."},
                  {"text": "Locate a body’s centre of gravity from the forces that hold it up."}],
         "notes": "• Discuss: read the four goals; the last one is today’s worked example, a car.\n"
                  "• Ask: which goal sounds hardest?\n"
                  "• Simply: two balances: forces and turning effects."},

        {"id": "k01", "section": "concepts", "layout": "content", "title": "What static equilibrium means",
         "minutes": 3,
         "body": [{"text": "A rigid body: a solid object whose shape does not change."},
                  {"text": "Equilibrium: it is not speeding up, and not starting to spin.", "claim": "c_def"},
                  {"text": "Physics words: zero linear and zero angular acceleration.", "level": 1},
                  {"text": "Static equilibrium: it is also at rest.", "claim": "c_def"}],
         "notes": "• Discuss: a book on a desk, a bridge, a ladder against a wall.\n"
                  "• Ask: is a car cruising at constant speed in equilibrium? (Yes, but not static.)\n"
                  "• Simply: static means at rest and staying at rest."},
        {"id": "k02", "section": "concepts", "layout": "content", "title": "First condition: forces balance",
         "minutes": 3,
         "body": [{"text": "Add every external force on the body, as vectors. The total must be zero.",
                   "claim": "c_first"},
                  {"text": "Split into components: each direction balances on its own."},
                  {"eq": "\\sum F_x = 0 \\qquad \\sum F_y = 0"}],
         "notes": "• Discuss: this is Newton’s second law with zero acceleration. (In 3D add ΣFz = 0.)\n"
                  "• Ask: a book rests on a table. Which two forces balance? (Weight down, table push up.)\n"
                  "• Simply: the pushes and pulls cancel, so the body does not start sliding."},
        {"id": "k03", "section": "concepts", "layout": "content_diagram", "title": "Why forces alone are not enough",
         "diagram": "d_couple", "minutes": 3,
         "body": [{"text": "Two equal, opposite forces add to zero."},
                  {"text": "If they act at different points, the body still turns.", "claim": "c_turn"},
                  {"text": "So we need a second condition, about turning."}],
         "notes": "• Discuss: push one end of a ruler up and the other end down with the same force.\n"
                  "• Ask: does the ruler slide? Does it spin? (No; yes.)\n"
                  "• Simply: balanced forces stop sliding, not spinning."},
        {"id": "k04", "section": "concepts", "layout": "content_diagram", "title": "Torque: the turning effect",
         "diagram": "d_lever", "minutes": 4,
         "body": [{"text": "Torque measures how strongly a force turns a body about an axis.", "claim": "c_torque"},
                  {"eq": "\\tau = r\\,F\\sin\\theta"},
                  {"text": "$r$: distance from the axis $O$ to where the force acts.", "level": 1},
                  {"text": "$\\theta$: angle between the line $OP$ and the force.", "level": 1},
                  {"text": "Unit: newton-metre (N·m).", "level": 1}],
         "notes": "• Discuss: a door handle is far from the hinge, so a small push turns the door.\n"
                  "• Ask: where is it hardest to push a door open? (Near the hinge, small r.)\n"
                  "• Simply: bigger force or longer distance means more turning."},
        {"id": "k05", "section": "concepts", "layout": "content_diagram", "title": "The lever arm",
         "diagram": "d_lever_perp", "minutes": 3,
         "body": [{"text": "Extend the force’s line (its line of action).", "claim": "c_lever"},
                  {"text": "Lever arm $r_{\\perp}$: the shortest distance from the axis to that line.",
                   "claim": "c_lever"},
                  {"eq": "\\tau = F\\,r_{\\perp} \\qquad r_{\\perp} = r\\sin\\theta"},
                  {"text": "A force whose line passes through the axis has zero torque.", "claim": "c_lever"}],
         "notes": "• Discuss: draw the force’s line long, then drop a perpendicular from the axis to it.\n"
                  "• Ask: what is the torque if you push straight at the hinge? (Zero.)\n"
                  "• Simply: only the sideways distance counts."},
        {"id": "k06", "section": "concepts", "layout": "content_diagram", "title": "Which way it turns: the sign",
         "diagram": "d_signs", "minutes": 3,
         "body": [{"text": "Counterclockwise turning: positive torque.", "claim": "c_sign"},
                  {"text": "Clockwise turning: negative torque.", "claim": "c_sign"},
                  {"text": "Keep the same rule for the whole problem."}],
         "notes": "• Discuss: hold a pencil at the centre and flick each end; name each turn.\n"
                  "• Ask: which way do a clock’s hands turn? (Clockwise, so minus.)\n"
                  "• Simply: like a clock is minus, the other way is plus."},
        {"id": "k07", "section": "concepts", "layout": "content", "title": "Second condition: torques balance",
         "minutes": 3,
         "body": [{"text": "Add the torques of all external forces about an axis. The total must be zero:",
                   "claim": "c_second"},
                  {"eq": "\\sum \\tau = 0"},
                  {"text": "Together with the force balance, this keeps the body at rest.", "claim": "c_second"}],
         "notes": "• Discuss: a seesaw with two children balances when the turning effects match.\n"
                  "• Ask: can a light child balance a heavy one? (Yes, by sitting farther out.)\n"
                  "• Simply: the clockwise turning cancels the counterclockwise turning."},
        {"id": "k08", "section": "concepts", "layout": "content", "title": "Any point can be the pivot", "minutes": 3,
         "body": [{"text": "Pivot: the point we measure torques about. We choose it."},
                  {"text": "A body at rest has zero total torque about every point.", "claim": "c_anypivot"},
                  {"text": "Best choice: a point where an unknown force acts. That force then has no torque."}],
         "notes": "• Discuss: today’s example solves the same car twice with two pivots.\n"
                  "• Ask: if a force acts right at the pivot, what is its lever arm? (Zero.)\n"
                  "• Simply: put the pivot on an unknown and it disappears from the equation."},
        {"id": "k09", "section": "concepts", "layout": "content", "title": "Weight and the centre of gravity",
         "minutes": 3,
         "body": [{"text": "Gravity pulls on every bit of a body.", "claim": "c_cg"},
                  {"text": "We replace all of it by one force, the weight $w$, at the centre of gravity (CG).",
                   "claim": "c_cg"},
                  {"text": "Near the Earth the CG is at the centre of mass (CM): book figures say CM.",
                   "claim": "c_cg"}],
         "notes": "• Discuss: balance a ruler on one finger; your finger is under its centre of gravity.\n"
                  "• Ask: where is the CG of a uniform ruler? (At its middle.)\n"
                  "• Simply: treat the weight as one arrow pointing down from one special point."},
        {"id": "k10", "section": "concepts", "layout": "content_diagram", "title": "Tipping over",
         "diagram": "d_tipping", "minutes": 3,
         "body": [{"text": "Area of support: the ground between the outermost wheels or feet."},
                  {"text": "Line straight down from the CG inside it: the body does not tip.", "claim": "c_tip"},
                  {"text": "Line outside it: the weight’s torque tips the body over.", "claim": "c_tip"}],
         "notes": "• Discuss: the loaded truck on a slope tips; the low car beside it does not.\n"
                  "• Ask: why do trucks carry heavy loads low? (A low CG stays over the wheels.)\n"
                  "• Simply: keep the weight’s line over the feet or wheels."},
        {"id": "k11", "section": "concepts", "layout": "content", "title": "How to solve a static problem",
         "minutes": 3,
         "body": [{"text": "Draw a free-body diagram: every external force, where it acts.", "claim": "c_steps"},
                  {"text": "Choose axes and a pivot.", "claim": "c_steps"},
                  {"text": "Write $\\sum F_x = 0$, $\\sum F_y = 0$ and $\\sum \\tau = 0$.", "claim": "c_steps"},
                  {"text": "Solve, then check with a second pivot."}],
         "notes": "• Discuss: three equations, so up to three unknowns in a flat (2D) problem.\n"
                  "• Ask: which step do people skip most? (The diagram.)\n"
                  "• Simply: picture, pivot, equations, solve, check."},

        {"id": "e01", "section": "example", "layout": "content_diagram",
         "title": "Example: where is a car’s centre of gravity?", "diagram": "d_car", "minutes": 3,
         "body": [{"text": f"Wheelbase (front axle to rear axle): $d = {c['ds']}$ m.", "claim": "c_example"},
                  {"text": f"The front wheels carry {c['front_pct']}% of the weight; the rear {c['rear_pct']}%."},
                  {"text": "Find $x$, the distance from the rear axle to the CG."}],
         "notes": "• Discuss: adapted from the book’s Example 12.1. A scale under each axle measures these shares.\n"
                  "• Ask: is the CG nearer the front or the rear? (The front: it carries more.)\n"
                  "• Simply: the heavier end is the end nearer the CG."},
        {"id": "e02", "section": "example", "layout": "content_diagram", "title": "Forces on the car",
         "diagram": "d_car_cg", "minutes": 3,
         "body": [{"text": "The photo’s arrows are the car pushing down on the road."},
                  {"text": "The road pushes back up just as hard: $F_{\\mathrm{F}}$ and $F_{\\mathrm{R}}$."},
                  {"text": "Pivot at the CG: $F_{\\mathrm{R}}$ turns the car counterclockwise (+), "
                           "$F_{\\mathrm{F}}$ clockwise (−), and $w$ not at all."}],
         "notes": "• Discuss: front is on the left. The diagram is drawn to scale with today’s answer.\n"
                  "• Ask: why does w not turn the car about the CG? (Its lever arm is zero.)\n"
                  "• Simply: on the free-body diagram we draw forces ON the car, so the road pushes up."},
        {"id": "e03", "section": "example", "layout": "content", "title": "Solve with the pivot at the CG",
         "minutes": 4,
         "body": [{"text": "Torques about the CG, counterclockwise positive:"},
                  {"eq": f"\\sum \\tau = x\\,({c['rear']}\\,w) - (d - x)({c['front']}\\,w) = 0"},
                  {"text": "Divide by $w$ (it cancels), then put in $d$:"},
                  {"eq": f"{c['rear']}\\,x = {c['front']}\\,({c['ds']} - x)"},
                  {"eq": f"{c['rear']}\\,x + {c['front']}\\,x = {c['front']} \\times {c['ds']}"},
                  {"eq": f"x = {c['xs']}\\;\\mathrm{{m}}", "answer": True}],
         "notes": "• Discuss: one line per step; move all x terms to the left.\n"
                  "• Ask: did we need the car’s weight? (No, w cancelled.)\n"
                  "• Simply: the CG is a bit nearer the front, as we guessed."},
        {"id": "e04", "section": "example", "layout": "content_diagram", "title": "Check: pivot at the front axle",
         "diagram": "d_car_front", "minutes": 4,
         "body": [{"text": "Now $F_{\\mathrm{F}}$ acts at the pivot, so it has no torque:"},
                  {"eq": f"\\sum \\tau = d\\,({c['rear']}\\,w) - (d - x)\\,w = 0"},
                  {"eq": f"x = d - {c['rear']}\\,d = {c['ds']} - {c['rear_d']} = {c['xs']}\\;\\mathrm{{m}}"},
                  {"text": f"Same answer. The CG is {c['d_minus_x']} m behind the front axle."}],
         "notes": "• Discuss: a different pivot, a different equation, the same answer.\n"
                  "• Ask: which pivot was quicker? Why?\n"
                  "• Simply: this is how we check: change the pivot and solve again."},
        {"id": "y01", "section": "example", "layout": "content", "title": "Your turn: balance a seesaw",
         "minutes": 4,
         "body": [{"text": f"Child A ({s['wa']} N) sits {s['ra']} m left of the pivot."},
                  {"text": f"Where must child B ({s['wb']} N) sit, on the right, so the seesaw balances?"},
                  {"text": "Take torques about the pivot. Ignore the board’s own weight.", "level": 1}],
         "notes": "• Discuss: give two minutes; walk around and look for the torque equation.\n"
                  "• Ask: which child turns the seesaw counterclockwise? (A, on the left.)\n"
                  "• Simply: lighter child, longer lever arm."},
        {"id": "y02", "section": "example", "layout": "content", "title": "Your turn: answer", "minutes": 2,
         "body": [{"eq": f"\\sum \\tau = {s['wa']}({s['ra']}) - {s['wb']}\\,r_B = 0"},
                  {"eq": f"r_B = {s['tq']} / {s['wb']}"},
                  {"eq": f"r_B = {s['rb']}\\;\\mathrm{{m}}", "answer": True}],
         "notes": "• Discuss: counterclockwise (A) is plus, clockwise (B) is minus.\n"
                  "• Ask: is B farther out than A? Does that make sense? (Yes; B is lighter.)\n"
                  "• Simply: weight times distance must match on both sides."},

        {"id": "z01", "section": "close", "layout": "summary", "title": "Summary", "minutes": 3,
         "body": [{"text": "At rest: forces balance and torques balance."},
                  {"eq": "\\sum F_x = 0 \\qquad \\sum F_y = 0 \\qquad \\sum \\tau = 0"},
                  {"text": "Torque = force × lever arm; counterclockwise is positive."},
                  {"text": "Any pivot works; pick one on an unknown force."},
                  {"text": "Weight acts at the centre of gravity."}],
         "notes": "• Ask: what are the two conditions? (Forces add to zero; torques add to zero.)\n"
                  "• Discuss: next, section 12.3 uses them on ladders, beams and arms.\n"
                  "• Simply: no sliding, no spinning."},
        {"id": "z02", "section": "close", "layout": "references", "title": "References", "minutes": 1,
         "notes": "• Discuss: text and drawings are our own, from the LibreTexts copy (CC BY 4.0). Two book "
                  "figures are reused with a credit line on their slides; the car example is adapted from "
                  "Example 12.1.\n• Simply: anyone may reuse this book if they credit it."},
    ]
    car = {"d_len": c["d"], "x": c["x"], "front": c["front"], "rear": c["rear"]}
    return finish({
        "schema_version": 1, "spec_version": 2, "course": course(), "week": 12, "tag": f"Section {number(ID)}",
        "title": TITLE, "minutes": 0,
        "outcomes": ["State the two conditions for static equilibrium.", "Give the sign of a torque.",
                     "Explain why any point can be the pivot.", "Locate a centre of gravity from support forces."],
        "sections": [{"id": "intro", "title": "Title and outcomes", "minutes": 0},
                     {"id": "concepts", "title": "Concepts", "minutes": 0},
                     {"id": "example", "title": "Worked example and practice", "minutes": 0},
                     {"id": "close", "title": "Summary and references", "minutes": 0}],
        "slides": slides,
        "claims": [
            claim("c_def", "A rigid body is in equilibrium when its linear and angular accelerations are both zero; "
                           "static equilibrium means it is also at rest."),
            claim("c_first", "First condition: the vector sum of the external forces is zero."),
            claim("c_turn", "Equal and opposite forces acting along different lines can still rotate a body."),
            claim("c_torque", "Torque about an axis is r F sin(theta), in newton-metres."),
            claim("c_lever", "The lever arm is the perpendicular distance from the axis to the line of action; "
                             "a force through the axis has no torque."),
            claim("c_sign", "Counterclockwise torques are taken as positive and clockwise as negative."),
            claim("c_second", "Second condition: the sum of the external torques about any axis is zero."),
            claim("c_anypivot", "In equilibrium, the net torque is zero about any choice of axis."),
            claim("c_cg", "The weight acts at the centre of gravity, which coincides with the centre of mass in a "
                          "uniform gravitational field."),
            claim("c_tip", "A body tips over when the vertical line through its centre of gravity falls outside its "
                           "area of support."),
            claim("c_steps", "Problem-solving steps: free-body diagram, axes and pivot, equilibrium equations, solve."),
            claim("c_example", "Worked example adapted from the book's Example 12.1 (centre of gravity of a car)."),
        ],
        "diagrams": [
            drawing("d_couple", "couple", "A bar pushed up at one end and down at the other with equal forces: "
                                          "the total force is zero, but the bar turns clockwise."),
            drawing("d_lever", "lever_arm", "A wrench turning about axis O: force F acts at point P, a distance r "
                                            "from O, at angle theta to the line OP."),
            drawing("d_lever_perp", "lever_arm", "The same wrench with the force's line of action extended; the "
                                                 "lever arm r-perp is the perpendicular from O to that line.",
                    perp=True),
            drawing("d_signs", "torque_signs", "Left: a bar pushed up at its right end turns counterclockwise, "
                                               "positive. Right: pushed down at its right end, it turns clockwise, "
                                               "negative."),
            figure("d_tipping", ID, "tipping-a.png",
                   "A loaded truck on a slope tips over when the line down from its centre of mass leaves the area "
                   "of support; a low car beside it stays upright.", "12.2.2(a)", "cropped, enlarged"),
            figure("d_car", ID, "car.png",
                   f"A car with a {c['ds']} m wheelbase; {c['front_pct']}% of its weight on the front wheels and "
                   f"{c['rear_pct']}% on the rear.", "12.2.3"),
            drawing("d_car_cg", "two_support_beam",
                    f"The car as a beam, to scale: upward forces {c['front']} w at the front axle and {c['rear']} w "
                    f"at the rear, the weight w down at the CG, {c['xs']} m from the rear axle; pivot at the CG.",
                    pivot="cg", **car),
            drawing("d_car_front", "two_support_beam",
                    "The same beam with the pivot at the front axle.", pivot="front", **car),
        ],
        "references": references(ID),
    })
