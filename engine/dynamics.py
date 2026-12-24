"""Force diagrams (University Physics chapters 5 and 6), drawn in code. Each drawer takes the picture box and an
output stem and returns (svg, png). Arrow lengths are schematic unless the deck module passes lengths in
proportion; the deck module writes every label. No answer is drawn unless the deck module passes it."""

from __future__ import annotations

import math
from pathlib import Path

from matplotlib.patches import Arc, FancyArrowPatch, Polygon, Rectangle, Circle

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c
from engine.figures import hatch, spring_path

SMALL = ANGLE_PT * 0.85
COLORS = {"blue": d.BLUE, "red": d.CARDINAL, "grey": d.GRAPHITE, "ink": d.INK}
HEAD = "-|>,head_length=9,head_width=3.5"
THIN = "-|>,head_length=7,head_width=2.5"


def _u(deg: float) -> tuple[float, float]:
    return math.cos(math.radians(deg)), math.sin(math.radians(deg))


def _arrow(cv: Canvas, a, b, colour: str, lw: float = 2.5, style: str = HEAD, z: int = 4) -> None:
    cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=1, color=c(colour), lw=lw,
                                    shrinkA=0, shrinkB=0, zorder=z))


def _box(cv: Canvas, centre, w: float, h: float, text: str = "", angle: float = 0.0) -> None:
    """A filled block centred at `centre`, rotated by `angle` degrees."""
    ux, uy = _u(angle)
    vx, vy = -uy, ux
    pts = [(centre[0] + sx * w / 2 * ux + sy * h / 2 * vx, centre[1] + sx * w / 2 * uy + sy * h / 2 * vy)
           for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    cv.ax.add_patch(Polygon(pts, closed=True, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=3))
    if text:
        cv.label(centre, text, LABEL_PT)


def _lab(cv: Canvas, xy, text: str, colour: str, size: float = LABEL_PT, ha: str = "center") -> None:
    """A label on a white patch, so axis and guide lines do not run through it."""
    cv.ax.text(xy[0], xy[1], text, fontsize=size, color=c(colour), ha=ha, va="center", zorder=7,
               bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.5})


def _force_set(cv: Canvas, origin, forces: list, unit: float, start: float = 0.0) -> None:
    """forces = [[label, angle_deg, length, colour], ...]; arrows start `start` from the origin."""
    for label, ang, length, *rest in forces:
        colour = COLORS[rest[0]] if rest else d.BLUE
        u = _u(ang)
        a = (origin[0] + start * u[0], origin[1] + start * u[1])
        b = (a[0] + length * unit * u[0], a[1] + length * unit * u[1])
        _arrow(cv, a, b, colour)
        if label:
            _lab(cv, (b[0] + 0.3 * u[0], b[1] + 0.3 * u[1]), label, colour)


def fbd(box: d.Box, stem: Path, forces: list | None = None, axes: list | None = None, axis_angle: float = 0.0,
        accel: list | None = None, body: str = "dot", arc: list | None = None) -> tuple[Path, Path]:
    """A free-body diagram: the body as a dot (or a small block) with each force drawn from it.
    forces = [[label, angle_deg, length, colour], ...], length 0.3 to 1.0 of the longest arrow;
    axes = [x name, y name] thin axes through the body, turned by `axis_angle` (for an incline);
    accel = [angle_deg, label] a thin acceleration arrow drawn beside the diagram, not on the body;
    arc = [from_deg, to_deg, text] an angle mark at the body."""
    forces = forces or []
    unit = min(box.width, box.height) / 2 - 0.75
    cv = Canvas(box.width, box.height, origin=(box.width / 2 - (0.5 if accel else 0.0), box.height / 2))
    if axes:
        r = unit + 0.35
        for k, name in enumerate(axes):
            u = _u(axis_angle + 90 * k)
            cv.line((-r * u[0], -r * u[1]), (r * u[0], r * u[1]), d.GRAPHITE, 0.8, dashed=True, z=1)
            cv.label(((r + 0.18) * u[0], (r + 0.18) * u[1]), name, SMALL, d.GRAPHITE)
    start = 0.0
    if body == "block":
        _box(cv, (0, 0), 0.6, 0.45, angle=axis_angle)
        start = 0.0
    _force_set(cv, (0, 0), forces, unit, start)
    cv.ax.plot([0], [0], "o", color=c(d.INK), ms=7, zorder=6)
    if arc:
        cv.angle((0, 0), arc[0], arc[1], "")
        mid = _u((arc[0] + arc[1]) / 2)
        cv.label((0.75 * mid[0] + 0.15, 0.75 * mid[1]), arc[2], SMALL, d.GRAPHITE, ha="left")
    if accel:
        u = _u(accel[0])
        x0 = box.width / 2 - 0.15
        a = (x0 - 0.35 * u[0], 0.9 - 0.35 * u[1])
        b = (x0 + 0.35 * u[0], 0.9 + 0.35 * u[1])
        _arrow(cv, a, b, d.CARDINAL, lw=1.6, style=THIN)
        cv.label((x0, 0.9 - 0.45), accel[1], LABEL_PT, d.CARDINAL)
    return cv.save(stem)


