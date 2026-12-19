"""Phase 2 acceptance, through the running app's API (the same calls the Lesson screen makes):

build the deck, edit the built file as a user would in PowerPoint, build again, and check both versions exist and the
edited file was left alone. Run against dev data only. Prints file names, versions, states and PASS/FAIL.

Usage: start scripts/run_app.py (with TEACHING_ROOT inside ./dev-data), then:
       .venv\\Scripts\\python scripts\\phase2_acceptance.py [lesson_id]
"""

from __future__ import annotations

import hashlib
import http.cookiejar
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

from pptx import Presentation

ROOT = Path(__file__).resolve().parent.parent
BASE = "http://127.0.0.1:8000"
jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))


def call(path: str, data: dict | None = None, method: str | None = None) -> dict:
    token = next((c.value for c in jar if c.name == "csrftoken"), "")
    req = urllib.request.Request(f"{BASE}/api/{path}", method=method or ("POST" if data is not None else "GET"),
                                 data=None if data is None else json.dumps(data).encode(),
                                 headers={"Content-Type": "application/json", "X-CSRFToken": token,
                                          "Referer": BASE + "/"})
    with opener.open(req, timeout=30) as r:
        return json.loads(r.read())


def build(lesson_id: int, force: bool = False) -> dict:
    job = call(f"lessons/{lesson_id}/build", {"force": force})
    t0 = time.time()
    while job["status"] in ("queued", "running"):
        if time.time() - t0 > 600:
            raise SystemExit("FAIL: build took over 10 minutes (is the worker running?)")
        time.sleep(2)
        job = call(f"jobs/{job['id']}")
    print(f"  job {job['id']}: {job['status']} in {time.time() - t0:.0f} s  {job['result'].get('message') or job['error']}")
    return job


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    lesson_id = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    opener.open(BASE + "/", timeout=30).read()  # gets the CSRF cookie, like the browser
    lesson = call(f"lessons/{lesson_id}")
    teaching = Path(os.environ.get("TEACHING_ROOT") or ROOT / "dev-data" / "Teaching")
    folder = teaching / lesson["folder"]
    if (ROOT / "dev-data").resolve() not in folder.resolve().parents:
        raise SystemExit("FAIL: refusing to run outside ./dev-data")
    before = {o["version"] for o in lesson["outputs"]}
    print(f"Lesson {lesson_id}, spec v{lesson['spec_version']}, existing slide versions: {sorted(before) or 'none'}")

    print("1. Build the deck")
    first = build(lesson_id, force=bool(before))
    v1 = first["result"]["version"]
    p1 = folder / f"Slides v{v1}.pptx"

    print(f"2. Edit Slides v{v1}.pptx as a user would (change slide 2's title, save)")
    prs = Presentation(str(p1))
    prs.slides[1].shapes.title.text_frame.text = "What you will be able to do today"
    prs.save(str(p1))
    edited_hash = sha(p1)
    state = next(o["state"] for o in call(f"lessons/{lesson_id}")["outputs"] if o["version"] == v1)
    print(f"  app now reports Slides v{v1}: {state}")

    print("3. Build again")
    second = build(lesson_id)
    v2 = second["result"]["version"]
    p2 = folder / f"Slides v{v2}.pptx"

    outputs = {o["version"]: o for o in call(f"lessons/{lesson_id}")["outputs"]}
    checks = {
        "first build succeeded": first["status"] == "done",
        "app saw the edit": state == "edited",
        "second build made a new version": second["status"] == "done" and v2 == v1 + 1,
        "both files exist": p1.is_file() and p2.is_file(),
        "edited file untouched": sha(p1) == edited_hash
        and Presentation(str(p1)).slides[1].shapes.title.text_frame.text == "What you will be able to do today",
        "new file is a fresh build": outputs[v2]["state"] == "unchanged"
        and Presentation(str(p2)).slides[1].shapes.title.text_frame.text == "What you will be able to do",
        "no build check problems": not second["result"].get("checks"),
    }
    print(f"Files in the lesson folder: {sorted(p.name for p in folder.glob('*.pptx'))}")
    print(f"Slides in v{v2}: {outputs[v2]['slide_count']}")
    for name, ok in checks.items():
        print(f"  {'PASS' if ok else 'FAIL'}: {name}")
    print("RESULT:", "PASS" if all(checks.values()) else "FAIL")
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
