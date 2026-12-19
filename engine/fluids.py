"""Concept diagrams for fluid mechanics (University Physics chapter 14), drawn in code. Each drawer takes the
picture box and an output stem and returns (svg, png). Shapes only: no values are read off these drawings."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c
from engine.figures import hatch
from engine.gravity import SMALL, _dim

ARROW = "-|>,head_length=6,head_width=2.5"


def _canvas(box: d.Box, dy: float = 0.0) -> Canvas:
    return Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2 + dy))


def _fill(cv: Canvas, pts, color: str = d.WATER, z: float = 1) -> None:
    cv.ax.add_patch(Polygon(pts, closed=True, facecolor=c(color), edgecolor="none", zorder=z))


def _rect(cv: Canvas, x0: float, y0: float, x1: float, y1: float, color: str = d.WATER, z: float = 1) -> None:
    _fill(cv, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color, z)


def _wall(cv: Canvas, pts, lw: float = 1.75, color: str = d.INK, z: float = 4) -> None:
    cv.ax.plot([p[0] for p in pts], [p[1] for p in pts], color=c(color), lw=lw, solid_joinstyle="miter",
               solid_capstyle="butt", zorder=z)


def _surface(cv: Canvas, x0: float, x1: float, y: float) -> None:
    cv.line((x0, y), (x1, y), d.BLUE, 1.5, z=3)


def _arrow(cv: Canvas, a, b, color: str = d.BLUE, lw: float = 1.5) -> None:
    cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=ARROW, mutation_scale=1, color=c(color), lw=lw,
                                    shrinkA=0, shrinkB=0, zorder=5))


def _block(cv: Canvas, x0: float, y0: float, x1: float, y1: float, fill: str = d.MIST) -> None:
    cv.ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=c(fill), edgecolor=c(d.INK), lw=1.5,
                              zorder=3))


def _dot(cv: Canvas, xy) -> None:
    cv.ax.plot([xy[0]], [xy[1]], "o", color=c(d.INK), ms=5, zorder=6)


def phases(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """Particles in a solid (fixed places), a liquid (touching but free to slide) and a gas (far apart, moving)."""
    cv = _canvas(box)
    w, h, gap, r, y0 = 1.6, 1.8, 0.22, 0.13, -0.7
    liquid = [(-0.52, 0), (-0.26, 0), (0.0, 0), (0.26, 0), (0.52, 0), (-0.39, 0.25), (-0.12, 0.24), (0.15, 0.26),
              (0.42, 0.24), (-0.5, 0.5), (-0.2, 0.49), (0.32, 0.5)]
    gas = [((-0.45, 0.35), (0.3, 0.25)), ((0.35, 0.55), (-0.25, 0.3)), ((0.45, 1.35), (0.1, -0.35)),
           ((-0.35, 1.15), (0.35, 0.1)), ((0.0, 0.85), (-0.3, -0.25)), ((-0.5, 1.55), (0.3, -0.15))]
    for k, name in enumerate(("solid", "liquid", "gas")):
        cx = (k - 1) * (w + gap)
        cv.ax.add_patch(Rectangle((cx - w / 2, y0), w, h, fill=False, edgecolor=c(d.GRAPHITE), lw=1.0, zorder=2))
        if name == "solid":
            pts = [(cx + (i - 1.5) * 0.27, y0 + 0.35 + j * 0.27) for i in range(4) for j in range(4)]
        elif name == "liquid":
            pts = [(cx + x, y0 + r + 0.03 + y) for x, y in liquid]
        else:
            pts = [(cx + x, y0 + y) for (x, y), _ in gas]
        for p in pts:
            cv.ax.add_patch(Circle(p, r, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.2, zorder=3))
        if name == "gas":
            for (x, y), (vx, vy) in gas:
                a = (cx + x + vx * 0.5, y0 + y + vy * 0.5)
                _arrow(cv, a, (a[0] + vx * 0.9, a[1] + vy * 0.9), d.GRAPHITE, 1.0)
        cv.label((cx, y0 - 0.35), name, LABEL_PT)
    return cv.save(stem)


def pressure_area(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """The same force on a large area and on a small area: the small area gets the larger pressure."""
    cv = _canvas(box)
    g = -0.9
    for cx, half, text in ((-1.4, 0.8, "large area\nlow pressure"), (1.4, 0.12, "small area\nhigh pressure")):
        hatch(cv, (cx - 1.1, g), (cx + 1.1, g), (0, -1))
        _block(cv, cx - half, g, cx + half, g + 0.3)
        cv.force((cx, 1.5), (cx, g + 0.3), d.CARDINAL)
        cv.label((cx + 0.25, 0.9), "$F$", LABEL_PT, ha="left")
        cv.label((cx, g - 0.75), text, SMALL, d.GRAPHITE)
    cv.label((0, 2.05), "same force on each", SMALL, d.GRAPHITE)
    return cv.save(stem)


def depth_column(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """An open tank: air pushes on the surface with p0; at depth h the pressure is p0 + rho g h, in every
    direction."""
    cv = _canvas(box)
    x0, x1, yb, yt, ys = -1.5, 1.5, -2.0, 1.5, 0.9
    _rect(cv, x0, yb, x1, ys)
    _surface(cv, x0, x1, ys)
    _wall(cv, [(x0, yt), (x0, yb), (x1, yb), (x1, yt)])
    for x in (-0.9, -0.3):
        _arrow(cv, (x, 1.85), (x, ys + 0.04), d.GRAPHITE, 1.5)
    cv.label((0.0, 1.55), "$p_0$ (air)", ANGLE_PT, d.GRAPHITE, ha="left")
    pt = (0.5, -0.8)
    _dot(cv, pt)
    for ux, uy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        _arrow(cv, (pt[0] + ux * 0.6, pt[1] + uy * 0.6), (pt[0] + ux * 0.12, pt[1] + uy * 0.12))
    _dim(cv, (-0.7, ys), (-0.7, pt[1]), "$h$", off=(-0.25, 0.0))
    cv.line((-0.7, pt[1]), (pt[0] - 0.65, pt[1]), d.GRAPHITE, 0.8, dashed=True)
    cv.label((0.0, -1.6), "$p = p_0 + \\rho g h$", LABEL_PT, d.BLUE)
    cv.label((0.0, -2.35), "pushes equally in every direction", SMALL, d.GRAPHITE)
    return cv.save(stem)


def vessels(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """Connected vessels of different shapes fill to the same level: pressure depends only on depth."""
    cv = _canvas(box)
    lvl, top, yb, yp = 0.6, 1.3, -1.9, -1.5

    def at(a, b, y):  # x on the wall from a to b at height y
        return a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1])

    v2l, v2r = ((-0.35, yp), (-1.2, top)), ((0.35, yp), (1.2, top))
    v3l, v3r = ((1.6, yp), (2.2, top)), ((2.05, yp), (2.65, top))
    _rect(cv, -2.6, yb, 2.6, yp)
    _rect(cv, -2.4, yp - 0.01, -1.9, lvl)
    _fill(cv, [(-0.35, yp - 0.01), (0.35, yp - 0.01), (at(*v2r, lvl), lvl), (at(*v2l, lvl), lvl)])
    _fill(cv, [(1.6, yp - 0.01), (2.05, yp - 0.01), (at(*v3r, lvl), lvl), (at(*v3l, lvl), lvl)])
    for xl, xr in ((-2.4, -1.9), (at(*v2l, lvl), at(*v2r, lvl)), (at(*v3l, lvl), at(*v3r, lvl))):
        _surface(cv, xl, xr, lvl)
    _wall(cv, [(-2.4, top), (-2.4, yp), (-2.6, yp), (-2.6, yb), (2.6, yb), (2.6, yp), (2.05, yp), (2.65, top)])
    _wall(cv, [(-1.9, top), (-1.9, yp), (-0.35, yp), (-1.2, top)])
    _wall(cv, [(1.2, top), (0.35, yp), (1.6, yp), (2.2, top)])
    cv.line((-2.75, lvl), (2.8, lvl), d.GRAPHITE, 0.8, dashed=True)
    cv.label((0.0, -2.3), "same level in every shape", SMALL, d.GRAPHITE)
    return cv.save(stem)


def dam(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """Water pushes on a dam; the push grows steadily with depth, so the arrows form a triangle."""
    cv = _canvas(box)
    face, ys, yb = 0.9, 1.2, -1.8
    _rect(cv, -2.8, yb, face, ys)
    _surface(cv, -2.8, face, ys)
    _fill(cv, [(face, yb), (2.3, yb), (1.5, 1.7), (face, 1.7)], d.MIST, 3)
    _wall(cv, [(face, 1.7), (face, yb)], 1.5)
    _wall(cv, [(face, 1.7), (1.5, 1.7), (2.3, yb)], 1.5)
    hatch(cv, (-2.8, yb), (2.6, yb), (0, -1))
    k, depth = 0.4, ys - yb
    for frac in (0.2, 0.4, 0.6, 0.8, 1.0):
        y = ys - frac * depth
        cv.force((face - k * frac * depth, y + (0.12 if frac == 1.0 else 0)),
                 (face, y + (0.12 if frac == 1.0 else 0)), d.BLUE)
    cv.line((face, ys), (face - k * depth, yb), d.GRAPHITE, 0.8, dashed=True)
    _dim(cv, (-2.4, ys), (-2.4, yb), "$h$", off=(0.25, 0.0))
    cv.label((1.45, 0.2), "dam", SMALL, d.GRAPHITE)
    cv.label((-1.3, 0.75), "water", SMALL, d.BLUE)
    cv.label((0.0, -2.3), "deeper: bigger push", SMALL, d.GRAPHITE)
    return cv.save(stem)


def _u_walls(cv: Canvas, xl0: float, xl1: float, xr0: float, xr1: float, yb: float, yi: float, top_l: float,
             top_r: float) -> None:
    """A U-tube: outer wall through the bottom yb, inner wall through yi."""
    _wall(cv, [(xl0, top_l), (xl0, yb), (xr1, yb), (xr1, top_r)])
    _wall(cv, [(xl1, top_l), (xl1, yi), (xr0, yi), (xr0, top_r)])


def manometer(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """An open-tube manometer: gas at pressure p on the left, air on the open right; the liquid stands h higher
    on the right when p is above atmospheric."""
    cv = _canvas(box)
    xl0, xl1, xr0, xr1, yb, yi = -0.6, -0.3, 0.9, 1.2, -1.9, -1.6
    y_left, y_right = -0.6, 0.6
    cv.ax.add_patch(Circle((-1.85, 0.2), 0.65, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.75, zorder=3))
    cv.label((-1.85, 0.2), "gas $p$", ANGLE_PT)
    _rect(cv, -1.25, 0.05, xl1, 0.35, d.MIST, 2)
    _wall(cv, [(-1.22, 0.35), (xl1, 0.35)])
    _wall(cv, [(-1.22, 0.05), (xl0, 0.05)])
    _rect(cv, xl0, y_left, xl1, 0.35, d.MIST, 2)
    _rect(cv, xl0, yb, xl1, y_left)
    _rect(cv, xl0, yb, xr1, yi)
    _rect(cv, xr0, yi - 0.01, xr1, y_right)
    _surface(cv, xl0, xl1, y_left)
    _surface(cv, xr0, xr1, y_right)
    _wall(cv, [(xl0, 0.05), (xl0, yb), (xr1, yb), (xr1, 1.8)])
    _wall(cv, [(xl1, 0.35), (xl1, yi), (xr0, yi), (xr0, 1.8)])
    cv.line((xl1, y_left), (1.75, y_left), d.GRAPHITE, 0.8, dashed=True)
    cv.line((xr1, y_right), (1.75, y_right), d.GRAPHITE, 0.8, dashed=True)
    _dim(cv, (1.6, y_left), (1.6, y_right), "$h$", off=(0.25, 0.0))
    cv.label((1.05, 2.1), "open: $p_{atm}$", ANGLE_PT, d.GRAPHITE)
    cv.label((0.3, -1.25), "liquid $\\rho$", SMALL, d.BLUE)
    cv.label((0.0, -2.35), "$p - p_{atm} = \\rho g h$", LABEL_PT, d.BLUE)
    return cv.save(stem)


def barometer(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A mercury barometer: air pushes on the open dish and holds up a column of height h; above it is nearly
    empty."""
    cv = _canvas(box)
    ys, top, col = -1.5, 2.0, 1.0
    _rect(cv, -2.0, -2.0, 2.0, ys, d.MIST)
    _rect(cv, -0.25, ys - 0.01, 0.25, col, d.MIST)
    cv.line((-2.0, ys), (-0.25, ys), d.GRAPHITE, 1.5, z=3)
    cv.line((0.25, ys), (2.0, ys), d.GRAPHITE, 1.5, z=3)
    cv.line((-0.25, col), (0.25, col), d.GRAPHITE, 1.5, z=3)
    _wall(cv, [(-2.0, -1.15), (-2.0, -2.0), (2.0, -2.0), (2.0, -1.15)])
    _wall(cv, [(-0.25, -1.85), (-0.25, top), (0.25, top), (0.25, -1.85)])
    for x in (-1.4, 1.1):
        _arrow(cv, (x, -0.6), (x, ys + 0.03), d.GRAPHITE, 1.5)
    cv.label((1.25, -0.4), "$p_{atm}$", ANGLE_PT, d.GRAPHITE, ha="left")
    cv.label((0.45, 1.55), "nearly empty: $p \\approx 0$", SMALL, d.GRAPHITE, ha="left")
    cv.line((-0.85, col), (-0.25, col), d.GRAPHITE, 0.8, dashed=True)
    _dim(cv, (-0.7, ys), (-0.7, col), "$h$", off=(-0.25, 0.0))
    cv.label((0.9, -1.75), "mercury", SMALL, d.GRAPHITE)
    cv.label((0.0, -2.35), "$p_{atm} = \\rho g h$", LABEL_PT, d.BLUE)
    return cv.save(stem)


