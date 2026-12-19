"""Diagrams generated from a particle-equilibrium model: space diagram and free-body diagram,
plus small concept diagrams. Style per docs/DESIGN.md section 7.

Lengths are in inches on the slide. Text sizes never scale; geometry scales to fit the placeholder.
"""

from __future__ import annotations

import math
from pathlib import Path

from matplotlib.patches import Arc, Circle, FancyArrowPatch, Polygon, Rectangle

from engine import design as d
from engine.diagrams import ANGLE_PT, LABEL_PT, Canvas, c
from engine.particle import Force, Model

DOT_R = 0.07
BLOCK_W, BLOCK_H = 1.0, 0.55


# ---------- helpers ----------

def u(deg: float) -> tuple[float, float]:
    r = math.radians(deg)
    return math.cos(r), math.sin(r)


def add(p, v, k=1.0):
    return (p[0] + k * v[0], p[1] + k * v[1])


def force_dir(f: Force, values: dict) -> float:
    if f.direction is not None:
        return f.direction % 360
    th = values[f.angle_key]
    sx, sy = f.quadrant
    if f.ref == "h":
        return math.degrees(math.atan2(sy * math.sin(math.radians(th)), sx * math.cos(math.radians(th)))) % 360
    return math.degrees(math.atan2(sy * math.cos(math.radians(th)), sx * math.sin(math.radians(th)))) % 360


def angle_text(f: Force, dirn: float) -> str | None:
    """Label for the angle arc, or None when the force lies along an axis."""
    if abs(dirn % 90) < 1e-6 or abs(dirn % 90 - 90) < 1e-6:
        return None
    if f.direction is None:
        return f"${f.angle_label}$"
    acute = min(dirn % 180, 180 - dirn % 180)
    shown = acute if f.ref == "h" else 90 - acute
    return f"{shown:.0f}°"


def draw_angle(cv: Canvas, p, f: Force, dirn: float, ref_len: float = 0.8) -> None:
    text = angle_text(f, dirn)
    if text is None:
        return
    if f.ref == "h":
        ref = 0.0 if math.cos(math.radians(dirn)) > 0 else 180.0
    else:
        ref = 90.0 if math.sin(math.radians(dirn)) > 0 else 270.0
    cv.line(p, add(p, u(ref), ref_len), d.STEEL, 1.0, dashed=True)
    a, b = sorted((ref, dirn))
    if b - a > 180:
        a, b = b, a + 360
    cv.angle(p, a, b, text)


def label_spot(p, dirs: list[float], dist: float = 0.34):
    """Point beside p, in the middle of the widest gap between the given directions."""
    if not dirs:
        return add(p, (0.25, -0.25))
    ds = sorted(x % 360 for x in dirs)
    gaps = [((ds[(i + 1) % len(ds)] - ds[i]) % 360 or 360, ds[i]) for i in range(len(ds))]
    width, start = max(gaps)
    return add(p, u(start + width / 2), dist)


def hatch(cv: Canvas, a, b, side: tuple[float, float]) -> None:
    """Support line from a to b with 45-degree hatching on the given side."""
    cv.line(a, b, d.GRAPHITE, 1.25)
    length = math.dist(a, b)
    n = max(2, int(length / 0.085))
    t = ((b[0] - a[0]) / length, (b[1] - a[1]) / length)
    for i in range(n + 1):
        q = add(a, t, i * length / n)
        tip = add(q, (side[0] * 0.12 + t[0] * 0.12, side[1] * 0.12 + t[1] * 0.12))
        cv.line(q, tip, d.STEEL, 0.75)


def block(cv: Canvas, top_center, text: str, color: str = d.INK) -> None:
    x, y = top_center
    cv.ax.add_patch(Rectangle((x - BLOCK_W / 2, y - BLOCK_H), BLOCK_W, BLOCK_H, facecolor=c(d.MIST),
                              edgecolor=c(d.INK), lw=1.5, zorder=3))
    cv.label((x, y - BLOCK_H / 2), text, LABEL_PT, color)


def spring_path(a, b, teeth: int = 8, amp: float = 0.09):
    length = math.dist(a, b)
    t = ((b[0] - a[0]) / length, (b[1] - a[1]) / length)
    n = (-t[1], t[0])
    lead = min(0.18, length * 0.15)
    pts = [a, add(a, t, lead)]
    body = length - 2 * lead
    for i in range(1, 2 * teeth):
        s = lead + body * i / (2 * teeth)
        side = amp if i % 2 else -amp
        pts.append(add(add(a, t, s), n, side))
    pts += [add(a, t, length - lead), b]
    return pts


