"""Concept diagrams for the lesson's explanation slides, drawn fresh in code (never copied from a book).

Each drawer takes the picture placeholder box and an output stem, and returns (svg, png).
Lengths are inches on the slide; text sizes are the slide sizes. Style per docs/DESIGN.md section 7:
known forces Ink, unknown forces Cardinal, reactions Blue, construction lines Steel.
"""

from __future__ import annotations

import math
from pathlib import Path

from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c
from engine.figures import DOT_R, add, block, hatch, u


def _dot(cv: Canvas, p, r: float = DOT_R) -> None:
    cv.ax.add_patch(Circle(p, r, color=c(d.INK), zorder=5))


def _caption(cv: Canvas, p, text: str) -> None:
    cv.label(p, text, ANGLE_PT, d.GRAPHITE)


def _thin_arrow(cv: Canvas, a, b, color: str = d.GRAPHITE) -> None:
    cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>,head_length=9,head_width=3.5", mutation_scale=1,
                                    color=c(color), lw=1.5, shrinkA=0, shrinkB=0, zorder=4))


# ---------- components of a force ----------

def _components(box: d.Box, stem: Path, from_axis: str) -> tuple[Path, Path]:
    cv = Canvas(box.width, box.height, origin=(1.2, 1.5))
    theta = 35 if from_axis == "x" else 30
    dirn = theta if from_axis == "x" else 90 - theta
    length = 3.2
    head = add((0, 0), u(dirn), length)
    cv.line((-0.4, 0), (4.0, 0), d.STEEL, 1.0)
    cv.line((0, -0.4), (0, 3.0), d.STEEL, 1.0)
    cv.label((4.2, 0), "$x$", LABEL_PT, d.GRAPHITE)
    cv.label((0.3, 3.0), "$y$", LABEL_PT, d.GRAPHITE)
    cv.line(head, (head[0], 0), d.STEEL, 1.0, dashed=True)
    cv.line(head, (0, head[1]), d.STEEL, 1.0, dashed=True)
    cv.force((0, 0), (head[0], 0), d.GRAPHITE)
    cv.force((0, 0), (0, head[1]), d.GRAPHITE)
    cv.force((0, 0), head, d.INK)
    cv.label(add(head, (0.3, 0.1)), "$F$", LABEL_PT)
    x_text, y_text = (r"$F\cos\theta$", r"$F\sin\theta$") if from_axis == "x" else (r"$F\sin\theta$", r"$F\cos\theta$")
    cv.label((head[0] / 2, -0.4), x_text, LABEL_PT, d.GRAPHITE)
    cv.label((-0.75, head[1] / 2), y_text, LABEL_PT, d.GRAPHITE)
    if from_axis == "x":
        cv.angle((0, 0), 0, dirn, r"$\theta$")
    else:
        cv.angle((0, 0), dirn, 90, r"$\theta$")
    _dot(cv, (0, 0))
    return cv.save(stem)


def components_x(box, stem):
    return _components(box, stem, "x")


def components_y(box, stem):
    return _components(box, stem, "y")


# ---------- the particle model ----------

