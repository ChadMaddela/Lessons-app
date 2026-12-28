"""Phase 7: compare qwen3.5:4b and qwen3.5:9b on the same tasks, with fixed seeds.

Material is open or fake only: problem texts from the templates, and lesson text from the University Physics specs
(LibreTexts copies, CC BY 4.0). Code judges what code can: a rewording passes only if engine.problems.reword accepts
it; a conceptual question is "well formed" if it has a stem, four different choices, a key in range and no number to
compute. Whether a question is good is Chad's call on the rating screen.

  phase7_compare.py            -> dev-data/phase7/compare.json and compare.md
"""

from __future__ import annotations

import json
import os
import re
import statistics
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "lessons_site.settings")

import django  # noqa: E402

django.setup()

from engine.problems import REGISTRY  # noqa: E402
from engine.problems.reword import check_reword  # noqa: E402
from privacy_gate import local_ai  # noqa: E402
from privacy_gate.labels import Text  # noqa: E402

OUT = REPO / "dev-data" / "phase7"
LESSONS = ["5.02", "6.02", "8.03", "12.02"]  # Vol. 1 sections: forces, friction, energy, static equilibrium
SEEDS = range(5)
QUESTIONS = 5


def lesson_text(section: str) -> str:
    path = next((REPO / "specs" / "up1").glob(f"*/{section}.json"))
    spec = json.loads(path.read_text(encoding="utf-8"))
    lines = [spec["title"]]
    for s in spec["slides"]:
        if s.get("layout") in ("content", "content_diagram", "two_content", "text"):
            lines.append(s.get("title", ""))
            lines += [i["text"] for i in s.get("body", []) if i.get("text")]
    return "\n".join(x for x in lines if x)[:6000]


def well_formed(q: dict) -> list[str]:
    issues = []
    choices = q.get("choices") or []
    if not str(q.get("stem", "")).strip():
        issues.append("no stem")
    if len(choices) != 4 or len({str(c).strip().lower() for c in choices}) != 4:
        issues.append("choices not 4 different")
    if not isinstance(q.get("answer"), int) or not 0 <= q["answer"] <= 3:
        issues.append("key out of range")
    if re.search(r"\d+(\.\d+)?\s*(N|kg|m|s|J|W|°)\b", str(q.get("stem", ""))):
        issues.append("asks for a calculation")
    return issues


def gpu_split(model: str) -> str:
    """Share of the loaded model in graphics memory, from Ollama's /api/ps on this PC."""
    import http.client

    conn = http.client.HTTPConnection(local_ai.HOST, local_ai.PORT, timeout=10)
    try:
        conn.request("GET", "/api/ps")
        data = json.loads(conn.getresponse().read())
    finally:
        conn.close()
    m = next((x for x in data.get("models", []) if x.get("name") == model), None)
    if not m or not m.get("size"):
        return "?"
    return f"{100 * m.get('size_vram', 0) / m['size']:.0f}% GPU, {m['size'] / 2**30:.1f} GB"


def run_model(model: str) -> dict:
    res = {"model": model, "reword": [], "conceptual": [], "seconds": [], "tps": []}
    t0 = time.perf_counter()
    first = local_ai.ask(local_ai.task("reword", model, (Text("A 10 N box rests on a table.", "open", "app"),),
                                       seed=999))
    res["load_seconds"] = first["load_seconds"]
    res["first_call_seconds"] = round(time.perf_counter() - t0, 1)
    res["gpu"] = gpu_split(model)
    for t in REGISTRY.values():
        for seed in SEEDS:
            orig = t.generate(seed).text
            out = local_ai.ask(local_ai.task("reword", model, (Text(orig, "open", "app"),), seed=seed + 1))
            new = str(out["reply"].get("text", ""))
            reasons = check_reword(orig, new)
            res["reword"].append({"template": t.id, "seed": seed, "original": orig, "reworded": new,
                                  "accepted": not reasons, "reasons": reasons})
            res["seconds"].append(out["seconds"])
            res["tps"].append(out["tokens_per_second"])
    for section in LESSONS:
        text = lesson_text(section)
        out = local_ai.ask(local_ai.task("conceptual", model, (Text(text, "open", f"up1:{section}"),),
                                         count=QUESTIONS, seed=11, temperature=0.4))
        qs = out["reply"].get("questions") or []
        res["seconds"].append(out["seconds"])
        res["tps"].append(out["tokens_per_second"])
        res["conceptual"].append({"section": section, "seconds": out["seconds"],
                                  "questions": [{**q, "issues": well_formed(q)} for q in qs]})
    return res


def summary(r: dict) -> dict:
    qs = [q for c in r["conceptual"] for q in c["questions"]]
    return {"model": r["model"], "first_call_s": r["first_call_seconds"], "load_s": r["load_seconds"], "gpu": r["gpu"],
            "median_call_s": round(statistics.median(r["seconds"]), 1),
            "tokens_per_s": round(statistics.median([x for x in r["tps"] if x]), 1),
            "reword_accepted": f"{sum(x['accepted'] for x in r['reword'])}/{len(r['reword'])}",
            "questions": len(qs), "well_formed": sum(not q["issues"] for q in qs),
            "conceptual_s_per_lesson": round(statistics.median(c["seconds"] for c in r["conceptual"]), 1)}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    have = local_ai.models_available()
    results = [run_model(m) for m in local_ai.OLLAMA_MODELS if m in have]
    (OUT / "compare.json").write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    rows = [summary(r) for r in results]
    md = ["| | " + " | ".join(r["model"] for r in rows) + " |", "|---|" + "---|" * len(rows)]
    for key, name in [("first_call_s", "First call (load), s"), ("gpu", "Runs on"), ("median_call_s", "Median call, s"),
                      ("tokens_per_s", "Tokens per second"), ("reword_accepted", "Rewordings accepted by code"),
                      ("well_formed", "Well-formed questions"), ("questions", "Questions written"),
                      ("conceptual_s_per_lesson", "Seconds per 5 questions")]:
        md.append(f"| {name} | " + " | ".join(str(r[key]) for r in rows) + " |")
    (OUT / "compare.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