def incline(box: d.Box, stem: Path, theta: float = 25.0, forces: list | None = None, label: str = "",
            angle_text: str = "") -> tuple[Path, Path]:
    """A block on a slope rising to the left at `theta` degrees, with forces drawn from the block centre.
    forces = [[label, kind, length, colour], ...] where kind is "weight", "normal", "up" (up the slope),
    "down" (down the slope) or an angle in degrees; angle_text labels the slope angle (default theta)."""
    forces = forces or []
    w, h = box.width, box.height
    base = w - 0.9
    rise = min(base * math.tan(math.radians(theta)), h - 1.3)
    run = rise / math.tan(math.radians(theta))
    cv = Canvas(w, h, origin=(0.45, 0.45))
    x_right = run
    tri = [(0, 0), (x_right, 0), (0, rise)]
    cv.ax.add_patch(Polygon(tri, closed=True, facecolor="white", edgecolor=c(d.GRAPHITE), lw=1.25, zorder=2))
    cv.angle((x_right, 0), 180 - theta, 180, angle_text or f"${theta:g}^\\circ$")
    down = 180 + 0.0 - theta  # direction down the slope (toward the lower right)
    down = -theta
    along = _u(down)
    norm = (-along[1], along[0])
    s = math.hypot(x_right, rise) * 0.45
    bw, bh = 0.7, 0.5
    foot = (0 + s * along[0], rise + s * along[1])
    centre = (foot[0] + bh / 2 * norm[0], foot[1] + bh / 2 * norm[1])
    _box(cv, centre, bw, bh, label, angle=down)
    dirs = {"weight": -90.0, "normal": math.degrees(math.atan2(norm[1], norm[0])), "down": down,
            "up": down + 180}
    unit = min(min(w, h) / 3, centre[1] + 0.45 - 0.55)
    for lab, kind, length, *rest in forces:
        ang = dirs[kind] if isinstance(kind, str) else float(kind)
        _force_set(cv, centre, [[lab, ang, length, *rest]], unit)
    cv.ax.plot([centre[0]], [centre[1]], "o", color=c(d.INK), ms=5, zorder=6)
    return cv.save(stem)


