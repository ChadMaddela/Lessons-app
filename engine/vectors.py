"""Vector diagrams (University Physics chapters 2 and 4), drawn in code. Each drawer takes the picture box and an
output stem and returns (svg, png). `vector_plot` draws vectors to scale from components computed in the deck
module; the other drawers are concept sketches (shapes only, no values read off them)."""

from __future__ import annotations

import math
from pathlib import Path

from matplotlib.patches import FancyArrowPatch

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c

SMALL = ANGLE_PT * 0.85
THIN = "-|>,head_length=7,head_width=2.5"
COLORS = {"blue": d.BLUE, "red": d.CARDINAL, "grey": d.GRAPHITE, "ink": d.INK}


def _arrow(cv: Canvas, a, b, color: str, lw: float = 2.5, dashed: bool = False) -> None:
    cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>,head_length=9,head_width=3.5", mutation_scale=1,
                                    color=c(color), lw=lw, shrinkA=0, shrinkB=0, zorder=4,
                                    linestyle=(0, (4, 3)) if dashed else "-"))


def _thin(cv: Canvas, a, b, color: str = d.GRAPHITE) -> None:
    cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=THIN, mutation_scale=1, color=c(color), lw=1.1,
                                    shrinkA=0, shrinkB=0, zorder=2))


def _side_label(cv: Canvas, a, b, text: str, color: str, side: float = 1.0) -> None:
    """Label beside the middle of arrow a->b, offset to its left (side=1) or right (side=-1)."""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy) or 1.0
    cv.label((mx - side * dy / n * 0.3, my + side * dx / n * 0.3), text, LABEL_PT, color)


def vector_plot(box: d.Box, stem: Path, vecs: list | None = None, mode: str = "chain",
                resultant: list | None = None, axes: list | None = None) -> tuple[Path, Path]:
    """Vectors drawn to scale. vecs = [[label, x, y, colour, side], ...] in any one unit.
    mode "chain": tail to head from the origin; "origin": every vector starts at the origin.
    resultant = [label, colour, side, fraction]: arrow from the origin to the last head (chain mode); its label
    sits beside the point `fraction` of the way along (default 0.5).
    axes = [x name, y name] draws thin axes through the origin (e.g. ["E", "N"])."""
    vecs = vecs or []
    pts, tails, p = [(0.0, 0.0)], [], (0.0, 0.0)
    for _, x, y, *_ in vecs:
        start = p if mode == "chain" else (0.0, 0.0)
        tails.append(start)
        p = (start[0] + x, start[1] + y)
        pts.append(p)
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    w, h = max(xs) - min(xs) or 1.0, max(ys) - min(ys) or 1.0
    k = min((box.width - 1.4) / w, (box.height - 1.3) / h)
    cx, cy = (max(xs) + min(xs)) / 2 * k, (max(ys) + min(ys)) / 2 * k
    cv = Canvas(box.width, box.height, origin=(box.width / 2 - cx, box.height / 2 - cy))
    if axes:
        x0, x1 = min(xs) * k - 0.45, max(xs) * k + 0.45
        y0, y1 = min(ys) * k - 0.45, max(ys) * k + 0.45
        _thin(cv, (x0, 0), (x1, 0))
        _thin(cv, (0, y0), (0, y1))
        cv.label((x1 + 0.05, -0.22), axes[0], SMALL, d.GRAPHITE, ha="right")
        cv.label((0.22, y1 - 0.05), axes[1], SMALL, d.GRAPHITE, ha="left")
    for (label, x, y, *rest), t in zip(vecs, tails):
        colour = COLORS[rest[0]] if rest else d.BLUE
        side = rest[1] if len(rest) > 1 else 1.0
        a, b = (t[0] * k, t[1] * k), ((t[0] + x) * k, (t[1] + y) * k)
        _arrow(cv, a, b, colour)
        if label:
            _side_label(cv, a, b, label, colour, side)
    if resultant and mode == "chain":
        b = (pts[-1][0] * k, pts[-1][1] * k)
        _arrow(cv, (0, 0), b, COLORS[resultant[1]] if len(resultant) > 1 else d.CARDINAL)
        f = resultant[3] if len(resultant) > 3 else 0.5
        _side_label(cv, (0, 0), (2 * f * b[0], 2 * f * b[1]), resultant[0],
                    COLORS[resultant[1]] if len(resultant) > 1 else d.CARDINAL,
                    resultant[2] if len(resultant) > 2 else -1.0)
    cv.ax.plot([0], [0], "o", color=c(d.INK), ms=4, zorder=5)
    return cv.save(stem)