def particle(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A ring where three cables meet: every line of action passes through the centre."""
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2 + 0.2))
    r = 0.55
    _ring(cv, (0, 0), r)
    for dirn, reach in ((150, 1.6), (35, 1.6), (270, 0.8)):
        rim = add((0, 0), u(dirn), r)
        cv.line(rim, add(rim, u(dirn), reach), d.INK, 2.0)
        cv.line((0, 0), rim, d.STEEL, 1.0, dashed=True)
    _dot(cv, (0, 0), 0.05)
    _caption(cv, (0, -2.25), "All three lines meet at one point:\nthe ring acts like a single point.")
    return cv.save(stem)


def _ring(cv: Canvas, p, r: float) -> None:
    cv.ax.add_patch(Circle(p, r, facecolor="none", edgecolor=c(d.INK), lw=4.0, zorder=4))


def particle_vs_beam(box: d.Box, stem: Path) -> tuple[Path, Path]:
    cv = Canvas(box.width, box.height, origin=(0, box.height / 2))
    p = (1.3, 0.5)
    for dirn in (140, 40, 270):
        cv.force(p, add(p, u(dirn), 1.0), d.INK)
    _dot(cv, p)
    _caption(cv, (1.3, -1.25), "Ring: forces meet\nat one point.\nUse a particle.")
    x0, x1, y = 3.0, 5.5, 0.5
    cv.ax.add_patch(Rectangle((x0, y - 0.12), x1 - x0, 0.24, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=3))
    cv.force((x0 + 0.1, y - 1.1), (x0 + 0.1, y - 0.14), d.BLUE)
    cv.force((x1 - 0.1, y - 1.1), (x1 - 0.1, y - 0.14), d.BLUE)
    cv.force((x0 + 0.9, y + 1.0), (x0 + 0.9, y + 0.14), d.INK)
    _caption(cv, (4.25, -1.25), "Beam: forces act at\ndifferent points.\nIt can turn.")
    return cv.save(stem)


def couple(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """Two equal, opposite forces on a bar at different points: they add to zero, yet the bar turns."""
    cv = Canvas(box.width, box.height, origin=(0, box.height / 2))
    x0, x1, y = 0.9, 4.1, 0.2
    cv.ax.add_patch(Rectangle((x0, y - 0.12), x1 - x0, 0.24, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=3))
    cv.force((x0 + 0.1, y - 1.3), (x0 + 0.1, y - 0.14), d.INK)
    cv.force((x1 - 0.1, y + 1.3), (x1 - 0.1, y + 0.14), d.INK)
    cv.label((x0 + 0.5, y - 1.0), "$F$", LABEL_PT)
    cv.label((x1 - 0.5, y + 1.0), "$F$", LABEL_PT)
    mid = ((x0 + x1) / 2, y)
    # up at the left end, down at the right end: the bar turns clockwise, so the arrow runs left to right over the top
    cv.ax.add_patch(FancyArrowPatch(add(mid, (-0.75, 0.55)), add(mid, (0.75, 0.55)),
                                    connectionstyle="arc3,rad=-0.45",
                                    arrowstyle="-|>,head_length=9,head_width=3.5", mutation_scale=1,
                                    color=c(d.CARDINAL), lw=2, zorder=4))
    _caption(cv, (2.5, -1.6), "Total force is zero,\nbut the bar turns.")
    return cv.save(stem)


# ---------- equilibrium ----------

def balance(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A hanging lamp: two forces act, and they cancel."""
    cv = Canvas(box.width, box.height, origin=(0, box.height / 2))
    x = 1.3
    hatch(cv, (x - 0.6, 1.9), (x + 0.6, 1.9), (0, 1))
    cv.line((x, 1.9), (x, 0.3), d.INK, 1.5)
    block(cv, (x, 0.3), "lamp")
    _caption(cv, (x, -1.0), "the real lamp")
    fx = 3.9
    _dot(cv, (fx, 0.0))
    cv.force((fx, 0.0), (fx, 1.5), d.INK)
    cv.force((fx, 0.0), (fx, -1.5), d.INK)
    cv.label((fx + 0.4, 1.3), "$T$", LABEL_PT)
    cv.label((fx + 0.45, -1.3), "$W$", LABEL_PT)
    _caption(cv, (fx, -2.05), "equal and opposite:\nthe resultant is zero")
    _thin_arrow(cv, (2.3, 0.0), (3.2, 0.0))
    return cv.save(stem)


# ---------- free-body diagram ----------

def fbd_idea(box: d.Box, stem: Path) -> tuple[Path, Path]:
    cv = Canvas(box.width, box.height, origin=(0, box.height / 2))
    a = (1.3, 0.2)
    hatch(cv, (0.05, 1.6), (2.75, 1.6), (0, 1))
    for dirn in (130, 45):
        end = add(a, u(dirn), (1.6 - a[1]) / math.sin(math.radians(dirn)))
        cv.line(a, end, d.INK, 1.5)
    cv.line(a, (a[0], a[1] - 0.4), d.INK, 1.5)
    block(cv, (a[0], a[1] - 0.4), "W")
    _dot(cv, a)
    _caption(cv, (1.3, -1.6), "1. the real situation")
    _thin_arrow(cv, (2.75, 0.2), (3.35, 0.2))
    p = (4.5, 0.2)
    for dirn, text in ((130, "$T_1$"), (45, "$T_2$")):
        head = add(p, u(dirn), 1.05)
        cv.force(p, head, d.CARDINAL)
        cv.label(add(head, u(dirn), 0.3), text, LABEL_PT, d.CARDINAL)
    cv.force(p, (p[0], p[1] - 1.05), d.INK)
    cv.label((p[0] + 0.35, p[1] - 0.95), "$W$", LABEL_PT)
    _dot(cv, p)
    _caption(cv, (4.5, -1.6), "2. the ring alone,\nwith every force on it")
    return cv.save(stem)


def weight(box: d.Box, stem: Path) -> tuple[Path, Path]:
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2))
    w, h = 1.8, 1.2
    cv.ax.add_patch(Rectangle((-w / 2, 0.2), w, h, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=3))
    g = (0, 0.2 + h / 2)
    _dot(cv, g, 0.06)
    cv.label((0.3, g[1] + 0.2), "G", LABEL_PT)
    cv.force(g, (0, -1.4), d.INK)
    cv.label((0.9, -1.2), "$W = m\\,g$", LABEL_PT)
    cv.line((-2.2, 0.2), (2.2, 0.2), d.STEEL, 1.0, dashed=True)
    _caption(cv, (0, -2.1), "straight down, from the centre of gravity G")
    return cv.save(stem)