def magnitude_text(f: Force) -> str:
    return f"{f.magnitude:.0f} N" if f.magnitude is not None else f"${f.label}$"


def fit(cv_w: float, cv_h: float, pts: list[tuple[float, float]], margin=(0.45, 0.4)):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    bw, bh = max(xs) - min(xs), max(ys) - min(ys)
    k = min((cv_w - 2 * margin[0]) / max(bw, 1e-6), (cv_h - 2 * margin[1]) / max(bh, 1e-6))
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    return k, (cx, cy)


# ---------- space diagram ----------

def space_diagram(model: Model, values: dict, box: d.Box, stem: Path) -> tuple[Path, Path]:
    if model.incline_deg is not None:
        return incline_space(model, values, box, stem)
    unit = 1.0
    for _ in range(4):
        geo = _space_geometry(model, values, unit)
        k, _ = fit(box.width, box.height, geo["extent"])
        if 0.97 < k < 1.03:
            break
        unit *= min(k, 1.6)
    k, center = fit(box.width, box.height, geo["extent"])
    cv = Canvas(box.width, box.height, origin=(box.width / 2 - center[0], box.height / 2 - center[1]))

    if geo["ceiling"]:
        x0, x1, y = geo["ceiling"]
        hatch(cv, (x0, y), (x1, y), (0, 1))
    for p in model.particles:
        pos = geo["pos"][p.name]
        dirs = []
        for f in p.forces:
            dirn = force_dir(f, values)
            dirs.append(dirn)
            end = geo["ends"].get((p.name, f.key))
            if f.kind == "cable":
                cv.line(pos, end, d.INK, 1.5)
                draw_angle(cv, pos, f, dirn)
            elif f.kind == "spring":
                xs, ys = zip(*spring_path(pos, end))
                cv.ax.plot(xs, ys, color=c(d.INK), lw=1.5, zorder=2)
                wall = 1 if math.cos(math.radians(dirn)) > 0 else -1
                hatch(cv, (end[0], end[1] - 0.35), (end[0], end[1] + 0.35), (wall, 0))
                draw_angle(cv, pos, f, dirn)
            elif f.kind == "pulley":
                center_p, r = end, 0.16
                dist = math.dist(pos, center_p)
                base = math.degrees(math.atan2(center_p[1] - pos[1], center_p[0] - pos[0]))
                off = math.degrees(math.asin(r / dist))
                tangent = add(pos, u(base + off), math.sqrt(dist ** 2 - r ** 2))
                cv.line(pos, tangent, d.INK, 1.5)
                cv.ax.add_patch(Circle(center_p, r, facecolor=c(d.WHITE), edgecolor=c(d.GRAPHITE), lw=1.25, zorder=3))
                cv.ax.add_patch(Arc(center_p, 2 * r, 2 * r, theta1=0, theta2=base + off + 90, color=c(d.INK), lw=1.5, zorder=4))
                cv.line(center_p, (center_p[0], geo["ceiling"][2]), d.GRAPHITE, 1.25)
                drop = (center_p[0] + r, pos[1] - 0.15)
                cv.line((center_p[0] + r, center_p[1]), drop, d.INK, 1.5)
                block(cv, drop, magnitude_text(f))
                cv.ax.add_patch(Circle(center_p, 0.03, color=c(d.GRAPHITE), zorder=5))
                draw_angle(cv, pos, f, dirn)
            elif f.kind == "weight":
                top = add(pos, (0, -0.42))
                cv.line(pos, top, d.INK, 1.5)
                block(cv, top, magnitude_text(f), d.INK if f.magnitude is not None else d.CARDINAL)
            elif f.kind == "applied":
                cv.force(add(pos, u(dirn), 0.12), add(pos, u(dirn), 0.95), d.INK)
                cv.label(add(pos, u(dirn), 1.2), magnitude_text(f), LABEL_PT,
                         d.INK if f.magnitude is not None else d.CARDINAL)
            elif f.kind == "link" and f.target and p.name < f.target:
                cv.line(pos, geo["pos"][f.target], d.INK, 1.5)
        cv.ax.add_patch(Circle(pos, DOT_R, color=c(d.INK), zorder=5))
        cv.label(label_spot(pos, dirs), p.name, LABEL_PT)
    for name, spot in geo["anchor_labels"].items():
        cv.label(spot, name, LABEL_PT)
    return cv.save(stem)


