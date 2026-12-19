"""Reference formatting. Code writes every reference from structured source records."""

from __future__ import annotations

from engine.spec import Person, Reference

Segment = tuple[str, bool]  # (text, italic)


def _initials(given: str) -> str:
    parts = given.replace("-", " ").split()
    return " ".join(f"{p[0]}." for p in parts if p)


def _apa_author(p: Person) -> str:
    return f"{p.family}, {_initials(p.given)}"


def apa_authors(people: list[Person]) -> str:
    names = [_apa_author(p) for p in people]
    if len(names) == 1:
        return names[0]
    if len(names) <= 20:
        return ", ".join(names[:-1]) + ", & " + names[-1]
    return ", ".join(names[:19]) + ", . . . " + names[-1]


def apa7(ref: Reference) -> list[Segment]:
    """APA 7 reference as text segments, so the title can be italic. With no person as author, the publishing
    organisation is the group author (and is not repeated as publisher); with neither, the title comes first."""
    year = f"({ref.year})." if ref.year else "(n.d.)."
    publisher = ref.publisher
    if ref.authors:
        segs: list[Segment] = [(f"{apa_authors(ref.authors)} {year} ", False)]
    elif ref.publisher:
        segs, publisher = [(f"{ref.publisher}. {year} ", False)], None
    else:
        segs = [(ref.title, True), (f" {year}", False)]
        if ref.url:
            segs.append((f" {ref.url}", False))
        return segs
    segs.append((ref.title, True))
    end = f" ({ref.edition} ed.)." if ref.kind == "book" and ref.edition else "."
    segs.append((end + (" " if publisher else ""), False))
    if publisher:
        segs.append((f"{publisher}.", False))
    if ref.url:
        segs.append((f" {ref.url}", False))
    return segs


def ieee(ref: Reference, number: int) -> list[Segment]:
    names = [f"{_initials(p.given)} {p.family}" for p in ref.authors] or ([ref.publisher] if ref.publisher else [])
    if not names:
        authors = ""
    elif len(names) == 1:
        authors = names[0]
    else:
        authors = ", ".join(names[:-1]) + ", and " + names[-1]
    segs: list[Segment] = [(f"[{number}] {authors}, " if authors else f"[{number}] ", False), (ref.title, True)]
    tail = []
    if ref.edition:
        tail.append(f"{ref.edition} ed")
    if ref.publisher:
        tail.append(ref.publisher)
    if ref.year:
        tail.append(str(ref.year))
    segs.append(((", " + ", ".join(tail)) if tail else "", False))
    segs.append((f". [Online]. Available: {ref.url}" if ref.url else ".", False))
    return segs


def sort_key(ref: Reference) -> tuple[str, int]:
    return (ref.authors[0].family.lower() if ref.authors else ref.title.lower(), ref.year or 0)
