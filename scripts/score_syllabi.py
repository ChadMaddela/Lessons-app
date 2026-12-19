"""Score the syllabus reader on the fake syllabi against truth.json: per file, fields right out of fields checked.

Prints counts and the fields that differ (fake data only). Usage:
  .venv\\Scripts\\python scripts\\score_syllabi.py [dir]   (after scripts\\make_fake_syllabi.py)
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from engine.syllabus.read import read  # noqa: E402

FIELDS = ["week_from", "week_to", "kind", "topic", "subtopics", "outcomes", "hours"]


def score(rows: list[dict], truth: list[dict], check_outcomes: bool = True,
          check_hours: bool = True) -> tuple[int, int, list[str]]:
    right = total = 0
    diffs = []
    for i, want in enumerate(truth):
        got = rows[i] if i < len(rows) else {}
        for f in FIELDS:
            if (f == "outcomes" and not check_outcomes) or (f == "hours" and not check_hours):
                continue
            total += 1
            if got.get(f) == want[f]:
                right += 1
            else:
                diffs.append(f"row {i + 1} {f}: got {got.get(f)!r}, want {want[f]!r}")
    if len(rows) != len(truth):
        diffs.append(f"{len(rows)} rows, want {len(truth)}")
    return right, total, diffs


def main(folder: Path) -> int:
    truth = json.loads((folder / "truth.json").read_text(encoding="utf-8"))
    worst = 1.0
    for name, want in truth.items():
        for ext in (".docx", ".pdf"):
            path = folder / f"{name}{ext}"
            if not path.exists():
                continue
            reading = read(path)
            right, total, diffs = score(reading.rows, want, check_outcomes=name != "week_list",
                                        check_hours=name != "week_list")
            worst = min(worst, right / total)
            print(f"{path.name}: {right}/{total} fields right ({100 * right / total:.1f}%) | {' '.join(reading.notes)}")
            for d in diffs[:12]:
                print("   " + d)
    scan = folder / "scanned.pdf"
    if scan.exists():
        print(f"scanned.pdf: {len(read(scan).rows)} rows | {' '.join(read(scan).notes)}")
    return 0 if worst >= 0.95 else 1


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("dev-data/syllabi")))