def components(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A vector A at angle theta from +x, with its x and y components drawn dashed."""
    cv = Canvas(box.width, box.height, origin=(1.2, 1.3))
    ax_, ay_ = 3.2, 2.3
    _thin(cv, (-0.4, 0), (box.width - 1.6, 0))
    _thin(cv, (0, -0.4), (0, box.height - 1.7))
    cv.label((box.width - 1.7, -0.25), "$x$", LABEL_PT, d.GRAPHITE)
    cv.label((-0.25, box.height - 1.8), "$y$", LABEL_PT, d.GRAPHITE)
    _arrow(cv, (0, 0), (ax_, 0), d.GRAPHITE, 2.0, dashed=True)
    _arrow(cv, (ax_, 0), (ax_, ay_), d.GRAPHITE, 2.0, dashed=True)
    _arrow(cv, (0, 0), (ax_, ay_), d.CARDINAL)
    cv.label((ax_ / 2, -0.4), "$A_x$", LABEL_PT, d.GRAPHITE)
    cv.label((ax_ + 0.2, ay_ / 2), "$A_y$", LABEL_PT, d.GRAPHITE, ha="left")
    cv.label((ax_ / 2 - 0.3, ay_ / 2 + 0.35), "$\\vec{A}$", LABEL_PT, d.CARDINAL)
    cv.angle((0, 0), 0, math.degrees(math.atan2(ay_, ax_)), "$\\theta$")
    return cv.save(stem)


def scale(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A, 2A (same direction, twice as long) and -A (same length, reversed)."""
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2))
    rows = [("$\\vec{A}$", 0, 1.4, d.BLUE), ("$2\\vec{A}$", 0, 0.2, d.CARDINAL), ("$-\\vec{A}$", 1, -1.0, d.GRAPHITE)]
    for text, rev, y, col in rows:
        n = 2 if text.startswith("$2") else 1
        a, b = (-1.6, y), (-1.6 + 1.5 * n, y)
        if rev:
            a, b = b, a
        _arrow(cv, a, b, col)
        cv.label((2.0, y), text, LABEL_PT, col, ha="left")
    return cv.save(stem)


