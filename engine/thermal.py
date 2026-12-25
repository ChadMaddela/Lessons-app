"""Temperature and heat diagrams (University Physics Vol. 2, chapter 1), drawn in code. Each drawer takes the
picture box and an output stem and returns (svg, png). Shapes are schematic; the deck module writes every label
and passes every number that is printed. Heating curves and other plots use kinematics.graph."""

from __future__ import annotations

from pathlib import Path

import numpy as np

from matplotlib.patches import FancyArrowPatch, Rectangle

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c
from engine.figures import hatch

SMALL = ANGLE_PT * 0.85
HEAD = "-|>,head_length=9,head_width=3.5"
BOTH = "<|-|>,head_length=7,head_width=2.5"


def _arrow(cv: Canvas, a, b, colour: str, lw: float = 2.2, style: str = HEAD) -> None:
    cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=1, color=c(colour), lw=lw,
                                    shrinkA=0, shrinkB=0, zorder=5))


def _block(cv: Canvas, x: float, y: float, w: float, h: float, fill: str, text: str = "", sub: str = "") -> None:
    cv.ax.add_patch(Rectangle((x, y), w, h, facecolor=c(fill), edgecolor=c(d.INK), lw=1.4, zorder=3))
    if text:
        cv.label((x + w / 2, y + h / 2 + (0.18 if sub else 0)), text, LABEL_PT)
    if sub:
        cv.label((x + w / 2, y + h / 2 - 0.25), sub, SMALL, d.GRAPHITE)


def contact(box: d.Box, stem: Path, left: str = "A", right: str = "B", left_t: str = "hot",
            right_t: str = "cold", flow: str = "heat", after: str = "") -> tuple[Path, Path]:
    """Two blocks touching: heat flows from the hotter (left, cardinal tint) to the colder (right, blue tint).
    With `after` set, a second row shows them later at one common temperature."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    bw, bh = 1.7, 1.2
    x0 = w / 2 - bw
    y1 = h - 2.5 if after else h / 2 - bh / 2
    _block(cv, x0, y1, bw, bh, "F4D9DD", left, left_t)
    _block(cv, x0 + bw, y1, bw, bh, d.WATER, right, right_t)
    _arrow(cv, (w / 2 - 0.6, y1 + bh + 0.35), (w / 2 + 0.6, y1 + bh + 0.35), d.CARDINAL)
    cv.label((w / 2, y1 + bh + 0.65), flow, SMALL, d.CARDINAL)
    if after:
        y2 = 0.4
        _block(cv, x0, y2, bw, bh, d.MIST, left, after)
        _block(cv, x0 + bw, y2, bw, bh, d.MIST, right, after)
        _arrow(cv, (w / 2, y1 - 0.15), (w / 2, y2 + bh + 0.15), d.GRAPHITE, 1.4)
    return cv.save(stem)


def zeroth(box: d.Box, stem: Path, a: str = "A", b: str = "B", m: str = "C", tie: str = "same $T$"
           ) -> tuple[Path, Path]:
    """The zeroth law: A and B each in thermal equilibrium with C (double arrows), so A and B are too (dashed)."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    bw, bh = 1.3, 1.0
    pa, pb, pc = (0.5, h - 1.6), (w - 0.5 - bw, h - 1.6), (w / 2 - bw / 2, 0.5)
    for (x, y), name, fill in ((pa, a, "F4D9DD"), (pb, b, d.WATER), (pc, m, d.MIST)):
        _block(cv, x, y, bw, bh, fill, name)
    _arrow(cv, (pa[0] + bw / 2, pa[1] - 0.1), (pc[0] + 0.2, pc[1] + bh + 0.1), d.GRAPHITE, 1.4, BOTH)
    _arrow(cv, (pb[0] + bw / 2, pb[1] - 0.1), (pc[0] + bw - 0.2, pc[1] + bh + 0.1), d.GRAPHITE, 1.4, BOTH)
    cv.line((pa[0] + bw + 0.1, pa[1] + bh / 2), (pb[0] - 0.1, pb[1] + bh / 2), d.CARDINAL, 1.6, dashed=True, z=4)
    cv.label((w / 2, pa[1] + bh / 2 + 0.3), tie, SMALL, d.CARDINAL)
    return cv.save(stem)


