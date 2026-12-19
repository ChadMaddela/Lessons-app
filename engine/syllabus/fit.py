"""Fit syllabus rows to the course's weeks and class minutes, and say what does not fit.

One class meeting a week (PROMPT section 2). A topic over several weeks is split into parts by its subtopics;
several topics in one week are joined. Exam weeks hold no lesson. Flags are short and name weeks, not text.
"""

from __future__ import annotations

import math

DEFAULT_SPLIT_180 = [  # PROMPT section 7
    {"part": "Title, outcomes, recap", "minutes": 10, "slides": 3},
    {"part": "Concepts", "minutes": 75, "slides": 25},
    {"part": "Worked problems", "minutes": 70, "slides": 14},
    {"part": "Quiz", "minutes": 15, "slides": 0},
    {"part": "Summary and references", "minutes": 10, "slides": 2},
]


def default_split(minutes: int) -> list[dict]:
    """The section 7 split, scaled to the class length; minutes still add up exactly."""
    scale = minutes / 180
    out = [{**p, "minutes": round(p["minutes"] * scale), "slides": round(p["slides"] * scale)} for p in DEFAULT_SPLIT_180]
    out[1]["minutes"] += minutes - sum(p["minutes"] for p in out)  # rounding goes to Concepts
    return out


def split_problems(split_minutes: int) -> int:
    return max(0, round(split_minutes / 10))  # 10 minutes per worked problem


def fit(rows: list[dict], n_weeks: int, minutes: int) -> tuple[list[dict], list[str]]:
    """A plan entry per week 1..n_weeks, and flags for Chad to look at."""
    flags: list[str] = []
    slots: dict[int, list[dict]] = {w: [] for w in range(1, n_weeks + 1)}
    groups: list[tuple[int, int, list[dict]]] = []
    for r in rows:
        a, b = r.get("week_from"), r.get("week_to") or r.get("week_from")
        if a is None:
            flags.append(f"“{_short(r)}” has no week, so it is not placed.")
            continue
        a, b = min(a, b), max(a, b)
        if groups and (groups[-1][0], groups[-1][1]) == (a, b):
            groups[-1][2].append(r)
        else:
            groups.append((a, b, [r]))
    fixed = sorted({w for a, b, ms in groups for m in ms if m["kind"] != "lesson" for w in range(a, b + 1)})
    periods: dict[int, list[tuple[int, int, list[dict]]]] = {}
    for a, b, members in groups:
        _check_hours(members, a, b, minutes, flags)
        lessons = [m for m in members if m["kind"] == "lesson"]
        for m in members:
            if m["kind"] != "lesson":
                for w in range(a, b + 1):
                    _put(slots, w, {**_entry(m), "kind": m["kind"]}, flags, n_weeks)
        if lessons:
            periods.setdefault(sum(1 for f in fixed if f < a), []).append((a, b, lessons))
    for period in periods.values():
        if _overlaps(period):
            placed = _reflow(period, fixed)
            first, last = min(a for a, _, _ in period), max(b for _, b, _ in period)
            flags.append(f"Weeks {first}–{last}: the syllabus weeks overlap, so these topics were placed in order, "
                         "one after another. Check them.")
        else:
            placed = [p for a, b, lessons in period for p in _spread(lessons, list(range(a, b + 1)))]
        for w, entry in placed:
            if entry.pop("_empty_part", False):
                flags.append(f"Week {w}: “{entry['title'][:60]}” has no subtopics; add some or join it to "
                             "the week before.")
            _put(slots, w, entry, flags, n_weeks)
    plan = []
    for w in range(1, n_weeks + 1):
        entries = slots[w]
        if not entries:
            flags.append(f"Week {w} has no topic.")
            plan.append({"week": w, "kind": "empty", "title": "", "subtopics": [], "outcomes": [], "minutes": 0,
                         "rows": []})
            continue
        lesson_entries = [e for e in entries if e["kind"] == "lesson"]
        others = [e for e in entries if e["kind"] != "lesson"]
        if lesson_entries and others:
            what = "an exam" if others[0]["kind"] == "exam" else "a non-lesson row"
            flags.append(f"Week {w} has a lesson and {what}; only the lesson is planned.")
        if len(lesson_entries) > 1:
            flags.append(f"Week {w} has {len(lesson_entries)} topics; they are joined into one lesson.")
        chosen = lesson_entries or others
        plan.append(_join(w, chosen, minutes))
    return plan, flags


