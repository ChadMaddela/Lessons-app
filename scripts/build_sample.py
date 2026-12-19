"""Phase 1: build the template and the sample deck, render every slide through PowerPoint, report.

Usage: .venv\\Scripts\\python scripts\\build_sample.py [spec.json]
Writes only under ./dev-data/phase1 and ./templates.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.checks import check_deck  # noqa: E402
from engine.deck import build_deck  # noqa: E402
from engine.render import render_deck  # noqa: E402
from engine.spec import load_lesson  # noqa: E402
from engine.template import build_template  # noqa: E402

DEFAULT_SPEC = ROOT / "specs" / "statics-week04-equilibrium-particle-2d.json"
OUT = ROOT / "dev-data" / "phase1"

def main() -> int:
    spec_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SPEC
    lesson = load_lesson(spec_path)
    template = build_template()
    deck_path = OUT / f"Slides v{lesson.spec_version}.pptx"
    report = build_deck(lesson, template, deck_path, OUT / "work")
    print(f"Built {deck_path.relative_to(ROOT)}: {report.slides} slides")
    for line in report.splits:
        print("  split:", line)

    problems = check_deck(deck_path)
    render = render_deck(deck_path, OUT / "renders")
    print(f"PowerPoint opened the file: {'yes' if render.opened_cleanly else 'NO'}")
    print(f"Rendered {len(render.images)} slide images to {(OUT / 'renders').relative_to(ROOT)}")
    for line in problems + render.overflows:
        print("  PROBLEM:", line)
    if problems or render.overflows:
        print("RESULT: problems found")
        return 1
    print("RESULT: static checks and overflow check passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
