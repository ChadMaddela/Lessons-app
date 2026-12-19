"""Space diagrams for the rigid-body templates, drawn in code (matplotlib) in the slide diagram style."""

from __future__ import annotations

import math
from pathlib import Path

from matplotlib.patches import Circle, Polygon, Rectangle

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c
from engine.figures import hatch


def _dimension(cv: Canvas, x0: float, x1: float, y: float, text: str) -> None:
    cv.line((x0, y), (x1, y), d.GRAPHITE, 1.0)
    for x in (x0, x1):
        cv.line((x, y - 0.08), (x, y + 0.08), d.GRAPHITE, 1.0)
    if x1 - x0 < 1.6:  # too short to hold its label (and under the pin's hatching): label it beside the end
        cv.label((x1 + 0.12, y), text, ANGLE_PT, d.GRAPHITE, ha="left")
    else:
        cv.label(((x0 + x1) / 2, y + 0.2), text, ANGLE_PT, d.GRAPHITE)


def beam(L: float, a: float, P: float, w: float, stem: Path) -> Path:
    """Pin at A, roller at B, point load P at a from A, uniform load w over the whole span."""
    cv = Canvas(6.0, 3.4, origin=(0, 0))
    x0, x1, top, thick = 0.7, 5.3, 1.35, 0.16
    xa = x0 + (x1 - x0) * a / L
    cv.ax.add_patch(Rectangle((x0, top - thick), x1 - x0, thick, facecolor=c(d.MIST), edgecolor=c(d.INK),
                              lw=1.5, zorder=3))
    # supports
    base = top - thick - 0.32
    cv.ax.add_patch(Polygon([(x0, top - thick), (x0 - 0.17, base), (x0 + 0.17, base)], closed=True,
                            facecolor=c(d.WHITE), edgecolor=c(d.INK), lw=1.5, zorder=3))
    hatch(cv, (x0 - 0.3, base), (x0 + 0.3, base), (0, -1))
    cv.ax.add_patch(Circle((x1, top - thick - 0.14), 0.14, facecolor=c(d.WHITE), edgecolor=c(d.INK), lw=1.5,
                           zorder=3))
    hatch(cv, (x1 - 0.3, base), (x1 + 0.3, base), (0, -1))
    cv.label((x0 - 0.45, top - 0.1), "A", LABEL_PT)
    cv.label((x1 + 0.45, top - 0.1), "B", LABEL_PT)
    # uniform load: arrows with a line joining their tails
    udl_top = top + 0.55
    n = 10
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        if abs(x - xa) < 0.3:
            continue
        cv.force((x, udl_top), (x, top + 0.02), d.INK)
    cv.line((x0, udl_top), (x1, udl_top), d.INK, 1.5)
    label_x = (x0 + xa) / 2 if xa - x0 > x1 - xa else (xa + x1) / 2  # in the wider gap, clear of the point load
    cv.label((label_x, udl_top + 0.25), f"{w:g} kN/m", LABEL_PT)
    # point load
    cv.force((xa, udl_top + 0.75), (xa, top + 0.02), d.INK)
    cv.label((xa + 0.15, udl_top + 0.7), f"{P:g} kN", LABEL_PT, ha="left")
    # dimensions
    _dimension(cv, x0, xa, 0.62, f"{a:g} m")
    _dimension(cv, x0, x1, 0.08, f"{L:g} m")
    _, png = cv.save(stem)
    return png


def ladder(L: float, W: float, theta: float, stem: Path) -> Path:
    """Foot A on the floor, top B on a smooth wall at the right, weight W at the middle."""
    cv = Canvas(4.6, 3.9, origin=(0, 0))
    draw_len = min(3.3, 2.95 / math.sin(math.radians(theta)))  # keep the top and its label inside
    wall_x, floor_y = 4.0, 0.45
    th = math.radians(theta)
    A = (wall_x - draw_len * math.cos(th), floor_y)
    B = (wall_x, floor_y + draw_len * math.sin(th))
    hatch(cv, (0.2, floor_y), (wall_x, floor_y), (0, -1))
    hatch(cv, (wall_x, floor_y), (wall_x, B[1] + 0.35), (1, 0))
    cv.line(A, B, d.GRAPHITE, 5.0, z=3)
    mid = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    cv.force(mid, (mid[0], mid[1] - 0.8), d.INK)
    cv.label((mid[0] - 0.2, mid[1] + 0.12), f"{W:g} N", LABEL_PT, ha="right")  # open side, by the arrow's tail
    cv.angle(A, 0, theta, f"{theta:g}°")
    cv.label((A[0] - 0.2, A[1] + 0.2), "A", LABEL_PT)
    cv.label((B[0] - 0.3, B[1] - 0.05), "B", LABEL_PT)
    # length label beside the lower part, offset to the open side
    nx, ny = -math.sin(th), math.cos(th)
    q = (A[0] + 0.25 * (B[0] - A[0]) + 0.4 * nx, A[1] + 0.25 * (B[1] - A[1]) + 0.4 * ny)
    cv.label(q, f"{L:g} m", ANGLE_PT, d.GRAPHITE)
    _, png = cv.save(stem)
    return png