def contact(box: d.Box, stem: Path, left: str = "$m_1$", right: str = "$m_2$", push: str = "$\\vec{F}$",
            pairs: bool = False) -> tuple[Path, Path]:
    """Two blocks side by side on a floor, pushed from the left. With `pairs`, the blocks are drawn apart with the
    contact forces they exert on each other."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0.9))
    hatch(cv, (0.3, 0), (w - 0.3, 0), (0, -1))
    gap = 0.9 if pairs else 0.0
    x1 = w / 2 - 0.5 - gap / 2
    cv.ax.add_patch(Rectangle((x1 - 0.8, 0), 0.8, 0.8, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=3))
    cv.label((x1 - 0.4, 0.4), left, LABEL_PT)
    x2 = x1 + gap
    cv.ax.add_patch(Rectangle((x2, 0), 1.3, 1.3, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=3))
    cv.label((x2 + 0.65, 0.65), right, LABEL_PT)
    _arrow(cv, (x1 - 1.9, 0.4), (x1 - 0.85, 0.4), d.CARDINAL)
    cv.label((x1 - 1.4, 0.7), push, LABEL_PT, d.CARDINAL)
    if pairs:  # each contact force drawn just above the block it acts on, labelled above its own arrow
        _arrow(cv, (x1, 1.0), (x1 - 0.7, 1.0), d.BLUE)
        cv.label((x1 - 0.35, 1.3), "$\\vec{A}_{21}$", LABEL_PT, d.BLUE)
        _arrow(cv, (x2, 1.5), (x2 + 0.7, 1.5), d.BLUE)
        cv.label((x2 + 0.35, 1.8), "$\\vec{A}_{12}$", LABEL_PT, d.BLUE)
    return cv.save(stem)


def fbd_pair(box: d.Box, stem: Path, left: list | None = None, right: list | None = None,
             names: list | None = None) -> tuple[Path, Path]:
    """Two free-body diagrams side by side, one per object. left/right = [[label, angle_deg, length, colour], ...];
    names = [left name, right name] written under each dot."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, h / 2))
    unit = min(w / 4 - 0.45, h / 2 - 0.6)
    for k, forces in enumerate((left or [], right or [])):
        o = (w * (0.25 + 0.5 * k), 0.0)
        _force_set(cv, o, forces, unit)
        cv.ax.plot([o[0]], [o[1]], "o", color=c(d.INK), ms=7, zorder=6)
        if names:
            cv.label((o[0] - 0.35, o[1] - 0.3), names[k], LABEL_PT, d.INK, ha="right")
    cv.line((w / 2, -h / 2 + 0.3), (w / 2, h / 2 - 0.3), d.GRAPHITE, 0.6, dashed=True)
    return cv.save(stem)