def scales(box: d.Box, stem: Path, heads: list | None = None, rows: list | None = None) -> tuple[Path, Path]:
    """Three thermometer scales side by side (heads, e.g. ["°F", "°C", "K"]); rows = [[name, a, b, c], ...]
    from top to bottom, each drawn as a dashed line across the scales with its three readings."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    heads = heads or ["", "", ""]
    rows = rows or []
    xs = [1.9 + i * 1.35 for i in range(3)]
    top, bot = h - 0.8, 0.35
    for x, head in zip(xs, heads):
        cv.ax.add_patch(Rectangle((x - 0.12, bot), 0.24, top - bot, facecolor="white", edgecolor=c(d.INK),
                                  lw=1.2, zorder=3))
        cv.label((x, top + 0.35), head, LABEL_PT)
    n = max(len(rows), 1)
    for i, (name, *vals) in enumerate(rows):
        y = top - 0.35 - i * (top - bot - 0.7) / max(n - 1, 1)
        cv.line((0.05, y), (xs[-1] + 0.4, y), d.STEEL, 0.8, dashed=True, z=2)
        cv.label((0.05, y + 0.2), name, SMALL, d.GRAPHITE, ha="left")
        for x, v in zip(xs, vals):
            cv.ax.text(x, y, v, fontsize=SMALL, color=c(d.CARDINAL), ha="center", va="center", zorder=6,
                       bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5})
    return cv.save(stem)


def bar(box: d.Box, stem: Path, cold: str = "$T$", hot: str = "$T + \\Delta T$", length: str = "$L$",
        change: str = "$\\Delta L$") -> tuple[Path, Path]:
    """A rod fixed at its left end, shown cold (top) and hot (bottom, longer by the exaggerated change)."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0.5, 0))
    L, dL, th = w - 2.2, 0.7, 0.45
    y1, y2 = h - 1.6, h - 3.4
    for y, extra, fill, name in ((y1, 0, d.WATER, cold), (y2, dL, "F4D9DD", hot)):
        cv.ax.add_patch(Rectangle((0, y), L + extra, th, facecolor=c(fill), edgecolor=c(d.INK), lw=1.4, zorder=3))
        cv.label((0.1, y + th + 0.25), name, SMALL, d.GRAPHITE, ha="left")
    hatch(cv, (0, y2 - 0.2), (0, y1 + th + 0.2), (-1, 0))
    cv.line((0, y2 - 0.2), (0, y1 + th + 0.2), d.INK, 1.6, z=4)
    _arrow(cv, (0, y1 - 0.35), (L, y1 - 0.35), d.GRAPHITE, 1.1, BOTH)
    cv.label((L / 2, y1 - 0.6), length, LABEL_PT, d.GRAPHITE)
    cv.line((L, y1), (L, y2 - 0.5), d.STEEL, 0.8, dashed=True, z=2)
    cv.line((L + dL, y2), (L + dL, y2 - 0.5), d.STEEL, 0.8, dashed=True, z=2)
    _arrow(cv, (L, y2 - 0.4), (L + dL, y2 - 0.4), d.CARDINAL, 1.1, BOTH)
    cv.label((L + dL / 2, y2 - 0.7), change, LABEL_PT, d.CARDINAL)
    return cv.save(stem)