def _space_geometry(model: Model, values: dict, unit: float) -> dict:
    pos = {p.name: (p.pos[0] * unit, p.pos[1] * unit) for p in model.particles}
    top = max(y for _, y in pos.values())
    ceiling_y = top + 1.25 * unit
    ends, anchor_labels, extent, ceiling_x = {}, {}, [], []
    for p in model.particles:
        base = pos[p.name]
        extent.append(base)
        for f in p.forces:
            dirn = force_dir(f, values)
            ux, uy = u(dirn)
            if f.kind in ("cable", "pulley") and uy > 0.3:
                target_y = ceiling_y - (0.35 if f.kind == "pulley" else 0)
                end = add(base, (ux, uy), (target_y - base[1]) / uy)
                ends[(p.name, f.key)] = end
                ceiling_x.append(end[0])
                extent.append(end)
                if f.anchor:
                    side = 1 if ux > 0 else -1
                    off = (0.16 if f.kind == "pulley" else 0) + 0.2
                    anchor_labels[f.anchor] = (end[0] + side * off, end[1] - 0.3 if f.kind != "pulley" else end[1] + 0.05)
                if f.kind == "pulley":
                    extent += [(end[0] + 0.16 + BLOCK_W / 2, base[1] - 0.15 - BLOCK_H)]
            elif f.kind in ("cable", "spring"):
                end = add(base, (ux, uy), 1.3 * unit)
                ends[(p.name, f.key)] = end
                extent.append(add(end, (0.15 * (1 if ux > 0 else -1), 0.35)))
                extent.append(add(end, (0, -0.35)))
                if f.anchor:
                    anchor_labels[f.anchor] = (end[0] - 0.05 * (1 if ux > 0 else -1), end[1] + 0.55)
            elif f.kind == "weight":
                extent += [add(base, (-BLOCK_W / 2, -0.42 - BLOCK_H)), add(base, (BLOCK_W / 2, -0.42 - BLOCK_H))]
            elif f.kind == "applied":
                extent.append(add(base, (ux, uy), 1.45))
    ceiling = None
    if ceiling_x:
        ceiling = (min(ceiling_x) - 0.35, max(ceiling_x) + 0.35, ceiling_y)
        extent += [(ceiling[0], ceiling_y + 0.15), (ceiling[1], ceiling_y + 0.15)]
    return {"pos": pos, "ends": ends, "ceiling": ceiling, "anchor_labels": anchor_labels, "extent": extent}


def incline_space(model: Model, values: dict, box: d.Box, stem: Path) -> tuple[Path, Path]:
    alpha = model.incline_deg or 0
    run = box.width - 1.3
    rise = run * math.tan(math.radians(alpha))
    cv = Canvas(box.width, box.height, origin=(0.65, box.height / 2 - rise / 2 + 0.3))
    tri = Polygon([(0, 0), (run, 0), (run, rise)], closed=True, facecolor=c(d.MIST), edgecolor=c(d.INK), lw=1.5, zorder=2)
    cv.ax.add_patch(tri)
    hatch(cv, (-0.3, 0), (run + 0.3, 0), (0, -1))
    along = u(alpha)
    normal = u(alpha + 90)
    side = 0.75
    base_pt = add((0, 0), along, run / math.cos(math.radians(alpha)) * 0.42)
    corners = [base_pt, add(base_pt, along, side), add(add(base_pt, along, side), normal, side), add(base_pt, normal, side)]
    cv.ax.add_patch(Polygon(corners, closed=True, facecolor=c(d.WHITE), edgecolor=c(d.INK), lw=1.5, zorder=4))
    center = add(add(base_pt, along, side / 2), normal, side / 2)
    cable_start = add(add(base_pt, along, side), normal, side / 2)
    top = (run, rise)
    post = add(top, normal, side / 2)
    cv.line(cable_start, post, d.INK, 1.5)
    hatch(cv, (run, rise - 0.05), (run, rise + side + 0.25), (1, 0))
    cv.ax.add_patch(Arc((0, 0), 1.3, 1.3, theta1=0, theta2=alpha, color=c(d.GRAPHITE), lw=1.0, zorder=3))
    mid = u(alpha / 2)
    cv.label((0.95 * mid[0] + 0.2, 0.95 * mid[1]), f"{alpha:.0f}°", ANGLE_PT, d.GRAPHITE)
    cv.label(center, "A", LABEL_PT)
    cv.label(add(post, (0.3, 0.1)), "B", LABEL_PT)
    w = next(f for f in model.particles[0].forces if f.kind == "weight")
    cv.label(add(center, (-0.45, 0.95)), f"{w.magnitude:.0f} N", LABEL_PT)  # beside the crate, off the slope
    return cv.save(stem)