def table_pulley(box: d.Box, stem: Path, top: str = "$m_1$", hang: str = "$m_2$",
                 forces: bool = False) -> tuple[Path, Path]:
    """A block on a table tied by a string over a pulley at the edge to a hanging block. With `forces`, the
    tension on each block and the weights."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0, 0))
    ty = h * 0.62
    edge = w * 0.66
    cv.ax.add_patch(Rectangle((0.3, ty - 0.18), edge - 0.3, 0.18, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.2,
                              zorder=2))
    r = 0.2
    pc = (edge + r, ty + r * 0.2)
    cv.ax.add_patch(Circle(pc, r, facecolor="white", edgecolor=c(d.INK), lw=1.5, zorder=4))
    bx = edge * 0.45
    cv.ax.add_patch(Rectangle((bx - 0.45, ty), 0.9, 0.6, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=3))
    cv.label((bx, ty + 0.3), top, LABEL_PT)
    sy = ty + r * 0.2 + r
    cv.line((bx + 0.45, sy), (pc[0], sy), d.INK, 1.2, z=3)
    hx = pc[0] + r
    hy = ty - 1.6
    cv.line((hx, pc[1]), (hx, hy + 0.6), d.INK, 1.2, z=3)
    cv.ax.add_patch(Rectangle((hx - 0.35, hy - 0.1), 0.7, 0.7, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5,
                              zorder=3))
    cv.label((hx, hy + 0.25), hang, LABEL_PT)
    if forces:
        _arrow(cv, (bx + 0.5, ty + 0.3), (bx + 1.3, ty + 0.3), d.BLUE)
        cv.label((bx + 0.95, ty + 0.55), "$T$", LABEL_PT, d.BLUE)
        _arrow(cv, (hx + 0.55, hy + 0.25), (hx + 0.55, hy + 0.95), d.BLUE)
        cv.label((hx + 0.8, hy + 0.75), "$T$", LABEL_PT, d.BLUE)
        _arrow(cv, (hx + 0.55, hy + 0.15), (hx + 0.55, hy - 0.6), d.CARDINAL)
        cv.label((hx + 0.95, hy - 0.35), "$m_2 g$", LABEL_PT, d.CARDINAL)
    return cv.save(stem)


def tightrope(box: d.Box, stem: Path, theta: float = 5.0, angle_text: str = "",
              weight: str = "$\\vec{w}$") -> tuple[Path, Path]:
    """A rope between two poles sagging at the middle under a load. The sag angle is exaggerated for clarity and
    labelled with `angle_text`; tensions pull along each half; the weight hangs from the middle."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(w / 2, h * 0.6))
    half = w / 2 - 0.6
    show = max(theta, 12.0)
    sag = half * math.tan(math.radians(show))
    for sx in (-1, 1):
        cv.line((sx * half, 0), (sx * half, -h * 0.5), d.GRAPHITE, 3.0)
        cv.line((sx * half, 0), (0, -sag), d.INK, 1.5, z=3)
    cv.line((0, -sag), (half * 0.9, -sag), d.GRAPHITE, 0.8, dashed=True)
    cv.angle((0, -sag), 0, show, "")
    cv.label((1.6, -sag + 0.12), angle_text or f"${theta:g}^\\circ$", SMALL, d.GRAPHITE, ha="left")
    L = 1.2
    for sx, name in ((-1, "$\\vec{T}_L$"), (1, "$\\vec{T}_R$")):
        u = (sx * math.cos(math.radians(show)), math.sin(math.radians(show)))
        b = (L * u[0], -sag + L * u[1])
        _arrow(cv, (0, -sag), b, d.BLUE)
        cv.label((b[0], b[1] + 0.3), name, LABEL_PT, d.BLUE)
    _arrow(cv, (0, -sag), (0, -sag - 1.0), d.CARDINAL)
    cv.label((0.3, -sag - 0.9), weight, LABEL_PT, d.CARDINAL)
    cv.ax.plot([0], [-sag], "o", color=c(d.INK), ms=7, zorder=6)
    return cv.save(stem)


