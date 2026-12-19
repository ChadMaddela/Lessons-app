"""University Physics Vol. 1 section decks: one module per section, named sCC_SS (e.g. s12_02 for 12.02)."""

from __future__ import annotations

from engine.up1_decks import s12_02

SECTIONS = {m.ID: m for m in (s12_02,)}


def available() -> list[str]:
    """Section ids that have a deck module, in book order."""
    return sorted(SECTIONS)


def spec(section_id: str) -> dict:
    return SECTIONS[section_id].spec()
