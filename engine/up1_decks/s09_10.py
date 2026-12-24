"""9.10 Center of Mass, part 2 (OpenStax 9.6). Our own words and drawings. The hoop is the book's example; the rod,
the shell numbers and the exercise are ours (values marked assumed in assets/up1/data/ch09.json). Integrals are done
with SymPy; every number on a slide is computed below."""

from __future__ import annotations

import math

import sympy as sp

from engine.up1_decks.common import EQ, T, claim, data, drawing, lesson, sf, slide
from engine.up1_decks.common import gnum as g

ID = "9.10"
TITLE = "Center of Mass (Part 2)"
G = data(9)["g"]
TH, X, L, K = sp.symbols("theta x L k", positive=True)


def hoop() -> dict:
    """The book's Example 1: a uniform hoop of radius r, origin at its centre. dm = lambda r dtheta with
    lambda = M / (2 pi r); x_CM = (1/2pi) integral r cos theta, y_CM = (1/2pi) integral r sin theta."""
    return {"ix": sp.latex(sp.integrate(sp.cos(TH), (TH, 0, 2 * sp.pi))),
            "iy": sp.latex(sp.integrate(sp.sin(TH), (TH, 0, 2 * sp.pi)))}


def rod() -> dict:
    """Our own: a uniform rod (lambda constant) along x from 0 to L: x_CM = integral x lambda dx / (lambda L).
    Your turn: lambda = k x; x_CM = integral k x^2 dx / integral k x dx, then L = 3.0 m (assumed)."""
    u = sp.integrate(X, (X, 0, L)) / L
    num, den = sp.integrate(K * X ** 2, (X, 0, L)), sp.integrate(K * X, (X, 0, L))
    nu = sp.simplify(num / den)
    Lv = data(9)["rod_assumed"]["L"]
    return {"u": sp.latex(u), "num": sp.latex(num), "den": sp.latex(den), "nu": sp.latex(nu), "L": sf(Lv, 2),
            "x": sf(float(nu.subs(L, Lv)), 2),
            "up": str(u).replace("*", ""), "np": str(nu).replace("*", "")}


def shell() -> dict:
    """Our own numbers: a shell moving at 20 m/s horizontally at the top of its path, 80 m up, splits into two
    equal halves; one drops straight down from rest. v_CM stays 20 m/s, so the other half moves at
    2 v_CM = 40 m/s. Both fall for t = sqrt(2H/g); the centre of mass lands at v t, the half at 2 v t."""
    s = data(9)["shell_assumed"]
    t = math.sqrt(2 * s["H"] / G)
    v2 = 2 * s["v_top"]
    return {"v": g(s["v_top"]), "H": g(s["H"]), "g": g(G), "v2": g(v2), "t": sf(t, 3), "xc": sf(s["v_top"] * t, 3),
            "x2": sf(v2 * t, 3), "raw": (s["v_top"], s["H"], t)}