def two_liquids(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A U-tube holding liquid 1, with a lighter liquid 2 poured on the right: measured from the interface level,
    rho1 h1 = rho2 h2."""
    cv = _canvas(box)
    xl0, xl1, xr0, xr1, yb, yi, top = -1.5, -0.9, 0.9, 1.5, -2.0, -1.4, 1.9
    y_int, y1, y2 = -0.5, 0.9, 1.1
    _rect(cv, xl0, yb, xl1, y1)
    _rect(cv, xl0, yb, xr1, yi)
    _rect(cv, xr0, yi - 0.01, xr1, y_int)
    _rect(cv, xr0, y_int, xr1, y2, d.MIST)
    _surface(cv, xl0, xl1, y1)
    cv.line((xr0, y2), (xr1, y2), d.GRAPHITE, 1.5, z=3)
    cv.line((xr0, y_int), (xr1, y_int), d.BLUE, 1.5, z=3)
    _u_walls(cv, xl0, xl1, xr0, xr1, yb, yi, top, top)
    cv.line((-2.0, y_int), (2.0, y_int), d.GRAPHITE, 0.8, dashed=True)
    cv.line((-2.0, y1), (xl0, y1), d.GRAPHITE, 0.8, dashed=True)
    cv.line((xr1, y2), (2.0, y2), d.GRAPHITE, 0.8, dashed=True)
    _dim(cv, (-1.85, y_int), (-1.85, y1), "$h_1$", off=(-0.32, 0.0))
    _dim(cv, (1.85, y_int), (1.85, y2), "$h_2$", off=(0.32, 0.0))
    cv.label((-1.2, -0.9), "$\\rho_1$", LABEL_PT, d.BLUE)
    cv.label((1.2, 0.3), "$\\rho_2$", LABEL_PT)
    cv.label((0.0, -2.35), "$\\rho_1 h_1 = \\rho_2 h_2$", LABEL_PT, d.BLUE)
    return cv.save(stem)


def hydraulic(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A hydraulic press: a small force F1 on a small piston A1 holds up a large force F2 on a large piston A2."""
    cv = _canvas(box)
    s0, s1, b0, b1, yb, yi = -2.2, -1.6, 0.0, 2.4, -1.9, -1.4
    ps = pb = 0.1  # both pistons at the same height, as the formula assumes
    _rect(cv, s0, yb, s1, ps)
    _rect(cv, s0, yb, b1, yi)
    _rect(cv, b0, yi - 0.01, b1, pb)
    _block(cv, s0 + 0.03, ps, s1 - 0.03, ps + 0.25, d.STEEL)
    _block(cv, b0 + 0.03, pb, b1 - 0.03, pb + 0.25, d.STEEL)
    _wall(cv, [(s0, 1.4), (s0, yb), (b1, yb), (b1, 1.0)])
    _wall(cv, [(s1, 1.4), (s1, yi), (b0, yi), (b0, 1.0)])
    cv.force((-1.9, 2.2), (-1.9, ps + 0.25), d.CARDINAL)
    cv.label((-1.45, 1.8), "$F_1$", LABEL_PT, ha="left")
    cv.force((1.2, pb + 0.25), (1.2, 1.9), d.CARDINAL)
    cv.label((1.5, 1.4), "$F_2$", LABEL_PT, ha="left")
    cv.label((-1.9, -0.45), "$A_1$", ANGLE_PT)
    cv.label((1.2, -0.75), "$A_2$", ANGLE_PT)
    cv.label((0.1, -2.35), "same pressure: $F_1/A_1 = F_2/A_2$", ANGLE_PT, d.BLUE)
    return cv.save(stem)


def buoyancy(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A block under water: the water pushes up on the bottom harder than down on the top, because the bottom is
    deeper. The side pushes cancel."""
    cv = _canvas(box)
    ys = 1.3
    _rect(cv, -2.3, -2.1, 2.3, ys)
    _surface(cv, -2.3, 2.3, ys)
    _wall(cv, [(-2.3, 1.7), (-2.3, -2.1), (2.3, -2.1), (2.3, 1.7)])
    x0, x1, y0, y1 = -0.75, 0.75, -1.0, 0.2
    _block(cv, x0, y0, x1, y1)
    for x in (-0.35, 0.35):
        cv.force((x, y1 + 0.4), (x, y1), d.BLUE)
        cv.force((x, y0 - 0.95), (x, y0), d.BLUE)
    for y in (-0.15, -0.65):
        cv.force((x0 - 0.65, y), (x0, y), d.BLUE)
        cv.force((x1 + 0.65, y), (x1, y), d.BLUE)
    cv.label((0.55, 0.85), "small push", SMALL, d.BLUE, ha="left")
    cv.label((0.55, -1.75), "big push", SMALL, d.BLUE, ha="left")
    cv.label((0.0, -2.4), "net push is up: the buoyant force", SMALL, d.GRAPHITE)
    return cv.save(stem)


def floating(box: d.Box, stem: Path, fraction: float = 0.6) -> tuple[Path, Path]:
    """A floating block with `fraction` of its height under water: the buoyant force F_B balances the weight w."""
    cv = _canvas(box)
    ys, hb, k = 0.6, 1.6, 0.7
    _rect(cv, -2.3, -2.1, 2.3, ys)
    _surface(cv, -2.3, 2.3, ys)
    _wall(cv, [(-2.3, 2.2), (-2.3, -2.1), (2.3, -2.1), (2.3, 2.2)])
    bottom = ys - fraction * hb
    top = bottom + hb
    _block(cv, -0.8, bottom, 0.8, top)
    cv.force((-0.3, bottom - k), (-0.3, bottom), d.CARDINAL)  # the water pushes up on the bottom
    cv.force((0.3, top + k), (0.3, top), d.CARDINAL)  # the weight, drawn pressing down on the block
    cv.label((-0.55, bottom - k / 2), "$F_B$", LABEL_PT, ha="right")
    cv.label((0.55, top + k / 2), "$w$", LABEL_PT, ha="left")
    cv.line((0.8, bottom), (1.5, bottom), d.GRAPHITE, 0.8, dashed=True)
    _dim(cv, (1.35, bottom), (1.35, ys), "under", off=(0.45, 0.0))
    cv.label((0.0, -2.4), "fraction under = $\\rho_{obj}/\\rho_{fl}$", SMALL, d.GRAPHITE)
    return cv.save(stem)


def continuity(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A pipe narrows from area A1 to A2: the same volume passes each second, so the water speeds up."""
    cv = _canvas(box, dy=-0.2)
    wide, narrow = 0.9, 0.35
    top = [(-2.8, wide), (-0.6, wide), (0.6, narrow), (2.8, narrow)]
    bot = [(x, -y) for x, y in top]
    _fill(cv, top + bot[::-1])
    _wall(cv, top)
    _wall(cv, bot)
    cv.line((-1.85, -wide), (-1.85, wide), d.GRAPHITE, 0.8, dashed=True)
    cv.line((1.75, -narrow), (1.75, narrow), d.GRAPHITE, 0.8, dashed=True)
    cv.force((-2.5, 0), (-1.8, 0), d.BLUE)
    cv.force((0.85, 0), (2.65, 0), d.BLUE)
    cv.label((-1.85, 1.25), "$A_1$, slow $v_1$", ANGLE_PT, ha="center")
    cv.label((1.75, 0.7), "$A_2$, fast $v_2$", ANGLE_PT, ha="center")
    cv.label((0.0, -1.5), "$A_1 v_1 = A_2 v_2$", LABEL_PT, d.BLUE)
    cv.label((0.0, -2.0), "same volume every second", SMALL, d.GRAPHITE)
    return cv.save(stem)


def flow_types(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """Laminar flow (smooth layers) and turbulent flow (eddies after an obstacle)."""
    cv = _canvas(box)
    xs = np.linspace(-2.6, 2.6, 300)
    for y0, y1, name in ((0.6, 1.9, "laminar"), (-1.9, -0.6, "turbulent")):
        _rect(cv, -2.6, y0, 2.6, y1)
        cv.line((-2.6, y0), (2.6, y0), d.INK, 1.75, z=4)
        cv.line((-2.6, y1), (2.6, y1), d.INK, 1.75, z=4)
        cv.label((0.0, y1 + 0.25), name, LABEL_PT)
        for k in range(1, 5):
            y = y0 + k * (y1 - y0) / 5
            if name == "laminar":
                cv.ax.plot(xs, np.full_like(xs, y), color=c(d.BLUE), lw=1.2, zorder=3)
            else:
                grow = np.clip((xs + 0.8) / 1.2, 0, 1)
                wob = grow * 0.16 * np.sin(4.2 * xs + 1.7 * k) * np.cos(1.3 * xs + k)
                cv.ax.plot(xs, y + wob, color=c(d.BLUE), lw=1.2, zorder=3)
    _block(cv, -1.15, -1.9, -0.85, -1.35, d.STEEL)
    for cx, cy, r in ((0.3, -1.05, 0.16), (1.2, -1.45, 0.14), (1.9, -0.95, 0.15), (0.75, -1.6, 0.1)):
        cv.ax.add_patch(Circle((cx, cy), r, fill=False, edgecolor=c(d.BLUE), lw=1.2, zorder=3))
    return cv.save(stem)


def bernoulli_pipe(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """Water flows from a wide low pipe (point 1) up into a narrow high pipe (point 2)."""
    cv = _canvas(box)
    top = [(-2.6, -0.8), (-0.9, -0.8), (0.7, 1.3), (2.7, 1.3)]
    bot = [(-2.6, -1.9), (-0.9, -1.9), (0.7, 0.7), (2.7, 0.7)]
    _fill(cv, top + bot[::-1])
    _wall(cv, top)
    _wall(cv, bot)
    p1, p2 = (-1.9, -1.35), (1.7, 1.0)
    _dot(cv, p1)
    _dot(cv, p2)
    _arrow(cv, (-1.6, -1.35), (-1.05, -1.35), d.BLUE, 2.0)
    _arrow(cv, (2.0, 1.0), (2.65, 1.0), d.BLUE, 2.0)
    cv.label((-1.75, -0.45), "1: $p_1$, $v_1$, $y_1$", ANGLE_PT)
    cv.label((1.7, 1.7), "2: $p_2$, $v_2$, $y_2$", ANGLE_PT)
    datum = -2.3
    cv.line((-2.7, datum), (2.7, datum), d.GRAPHITE, 1.0)
    cv.label((2.7, datum + 0.22), "$y = 0$", SMALL, d.GRAPHITE, ha="right")
    for p in (p1, p2):
        cv.line((p[0], p[1]), (p[0], datum), d.GRAPHITE, 0.8, dashed=True)
    return cv.save(stem)


def venturi(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """A pipe with a narrow throat and open tubes on top: the water stands lowest above the throat, where the flow
    is fastest and the pressure lowest."""
    cv = _canvas(box)
    top = [(-2.8, -0.2), (-1.2, -0.2), (-0.4, -0.45), (0.4, -0.45), (1.2, -0.2), (2.8, -0.2)]
    bot = [(x, -1.4 - (y + 0.2)) for x, y in top]
    _fill(cv, top + bot[::-1])
    _wall(cv, top)
    _wall(cv, bot)
    for x, base, level in ((-2.0, -0.2, 1.5), (0.0, -0.45, 0.25), (2.0, -0.2, 1.3)):
        _rect(cv, x - 0.15, base - 0.03, x + 0.15, level, z=4.5)
        _wall(cv, [(x - 0.15, base), (x - 0.15, 2.2)], 1.5, z=5)
        _wall(cv, [(x + 0.15, base), (x + 0.15, 2.2)], 1.5, z=5)
        cv.line((x - 0.15, level), (x + 0.15, level), d.BLUE, 1.5, z=5)
    _arrow(cv, (-2.7, -0.8), (-2.25, -0.8), d.BLUE, 2.0)
    _arrow(cv, (-0.35, -0.8), (0.45, -0.8), d.BLUE, 2.0)
    cv.label((-2.0, -1.75), "slow, high $p$", SMALL, d.GRAPHITE)
    cv.label((0.0, -1.75), "fast, low $p$", SMALL, d.GRAPHITE)
    cv.label((2.0, -1.75), "slow, high $p$", SMALL, d.GRAPHITE)
    cv.label((0.0, -2.3), "faster flow, lower pressure", SMALL, d.GRAPHITE)
    return cv.save(stem)


def viscous_plates(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """Fluid between a fixed plate and a plate dragged at speed v: the layers move at speeds from 0 to v."""
    cv = _canvas(box)
    y0, y1 = -1.3, 1.0
    _rect(cv, -2.4, y0, 2.4, y1)
    hatch(cv, (-2.4, y0), (2.4, y0), (0, -1))
    _block(cv, -2.2, y1, 1.5, y1 + 0.22, d.STEEL)
    cv.force((1.5, y1 + 0.11), (2.6, y1 + 0.11), d.CARDINAL)
    cv.label((2.1, y1 + 0.5), "$F$", LABEL_PT)
    cv.label((-0.35, y1 + 0.5), "plate moves at $v$", SMALL, d.GRAPHITE)
    xs, n = -1.7, 5
    tips = []
    for k in range(1, n + 1):
        y = y0 + k * (y1 - y0) / (n + 1)
        length = 1.9 * (y - y0) / (y1 - y0)
        _arrow(cv, (xs, y), (xs + length, y), d.BLUE, 1.5)
        tips.append((xs + length, y))
    cv.line((xs, y0), (xs, y1), d.GRAPHITE, 0.8)
    cv.line((xs, y0), (xs + 1.9, y1), d.GRAPHITE, 0.8, dashed=True)
    _dim(cv, (1.9, y0), (1.9, y1 - 0.02), "$L$", off=(0.25, 0.0))
    cv.label((0.0, y0 - 0.5), "fixed plate", SMALL, d.GRAPHITE)
    cv.label((0.0, -2.35), "$F = \\eta\\, vA/L$", LABEL_PT, d.BLUE)
    return cv.save(stem)


def poiseuille(box: d.Box, stem: Path) -> tuple[Path, Path]:
    """Viscous flow in a tube of radius r and length l, from p1 to p2: fastest on the axis, zero at the wall."""
    cv = _canvas(box, dy=-0.3)
    r = 1.0
    _rect(cv, -2.6, -r, 2.6, r)
    cv.line((-2.6, r), (2.6, r), d.INK, 2.0, z=4)
    cv.line((-2.6, -r), (2.6, -r), d.INK, 2.0, z=4)
    cv.line((-2.6, 0), (2.6, 0), d.GRAPHITE, 0.8, dashed=True)
    x0, vmax = -1.2, 1.7
    for y in np.linspace(-0.8, 0.8, 7):
        length = vmax * (1 - (y / r) ** 2)
        _arrow(cv, (x0, y), (x0 + length, y), d.BLUE, 1.5)
    ys = np.linspace(-r, r, 80)
    cv.ax.plot(x0 + vmax * (1 - (ys / r) ** 2), ys, color=c(d.GRAPHITE), lw=0.8, linestyle=(0, (4, 3)), zorder=3)
    cv.line((x0, -r), (x0, r), d.GRAPHITE, 0.8)
    _dim(cv, (1.6, 0), (1.6, r), "$r$", off=(0.25, 0.0))
    _dim(cv, (-2.6, -r - 0.4), (2.6, -r - 0.4), "$l$", off=(0.0, -0.3))
    cv.label((-2.35, r + 0.35), "$p_1$", LABEL_PT)
    cv.label((2.35, r + 0.35), "$p_2$", LABEL_PT)
    cv.label((0.0, r + 0.8), "fastest in the middle, zero at the wall", SMALL, d.GRAPHITE)
    return cv.save(stem)


DRAWERS = {"phases": phases, "pressure_area": pressure_area, "depth_column": depth_column, "vessels": vessels,
           "dam": dam, "manometer": manometer, "barometer": barometer, "two_liquids": two_liquids,
           "hydraulic": hydraulic, "buoyancy": buoyancy, "floating": floating, "continuity": continuity,
           "flow_types": flow_types, "bernoulli_pipe": bernoulli_pipe, "venturi": venturi,
           "viscous_plates": viscous_plates, "poiseuille": poiseuille}