# ---------- free-body diagram ----------

def fbd(model: Model, values: dict, box: d.Box, stem: Path, with_key: bool = False) -> tuple[Path, Path]:
    n = len(model.particles)
    length = 1.45 if n == 1 else 1.0
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2 - 0.15))
    centers = [(0.0, 0.15)] if n == 1 else [(-1.45, 0.2), (1.35, 0.2)]
    has_reaction = False
    for p, pos in zip(model.particles, centers):
        dirs = []
        for f in p.forces:
            dirn = force_dir(f, values)
            dirs.append(dirn)
            known = f.magnitude is not None
            color = d.BLUE if f.kind == "normal" else (d.INK if known else d.CARDINAL)
            has_reaction |= f.kind == "normal"
            head = add(pos, u(dirn), length)
            cv.force(pos, head, color)
            spot = add(head, u(dirn), 0.32)
            if abs(math.cos(math.radians(dirn))) < 0.2:  # vertical force: label beside the arrowhead
                spot = add(add(head, u(dirn), -0.12), (0.45, 0))
            if f.kind == "link":  # link forces point at each other: label above the shaft
                spot = add(add(pos, u(dirn), length * 0.55), (0, 0.32))
            cv.label(spot, magnitude_text(f), LABEL_PT, color)
            draw_angle(cv, pos, f, dirn, ref_len=0.75 if n == 1 else 0.6)
        cv.ax.add_patch(Circle(pos, DOT_R, color=c(d.INK), zorder=5))
        cv.label(label_spot(pos, dirs, 0.3), p.name, LABEL_PT)
    cv.axes_glyph((-box.width / 2 + 0.35, -box.height / 2 + 0.95))
    if with_key:
        items = [("known", d.INK), ("unknown", d.CARDINAL)] + ([("reaction", d.BLUE)] if has_reaction else [])
        x, y = -box.width / 2 + 1.55, -box.height / 2 + 0.4
        for text, color in items:
            cv.force((x, y), (x + 0.4, y), color)
            cv.label((x + 0.5, y), text, ANGLE_PT, d.INK, ha="left")
            x += 1.45
    return cv.save(stem)


# ---------- concept diagrams ----------

def spring_concept(box: d.Box, stem: Path) -> tuple[Path, Path]:
    cv = Canvas(box.width, box.height, origin=(0.6, box.height / 2))
    hatch(cv, (0, -1.6), (0, 1.6), (-1, 0))
    l0, s = 2.6, 1.2
    for y, length, tag in ((0.85, l0, "unstretched"), (-0.85, l0 + s, "stretched")):
        xs, ys = zip(*spring_path((0, y), (length, y), teeth=9, amp=0.12))
        cv.ax.plot(xs, ys, color=c(d.INK), lw=1.5, zorder=2)
        cv.ax.add_patch(Circle((length, y), DOT_R, color=c(d.INK), zorder=5))
        cv.label((0.15, y + 0.42), tag, ANGLE_PT, d.GRAPHITE, ha="left")
    cv.force((l0 + s, -0.85), (l0 + s + 0.95, -0.85), d.INK)
    cv.label((l0 + s + 1.1, -0.55), "$F$", LABEL_PT)
    cv.line((l0, 0.85), (l0, -1.3), d.STEEL, 0.75, dashed=True)
    for (a, b, text, y) in (((0, -1.5), (l0, -1.5), "$l_0$", -1.5), ((l0, -1.5), (l0 + s, -1.5), "$s$", -1.5)):
        cv.ax.add_patch(FancyArrowPatch(a, b, arrowstyle="<->,head_length=6,head_width=2.5", mutation_scale=1,
                                        color=c(d.GRAPHITE), lw=1.0, shrinkA=0, shrinkB=0))
        cv.label(((a[0] + b[0]) / 2, y - 0.25), text, LABEL_PT, d.GRAPHITE)
    return cv.save(stem)