def spring_block(box: d.Box, stem: Path, stretch: float = 0.0) -> tuple[Path, Path]:
    """A spring tied to a wall and a block on a floor: relaxed (stretch 0), stretched (+) or compressed (−),
    with the restoring force on the block and the x = 0 mark at the relaxed end."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(0.5, h / 2 - 0.4))
    hatch(cv, (0, -0.0), (0, 1.0), (-1, 0))
    hatch(cv, (0, 0), (w - 0.8, 0), (0, -1))
    relax = w * 0.42
    end = relax + stretch
    pts = spring_path((0, 0.4), (end, 0.4), teeth=9, amp=0.12)
    cv.ax.plot([p[0] for p in pts], [p[1] for p in pts], color=c(d.INK), lw=1.4, zorder=3)
    cv.ax.add_patch(Rectangle((end, 0), 0.8, 0.8, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=3))
    cv.line((relax, -0.15), (relax, 1.15), d.GRAPHITE, 0.8, dashed=True)
    cv.label((relax - 0.05, 1.35), "$x = 0$", SMALL, d.GRAPHITE, ha="right")
    if stretch:
        sgn = 1 if stretch > 0 else -1
        y = -0.15
        _arrow(cv, (relax, y - 0.35), (end, y - 0.35), d.GRAPHITE, lw=1.1, style=THIN)
        cv.label(((relax + end) / 2, y - 0.6), "$x$", SMALL, d.GRAPHITE)
        bc = end + 0.4
        _arrow(cv, (bc, 1.1), (bc - sgn * 1.0, 1.1), d.CARDINAL)
        cv.label((bc - sgn * 0.5, 1.4), "$F = -kx$", SMALL, d.CARDINAL)
    return cv.save(stem)


def atwood(box: d.Box, stem: Path, left: str = "$m_1$", right: str = "$m_2$",
           arrows: list | None = None) -> tuple[Path, Path]:
    """Two blocks hung over one pulley from a ceiling; the right block is drawn lower (heavier). `arrows` =
    [left label, right label] marks the positive direction for each: up on the left, down on the right."""
    w, h = box.width, box.height
    cv = Canvas(w, h, origin=(w / 2, h - 0.4))
    hatch(cv, (-1.0, 0), (1.0, 0), (0, 1))
    r = 0.55
    pc = (0, -0.75)
    cv.line((0, 0), pc, d.INK, 1.2, z=3)
    cv.ax.add_patch(Circle(pc, r, facecolor="white", edgecolor=c(d.INK), lw=1.5, zorder=4))
    ly, ry = -2.2, -3.0
    for x, y, name in ((-r, ly, left), (r, ry, right)):
        cv.line((x, pc[1]), (x, y + 0.35), d.INK, 1.2, z=3)
        _box(cv, (x, y), 0.75, 0.7, name)
    if arrows:
        _arrow(cv, (-r - 0.75, ly - 0.35), (-r - 0.75, ly + 0.45), d.GRAPHITE, lw=1.1, style=THIN)
        cv.label((-r - 0.95, ly + 0.05), arrows[0], SMALL, d.GRAPHITE, ha="right")
        _arrow(cv, (r + 0.75, ry + 0.4), (r + 0.75, ry - 0.4), d.GRAPHITE, lw=1.1, style=THIN)
        cv.label((r + 0.95, ry), arrows[1], SMALL, d.GRAPHITE, ha="left")
    return cv.save(stem)


def pendulum(box: d.Box, stem: Path, theta: float = 30.0, angle_text: str = "", length: str = "$L$",
             height: str = "$h$") -> tuple[Path, Path]:
    """A pendulum hung from a ceiling: the string at `theta` from the vertical (dashed), the bob there and at the
    lowest point, the swing arc, and the height `height` of the release point above the lowest point."""
    w, h = box.width, box.height
    L = h - 1.1
    cv = Canvas(w, h, origin=(w / 2 - 0.4, h - 0.45))
    hatch(cv, (-1.0, 0), (1.0, 0), (0, 1))
    th = math.radians(theta)
    bob = (-L * math.sin(th), -L * math.cos(th))
    low = (0, -L)
    cv.line((0, 0), low, d.GRAPHITE, 0.8, dashed=True)
    cv.line((0, 0), bob, d.INK, 1.4, z=3)
    cv.ax.add_patch(Arc((0, 0), 2 * L, 2 * L, theta1=-90 - theta - 4, theta2=-90 + 4, color=c(d.GRAPHITE), lw=0.8,
                        ls="--", zorder=2))
    for p, fill in ((bob, d.CARDINAL), (low, d.MIST)):
        cv.ax.add_patch(Circle(p, 0.16, facecolor=c(fill), edgecolor=c(d.INK), lw=1.2, zorder=5))
    cv.angle((0, 0), -90 - theta, -90, angle_text or f"${theta:g}^\\circ$")
    cv.label((bob[0] / 2 - 0.25, bob[1] / 2), length, LABEL_PT, d.INK, ha="right")
    cv.line((bob[0], bob[1]), (0.9, bob[1]), d.GRAPHITE, 0.8, dashed=True)
    cv.line((0.2, low[1]), (0.9, low[1]), d.GRAPHITE, 0.8, dashed=True)
    _arrow(cv, (0.75, low[1]), (0.75, bob[1]), d.GRAPHITE, lw=1.1, style="<|-|>,head_length=7,head_width=2.5")
    cv.label((0.95, (low[1] + bob[1]) / 2), height, LABEL_PT, d.GRAPHITE, ha="left")
    return cv.save(stem)


DRAWERS = {"pendulum": pendulum, "fbd": fbd, "incline": incline, "contact": contact, "table_pulley": table_pulley,
           "tightrope": tightrope, "spring_block": spring_block, "fbd_pair": fbd_pair, "atwood": atwood}
