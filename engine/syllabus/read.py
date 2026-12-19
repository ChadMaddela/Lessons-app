"""Read a syllabus (.docx or .pdf) into topic rows, by rules only: no AI.

A row is {"id", "week_from", "week_to", "kind", "topic", "subtopics", "outcomes", "hours"}; kind is "lesson",
"exam" or "other". The reader looks first for a learning-plan table (a header with a week column and a topic
column, as in OBE syllabi); if there is none, it reads "Week N: topic" lines. Notes say what it did, in counts
only, so they are safe to log.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

ROLE_PATTERNS = [  # checked in this order; each role goes to the first column that matches
    ("week", re.compile(r"\bweeks?\b|\bwk\.?\b|\bsessions?\b|time ?frame", re.I)),
    ("outcomes", re.compile(r"outcome|\bilos?\b|\bclos?\b|objective|competenc", re.I)),
    ("topic", re.compile(r"topic|content|subject matter|lesson|course outline|\bunits?\b|module", re.I)),
    ("hours", re.compile(r"hours?|\bhrs?\b|allot|duration|no\. ?of", re.I)),
]
EXAM = re.compile(r"\b(mid-?term|final|prelim(?:inary)?|pre-?final|major|periodic(?:al)?)\s+(exam(?:ination)?s?)\b"
                  r"|^\s*(mid-?term|finals?|prelims?)\s*$", re.I)
OTHER = re.compile(r"^\s*(course\s+)?orientation\s*$|^\s*(vmgo|holiday|no class(es)?|review)\b", re.I)
MARKER = re.compile(r"^\s*(?:[•●▪■◦○►➢✓*\-–—]|o(?=\s)|\(?\d{1,2}(?:\.\d{1,2})+[.)]?(?=\s)"
                    r"|\(?\d{1,2}[.)]|\(?[a-hA-H][.)]|\(?(?:i{1,3}|iv|v|vi{1,3}|ix|x)[.)])\s*")
HEADING = re.compile(r"^\s*(chapter|unit|module|lesson|topic|part)\s*[\divxlIVXL]+\s*[:.\-–]?\s*", re.I)
LEAD_IN = re.compile(r"(able to|students?|learners?|should|will|can|topics?|contents?|outcomes?)\b.*:\s*$", re.I)
WEEK_LINE = re.compile(r"^\s*(?:weeks?|wk\.?)\s*(\d{1,2})(?:\s*(?:-|–|—|to|&|and|,)\s*(\d{1,2}))?\s*[:.\-–—)]?\s*(.*)$",
                       re.I)
HOURS = re.compile(r"(\d+(?:\.\d+)?)\s*(min|minutes|hrs?|hours?)?", re.I)

MAX_WEEK = 30


@dataclass
class Reading:
    rows: list[dict]
    notes: list[str] = field(default_factory=list)


# ---------- cell text ----------


def _clean(text: str | None) -> str:
    text = (text or "").replace("\xa0", " ").replace("​", "")
    return "\n".join(re.sub(r"[ \t]+", " ", line).strip() for line in text.splitlines())


def items(text: str | None, wrapped: bool = False) -> list[str]:
    """Split a cell into its items, without bullets or numbering. `wrapped`: lines may be soft wraps (PDF)."""
    lines = [ln for ln in _clean(text).splitlines() if ln]
    if wrapped:
        has_markers = any(MARKER.match(ln) for ln in lines)
        joined: list[str] = []
        for ln in lines:
            starts_item = bool(MARKER.match(ln)) if has_markers else not (joined and _continues(joined[-1], ln))
            if joined and not starts_item:
                joined[-1] = _join_wrap(joined[-1], ln)
            else:
                joined.append(ln)
        lines = joined
    out = []
    for ln in lines:
        ln = MARKER.sub("", ln, count=1).strip()
        if ln and not LEAD_IN.search(ln) and ln not in out:
            out.append(ln)
    return out


def _join_wrap(prev: str, line: str) -> str:
    """Join a soft-wrapped line. A line ending in "-" keeps it: Word does not hyphenate by itself."""
    return prev + line if prev.endswith(("-", "–")) else f"{prev} {line}"


def _continues(prev: str, line: str) -> bool:
    """A PDF line that carries on the previous one: the previous has no end mark and this starts in lower case."""
    return not re.search(r"[.;:!?)]$", prev) and (line[:1].islower() or prev.endswith(("-", ",", "and", "of", "the")))


def weeks(text: str | None) -> tuple[int | None, int | None]:
    nums = [int(n) for n in re.findall(r"\d{1,2}", _clean(text)) if 0 < int(n) <= MAX_WEEK]
    return (min(nums), max(nums)) if nums else (None, None)


def hours(text: str | None) -> float | None:
    m = HOURS.search(_clean(text))
    if not m:
        return None
    value = float(m.group(1))
    return round(value / 60, 2) if (m.group(2) or "").lower().startswith("min") else value


def _title(topic_items: list[str]) -> tuple[str, list[str]]:
    """Topic title and subtopics from a topic cell. "Chapter 2: Force Vectors" -> "Force Vectors"."""
    if not topic_items:
        return "", []
    first, rest = topic_items[0], topic_items[1:]
    stripped = HEADING.sub("", first).strip()
    if not stripped and rest:  # "Chapter 2" alone on its line: the title is on the next one
        stripped, rest = rest[0], rest[1:]
    return stripped or first, rest


def make_row(n: int, week_text: str | None, topic_text: str | None, outcome_text: str | None,
             hours_text: str | None, wrapped: bool, row_text: str = "") -> dict:
    topic_items = items(topic_text, wrapped)
    whole = " ".join([_clean(week_text), *topic_items, _clean(row_text).replace("\n", " ")])
    exam = EXAM.search(whole)
    title, subs = _title(topic_items)
    kind = "exam" if exam else "other" if OTHER.search(title) else "lesson"
    if exam and (not title or EXAM.search(title)):
        title, subs = _exam_name(exam), []
    w_from, w_to = weeks(week_text)
    return {"id": f"r{n}", "week_from": w_from, "week_to": w_to, "kind": kind, "topic": title, "subtopics": subs,
            "outcomes": [] if kind == "exam" else items(outcome_text, wrapped), "hours": hours(hours_text)}


def _exam_name(m: re.Match) -> str:
    word = (m.group(1) or m.group(3) or "").lower().replace("-", "")
    return {"midterm": "Midterm Examination", "final": "Final Examination", "finals": "Final Examination",
            "prelim": "Preliminary Examination", "prelims": "Preliminary Examination",
            "preliminary": "Preliminary Examination", "prefinal": "Pre-final Examination"}.get(
        word, f"{word.title()} Examination")


# ---------- tables ----------

Cell = tuple[object, str]  # (identity of a merged cell or None, text)


def header_roles(cells: list[str]) -> dict[str, int]:
    roles: dict[str, int] = {}
    for role, pattern in ROLE_PATTERNS:
        for i, text in enumerate(cells):
            if i not in roles.values() and pattern.search(text or "") and len(text or "") < 80:
                roles[role] = i
                break
    return roles if "topic" in roles and ("week" in roles or "outcomes" in roles) else {}


def rows_from_tables(tables: list[list[list[Cell]]], wrapped: bool) -> tuple[list[dict], list[str]]:
    rows: list[dict] = []
    roles: dict[str, int] = {}
    width = 0
    used_tables = 0
    for table in tables:
        if not table:
            continue
        found = header_roles([t for _, t in table[0]])
        if found:
            roles, width, body = found, len(table[0]), table[1:]
        elif roles and len(table[0]) == width:  # a plan table carried on to the next page, without its header
            body = table
        else:
            roles, width = {}, 0
            continue
        used_tables += 1
        previous: list[Cell] | None = None
        after_break = wrapped and bool(rows)  # in a PDF, a new table piece may start with the rest of a split row
        for raw in body:
            row = _unmerge(raw, previous)
            previous = raw
            if header_roles([t for _, t in raw]) == roles:  # a repeated header row
                continue
            get = {role: (row[i] if i < len(row) else "") for role, i in roles.items()}
            if not any(get.values()):
                continue
            if after_break and not get.get("week"):
                _append_split(rows[-1], get, wrapped)
                after_break = False
                continue
            after_break = False
            exam_text = " ".join(t for t in row if t and EXAM.search(t))  # e.g. one cell merged across columns
            new = make_row(len(rows) + 1, get.get("week"), get.get("topic"), get.get("outcomes"), get.get("hours"),
                           wrapped, exam_text)
            if not get.get("week") and rows and not _is_new_topic(new):
                _append(rows[-1], new)  # the rest of a row inside merged cells
            else:
                if not get.get("week") and rows:  # a second topic inside the same merged week cell
                    new["week_from"], new["week_to"] = rows[-1]["week_from"], rows[-1]["week_to"]
                rows.append(new)
    notes = [f"Read {used_tables} learning-plan table(s): {len(rows)} rows."] if used_tables else []
    return rows, notes


def _unmerge(raw: list[Cell], previous: list[Cell] | None) -> list[str]:
    """Text per column; a cell merged down from the row above (same identity) counts as empty."""
    out = []
    for i, (key, text) in enumerate(raw):
        same = previous is not None and key is not None and i < len(previous) and previous[i][0] is key
        repeat = i > 0 and key is not None and raw[i - 1][0] is key  # merged across columns
        out.append("" if same or repeat else text)
    return out


def _is_new_topic(row: dict) -> bool:
    return bool(row["topic"]) and row["kind"] == "lesson" and len(row["subtopics"]) > 0


def _append_split(target: dict, cells: dict, wrapped: bool) -> None:
    """The rest of a row that a page break split: its first line may finish the last item before the break."""
    for role, key in (("topic", "subtopics"), ("outcomes", "outcomes")):
        lines = [ln for ln in _clean(cells.get(role)).splitlines() if ln]
        if not lines:
            continue
        marked = any(MARKER.match(ln) for ln in lines)
        last = target[key][-1] if target[key] else (target["topic"] if key == "subtopics" else "")
        joined = False
        while last and lines and not MARKER.match(lines[0]) and (marked or _continues(last, lines[0])):
            last, joined = _join_wrap(last, lines.pop(0)), True
        if joined:
            if target[key]:
                target[key][-1] = last
            else:
                target["topic"] = last
            if target[key] and LEAD_IN.search(target[key][-1]):  # "...students should be" + "able to:"
                target[key].pop()
        target[key] += [x for x in items("\n".join(lines), wrapped) if x not in target[key]]
    target["hours"] = target["hours"] or hours(cells.get("hours"))


def _append(target: dict, extra: dict) -> None:
    for key in ("subtopics", "outcomes"):
        target[key] += [x for x in ([extra["topic"]] if key == "subtopics" and extra["topic"] else []) + extra[key]
                        if x not in target[key]]
    target["hours"] = target["hours"] or extra["hours"]


# ---------- plain "Week N: topic" lines ----------


HEADING_LINE = "\x00"  # read_docx puts this before a heading paragraph: it ends the current week's subtopics


def rows_from_lines(lines: list[str]) -> tuple[list[dict], list[str]]:
    rows: list[dict] = []
    collecting = True
    for line in lines:
        m = WEEK_LINE.match(line.lstrip(HEADING_LINE))
        if not m and line.startswith(HEADING_LINE):
            collecting = False
            continue
        if m:
            collecting, marked = True, None
            text = m.group(3).strip()
            rows.append(make_row(len(rows) + 1, f"{m.group(1)}-{m.group(2) or m.group(1)}", text, None, None, False))
            if not text:
                rows[-1]["topic"] = ""
        elif rows and collecting and line.strip():
            has_marker = bool(MARKER.match(line))
            item = MARKER.sub("", line, count=1).strip()
            subs = rows[-1]["subtopics"]
            if not rows[-1]["topic"]:
                rows[-1]["topic"] = _title([item])[0]
            elif marked and not has_marker:  # bulleted subtopics, then a plain line: a wrap, or the list ended
                if subs and _continues(subs[-1], item):
                    subs[-1] = _join_wrap(subs[-1], item)
                else:
                    collecting = False
            elif item and not LEAD_IN.search(item) and len(item) < 200:
                marked = has_marker if marked is None else marked
                subs.append(item)
    for r in rows:
        if r["kind"] == "lesson" and EXAM.search(r["topic"]):
            r["kind"], r["topic"] = "exam", _exam_name(EXAM.search(r["topic"]))
        if r["kind"] == "exam":
            r["subtopics"] = []
    notes = [f"No learning-plan table found; read {len(rows)} \"Week N\" lines."] if rows else []
    return rows, notes


# ---------- files ----------


def read_docx(path: Path) -> Reading:
    from docx import Document

    doc = Document(str(path))
    tables = []
    for t in doc.tables:
        tables.append([[(c._tc, c.text) for c in row.cells] for row in t.rows])
    rows, notes = rows_from_tables(tables, wrapped=False)
    if not rows:
        lines = [(HEADING_LINE if p.style is not None and p.style.name.lower().startswith(("heading", "title"))
                  else "") + p.text for p in doc.paragraphs]
        rows, notes = rows_from_lines(lines)
    return Reading(rows, notes or ["Found no weeks or topics in this file."])


def read_pdf(path: Path) -> Reading:
    import pdfplumber

    tables, lines, chars = [], [], 0
    with pdfplumber.open(str(path)) as pdf:
        for page in pdf.pages:
            chars += len(page.chars)
            for t in page.extract_tables():
                tables.append([[(None, c) for c in row] for row in t])
            lines += (page.extract_text() or "").splitlines()
        pages = len(pdf.pages)
    if chars == 0:
        return Reading([], [f"This PDF has {pages} page(s) but no text layer (a scan). Reading scans needs OCR, "
                            "which comes in Phase 6. Use the Word file, or add the topics by hand."])
    rows, notes = rows_from_tables(tables, wrapped=True)
    if not rows:
        rows, notes = rows_from_lines(lines)
    return Reading(rows, notes or ["Found no weeks or topics in this file."])


def read(path: Path) -> Reading:
    suffix = path.suffix.lower()
    if suffix == ".docx":
        return read_docx(path)
    if suffix == ".pdf":
        return read_pdf(path)
    raise ValueError("unsupported file type")