def pulley_concept(box: d.Box, stem: Path) -> tuple[Path, Path]:
    cv = Canvas(box.width, box.height, origin=(box.width / 2, box.height / 2))
    r = 0.45
    center = (0.0, 1.1)
    hatch(cv, (-0.6, 2.0), (0.6, 2.0), (0, 1))
    cv.line(center, (0, 2.0), d.GRAPHITE, 1.25)
    cv.ax.add_patch(Circle(center, r, facecolor=c(d.WHITE), edgecolor=c(d.GRAPHITE), lw=1.25, zorder=3))
    contact = 145  # the rope wraps over the top from the right side and leaves here, tangent to the pulley
    cv.ax.add_patch(Arc(center, 2 * r, 2 * r, theta1=0, theta2=contact, color=c(d.INK), lw=1.5, zorder=4))
    left = add(center, u(contact), r)
    tan_dir = contact + 90
    far_left = add(left, u(tan_dir), 2.0)
    cv.line(left, far_left, d.INK, 1.5)
    right = (r, center[1])
    cv.line(right, (r, -1.4), d.INK, 1.5)
    cv.force(add(left, u(tan_dir), 1.0), add(left, u(tan_dir), 1.9), d.CARDINAL)
    cv.force((r, -0.4), (r, -1.3), d.CARDINAL)
    cv.label(add(far_left, (-0.1, 0.35)), "$T$", LABEL_PT, d.CARDINAL)
    cv.label((r + 0.35, -1.15), "$T$", LABEL_PT, d.CARDINAL)
    cv.ax.add_patch(Circle(center, 0.04, color=c(d.GRAPHITE), zorder=5))
    cv.label((0.0, -2.1), "same tension on both sides", ANGLE_PT, d.GRAPHITE)
    return cv.save(stem)


def slope_concept(box: d.Box, stem: Path) -> tuple[Path, Path]:
    cv = Canvas(box.width, box.height, origin=(1.0, 2.0))
    k = 0.75
    head = (4 * k, 3 * k)
    cv.line((0, 0), (head[0], 0), d.INK, 1.5, dashed=True)
    cv.line((head[0], 0), head, d.INK, 1.5, dashed=True)
    cv.force((0, 0), head, d.INK)
    cv.label((head[0] / 2, -0.32), "4", ANGLE_PT, d.GRAPHITE)
    cv.label((head[0] + 0.28, head[1] / 2), "3", ANGLE_PT, d.GRAPHITE)
    cv.label((head[0] / 2 - 0.35, head[1] / 2 + 0.35), "5", ANGLE_PT, d.GRAPHITE)
    cv.label(add(head, (0.25, 0.3)), "$F$", LABEL_PT)
    cv.label((1.6, -0.95), r"$F_x = F\,(4/5)$", LABEL_PT)
    cv.label((1.6, -1.45), r"$F_y = F\,(3/5)$", LABEL_PT)
    cv.ax.add_patch(Circle((0, 0), DOT_R, color=c(d.INK), zorder=5))
    return cv.save(stem)


def incline_axes_concept(box: d.Box, stem: Path) -> tuple[Path, Path]:
    alpha = 25
    run = box.width - 1.3
    rise = run * math.tan(math.radians(alpha))
    cv = Canvas(box.width, box.height, origin=(0.65, box.height / 2 - rise / 2 - 0.2))
    cv.ax.add_patch(Polygon([(0, 0), (run, 0), (run, rise)], closed=True, facecolor=c(d.MIST),
                            edgecolor=c(d.INK), lw=1.5, zorder=2))
    hatch(cv, (-0.3, 0), (run + 0.3, 0), (0, -1))
    along, normal = u(alpha), u(alpha + 90)
    base_pt = add((0, 0), along, 1.6)
    side = 0.7
    corners = [base_pt, add(base_pt, along, side), add(add(base_pt, along, side), normal, side), add(base_pt, normal, side)]
    cv.ax.add_patch(Polygon(corners, closed=True, facecolor=c(d.WHITE), edgecolor=c(d.INK), lw=1.5, zorder=4))
    origin = add(add(base_pt, along, side / 2), normal, side / 2)
    for direction, name in ((alpha, "$x'$"), (alpha + 90, "$y'$")):
        tip = add(origin, u(direction), 1.4)
        cv.ax.add_patch(FancyArrowPatch(origin, tip, arrowstyle="-|>,head_length=8,head_width=3", mutation_scale=1,
                                        color=c(d.GRAPHITE), lw=1.25, shrinkA=0, shrinkB=0, zorder=5))
        cv.label(add(tip, u(direction), 0.28), name, LABEL_PT, d.GRAPHITE)
    cv.ax.add_patch(Arc((0, 0), 1.3, 1.3, theta1=0, theta2=alpha, color=c(d.GRAPHITE), lw=1.0, zorder=3))
    cv.label((0.95, 0.2), r"$\alpha$", ANGLE_PT, d.GRAPHITE)
    return cv.save(stem)


CONCEPTS = {
    "spring": spring_concept,
    "pulley": pulley_concept,
    "slope": slope_concept,
    "incline_axes": incline_axes_concept,
}