def parallelogram(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A and B from one point; the diagonal from that point is A + B; the other diagonal is A - B."""
    cv = Canvas(box.width, box.height, origin=(1.0, 1.3))
    a, b = (3.0, 0.6), (0.9, 2.2)
    s = (a[0] + b[0], a[1] + b[1])
    cv.line(a, s, d.STEEL, 1.0, dashed=True)
    cv.line(b, s, d.STEEL, 1.0, dashed=True)
    _arrow(cv, (0, 0), a, d.BLUE)
    _arrow(cv, (0, 0), b, d.BLUE)
    _arrow(cv, (0, 0), s, d.CARDINAL)
    _arrow(cv, b, a, d.GRAPHITE, 2.0)
    cv.label((1.6, 0.05), "$\\vec{A}$", LABEL_PT, d.BLUE)
    cv.label((0.15, 1.3), "$\\vec{B}$", LABEL_PT, d.BLUE)
    cv.label((2.6, 2.25), "$\\vec{A}+\\vec{B}$", LABEL_PT, d.CARDINAL)
    cv.label((2.35, 1.35), "$\\vec{A}-\\vec{B}$", SMALL, d.GRAPHITE, ha="left")
    return cv.save(stem)


def polar(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A point at distance r and angle phi from +x; its x = r cos(phi) and y = r sin(phi)."""
    cv = Canvas(box.width, box.height, origin=(1.3, 1.3))
    px, py = 2.9, 2.1
    _thin(cv, (-0.4, 0), (box.width - 1.7, 0))
    _thin(cv, (0, -0.4), (0, box.height - 1.7))
    cv.line((0, 0), (px, py), d.CARDINAL, 2.0)
    cv.line((px, 0), (px, py), d.GRAPHITE, 1.0, dashed=True)
    cv.line((0, py), (px, py), d.GRAPHITE, 1.0, dashed=True)
    cv.ax.plot([px], [py], "o", color=c(d.CARDINAL), ms=7, zorder=5)
    cv.label((px / 2 - 0.3, py / 2 + 0.3), "$r$", LABEL_PT, d.CARDINAL)
    cv.label((px, -0.35), "$x$", LABEL_PT, d.GRAPHITE)
    cv.label((-0.2, py), "$y$", LABEL_PT, d.GRAPHITE, ha="right")
    cv.angle((0, 0), 0, math.degrees(math.atan2(py, px)), "$\\varphi$")
    return cv.save(stem)


def _oblique(p3) -> tuple[float, float]:
    """3D point (x, y, z) to the page: y to the right, z up, x out of the page drawn down-left."""
    x, y, z = p3
    return (y - 0.55 * x, z - 0.45 * x)


def axes3d(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A right-handed set of axes with unit vectors i, j, k (curl x toward y: the thumb gives z)."""
    cv = Canvas(box.width, box.height, origin=(box.width / 2 - 0.2, box.height / 2 - 0.3))
    for p3, name, unit in (((2.6, 0, 0), "$x$", "$\\hat{i}$"), ((0, 2.4, 0), "$y$", "$\\hat{j}$"),
                           ((0, 0, 2.2), "$z$", "$\\hat{k}$")):
        _thin(cv, (0, 0), _oblique(p3))
        end = _oblique(p3)
        cv.label((end[0] * 1.1 + 0.05, end[1] * 1.1 + 0.1), name, LABEL_PT, d.GRAPHITE)
        u = _oblique(tuple(0.33 * v for v in p3))
        _arrow(cv, (0, 0), u, d.CARDINAL, 2.5)
        cv.label((u[0] + (0.25 if name != "$x$" else -0.3), u[1] + 0.25), unit, LABEL_PT, d.CARDINAL)
    cv.label((0.4, -1.75), "right-handed: $\\hat{i} \\times \\hat{j} = \\hat{k}$", SMALL, d.GRAPHITE)
    return cv.save(stem)


def projection(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A and B with angle phi between them; the shadow of A on B's line is A cos(phi)."""
    cv = Canvas(box.width, box.height, origin=(1.0, 1.4))
    phi = math.radians(38)
    a = (3.0 * math.cos(phi), 3.0 * math.sin(phi))
    _arrow(cv, (0, 0), (4.0, 0), d.BLUE)
    _arrow(cv, (0, 0), a, d.CARDINAL)
    cv.line(a, (a[0], 0), d.GRAPHITE, 1.0, dashed=True)
    cv.line((0, -0.45), (a[0], -0.45), d.GRAPHITE, 2.0)
    cv.label((a[0] / 2, -0.8), "$A\\cos\\varphi$", SMALL, d.GRAPHITE)
    cv.label((4.0, 0.3), "$\\vec{B}$", LABEL_PT, d.BLUE)
    cv.label((a[0] / 2 - 0.3, a[1] / 2 + 0.3), "$\\vec{A}$", LABEL_PT, d.CARDINAL)
    cv.angle((0, 0), 0, 38, "$\\varphi$")
    return cv.save(stem)


def cross(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A and B in a flat plane; A x B stands perpendicular to that plane (right-hand rule)."""
    cv = Canvas(box.width, box.height, origin=(box.width / 2 - 0.3, box.height / 2 - 0.6))
    plane = [_oblique(p) for p in ((2.2, -1.2, 0), (2.2, 2.4, 0), (-1.0, 2.4, 0), (-1.0, -1.2, 0))]
    cv.ax.fill([p[0] for p in plane], [p[1] for p in plane], color=c(d.MIST), zorder=1)
    a, b = _oblique((0, 2.0, 0)), _oblique((1.9, 0.6, 0))
    _arrow(cv, (0, 0), a, d.BLUE)
    _arrow(cv, (0, 0), b, d.BLUE)
    _arrow(cv, (0, 0), (0, 2.2), d.CARDINAL)
    cv.label((a[0] + 0.25, a[1] + 0.2), "$\\vec{B}$", LABEL_PT, d.BLUE)
    cv.label((b[0] - 0.1, b[1] - 0.3), "$\\vec{A}$", LABEL_PT, d.BLUE)
    cv.label((0.25, 2.35), "$\\vec{A} \\times \\vec{B}$", LABEL_PT, d.CARDINAL, ha="left")
    cv.label((0.4, -1.75), "perpendicular to both", SMALL, d.GRAPHITE)
    return cv.save(stem)


DRAWERS = {"vector_plot": vector_plot, "components2": components, "scale": scale, "parallelogram": parallelogram,
           "polar": polar, "axes3d": axes3d, "projection": projection, "cross": cross}
