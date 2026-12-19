"""University Physics Vol. 1 section decks: one module per section, named sCC_SS (e.g. s12_02 for 12.02)."""

from __future__ import annotations

from engine.up1_decks import (s12_02, s12_03, s12_04, s12_05, s12_06, s13_02, s13_03, s13_04, s13_05, s13_06,
                              s13_07, s13_08, s14_02, s14_03, s14_04, s14_05, s14_06, s14_07, s14_08, s14_09)

SECTIONS = {m.ID: m for m in (s12_02, s12_03, s12_04, s12_05, s12_06, s13_02, s13_03, s13_04, s13_05, s13_06,
                              s13_07, s13_08, s14_02, s14_03, s14_04, s14_05, s14_06, s14_07, s14_08, s14_09)}


def available() -> list[str]:
    """Section ids that have a deck module, in book order."""
    return sorted(SECTIONS)


def spec(section_id: str) -> dict:
    return SECTIONS[section_id].spec()