def cable_pull(box: d.Box, stem: Path) -> tuple[Path, Path]:
    cv = Canvas(box.width, box.height, origin=(0, box.height / 2))
    a = (1.7, -0.6)
    top = add(a, u(110), 2.4)
    hatch(cv, (top[0] - 0.5, top[1]), (top[0] + 0.5, top[1]), (0, 1))
    cv.line(a, top, d.INK, 1.5)
    _dot(cv, a)
    cv.label((a[0] + 0.35, a[1] - 0.2), "A", LABEL_PT)
    _caption(cv, (1.5, -1.6), "cable fixed at the top")
    _thin_arrow(cv, (2.5, 0.0), (3.1, 0.0))
    p = (4.3, -0.6)
    head = add(p, u(110), 1.6)
    cv.force(p, head, d.CARDINAL)
    cv.label(add(head, (0.35, 0.0)), "$T$", LABEL_PT, d.CARDINAL)
    _dot(cv, p)
    cv.label((p[0] + 0.35, p[1] - 0.2), "A", LABEL_PT)
    _caption(cv, (4.3, -1.6), "the cable pulls A\nalong its own line")
    return cv.save(stem)


def normal_force(box: d.Box, stem: Path) -> tuple[Path, Path]:
    alpha = 30
    run = box.width - 1.3
    rise = run * math.tan(math.radians(alpha))
    cv = Canvas(box.width, box.height, origin=(0.65, box.height / 2 - rise / 2 - 0.1))
    cv.ax.add_patch(Polygon([(0, 0), (run, 0), (run, rise)], closed=True, facecolor=c(d.MIST),
                            edgecolor=c(d.INK), lw=1.5, zorder=2))
    hatch(cv, (-0.3, 0), (run + 0.3, 0), (0, -1))
    along, normal = u(alpha), u(alpha + 90)
    base = add((0, 0), along, 2.0)
    side = 0.75
    corners = [base, add(base, along, side), add(add(base, along, side), normal, side), add(base, normal, side)]
    cv.ax.add_patch(Polygon(corners, closed=True, facecolor=c(d.WHITE), edgecolor=c(d.INK), lw=1.5, zorder=4))
    contact = add(base, along, side / 2)
    cv.force(add(contact, normal, side), add(contact, normal, side + 1.3), d.BLUE)
    cv.line(contact, add(contact, normal, side), d.BLUE, 1.0, dashed=True)
    tip = add(contact, normal, side + 1.3)
    cv.label(add(tip, (-0.3, 0.15)), "$N$", LABEL_PT, d.BLUE)
    _caption(cv, (2.9, -0.55), "N is perpendicular to the surface")
    return cv.save(stem)


# ---------- force triangle and Lami's theorem ----------

