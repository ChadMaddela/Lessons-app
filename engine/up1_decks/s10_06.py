"""10.6 Calculating Moments of Inertia (OpenStax 10.6). Our own words and drawings. Book values come from
assets/up1/data/ch10.json; every number on a slide is computed below, and every formula is integrated by SymPy."""

from __future__ import annotations

import math

import sympy as sp

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "10.06"
TITLE = "Calculating Moments of Inertia"
G = data(10)["g"]
IU = "\\;\\mathrm{kg}\\cdot\\mathrm{m}^2"
M, L, R, X, Rr, m, d = sp.symbols("M L R x r m d", positive=True)


def formulas() -> dict:
    """I of a thin rod about its centre and its end, and of a thin disk about its centre, by integration; the
    parallel-axis check that the end value equals the centre value plus M (L/2)^2."""
    lam = M / L
    centre = sp.integrate(X ** 2 * lam, (X, -L / 2, L / 2))
    end = sp.integrate(X ** 2 * lam, (X, 0, L))
    sigma = M / (sp.pi * R ** 2)
    disk = sp.integrate(Rr ** 2 * sigma * 2 * sp.pi * Rr, (Rr, 0, R))
    assert sp.simplify(centre + M * (L / 2) ** 2 - end) == 0
    hoop_cyl, solid_cyl = M * R ** 2, sp.Rational(1, 2) * M * R ** 2
    def ml(e) -> str:  # M before L, as written by hand
        return sp.latex(e).replace("L^{2} M", "M L^{2}")
    return {"centre": ml(centre), "end": ml(end), "disk": sp.latex(disk),
            "pa": ml(sp.simplify(centre + M * (L / 2) ** 2)),
            "hoop": sp.latex(hoop_cyl), "hoop_s": sp.latex(sp.simplify(hoop_cyl + M * R ** 2)),
            "solid": sp.latex(solid_cyl), "solid_s": sp.latex(sp.simplify(solid_cyl + M * R ** 2))}


def child() -> dict:
    """The book's Example 1: a 25 kg child 1.0 m from the centre of a 500 kg, 2.0 m radius merry-go-round (a
    uniform disk). I = m_c r_c^2 + (1/2) m_m r_m^2."""
    c = data(10)["child_disk"]
    Ic, Im = c["mc"] * c["rc"] ** 2, 0.5 * c["mm"] * c["rm"] ** 2
    return {"mc": g(c["mc"]), "rc": sf(c["rc"], 2), "mm": g(c["mm"]), "rm": sf(c["rm"], 2), "Ic": g(Ic), "Im": g(Im),
            "I": g(Ic + Im), "frac": c["rc"] / c["rm"]}


def rod_sphere() -> dict:
    """The book's Example 2: a 0.5 m, 2.0 kg rod with a 20.0 cm, 1.0 kg solid sphere at one end. (a) Axis at the
    free end of the rod: rod (1/3) m L^2, sphere (2/5) m r^2 + m (L + r)^2. (b) Axis at the joint: the sphere's
    centre is r from the axis. The book writes 20 kg for the rod in one line (its 0.167 uses 2.0 kg)."""
    s = data(10)["rod_sphere"]
    rod = s["m_rod"] * s["L"] ** 2 / 3
    own = 0.4 * s["m_ball"] * s["r"] ** 2
    fa, fb = s["m_ball"] * (s["L"] + s["r"]) ** 2, s["m_ball"] * s["r"] ** 2
    return {"L": g(s["L"]), "mr": sf(s["m_rod"], 2), "r": sf(s["r"], 2), "rcm": sf(s["r"] * 100, 3),
            "mb": sf(s["m_ball"], 2), "Lr": sf(s["L"] + s["r"], 2), "rod": sf(rod, 3), "own": sf(own, 2),
            "fa": sf(fa, 3), "fb": sf(fb, 2), "Ia": sf(rod + own + fa, 3), "Ib": sf(rod + own + fb, 3),
            "raw": s}