def calorimeter(box: d.Box, stem: Path, hot: str = "hot", cold: str = "water", flow: str = "$Q$",
                wall: str = "insulated wall") -> tuple[Path, Path]:
    """An insulated cup of water with a hot block in it; heat flows from the block into the water only."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    x0, x1, y0, top = 0.9, w - 0.9, 0.5, h - 1.2
    cv.ax.add_patch(Rectangle((x0 - 0.25, y0 - 0.25), x1 - x0 + 0.5, top - y0 + 0.25, facecolor=c(d.MIST),
                              edgecolor=c(d.INK), lw=1.2, zorder=2))
    cv.ax.add_patch(Rectangle((x0, y0), x1 - x0, top - y0 - 0.5, facecolor=c(d.WATER), edgecolor=c(d.INK),
                              lw=1.2, zorder=3))
    bx, bw = (x0 + x1) / 2 - 0.6, 1.2
    _block(cv, bx, y0 + 0.5, bw, 0.9, "F4D9DD", hot)
    for sx in (-1, 1):
        _arrow(cv, ((x0 + x1) / 2 + sx * 0.7, y0 + 0.95), ((x0 + x1) / 2 + sx * 1.4, y0 + 0.95), d.CARDINAL, 1.6)
    cv.label(((x0 + x1) / 2 + 1.05, y0 + 1.25), flow, SMALL, d.CARDINAL)
    cv.label((x0 + 0.15, top - 0.8), cold, SMALL, d.BLUE, ha="left")
    cv.label(((x0 + x1) / 2, top + 0.3), wall, SMALL, d.GRAPHITE)
    return cv.save(stem)


def phase_diagram(box: d.Box, stem: Path, solid: str = "solid", liquid: str = "liquid", gas: str = "gas",
                  triple: str = "triple point", critical: str = "critical point", p_axis: str = "$p$",
                  t_axis: str = "$T$") -> tuple[Path, Path]:
    """A schematic pT phase diagram of water (not to scale): the melting line leans left, the boiling line ends
    at the critical point, the sublimation line runs to the triple point."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0.6, 0.5))
    W, H = w - 1.1, h - 1.0
    _arrow(cv, (0, 0), (W, 0), d.INK, 1.2)
    _arrow(cv, (0, 0), (0, H), d.INK, 1.2)
    cv.label((W + 0.05, -0.3), t_axis, LABEL_PT, ha="right")
    cv.label((-0.3, H - 0.1), p_axis, LABEL_PT)
    tp, cp = (0.38 * W, 0.28 * H), (0.82 * W, 0.78 * H)
    s = np.linspace(0, 1, 50)
    cv.ax.plot(0.05 * W + (tp[0] - 0.05 * W) * s, 0.03 * H + (tp[1] - 0.03 * H) * s ** 2, color=c(d.INK), lw=1.8)
    cv.ax.plot(tp[0] + (cp[0] - tp[0]) * s, tp[1] + (cp[1] - tp[1]) * s ** 1.6, color=c(d.INK), lw=1.8)
    cv.line(tp, (tp[0] - 0.05 * W, 0.95 * H), d.INK, 1.8, z=3)
    for p, name, dx, dy in ((tp, triple, 0.15, -0.3), (cp, critical, -0.1, 0.2)):
        cv.ax.plot([p[0]], [p[1]], "o", color=c(d.CARDINAL), ms=8, zorder=6)
        cv.label((p[0] + dx, p[1] + dy), name, SMALL, d.CARDINAL, ha="left" if dx > 0 else "right")
    cv.label((0.15 * W, 0.65 * H), solid, LABEL_PT)
    cv.label((0.52 * W, 0.58 * H), liquid, LABEL_PT)
    cv.label((0.7 * W, 0.18 * H), gas, LABEL_PT)
    return cv.save(stem)


def slab(box: d.Box, stem: Path, hot: str = "$T_h$", cold: str = "$T_c$", thick: str = "$d$", area: str = "$A$",
         flow: str = "$P$") -> tuple[Path, Path]:
    """A slab of area A and thickness d, hot face on the left and cold face on the right; heat P flows across."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    x0, t, y0, H = w / 2 - 0.6, 1.2, 0.9, h - 2.0
    cv.ax.add_patch(Rectangle((x0, y0), t, H, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.4, zorder=3))
    cv.label((x0 - 0.9, y0 + H / 2 + 0.6), hot, LABEL_PT, d.CARDINAL)
    cv.label((x0 + t + 0.9, y0 + H / 2 + 0.6), cold, LABEL_PT, d.BLUE)
    _arrow(cv, (x0 - 1.3, y0 + H / 2), (x0 + t + 1.3, y0 + H / 2), d.CARDINAL, 2.4)
    cv.label((x0 + t + 1.0, y0 + H / 2 - 0.35), flow, LABEL_PT, d.CARDINAL)
    _arrow(cv, (x0, y0 - 0.35), (x0 + t, y0 - 0.35), d.GRAPHITE, 1.1, BOTH)
    cv.label((x0 + t / 2, y0 - 0.65), thick, LABEL_PT, d.GRAPHITE)
    cv.label((x0 + t / 2, y0 + H - 0.4), area, LABEL_PT, d.GRAPHITE)
    return cv.save(stem)


def rods(box: d.Box, stem: Path, left: str = "steel", right: str = "aluminum", hot: str = "$T_h$",
         cold: str = "$T_c$", joint: str = "$T$", flow: str = "$P$") -> tuple[Path, Path]:
    """Two equal rods welded end to end, insulated along their sides: hot end left, cold end right, the joint
    temperature T between; the same heat flow P passes through both."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    L, th, x0, y0 = (w - 1.6) / 2, 0.5, 0.8, h / 2 - 0.25
    for i, (name, fill) in enumerate(((left, d.MIST), (right, d.WATER))):
        cv.ax.add_patch(Rectangle((x0 + i * L, y0), L, th, facecolor=c(fill), edgecolor=c(d.INK), lw=1.4,
                                  zorder=3))
        cv.label((x0 + i * L + L / 2, y0 + th / 2), name, SMALL)
    for y in (y0 - 0.08, y0 + th + 0.08):
        cv.line((x0, y), (x0 + 2 * L, y), d.STEEL, 3.0, z=2)
    cv.label((x0 - 0.1, y0 + th + 0.45), hot, LABEL_PT, d.CARDINAL, ha="left")
    cv.label((x0 + 2 * L + 0.1, y0 + th + 0.45), cold, LABEL_PT, d.BLUE, ha="right")
    cv.ax.plot([x0 + L], [y0 + th / 2], "o", color=c(d.INK), ms=6, zorder=6)
    cv.label((x0 + L, y0 + th + 0.45), joint, LABEL_PT)
    _arrow(cv, (x0 + 0.3, y0 - 0.55), (x0 + 2 * L - 0.3, y0 - 0.55), d.CARDINAL, 2.0)
    cv.label((x0 + L, y0 - 0.85), flow, LABEL_PT, d.CARDINAL)
    return cv.save(stem)


