"""Table of specifications: Chad gives the topics with their hours, the total number of items and points, and the
share of easy, average and difficult items; code fills the table.

Items per topic follow the hours; items per difficulty follow the split. Every cell is rounded so that each row adds
up to its topic's items and each column to its difficulty's items, exactly (largest remainder, done for rows,
columns and then cells). Item numbers are given in order: topic by topic, easy first.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

LEVELS = ("easy", "average", "difficult")
DEFAULT_SPLIT = {"easy": 30, "average": 50, "difficult": 20}


@dataclass
class Topic:
    key: str  # lesson id or any stable id
    name: str
    hours: float


@dataclass
class Row:
    key: str
    name: str
    hours: float
    percent: float
    items: int
    cells: dict[str, int]
    numbers: dict[str, list[int]] = field(default_factory=dict)
    points: float = 0.0


def largest_remainder(total: int, weights: list[float]) -> list[int]:
    """Whole numbers in proportion to `weights` that add up to `total` exactly."""
    s = sum(weights)
    if total < 0 or s <= 0:
        raise ValueError("weights must add up to more than zero")
    ideal = [total * w / s for w in weights]
    out = [math.floor(x) for x in ideal]
    order = sorted(range(len(weights)), key=lambda i: (-(ideal[i] - out[i]), i))
    for i in order[: total - sum(out)]:
        out[i] += 1
    return out


def _cells(row_totals: list[int], col_totals: list[int], ideal: list[list[float]]) -> list[list[int]]:
    """Integer table with the given row and column totals, as close as possible to `ideal`."""
    cells = [[math.floor(x) for x in r] for r in ideal]
    need_r = [t - sum(r) for t, r in zip(row_totals, cells)]
    need_c = [t - sum(cells[i][j] for i in range(len(cells))) for j, t in enumerate(col_totals)]
    order = sorted(((ideal[i][j] - cells[i][j], i, j) for i in range(len(cells)) for j in range(len(col_totals))),
                   key=lambda x: (-x[0], x[1], x[2]))
    for _, i, j in order:
        if need_r[i] > 0 and need_c[j] > 0:
            cells[i][j] += 1
            need_r[i] -= 1
            need_c[j] -= 1
    # whatever is still short: rows and columns are short by the same total and a cell has no upper limit, so
    # pairing them in order (north-west corner) always finishes with every total exact
    for i in range(len(cells)):
        for j in range(len(col_totals)):
            k = min(need_r[i], need_c[j])
            if k > 0:
                cells[i][j] += k
                need_r[i] -= k
                need_c[j] -= k
    return cells


def fill(topics: list[Topic], total_items: int, split: dict[str, float] | None = None,
         total_points: float | None = None) -> dict:
    """The filled table: rows (one per topic), column totals, and the item numbers in each cell."""
    split = split or DEFAULT_SPLIT
    if not topics:
        raise ValueError("choose at least one topic")
    if total_items < 1:
        raise ValueError("the test needs at least one item")
    if any(t.hours <= 0 for t in topics):
        raise ValueError("every topic needs more than zero hours")
    if sum(split.get(lv, 0) for lv in LEVELS) <= 0:
        raise ValueError("the difficulty split must add up to more than zero")
    hours = [t.hours for t in topics]
    row_totals = largest_remainder(total_items, hours)
    col_totals = largest_remainder(total_items, [split.get(lv, 0) for lv in LEVELS])
    s_h, s_l = sum(hours), sum(split.get(lv, 0) for lv in LEVELS)
    ideal = [[total_items * (h / s_h) * (split.get(lv, 0) / s_l) for lv in LEVELS] for h in hours]
    cells = _cells(row_totals, col_totals, ideal)

    rows, n = [], 1
    for t, items, c in zip(topics, row_totals, cells):
        row = Row(t.key, t.name, t.hours, round(100 * t.hours / s_h, 1), items, dict(zip(LEVELS, c)))
        for lv, k in zip(LEVELS, c):
            row.numbers[lv] = list(range(n, n + k))
            n += k
        rows.append(row)
    each = (total_points / total_items) if total_points else 1.0
    for r in rows:
        r.points = round(r.items * each, 2)
    return {"rows": rows, "levels": list(LEVELS), "columns": dict(zip(LEVELS, col_totals)),
            "total_items": total_items, "total_hours": s_h, "points_each": round(each, 2),
            "total_points": round(total_points if total_points else total_items, 2)}


def write_docx(head: dict, table: dict, path) -> object:
    """The filled table as a Word file (landscape-friendly widths, Table Grid)."""
    from engine.exams.docx_writer import _base_document, _para, _widths

    doc = _base_document()
    _para(doc, head["course"], bold=True, size=14, keep=True)
    _para(doc, f"Table of specifications: {head['name']}", bold=True, size=13, keep=True)
    _para(doc, " · ".join(x for x in (head.get("term", ""), head.get("instructor", "")) if x.strip()), keep=True)
    split = table["columns"]
    _para(doc, f"{table['total_items']} items, {table['total_points']:g} points ({table['points_each']:g} each). "
               f"Easy {split['easy']}, average {split['average']}, difficult {split['difficult']}.")
    cols = ["Topic", "Hours", "%", "Items", "Easy", "Average", "Difficult", "Points", "Item numbers"]
    t = doc.add_table(rows=1, cols=len(cols))
    t.style = "Table Grid"
    for cell, text in zip(t.rows[0].cells, cols):
        cell.text = text
        cell.paragraphs[0].runs[0].bold = True
    for r in table["rows"]:
        nums = "; ".join(f"{lv[0].upper()} {_ranges(r.numbers[lv])}" for lv in LEVELS if r.numbers[lv])
        for cell, v in zip(t.add_row().cells, [r.name, f"{r.hours:g}", f"{r.percent:g}", r.items, r.cells["easy"],
                                               r.cells["average"], r.cells["difficult"], f"{r.points:g}", nums]):
            cell.text = str(v)
    for cell, v in zip(t.add_row().cells, ["Total", f"{table['total_hours']:g}", "100", table["total_items"],
                                           split["easy"], split["average"], split["difficult"],
                                           f"{table['total_points']:g}", ""]):
        cell.text = str(v)
    _widths(t, [1.6, 0.5, 0.45, 0.5, 0.5, 0.65, 0.65, 0.55, 1.5])
    _para(doc, "E = easy, A = average, D = difficult. Items per topic follow the hours; every row and column adds up.",
          italic=True)
    doc.save(str(path))
    return path


def _ranges(numbers: list[int]) -> str:
    """[1, 2, 3, 7] -> "1-3, 7"."""
    out, start = [], None
    for i, n in enumerate(numbers):
        if start is None:
            start = n
        if i == len(numbers) - 1 or numbers[i + 1] != n + 1:
            out.append(f"{start}" if start == n else f"{start}-{n}")
            start = None
    return ", ".join(out)
