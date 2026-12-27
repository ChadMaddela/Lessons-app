"""11.3 Magnetic Fields and Lines (University Physics Vol. 2, 11.3). Our own words; the alpha-particle example and the
field sizes are the book's, the exercise is ours, with values in assets/up2/data/ch11.json, and every number on a
slide is computed below. The book writes the velocity of part (b) along i; the -y direction is used."""

from __future__ import annotations

import math

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "11.03"
TITLE = "Magnetic Fields and Lines"


def fields() -> dict:
    f = data(11)["fields"]
    return {"earth": sci(f["earth_T"], 1), "earthG": sf(f["earth_G"], 1), "mag": sf(f["magnet_T"], 1),
            "sup": sf(f["super_T"], 2), "G": sci(f["gauss_T"], 1)}


def alpha() -> dict:
    """The book's alpha particle in B along +z: v along +x, -y, +z, then a general velocity."""
    p = data(11)["alpha"]
    q, b, v = p["q"], p["B"], p["v"]
    vx, vy, vz = p["vd"]
    fx, fy = q * vy * b, -q * vx * b
    ang = math.degrees(math.atan2(abs(fy), abs(fx)))
    k = 10 ** math.floor(math.log10(abs(vx)))
    return {"q": sci(q, 2), "B": sf(b, 2), "v": sci(v, 2), "F": sci(q * v * b, 2),
            "vx": sf(vx / k, 2), "vy": sf(vy / k, 2).replace("-", "−"), "vz": sf(vz / k, 2),
            "k": f"10^{{{round(math.log10(k))}}}",
            "Fx": sci(fx, 2), "Fy": sci(fy, 2), "Fm": sci(math.hypot(fx, fy), 2), "ang": sf(ang, 2)}


def turn() -> dict:
    """Our exercise: a proton at an angle to a uniform field."""
    o, k = data(11)["own"], data(11)["const"]
    f = k["e"] * o["pr_v"] * o["pr_B"] * math.sin(math.radians(o["pr_angle"]))
    return {"v": sci(o["pr_v"], 2), "B": sf(o["pr_B"], 2), "a": sf(o["pr_angle"], 2), "e": sci(k["e"], 4),
            "F": sci(f, 2)}


