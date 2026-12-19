"""Phase 3 acceptance: write 20 generated problems for an independent re-solve.

problems.md holds only what a student sees (text and questions). answers.json holds the app's answer key and
the four choices per part. Usage: .venv\\Scripts\\python scripts\\phase3_problems.py [out-dir]
"""

from __future__ import annotations

import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from engine.problems import REGISTRY  # noqa: E402

PLAN = [("two_cable", 7), ("beam_point_udl", 7), ("ladder_wall", 6)]


def main(out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    picker = random.Random(20261219)
    md, key = ["# Phase 3: 20 generated problems\n", "Solve each from the text alone. Units are SI.\n"], []
    n = 0
    for tid, count in PLAN:
        t = REGISTRY[tid]
        for _ in range(count):
            n += 1
            seed = picker.randrange(1, 10**9)
            p = t.generate(seed)
            rng = random.Random(seed)
            md.append(f"\n## Problem {n}\n\n{p.text}\n")
            for k, st in enumerate(p.stages):
                md.append(f"({'abcdef'[k]}) {st.question}")
            parts = []
            for k, st in enumerate(p.stages):
                choices = p.choices(st.target, rng)
                parts.append({"part": "abcdef"[k], "target": st.target, "answer": p.show(st.target),
                              "value": p.answers[st.target],
                              "choices": [{"letter": "ABCD"[i], "text": c.text, "correct": c.correct}
                                          for i, c in enumerate(choices)]})
            key.append({"problem": n, "template": tid, "seed": seed, "params": p.params, "parts": parts})
    (out / "problems.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (out / "answers.json").write_text(json.dumps(key, indent=1), encoding="utf-8")
    print(f"wrote {n} problems to {out}")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("dev-data/phase3"))