def pendulum() -> dict:
    """The book's Example 3: a 30 cm, 300 g rod pendulum released from rest at 30 degrees. Energy: the centre of
    mass falls (L/2)(1 - cos theta); (1/2)(1/3 m L^2) omega^2 = m g (L/2)(1 - cos theta), so
    omega = sqrt(3 g (1 - cos theta) / L); the mass cancels."""
    p = data(10)["rod_pendulum"]
    c = 1 - math.cos(math.radians(p["deg"]))
    w = math.sqrt(3 * G * c / p["L"])
    return {"L": sf(p["L"], 2), "Lcm": g(p["L"] * 100), "mg": g(p["m"] * 1000), "deg": g(p["deg"]), "g": g(G),
            "c": sf(c, 3), "w": sf(w, 2)}


def spec() -> dict:
    f, ch, rs, pe = formulas(), child(), rod_sphere(), pendulum()
    s = rs["raw"]
    slides = [
        slide("s01", "intro", TITLE, 2, ("for a solid body we add up tiny pieces with an integral.",
              "how could we add up the mass of a rod, bit by bit? (Cut it into tiny pieces.)",
              "sum becomes integral."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("three skills: integrate, shift the axis, add parts.", "which is easier to spin: a rod about its "
               "middle or its end? (The middle.)", "integrate, shift, add."),
              [T("Find I of simple uniform bodies."), T("Use the parallel-axis theorem."),
               T("Find I of a body made of parts.")]),

        slide("k01", "concepts", "From a sum to an integral", 3,
              ("cut the body into tiny pieces dm and add r² dm.", "what is λ for a 2 kg, 1 m rod? (2 kg/m.)",
               "I = ∫r² dm."),
              [EQ("I = \\int r^2\\,dm"),
               T("Rod: $dm = \\lambda\\,dx$, $\\lambda = M/L$.", "c_int"),
               T("Flat plate: $dm = \\sigma\\,dA$, $\\sigma = M/A$.", "c_int")]),
        slide("k02", "concepts", "A thin rod", 3,
              ("the axis decides the limits.", "why is the end value bigger? (More mass far away.)",
               "same rod, two axes."),
              [EQ(f"I_{{\\mathrm{{centre}}}} = \\int_{{-L/2}}^{{L/2}} x^2\\,\\frac{{M}}{{L}}\\,dx = {f['centre']}"),
               EQ(f"I_{{\\mathrm{{end}}}} = \\int_0^L x^2\\,\\frac{{M}}{{L}}\\,dx = {f['end']}")], diagram="d_rod"),
        slide("k03", "concepts", "A thin disk", 3,
              ("cut the disk into thin rings of radius r and width dr.", "ring area? (Circumference × width.)",
               "rings: dA = 2πr dr."),
              [EQ("dm = \\sigma\\,dA = \\frac{M}{\\pi R^2}\\,2\\pi r\\,dr"),
               EQ(f"I = \\int_0^R r^2\\,\\frac{{M}}{{\\pi R^2}}\\,2\\pi r\\,dr = {f['disk']}")], diagram="d_disk"),
        slide("k04", "concepts", "Shifting the axis; adding parts", 3,
              ("know I about the centre of mass? Shift it to any parallel axis.", "check: rod centre to rod end? "
               "(d = L/2 gives ⅓ML².)", "I = I_CM + Md²; add the parts."),
              [EQ("I = I_{\\mathrm{CM}} + Md^2"),
               EQ(f"{f['centre']} + M\\left(\\frac{{L}}{{2}}\\right)^2 = {f['pa']}"),
               T("Parts about one axis: $I = \\sum_i I_i$.", "c_pa")]),

        slide("e1a", "example", "Example 1: a child on a merry-go-round", 2,
              ("the book's playground example; the child is a point mass.", "who adds more to I, the child or "
               "the ride? (The ride.)", "add the two parts."),
              [T(f"A {ch['mc']} kg child sits {ch['rc']} m from the centre of a merry-go-round."),
               T(f"The ride is a uniform disk: {ch['mm']} kg, radius {ch['rm']} m."),
               T("Find the moment of inertia of the two together.")], diagram="d_child"),
        slide("e1b", "example", "Example 1: solution", 2,
              ("point mass mr², disk ½MR², then add.", "where would the child add most? (At the rim.)",
               "parts add."),
              [EQ(f"I_c = m_c r_c^2 = ({ch['mc']})({ch['rc']})^2 = {ch['Ic']}{IU}"),
               EQ(f"I_m = \\tfrac{{1}}{{2}}m_m r_m^2 = \\tfrac{{1}}{{2}}({ch['mm']})({ch['rm']})^2 = {ch['Im']}{IU}"),
               EQ(f"I = {ch['Ic']} + {ch['Im']} = {ch['I']}{IU}", answer=True)], diagram="d_child"),

        slide("e2a", "example", "Example 2: a rod and a sphere", 2,
              ("the book's rod-and-sphere; two different axes.", "which axis gives the larger I? (The free end: "
               "the sphere is far away.)", "rod + sphere, each about the axis."),
              [T(f"A {rs['L']} m, {rs['mr']} kg rod has a {rs['mb']} kg solid sphere, radius {rs['rcm']} cm, at "
                 "one end."),
               T("Find $I$ about an axis through (a) the free end of the rod, (b) the joint.")],
              diagram="d_rs_a"),
        slide("e2b", "example", "Example 2: axis at the free end", 3,
              ("the sphere: its own ⅖mr² plus md², with d from the axis to its centre.", "what is d here? (Rod "
               "length plus sphere radius.)", "parallel axis for the sphere."),
              [EQ(f"I_{{\\mathrm{{rod}}}} = \\tfrac{{1}}{{3}}({rs['mr']})({rs['L']})^2 = {rs['rod']}"),
               EQ(f"d = L + r = {rs['L']} + {rs['r']} = {rs['Lr']}\\;\\mathrm{{m}}"),
               EQ(f"I_{{\\mathrm{{sph}}}} = \\tfrac{{2}}{{5}}({rs['mb']})({rs['r']})^2 + ({rs['mb']})({rs['Lr']})^2 = "
                  f"{rs['own']} + {rs['fa']}"),
               EQ(f"I = {rs['rod']} + {rs['own']} + {rs['fa']} = {rs['Ia']}{IU}", answer=True)]),
        slide("e2c", "example", "Example 2: the second axis", 1,
              ("same body, axis moved to the joint.", "which part is now closer to the axis? (The sphere.)",
               "new axis, new distances."),
              [T("(b) Axis through the joint of rod and sphere.")], diagram="d_rs_b"),
        slide("e2d", "example", "Example 2: axis at the joint", 3,
              ("now the sphere's centre is only r from the axis.", "why is this much smaller? (The sphere is "
               "close to the axis.)", "same parts, new d."),
              [EQ(f"I_{{\\mathrm{{sph}}}} = {rs['own']} + ({rs['mb']})({rs['r']})^2 = {rs['own']} + {rs['fb']}"),
               EQ(f"I = {rs['rod']} + {rs['own']} + {rs['fb']} = {rs['Ib']}{IU}", answer=True)]),

        slide("e3a", "example", "Example 3: a swinging rod", 2,
              ("the book's rod pendulum; it turns about its top end.", "does the mass matter? (No: it cancels.)",
               "energy: U lost = K gained."),
              [T(f"A uniform rod, {pe['Lcm']} cm long and {pe['mg']} g, hangs from one end."),
               T(f"It is released from rest at {pe['deg']}° from the vertical."),
               T("Find its angular velocity at the lowest point.")], diagram="d_swing"),
        slide("e3b", "example", "Example 3: solution", 3,
              ("the centre of mass falls (L/2)(1 − cos θ); the rod turns about its end.", "why ⅓mL²? (Rod about its "
               "end.)", "U lost = ½Iω²."),
              [EQ(f"L = {pe['Lcm']}\\;\\mathrm{{cm}} = {pe['L']}\\;\\mathrm{{m}}, \\quad 1 - \\cos {pe['deg']}^\\circ = {pe['c']}"),
               EQ("mg\\frac{L}{2}(1 - \\cos\\theta) = \\tfrac{1}{2}\\left(\\tfrac{1}{3}mL^2\\right)\\omega^2"),
               EQ("\\omega = \\sqrt{\\frac{3g(1 - \\cos\\theta)}{L}}"),
               EQ(f"\\omega = \\sqrt{{\\frac{{3({pe['g']})({pe['c']})}}{{{pe['L']}}}}} = {pe['w']}\\;\\mathrm{{rad/s}}",
                  answer=True)]),

        slide("y01", "example", "Your turn: a cylinder about its side", 2,
              ("the book's exercise uses a thin-walled cylinder; we also do a solid one.", "how far is the centre "
               "from the new axis? (R.)", "parallel axis, d = R."),
              [T("A cylinder (mass $M$, radius $R$) turns about a line along its surface, parallel to its axis."),
               T("Find $I$ if it is (a) thin-walled, (b) solid.")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("I_CM is MR² for a thin wall, ½MR² for a solid.", "which is larger? (Thin-walled.)", "I_CM + MR²."),
              [EQ(f"(a)\\;\\; I = {f['hoop']} + MR^2 = {f['hoop_s']}", answer=True),
               EQ(f"(b)\\;\\; I = {f['solid']} + MR^2 = {f['solid_s']}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: torque, what makes things start turning.", "how do you move I to a new axis? (Add Md².)",
               "integrate, shift, add."),
              [T("$I = \\int r^2\\,dm$: rod $\\tfrac{1}{12}ML^2$, disk $\\tfrac{1}{2}MR^2$."),
               T("Parallel axis: $I = I_{\\mathrm{CM}} + Md^2$."), T("Parts: add their $I$ about one axis.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the examples are the book's "
               "merry-go-round, rod and sphere, and rod pendulum; the exercise is the book's, with a solid case added.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Calculate the moment of inertia for uniformly shaped, rigid bodies.",
                   "Apply the parallel axis theorem to find the moment of inertia about any axis parallel to one "
                   "already known.",
                   "Calculate the moment of inertia for compound objects."],
                  slides,
                  [claim("c_int", "For a continuous body I = integral of r^2 dm, with dm = lambda dx for a thin rod "
                                  "and dm = sigma dA for a thin plate."),
                   claim("c_pa", "Parallel-axis theorem: I = I_CM + M d^2; for a compound object the moments of "
                                 "inertia of its parts about the same axis add.")],
                  [drawing("d_rod", "rod_axis", "A thin rod turning about its centre; a small piece dm at x.",
                           length=1.0, axis=0.5, dm=[0.8, "$dm$"],
                           ticks=[[0, "$-L/2$"], [0.5, "$0$"], [0.8, "$x$"], [1, "$L/2$"]]),
                   drawing("d_disk", "spinner", "A thin uniform disk of radius R, turning about its centre.",
                           points=[], radius="$R$"),
                   drawing("d_child", "spinner", "The child sits halfway out on the disk.",
                           points=[[ch["frac"], 40, "child"]], radius="$r_m$"),
                   drawing("d_rs_a", "rod_axis", "Axis through the free end of the rod.",
                           length=s["L"], axis=0.0, ball=[s["r"], "sphere"],
                           ticks=[[0, "0"], [s["L"], f"{rs['L']} m"]]),
                   drawing("d_rs_b", "rod_axis", "Axis through the joint of rod and sphere.",
                           length=s["L"], axis=s["L"], ball=[s["r"], "sphere"],
                           ticks=[[0, "0"], [s["L"], f"{rs['L']} m"]]),
                   drawing("d_swing", "swing_rod", "The rod released at θ; its centre of mass, at L/2, drops h.",
                           theta=float(pe["deg"]))])