def spec() -> dict:
    ho, ro, sh = hoop(), rod(), shell()
    v, H, t = sh["raw"]
    n = 40
    up = [(-v * t * (1 - i / n), H * (1 - (1 - i / n) ** 2)) for i in range(n + 1)]
    cm = [(v * t * i / n, H * (1 - (i / n) ** 2)) for i in range(n + 1)]
    half = [(2 * v * t * i / n, H * (1 - (i / n) ** 2)) for i in range(n + 1)]
    slides = [
        slide("s01", "intro", TITLE, 2, ("for a solid object, the sum becomes an integral; and the centre of mass "
              "keeps moving the same way unless an outside force acts.", "a firework bursts: does the centre of mass "
              "change its path? (No.)", "integral form; steady motion."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("continuous objects, then how the centre of mass moves.", "a uniform rod: where is its centre of "
               "mass? (The middle.)", "sum becomes integral."),
              [T("Find the centre of mass of a continuous object."), T("Use the motion of the centre of mass."),
               T("Explain explosions with it.")]),

        slide("k01", "concepts", "Continuous objects", 3,
              ("cut the object into tiny pieces dm and add them up.", "what is λ for a uniform rod of mass M and "
               "length L? (M/L.)", "Σ becomes ∫."),
              [EQ("\\vec{r}_{\\mathrm{CM}} = \\frac{1}{M}\\int \\vec{r}\\,dm"),
               T("Thin object: linear density $\\lambda = dm/ds$.", "c_int"),
               T("Uniform: $\\lambda$ is constant, so $dm = \\lambda\\,ds$.", "c_int")], diagram="d_hoop"),
        slide("k02", "concepts", "Motion of the centre of mass", 3,
              ("no outside force: the centre of mass coasts.", "a person walks on a boat at rest: does the centre of "
               "mass move? (No; the boat moves back.)", "v_CM fixed when closed."),
              [EQ("M\\vec{v}_{\\mathrm{CM}} = \\sum_j m_j\\vec{v}_j = \\vec{p}_{\\mathrm{tot}}"),
               T("Closed system: $\\vec{v}_{\\mathrm{CM},f} = \\vec{v}_{\\mathrm{CM},i}$.", "c_move"),
               EQ("\\vec{a}_{\\mathrm{CM}} = \\frac{\\vec{F}_{\\mathrm{ext}}}{M}")]),
        slide("k03", "concepts", "Explosions", 2,
              ("the burst is internal: the pieces' forces cancel.", "what is the only outside force on a firework "
               "shell? (Gravity.)", "pieces scatter; CM follows the parabola."),
              [T("Internal forces do not change the centre-of-mass motion.", "c_burst"),
               T("A shell's centre of mass follows the same parabola after it bursts.", "c_burst"),
               T("Each piece is its own projectile.", "c_burst")]),

        slide("e1a", "example", "Example 1: a uniform hoop", 2,
              ("the book's hoop example; origin at the centre.", "guess the answer. (The centre, where there is no "
               "mass.)", "integrate around the ring."),
              [T("A thin uniform hoop has mass $M$ and radius $r$."),
               T("Find its centre of mass.")], diagram="d_hoop"),
        slide("e1b", "example", "Example 1: solution", 3,
              ("dm = λ r dθ and λ = M / 2πr; the M and r cancel.", "is there any mass at the answer? (No.)",
               "integrate cos and sin."),
              [EQ("x = r\\cos\\theta, \\quad y = r\\sin\\theta"),
               EQ("\\lambda = \\frac{M}{2\\pi r}, \\quad dm = \\lambda r\\,d\\theta = \\frac{M}{2\\pi}d\\theta"),
               EQ("x_{\\mathrm{CM}} = \\frac{1}{M}\\int x\\,dm = \\frac{1}{M}\\int_0^{2\\pi} r\\cos\\theta\\,"
                  "\\frac{M}{2\\pi}d\\theta"),
               EQ(f"x_{{\\mathrm{{CM}}}} = \\frac{{r}}{{2\\pi}}\\int_0^{{2\\pi}}\\cos\\theta\\,d\\theta = {ho['ix']}"),
               EQ(f"y_{{\\mathrm{{CM}}}} = \\frac{{r}}{{2\\pi}}\\int_0^{{2\\pi}}\\sin\\theta\\,d\\theta = {ho['iy']}"),
               T("The centre of the hoop.")], diagram="d_hoop"),

        slide("e2a", "example", "Example 2: a uniform rod", 2,
              ("our own example; the rod lies on the x axis from 0 to L.", "where is it? (The middle.)", "∫x dm / M."),
              [T("A thin uniform rod of length $L$ lies along $x$ from 0 to $L$."),
               T("Find its centre of mass.")]),
        slide("e2b", "example", "Example 2: solution", 2,
              ("dm = λ dx and M = λL.", "what if it were thicker at one end? (Shifted to that end.)", "middle."),
              [EQ("dm = \\lambda\\,dx, \\quad M = \\lambda L"),
               EQ(f"x_{{\\mathrm{{CM}}}} = \\frac{{1}}{{\\lambda L}}\\int_0^L x\\,\\lambda\\,dx = {ro['u']}",
                  answer=True)]),

        slide("e3a", "example", "Example 3: a bursting shell", 2,
              ("our own numbers for the book's fireworks example.", f"the other half: faster or slower than "
               f"{sh['v']} m/s? (Faster.)", "v_CM stays the same."),
              [T(f"A shell moves horizontally at {sh['v']} m/s at the top of its path, {sh['H']} m up."),
               T("It splits into two equal halves; one drops straight down from rest."),
               T("Find the other half's velocity, and where each lands.")], diagram="d_shell"),
        slide("e3b", "example", "Example 3: solution", 4,
              ("the burst is internal: v_CM keeps its value; both fall for the same time.", "where does the centre "
               "of mass land? (Where the whole shell would have.)", "v_CM fixed."),
              [EQ(f"2m({sh['v']}) = m(0) + m v_2 \\;\\Rightarrow\\; v_2 = {sh['v2']}\\;\\mathrm{{m/s}}", answer=True),
               EQ(f"t = \\sqrt{{2H/g}} = \\sqrt{{2({sh['H']})/{sh['g']}}} = {sh['t']}\\;\\mathrm{{s}}"),
               EQ(f"x_{{\\mathrm{{CM}}}} = ({sh['v']})({sh['t']}) = {sh['xc']}\\;\\mathrm{{m}}"),
               EQ(f"x_2 = ({sh['v2']})({sh['t']}) = {sh['x2']}\\;\\mathrm{{m}}", answer=True),
               T("Distances from below the burst. The first half lands right under it.")]),

        slide("y01", "example", "Your turn: a tapered rod", 2,
              ("our own exercise: the rod gets heavier toward x = L.", "past the middle or before? (Past.)",
               "∫x dm / ∫dm."),
              [T(f"A rod from 0 to $L$ has density $\\lambda = kx$, with $L$ = {ro['L']} m."),
               T("Find its centre of mass.")]),
        slide("y02", "example", "Your turn: answer", 3,
              ("integrate x dm and dm separately; k cancels.", f"uniform gave {ro['up']}; this gives? ({ro['np']}.)", "∫x dm / ∫dm."),
              [EQ(f"\\int_0^L x(kx)\\,dx = {ro['num']}, \\quad \\int_0^L kx\\,dx = {ro['den']}"),
               EQ(f"x_{{\\mathrm{{CM}}}} = {ro['nu']} = {ro['x']}\\;\\mathrm{{m}}", answer=True)]),

        slide("z01", "close", "Summary", 2,
              ("next: rockets, where the mass changes.", "what changes v_CM? (Only an external force.)",
               "integral; steady CM."),
              [T("$\\vec{r}_{\\mathrm{CM}} = \\frac{1}{M}\\int\\vec{r}\\,dm$."),
               T("Closed: $\\vec{v}_{\\mathrm{CM}}$ stays the same."), T("Bursts do not change the CM path.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text and drawings are our own, from the LibreTexts copy (CC BY 4.0); the hoop and fireworks are the "
               "book's examples; the rod, the shell's numbers and the exercise are ours.",
               "where can you read more? (The section page.)", "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Explain the meaning and usefulness of the concept of center of mass.",
                   "Calculate the center of mass of a given system.",
                   "Apply the center of mass concept in two and three dimensions.",
                   "Calculate the velocity and acceleration of the center of mass."],
                  slides,
                  [claim("c_int", "For a continuous object r_CM = (1/M) integral r dm; for a thin object dm = lambda "
                                  "ds with linear mass density lambda."),
                   claim("c_move", "With no external force the velocity of the center of mass does not change; "
                                   "a_CM = F_ext / M."),
                   claim("c_burst", "Internal forces in an explosion sum to zero, so the center of mass keeps its "
                                    "trajectory; each fragment moves as a projectile.")],
                  [drawing("d_hoop", "hoop", "A thin hoop of radius r; a small piece of mass dm at angle θ."),
                   drawing("d_shell", "graph", "The shell's path (red), the half that keeps going (blue) and the "
                           "centre of mass (dashed); the other half drops straight down.",
                           curves=[["", [p[0] for p in up], [p[1] for p in up], "red"],
                                   ["half 2", [p[0] for p in half], [p[1] for p in half], "blue", n // 2, "left"],
                                   ["half 1", [0, 0], [H, 0], "blue", 1, "right"]],
                           dashed=[[cm[i][0], cm[i][1], cm[i + 1][0], cm[i + 1][1]] for i in range(0, n, 2)],
                           xlabel="$x$", ylabel="$y$", points=[[0, H, "burst", "ink", "left"],
                                                              [v * t, 0, "CM", "grey", "center"]])])