def _three_forces(theta_left: float, theta_right: float) -> list[tuple[str, float, float]]:
    """Directions and relative sizes of the two cable tensions and the weight (W = 1), for drawing only."""
    s = math.sin(math.radians(theta_left + theta_right))
    t_ab = math.cos(math.radians(theta_right)) / s
    t_ac = math.cos(math.radians(theta_left)) / s
    return [("$W$", 270.0, 1.0), ("$T_{AC}$", theta_right, t_ac), ("$T_{AB}$", 180 - theta_left, t_ab)]


def force_triangle(box: d.Box, stem: Path) -> tuple[Path, Path]:
    cv = Canvas(box.width, box.height, origin=(0, box.height / 2))
    forces = _three_forces(30, 45)
    p = (1.45, 0.1)
    for text, dirn, _ in forces:
        head = add(p, u(dirn), 0.9)
        cv.force(p, head, d.INK)
        cv.label(add(head, u(dirn), 0.32), text, LABEL_PT)
    _dot(cv, p)
    _caption(cv, (1.3, -1.75), "forces at the ring")
    _thin_arrow(cv, (2.55, 0.1), (3.15, 0.1))
    k = 2.6
    q = (4.0, 1.4)
    for text, dirn, size in forces:
        nxt = add(q, u(dirn), size * k)
        cv.force(q, nxt, d.INK)
        mid = add(q, u(dirn), size * k / 2)
        cv.label(add(mid, u(dirn - 90), 0.32), text, LABEL_PT)
        q = nxt
    _caption(cv, (4.4, -1.75), "tip to tail:\nthe triangle closes")
    return cv.save(stem)


def lami(box: d.Box, stem: Path) -> tuple[Path, Path]:
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2 + 0.1))
    dirs = {"$F_1$": 150.0, "$F_2$": 30.0, "$F_3$": 270.0}
    for text, dirn in dirs.items():
        head = add((0, 0), u(dirn), 1.5)
        cv.force((0, 0), head, d.INK)
        cv.label(add(head, u(dirn), 0.35), text, LABEL_PT)
    cv.angle((0, 0), 30, 150, r"$\gamma$")
    cv.angle((0, 0), 150, 270, r"$\beta$")
    cv.angle((0, 0), 270, 390, r"$\alpha$")
    _dot(cv, (0, 0))
    _caption(cv, (0, -2.45), "each angle sits opposite one force")
    return cv.save(stem)


def third_law(box: d.Box, stem: Path) -> tuple[Path, Path]:
    cv = Canvas(box.width, box.height, origin=(0, box.height / 2))
    a, b = (1.4, 1.2), (4.4, 1.2)
    cv.line(a, b, d.INK, 1.5)
    _dot(cv, a)
    _dot(cv, b)
    cv.label((a[0], a[1] + 0.35), "A", LABEL_PT)
    cv.label((b[0], b[1] + 0.35), "B", LABEL_PT)
    _caption(cv, (2.9, 0.55), "two rings joined by cable AB")
    a2, b2 = (1.4, -0.9), (4.4, -0.9)
    cv.force(a2, (a2[0] + 1.1, a2[1]), d.CARDINAL)
    cv.force(b2, (b2[0] - 1.1, b2[1]), d.CARDINAL)
    _dot(cv, a2)
    _dot(cv, b2)
    cv.label((a2[0] + 0.6, a2[1] + 0.35), "$T_{AB}$", LABEL_PT, d.CARDINAL)
    cv.label((b2[0] - 0.6, b2[1] + 0.35), "$T_{AB}$", LABEL_PT, d.CARDINAL)
    cv.label((a2[0] - 0.35, a2[1]), "A", LABEL_PT)
    cv.label((b2[0] + 0.35, b2[1]), "B", LABEL_PT)
    _caption(cv, (2.9, -1.75), "same size, opposite directions")
    return cv.save(stem)


CONCEPT_DRAWERS = {
    "components_x": components_x,
    "components_y": components_y,
    "particle": particle,
    "particle_vs_beam": particle_vs_beam,
    "couple": couple,
    "balance": balance,
    "fbd_idea": fbd_idea,
    "weight": weight,
    "cable_pull": cable_pull,
    "normal": normal_force,
    "force_triangle": force_triangle,
    "lami": lami,
    "third_law": third_law,
}
