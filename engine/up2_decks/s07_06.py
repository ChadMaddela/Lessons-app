"""7.6 Equipotential Surfaces and Conductors (University Physics Vol. 2, 7.6). Our own words; the equipotential-radius
and parallel-plate examples are the book's (it gives the radii to 2 significant figures, as here), the exercise is
ours, with values in assets/up2/data/ch07.json, and every number on a slide is computed below."""

from __future__ import annotations

from engine.up2_decks.common import EQ, T, claim, data, drawing, lesson, sci, sf, slide

ID = "07.06"
TITLE = "Equipotential Surfaces and Conductors"


def radii() -> dict:
    """The book's example 1: r = kq/V for several potentials around a point charge."""
    c, e = data(7)["const"], data(7)["equip"]
    q = e["q_nC"] * 1e-9
    return {"qn": f"{e['q_nC']}", "q": sci(q, 2), "k": sci(c["k"], 3), "V": [f"{v}" for v in e["V"]],
            "r": [sf(c["k"] * q / v, 2) for v in e["V"]]}


def plates() -> dict:
    """The book's example 2: E = sigma / eps0, Delta V = E l, and the spacing of planes step_V apart."""
    c, p = data(7)["const"], data(7)["plates"]
    e = p["sigma"] / c["eps0"]
    l = p["l_mm"] / 1000
    dv = e * l
    top = int(float(sf(dv, 3)))
    return {"s": sci(p["sigma"], 3), "eps": sci(c["eps0"], 3), "E": sci(e, 3), "l": sf(p["l_mm"], 3),
            "lm": sci(l, 3), "dV": sf(dv, 3), "step": f"{p['step_V']}", "gap": sf(p["step_V"] / e * 1000, 2),
            "labels": [f"{v} V" for v in range(top - p["step_V"], 0, -p["step_V"])], "top": f"{top} V"}


def turn() -> dict:
    """Our exercise: two metal spheres joined by a wire share charge so that q1/R1 = q2/R2."""
    o = data(7)["own"]
    r1, r2, q = o["sph_R1"], o["sph_R2"], o["sph_Q_nC"]
    q1, q2 = round(q * r1 / (r1 + r2), 10), round(q * r2 / (r1 + r2), 10)  # rounded so float noise cannot shift sf
    return {"R1": sf(r1, 3), "R2": sf(r2, 3), "Q": sf(q, 3), "q1": sf(q1, 3), "q2": sf(q2, 3),
            "ratio": sf(r1 / r2, 3)}