def gas_box(box: d.Box, stem: Path, labels: str = "$p$, $V$, $T$, $N$", n: int = 40, piston: bool = True,
            arrows: bool = True, half: bool = False) -> tuple[Path, Path]:
    """A gas in a container: n molecules scattered at random (fixed seed), a few with velocity arrows, an
    optional piston on top, and one label line under the box. With half=True a wall splits the box and the gas
    fills only the left half (the right half is empty)."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    bw, bh = min(3.6, w - 1.0), min(2.6, h - 1.4)
    x0, y0 = w / 2 - bw / 2, 0.9
    cv.ax.add_patch(Rectangle((x0, y0), bw, bh, facecolor=c(d.WATER), edgecolor=c(d.INK), lw=1.8, zorder=2))
    if piston:
        cv.ax.add_patch(Rectangle((x0, y0 + bh - 0.25), bw, 0.25, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.4,
                                  zorder=4))
        cv.line((w / 2, y0 + bh), (w / 2, y0 + bh + 0.45), d.INK, 2.4, z=4)
    rng = np.random.default_rng(7)
    top = bh - (0.45 if piston else 0.2)
    gw = bw / 2 if half else bw
    if half:
        cv.line((x0 + gw, y0), (x0 + gw, y0 + bh), d.INK, 3.0, z=4)
    n = int(n)
    xs, ys = x0 + 0.2 + rng.random(n) * (gw - 0.4), y0 + 0.2 + rng.random(n) * (top - 0.2)
    cv.ax.plot(xs, ys, "o", color=c(d.CARDINAL), ms=5, zorder=5)
    if arrows:
        for i in range(0, n, 6):
            a = rng.random() * 2 * np.pi
            _arrow(cv, (xs[i], ys[i]), (xs[i] + 0.35 * np.cos(a), ys[i] + 0.35 * np.sin(a)), d.GRAPHITE, 1.2)
    cv.label((w / 2, y0 - 0.45), labels, LABEL_PT)
    return cv.save(stem)


def wall_hit(box: d.Box, stem: Path, before: str = "$v$ (in)", after: str = "$v'$ (out)", length: str = "",
             change: str = "wall gets $2mv_x$") -> tuple[Path, Path]:
    """A molecule bouncing off the right wall of a box of length l: it arrives with x-velocity v_x and leaves
    with -v_x, so the wall receives momentum 2 m v_x."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    x0, x1, y0, y1 = 0.6, w - 0.8, 0.9, h - 0.6
    cv.ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=c(d.WATER), edgecolor=c(d.INK), lw=1.8,
                              zorder=2))
    cv.line((x1, y0), (x1, y1), d.INK, 4.0, z=3)
    ym = (y0 + y1) / 2
    cv.ax.plot([x1 - 0.12], [ym], "o", color=c(d.CARDINAL), ms=10, zorder=6)
    _arrow(cv, (x1 - 1.9, ym + 0.55), (x1 - 0.2, ym + 0.05), d.CARDINAL)
    _arrow(cv, (x1 - 0.2, ym - 0.05), (x1 - 1.9, ym - 0.55), d.BLUE)
    cv.label((x1 - 1.3, ym + 0.75), before, LABEL_PT, d.CARDINAL)
    cv.label((x1 - 1.3, ym - 0.8), after, LABEL_PT, d.BLUE)
    cv.label((x1 + 0.15, y1 - 0.3), "wall", SMALL, ha="left")
    cv.label((x0 + 0.15, y1 - 0.3), change, LABEL_PT, ha="left")
    if length:
        _arrow(cv, (x0, y0 - 0.35), (x1, y0 - 0.35), d.GRAPHITE, 1.2, BOTH)
        cv.label((w / 2, y0 - 0.65), length, LABEL_PT, d.GRAPHITE)
    return cv.save(stem)