def spec() -> dict:
    fd, al, ty = fields(), alpha(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a magnetic field pushes on moving charges, sideways to their motion.",
              "does a magnet push on a charge at rest? (No.)", "moving charges feel B."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("the field is defined by the force it puts on a moving charge.", "what three things set the force? "
               "(Charge, speed, field.)", "force, direction, lines."),
              [T("Define the magnetic field from the force on a moving charge."),
               T("Find the direction of the force with the right-hand rule."),
               T("Sketch magnetic field lines.")]),

        slide("k01", "concepts", "Force on a moving charge", 3,
              ("the force is perpendicular to both the velocity and the field.", "when is the force zero? (Charge at "
               "rest, or moving along B.)", "q v cross B."),
              [T("A charge $q$ moving with $\\vec{v}$ in field $\\vec{B}$ feels:", "force"),
               EQ("\\vec{F} = q\\vec{v}\\times\\vec{B}, \\qquad F = qvB\\sin\\theta"),
               T("θ is the angle between $\\vec{v}$ and $\\vec{B}$.", "force"),
               T("Symbols: ⊙ out of the page; ⊗ or × into the page.", "force")], diagram="d_rhr"),
        slide("k02", "concepts", "Units and sizes", 2,
              ("the SI unit is the tesla; the gauss is a smaller unit still in use.", "is Earth's field strong or "
               "weak? (Very weak.)", "tesla; gauss is tiny."),
              [EQ(f"1\\;\\mathrm{{T}} = 1\\;\\frac{{\\mathrm{{N}}}}{{\\mathrm{{A}}\\cdot\\mathrm{{m}}}}, \\qquad "
                  f"1\\;\\mathrm{{G}} = {fd['G']}\\;\\mathrm{{T}}"),
               T(f"Earth's surface: about ${fd['earth']}$ T = {fd['earthG']} G.", "sizes"),
               T(f"Strong permanent magnet: about {fd['mag']} T; superconducting magnet: {fd['sup']} T or more.",
                 "sizes")]),
        slide("k03", "concepts", "Right-hand rule", 3,
              ("point fingers along v, curl them toward B; the thumb gives F for a positive charge.", "and for an "
               "electron? (Opposite way.)", "fingers v, curl to B, thumb F."),
              [T("Right hand: fingers along $\\vec{v}$, curl toward $\\vec{B}$; the thumb points along "
                 "$\\vec{F}$.", "rhr"),
               T("For a negative charge the force is the opposite way.", "rhr")], diagram="d_rhr"),
        slide("k04", "concepts", "Field lines", 3,
              ("field lines show the direction of B; crowding shows strength.", "can two lines cross? (No: B has one "
               "direction at each point.)", "direction and strength."),
              [T("$\\vec{B}$ is tangent to the line; closer lines mean a stronger field.", "lines"),
               T("Lines never cross.", "lines"),
               T("Outside a magnet they run from N to S.", "lines")], diagram="d_bar"),

        slide("e1a", "example", "Example 1: an alpha particle", 1,
              ("the book's example.", "which case gives no force? (Velocity along B.)", "cross product, four "
               "cases."),
              [T(f"$q$ = ${al['q']}$ C moves at ${al['v']}$ m/s in $B$ = {al['B']} T along $+z$."),
               T("Find the force when $\\vec{v}$ is along (a) $+x$, (b) $-y$, (c) $+z$.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("same size whenever v is perpendicular to B; the direction comes from the cross product.",
               "check (a) with your right hand: which way? (−y.)", "qvB, then direction."),
              [EQ(f"F = qvB = ({al['q']})({al['v']})({al['B']}) = {al['F']}\\;\\mathrm{{N}}", answer=True),
               EQ("(a)\\ \\hat{i}\\times\\hat{k} = -\\hat{j}, \\qquad (b)\\ (-\\hat{j})\\times\\hat{k} = -\\hat{i}, "
                  "\\qquad (c)\\ \\hat{k}\\times\\hat{k} = 0"),
               T("(a) along $-y$; (b) along $-x$; (c) zero.", "force"),
               EQ("\\hat{i}\\times\\hat{j} = \\hat{k},\\ \\ \\hat{j}\\times\\hat{k} = \\hat{i},\\ \\ \\hat{k}\\times\\hat{i} = "
                  "\\hat{j}\\ \\ (\\text{reversed order: minus})")]),
        slide("e1c", "example", "Example 1: any velocity", 3,
              ("only the parts of v perpendicular to B matter.", "why does the z-part drop out? (It is along B.)",
               "components."),
              [T(f"(d) $\\vec{{v}}$ = ({al['vx']}, {al['vy']}, {al['vz']}) $\\times {al['k']}$ m/s."),
               EQ(f"\\vec{{F}} = q(v_yB\\,\\hat{{i}} - v_xB\\,\\hat{{j}}) = ({al['Fx']})\\,\\hat{{i}} + "
                  f"({al['Fy']})\\,\\hat{{j}}\\;\\mathrm{{N}}", answer=True),
               EQ(f"F = {al['Fm']}\\;\\mathrm{{N}}, \\quad {al['ang']}^{{\\circ}}\\ \\text{{below the }} -x\\ "
                  "\\text{axis}", answer=True)]),

        slide("y01", "example", "Your turn: a proton", 2,
              ("our own exercise.", "does the angle matter? (Yes: sin theta.)", "q v B sin theta."),
              [T(f"A proton moves at ${ty['v']}$ m/s at {ty['a']}° to a {ty['B']} T field."),
               T(f"Find the size of the magnetic force ($e$ = ${ty['e']}$ C).")]),
        slide("y02", "example", "Your turn: answer", 1,
              ("sin of the angle cuts the force.", "largest force at what angle? (Ninety degrees.)",
               "q v B sin theta."),
              [EQ(f"F = evB\\sin\\theta = ({ty['e']})({ty['v']})({ty['B']})\\sin {ty['a']}^{{\\circ}} = {ty['F']}"
                  "\\;\\mathrm{N}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: what path a charge follows in a magnetic field.", "force on a charge at rest? (Zero.)",
               "F = q v cross B."),
              [T("$\\vec{F} = q\\vec{v}\\times\\vec{B}$; $F = qvB\\sin\\theta$."),
               T("Right-hand rule for direction; reverse for negative charges."),
               T("Field lines: N to S outside, never cross.")], layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); the example and field sizes are the book's; "
               "the exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define the magnetic field based on a moving charge experiencing a force.",
                   "Apply the right-hand rule to determine the direction of a magnetic force on a moving charge.",
                   "Draw magnetic field lines to show the direction and strength of a field."],
                  slides,
                  [claim("force", "A charge q moving with velocity v in a magnetic field B feels F = q v x B, of size "
                                  "qvB sin(theta); there is no force on a charge at rest or moving along B. Diagrams "
                                  "mark vectors out of the page with a dot and into the page with a cross."),
                   claim("sizes", "The SI unit is the tesla, 1 T = 1 N/(A m); the gauss is a ten-thousandth of a "
                                  "tesla; Earth's surface field is about half a gauss, strong permanent magnets about "
                                  "two teslas and superconducting magnets ten teslas or more."),
                   claim("rhr", "Right-hand rule: fingers along v, curled toward B, give the force on a positive "
                                "charge with the thumb; the force on a negative charge is opposite."),
                   claim("lines", "Magnetic field lines are tangent to B, closer where B is stronger, never cross and "
                                  "form closed loops, N to S outside a magnet.")],
                  [drawing("d_rhr", "m_field", "Velocity v and field B at angle theta; the force F points out of the page.",
                           mode="rhr", labels=["$\\vec{v}$", "$\\vec{B}$", "$\\theta$", "$\\vec{F}$"]),
                   drawing("d_bar", "m_field", "A bar magnet and its field lines, leaving N and entering S.",
                           mode="bar")])