def spec() -> dict:
    rd, pl, ty = radii(), plates(), turn()
    slides = [
        slide("s01", "intro", TITLE, 2, ("a contour map joins points of equal height; an equipotential joins "
              "points of equal potential.", "on a contour map, where is the hill steepest? (Where lines are "
              "close.)", "lines of equal V, like contour lines."), layout="title"),
        slide("s02", "intro", "What you will be able to do", 1,
              ("equipotentials and field lines always cross at right angles.", "does moving along a contour line "
               "change your height? (No.)", "same V, no work."),
              [T("Describe equipotential surfaces and lines."),
               T("Relate them to field lines."),
               T("Explain why a conductor is an equipotential.")]),

        slide("k01", "concepts", "Equipotential surfaces", 3,
              ("every point on the surface has the same potential.", "how much work to move a charge along one? "
               "(None.)", "same V everywhere on it."),
              [T("An equipotential surface has the same $V$ at every point.", "c_eq"),
               T("Moving a charge along it takes no work: $W = -q\\,\\Delta V = 0$.", "c_eq"),
               T("Point charge: spheres, $r = kq/V$.", "c_eq")], diagram="d_point"),
        slide("k02", "concepts", "Field lines cross at right angles", 3,
              ("if E had a part along the surface, moving along it would take work.", "close equipotentials mean "
               "strong or weak E? (Strong.)", "E ⟂ equipotentials."),
              [T("$\\vec{E}$ is always at right angles to equipotentials.", "c_perp"),
               T("$\\vec{E}$ points from high $V$ to low $V$.", "c_perp"),
               T("Equipotentials close together: strong field.", "c_perp")]),
        slide("k03", "concepts", "Conductors are equipotentials", 3,
              ("E = 0 inside a conductor at rest, so V does not change anywhere in it.", "what is V of a grounded "
               "conductor? (Zero.)", "whole conductor, one V."),
              [T("A conductor at rest has the same $V$ throughout and on its surface.", "c_cond"),
               T("Charged sphere: $V = kq/R$ inside and on it; $kq/r$ outside.", "c_cond"),
               T("Grounding a conductor fixes its potential at zero.", "c_cond")]),
        slide("k04", "concepts", "Sharp points", 3,
              ("two joined spheres reach the same V; the small one has a much higher charge density.", "why do "
               "lightning rods have sharp tips? (Strong field there.)", "sharp = crowded charge = strong field."),
              [T("Joined by a wire: same $V$, so $q_1/R_1 = q_2/R_2$.", "c_points"),
               T("Smaller radius: more charge per area, stronger field.", "c_points"),
               T("Charge crowds at sharp points of a conductor.", "c_points")], diagram="d_spheres"),

        slide("e1a", "example", "Example 1: equipotentials of a point charge", 1,
              ("the book's example.", "lower V: closer or farther? (Farther.)", "r = kq/V."),
              [T(f"A +{rd['qn']} nC charge sits at the origin."),
               T(f"Find the radii of the {rd['V'][0]}, {rd['V'][1]}, {rd['V'][2]} and {rd['V'][3]} V "
                 "equipotentials.")]),
        slide("e1b", "example", "Example 1: solution", 3,
              ("halving V doubles r.", "why are the lines farther apart further out? (E is weaker there.)",
               "r = kq/V."),
              [EQ(f"r = \\frac{{kq}}{{V}} = \\frac{{({rd['k']})({rd['q']})}}{{{rd['V'][0]}}} = {rd['r'][0]}"
                  "\\;\\mathrm{m}", answer=True),
               T(f"{rd['V'][1]} V: {rd['r'][1]} m. {rd['V'][2]} V: {rd['r'][2]} m. {rd['V'][3]} V: {rd['r'][3]} m.")]),
        slide("e2a", "example", "Example 2: parallel plates", 1,
              ("the book's example.", "where are the equipotentials? (Flat planes parallel to the plates.)",
               "E first, then ΔV."),
              [T(f"Two plates carry $\\pm{pl['s']}$ C/m² and are {pl['l']} mm apart."),
               T("Find $E$, the voltage, and how far apart planes "
                 f"{pl['step']} V apart are.")], diagram="d_plates_q"),
        slide("e2b", "example", "Example 2: solution", 3,
              ("a uniform field: equal steps in V are equal distances.", "how many equal steps fit? (Five.)",
               "σ/ε₀, then El."),
              [T("From chapter 6: $E = \\sigma/\\varepsilon_0$, with $\\varepsilon_0 = 8.85\\times 10^{-12}$ C²/(N·m²)."),
               EQ(f"E = \\frac{{\\sigma}}{{\\varepsilon_0}} = \\frac{{{pl['s']}}}{{{pl['eps']}}} = {pl['E']}"
                  "\\;\\mathrm{V/m}", answer=True),
               EQ(f"\\Delta V = Ed = ({pl['E']})({pl['lm']}) = {pl['dV']}\\;\\mathrm{{V}}", answer=True),
               T(f"Planes {pl['step']} V apart: $\\Delta V/E$ = {pl['gap']} mm.")]),

        slide("y01", "example", "Your turn: two joined spheres", 2,
              ("our own exercise.", "which sphere gets more charge? (The big one.)", "same V: q/R equal."),
              [T(f"Metal spheres of radius {ty['R1']} m and {ty['R2']} m are far apart, joined by a thin wire."),
               T(f"They share {ty['Q']} nC. Find each charge. Which has more charge per area?")]),
        slide("y02", "example", "Your turn: answer", 2,
              ("charge splits in proportion to radius.", "how many times bigger is σ on the small one? (Ratio of "
               "the radii.)", "q ∝ R, σ ∝ 1/R."),
              [EQ("\\frac{q_1}{R_1} = \\frac{q_2}{R_2},\\; q_1 + q_2 = Q \\;\\Rightarrow\\; "
                  "q_1 = Q\\frac{R_1}{R_1 + R_2}"),
               T(f"$q_1$ = {ty['q1']} nC, $q_2$ = {ty['q2']} nC."),
               T(f"The small sphere has {ty['ratio']} times the charge per area.")]),

        slide("z01", "close", "Summary", 2,
              ("next: uses of electrostatics.", "angle between E and an equipotential? (Ninety degrees.)",
               "equal V, right angles, conductors one V."),
              [T("Equipotentials: same $V$; no work to move along them."),
               T("$\\vec{E}$ is at right angles to them, pointing to lower $V$."),
               T("A conductor at rest is one equipotential; charge crowds at sharp points.")],
              layout="summary"),
        slide("z02", "close", "References", 1,
              ("text is our own, from the LibreTexts copy (CC BY 4.0); examples 1 and 2 are the book's; the "
               "exercise is ours.", "where can you read more? (The section page.)",
               "anyone may reuse this book if they credit it."),
              layout="references"),
    ]
    return lesson(ID, TITLE,
                  ["Define equipotential surfaces and equipotential lines.",
                   "Explain the relationship between equipotential lines and electric field lines.",
                   "Map equipotential lines for one or two point charges.",
                   "Describe the potential of a conductor.",
                   "Compare and contrast equipotential lines and elevation lines on topographic maps."],
                  slides,
                  [claim("c_eq", "An equipotential surface has the same potential everywhere; no work is done "
                                 "moving a charge along it; for a point charge they are spheres r = kq/V."),
                   claim("c_perp", "Field lines are perpendicular to equipotentials and point toward lower "
                                   "potential; close spacing means a strong field."),
                   claim("c_cond", "A conductor in electrostatic equilibrium is an equipotential; a charged sphere "
                                   "has V = kq/R inside and kq/r outside; grounding sets V = 0."),
                   claim("c_points", "Conductors joined by a wire reach equal potential, q1/R1 = q2/R2, so charge "
                                     "density and field are largest where the radius of curvature is smallest.")],
                  [drawing("d_point", "e_equip", "A + charge: field lines (grey) and equipotentials (dashed); "
                           "radii in proportion.", mode="point", labels=[f"{v} V" for v in rd["V"][:3]],
                           radii=[1 / float(v) for v in rd["V"][:3]]),
                   drawing("d_spheres", "e_equip", "Two metal spheres joined by a wire: same V; the big one holds "
                           "more charge, the small one more per area.", mode="spheres"),
                   drawing("d_plates_q", "e_equip", "Example 2: equipotential planes between the plates.",
                           mode="plates", labels=["", "", "", ""], left="+ plate", right="− plate"),
                   drawing("d_plates", "e_equip", f"Example 2: equipotential planes every {pl['step']} V between "
                           "the plates.", mode="plates", labels=pl["labels"], left=pl["top"], right="0 V")])
