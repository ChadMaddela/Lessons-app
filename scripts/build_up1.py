"""Build University Physics Vol. 1 section decks (LibreTexts copy, CC BY 4.0) into the project.

Usage: .venv\\Scripts\\python scripts\\build_up1.py [12.02 ...]   (no ids: every section that has a module)

For each section: writes the spec (specs/up1/), builds the deck into assets/up1/decks/<NN Chapter>/, renders every
slide through PowerPoint into dev-data/up1/renders/<id>/, and runs the static and overflow checks.
The decks are drafts: each stays unapproved until Chad approves it in the app.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine import up1, up1_decks  # noqa: E402
from engine.checks import check_deck  # noqa: E402
from engine.deck import build_deck  # noqa: E402
from engine.render import render_deck  # noqa: E402
from engine.spec import Lesson  # noqa: E402
from engine.template import build_template  # noqa: E402

SPECS, DECKS, OUT = ROOT / "specs" / "up1", ROOT / "assets" / "up1" / "decks", ROOT / "dev-data" / "up1"


def safe(name: str) -> str:
    return "".join(ch for ch in name if ch not in '<>:"/\\|?*').strip()


def build_one(section_id: str, template: Path) -> bool:
    sec = up1.by_id(section_id)
    chap = up1.chapter(sec["chapter"])
    folder = safe(f"{chap['number']:02d} {chap['title']}")
    data = up1_decks.spec(section_id)
    lesson = Lesson.model_validate(data)
    spec_path = SPECS / folder / f"{section_id}.json"
    spec_path.parent.mkdir(parents=True, exist_ok=True)
    spec_path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    deck_path = DECKS / folder / safe(f"{section_id} {sec['title']}.pptx")
    deck_path.parent.mkdir(parents=True, exist_ok=True)
    report = build_deck(lesson, template, deck_path, OUT / "work" / section_id)
    problems = check_deck(deck_path)
    render = render_deck(deck_path, OUT / "renders" / section_id)
    print(f"{section_id}: {report.slides} slides -> {deck_path.relative_to(ROOT)}; "
          f"PowerPoint opened: {'yes' if render.opened_cleanly else 'NO'}; rendered {len(render.images)}")
    for line in report.splits:
        print("  split:", line)
    for line in problems + render.overflows:
        print("  PROBLEM:", line)
    return render.opened_cleanly and not problems and not render.overflows


def main() -> int:
    ids = sys.argv[1:] or up1_decks.available()
    template = build_template()
    ok = all([build_one(i, template) for i in ids])
    print("RESULT:", "all checks passed" if ok else "problems found")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
