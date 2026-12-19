"""Problem templates. REGISTRY maps a template id to its object."""

from engine.problems.base import Template
from engine.problems.beam import SimpleBeam
from engine.problems.ladder import Ladder
from engine.problems.two_cable import TwoCable

REGISTRY: dict[str, Template] = {t.id: t for t in (TwoCable(), SimpleBeam(), Ladder())}