def system_box(box: d.Box, stem: Path, system: str = "system", boundary: str = "boundary",
               surroundings: str = "surroundings", heat: str = "$Q$", work: str = "$W$") -> tuple[Path, Path]:
    """A thermodynamic system (gas under a piston) inside a dashed boundary, with the surroundings outside;
    heat Q enters through the bottom and the gas does work W on the piston."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    bw, bh = 2.4, 2.0
    x0, y0 = w / 2 - bw / 2, 1.0
    cv.ax.add_patch(Rectangle((x0 - 0.3, y0 - 0.3), bw + 0.6, bh + 0.6, facecolor="none", edgecolor=c(d.GRAPHITE),
                              lw=1.4, ls=(0, (5, 4)), zorder=2))
    cv.ax.add_patch(Rectangle((x0, y0), bw, bh, facecolor=c(d.WATER), edgecolor=c(d.INK), lw=1.8, zorder=3))
    cv.ax.add_patch(Rectangle((x0, y0 + bh - 0.25), bw, 0.25, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.4,
                              zorder=4))
    cv.label((w / 2, y0 + bh / 2 - 0.1), system, LABEL_PT)
    cv.label((x0 + bw + 0.4, y0 + bh + 0.45), boundary, SMALL, d.GRAPHITE, ha="left")
    cv.label((0.3, h - 0.35), surroundings, SMALL, d.GRAPHITE, ha="left")
    _arrow(cv, (w / 2, y0 - 0.9), (w / 2, y0 - 0.05), d.CARDINAL)
    cv.label((w / 2 + 0.15, y0 - 0.6), heat, LABEL_PT, d.CARDINAL, ha="left")
    _arrow(cv, (w / 2, y0 + bh), (w / 2, y0 + bh + 0.8), d.BLUE)
    cv.label((w / 2 + 0.15, y0 + bh + 0.55), work, LABEL_PT, d.BLUE, ha="left")
    return cv.save(stem)


def reservoirs(box: d.Box, stem: Path, mode: str = "engine", hot: str = "hot reservoir $T_h$",
               cold: str = "cold reservoir $T_c$", device: str = "engine", qh: str = "$Q_h$", qc: str = "$Q_c$",
               work: str = "$W$") -> tuple[Path, Path]:
    """A device between a hot reservoir (top) and a cold one (bottom). mode "engine": Q_h flows down into the
    device, Q_c flows down out of it and W leaves to the right. mode "fridge": Q_c flows up into the device,
    Q_h flows up out of it and W comes in from the right."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    rw, rh = 3.6, 0.8
    xr = w / 2 - rw / 2 - 0.5
    xm = xr + rw / 2
    _block(cv, xr, h - rh - 0.2, rw, rh, "F4D9DD", hot)
    _block(cv, xr, 0.2, rw, rh, d.WATER, cold)
    cy, r = h / 2, 0.6
    cv.ax.add_patch(plt_circle((xm, cy), r))
    cv.label((xm, cy), device, SMALL)
    top, bot = h - rh - 0.25, rh + 0.25
    if mode == "engine":
        _arrow(cv, (xm, top), (xm, cy + r + 0.05), d.CARDINAL)
        _arrow(cv, (xm, cy - r - 0.05), (xm, bot), d.BLUE)
        _arrow(cv, (xm + r + 0.05, cy), (xm + r + 1.3, cy), d.GRAPHITE)
    else:
        _arrow(cv, (xm, cy + r + 0.05), (xm, top), d.CARDINAL)
        _arrow(cv, (xm, bot), (xm, cy - r - 0.05), d.BLUE)
        _arrow(cv, (xm + r + 1.3, cy), (xm + r + 0.05, cy), d.GRAPHITE)
    cv.label((xm + 0.15, (top + cy + r) / 2), qh, LABEL_PT, d.CARDINAL, ha="left")
    cv.label((xm + 0.15, (bot + cy - r) / 2), qc, LABEL_PT, d.BLUE, ha="left")
    cv.label((xm + r + 0.7, cy + 0.3), work, LABEL_PT, d.GRAPHITE)
    return cv.save(stem)


def plt_circle(centre, r):
    """A device circle in the house style (white fill, ink edge)."""
    from matplotlib.patches import Circle
    return Circle(centre, r, facecolor="white", edgecolor=c(d.INK), lw=1.6, zorder=4)


DRAWERS = {"reservoirs": reservoirs, "system_box": system_box, "gas_box": gas_box, "wall_hit": wall_hit, "thermal_contact": contact, "zeroth": zeroth, "scales": scales, "bar": bar, "calorimeter": calorimeter,
           "phase_diagram": phase_diagram, "slab": slab, "rods": rods}
