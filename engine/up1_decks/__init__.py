"""University Physics Vol. 1 section decks: one module per section, named sCC_SS (e.g. s12_02 for 12.02).
Every module in this package with that name pattern is registered; each must define ID, TITLE and spec()."""

from __future__ import annotations

import importlib
import pkgutil
import re

_NAME = re.compile(r"s\d\d_\d\d")
SECTIONS = {}
for _info in pkgutil.iter_modules(__path__):
    if _NAME.fullmatch(_info.name):
        _mod = importlib.import_module(f"{__name__}.{_info.name}")
        SECTIONS[_mod.ID] = _mod


def available() -> list[str]:
    """Section ids that have a deck module, in book order."""
    return sorted(SECTIONS, key=lambda i: tuple(int(n) for n in i.split(".")))


def spec(section_id: str) -> dict:
    return SECTIONS[section_id].spec()