def _short(row: dict, n: int = 40) -> str:
    t = row.get("topic") or "(no topic)"
    return t if len(t) <= n else t[: n - 1] + "…"


def _entry(row: dict) -> dict:
    return {"kind": row["kind"], "title": row["topic"], "subtopics": list(row["subtopics"]),
            "outcomes": list(row["outcomes"]), "rows": [row.get("id", "")]}


def _put(slots: dict, week: int, entry: dict, flags: list[str], n_weeks: int) -> None:
    if week not in slots:
        msg = f"Weeks after {n_weeks} are outside the course; “{entry['title'][:40]}” in week {week} is not placed."
        if msg not in flags:
            flags.append(msg)
        return
    slots[week].append(entry)


def _overlaps(period: list[tuple[int, int, list[dict]]]) -> bool:
    spans = sorted((a, b) for a, b, _ in period)
    return any(spans[i + 1][0] <= spans[i][1] for i in range(len(spans) - 1))


def _reflow(period: list[tuple[int, int, list[dict]]], fixed: list[int]) -> list[tuple[int, dict]]:
    """Overlapping week ranges: put the topics in their order over the period's free weeks. A topic's weight is
    its share of its range, so a two-week topic still tends to get two weeks."""
    first, last = min(a for a, _, _ in period), max(b for _, b, _ in period)
    free = [w for w in range(first, last + 1) if w not in fixed]
    lessons, weights = [], []
    for a, b, members in period:
        outcomes = next((r["outcomes"] for r in members if r["outcomes"]), [])
        for r in members:
            lessons.append({**r, "outcomes": list(r["outcomes"] or outcomes)})
            weights.append((b - a + 1) / len(members))
    return _spread(lessons, free, weights)


def _spread(lessons: list[dict], weeks: list[int], weights: list[float] | None = None) -> list[tuple[int, dict]]:
    """Place k lesson rows over the given weeks: one each, split a topic over several weeks, or share weeks."""
    n, k = len(weeks), len(lessons)
    group_outcomes = next((r["outcomes"] for r in lessons if r["outcomes"]), [])  # one merged outcome cell
    if k >= n:  # share: consecutive rows fill the weeks as evenly as possible
        per = math.ceil(k / n)
        return [(weeks[i // per], {**_entry(r), "outcomes": list(r["outcomes"] or group_outcomes)})
                for i, r in enumerate(lessons)]
    weight = weights or [len(r["subtopics"]) for r in lessons]  # by default, more subtopics get more weeks
    weeks_for = [1] * k
    for _ in range(n - k):
        i = max(range(k), key=lambda j: (weight[j] / weeks_for[j], -j))
        weeks_for[i] += 1
    out, at = [], 0
    for r, count in zip(lessons, weeks_for):
        subs = r["subtopics"]
        size = math.ceil(len(subs) / count) if subs else 0
        for part in range(count):
            e = _entry(r)
            e["outcomes"] = e["outcomes"] or list(group_outcomes)
            if count > 1:
                e["title"] = f"{r['topic']} (part {part + 1} of {count})"
                e["subtopics"] = subs[part * size:(part + 1) * size]
                e["_empty_part"] = not e["subtopics"]
            out.append((weeks[at], e))
            at += 1
    return out


def _join(week: int, entries: list[dict], minutes: int) -> dict:
    first = entries[0]
    title = first["title"] if len(entries) == 1 else " and ".join(e["title"] for e in entries if e["title"])
    joined = {"week": week, "kind": first["kind"], "title": title, "subtopics": [], "outcomes": [], "rows": [],
              "minutes": minutes if first["kind"] == "lesson" else 0}
    for e in entries:
        joined["subtopics"] += [s for s in e["subtopics"] if s not in joined["subtopics"]]
        joined["outcomes"] += [o for o in e["outcomes"] if o not in joined["outcomes"]]
        joined["rows"] += [r for r in e["rows"] if r not in joined["rows"]]
    return joined


def _check_hours(members: list[dict], a: int, b: int, minutes: int, flags: list[str]) -> None:
    total = sum(m["hours"] or 0 for m in members if m["kind"] == "lesson")
    if not total:
        return
    per_week = total * 60 / (b - a + 1)
    if abs(per_week - minutes) > 0.1 * minutes:
        where = f"week {a}" if a == b else f"weeks {a}–{b}"
        flags.append(f"The syllabus gives {total:g} h for {where} ({per_week:.0f} min a week); "
                     f"classes are {minutes} min.")
