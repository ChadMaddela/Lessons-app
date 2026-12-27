"""Report whether the tools and keys the Lessons app needs are ready.

Standard library only. Never prints a key value. Never touches C:\\Teaching.
Exit code 0 when everything needed for the current phase (Phase 1) is ready.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = ROOT / ".env"
KEY_NAMES = ("GEMINI_API_KEY", "YOUTUBE_API_KEY")


def run_version(cmd: list[str]) -> str | None:
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
    except (OSError, subprocess.TimeoutExpired):
        return None
    text = (out.stdout or out.stderr).strip()
    return text.splitlines()[0] if text else None


def version_tuple(text: str | None) -> tuple[int, ...]:
    match = re.search(r"(\d+)\.(\d+)", text or "")
    return (int(match.group(1)), int(match.group(2))) if match else (0, 0)


def find_exe(name: str, fallbacks: list[Path]) -> str | None:
    found = shutil.which(name)
    if found:
        return found
    for path in fallbacks:
        if path.exists():
            return str(path)
    return None


def office_app_installed(exe: str) -> bool:
    if sys.platform != "win32":
        return False
    import winreg

    key = rf"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\{exe}"
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key):
            return True
    except OSError:
        return False


def keys_set() -> dict[str, bool]:
    """Return only whether each key has a non-empty value. Values are never returned."""
    result = {name: False for name in KEY_NAMES}
    if not ENV_FILE.exists():
        return result
    for line in ENV_FILE.read_text(encoding="utf-8", errors="ignore").splitlines():
        name, sep, value = line.partition("=")
        name = name.strip()
        if sep and name in result:
            result[name] = bool(value.strip().strip('"').strip("'"))
    return result


def main() -> int:
    rows: list[tuple[str, str, bool, str]] = []  # (needed in, item, ready, detail)

    rows.append(("Phase 1", "Python >= 3.11", sys.version_info >= (3, 11), sys.version.split()[0]))

    git = run_version(["git", "--version"])
    rows.append(("Phase 1", "Git", git is not None, git or "not found"))

    node = run_version(["node", "--version"])
    rows.append(("Phase 1", "Node.js >= 20", version_tuple(node) >= (20, 0), node or "not found"))

    npm_exe = shutil.which("npm.cmd") or shutil.which("npm")
    npm = run_version([npm_exe, "--version"]) if npm_exe else None
    rows.append(("Phase 1", "npm", npm is not None, npm or "not found"))

    ppt = office_app_installed("POWERPNT.EXE")
    word = office_app_installed("Winword.exe")
    soffice = find_exe("soffice", [Path(r"C:\Program Files\LibreOffice\program\soffice.exe")])
    renderer_ok = ppt or soffice is not None
    detail = "PowerPoint" if ppt else ("LibreOffice" if soffice else "neither PowerPoint nor LibreOffice")
    rows.append(("Phase 1", "Slide renderer", renderer_ok, detail))
    rows.append(("Phase 3", "Word (or LibreOffice)", word or soffice is not None, "Word" if word else detail))

    rows.append(("Phase 1", ".gitignore excludes .env", ".env" in (ROOT / ".gitignore").read_text(encoding="utf-8")
                 if (ROOT / ".gitignore").exists() else False, ""))

    try:
        import django
        import rest_framework
        web = f"Django {django.__version__}, DRF {rest_framework.__version__}"
    except ImportError:
        web = None
    rows.append(("Phase 2", "Django + DRF installed", web is not None, web or "run pip install -r requirements.txt"))
    built = (ROOT / "frontend" / "dist" / "index.html").exists()
    rows.append(("Phase 2", "Screens built", built, "frontend/dist" if built else "cd frontend; npm install; npm run build"))

    default_tess = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
    tess = find_exe("tesseract", [default_tess])
    tess_note = ("found" if tess and Path(tess) == default_tess else
                 "found; the app uses it only if TESSERACT_PATH in .env names it" if tess else
                 "not installed (free: UB Mannheim Windows build)")
    rows.append(("Phase 6", "Tesseract OCR", tess is not None, tess_note))

    ollama = find_exe("ollama", [Path.home() / "AppData/Local/Programs/Ollama/ollama.exe"])
    rows.append(("Phase 7", "Ollama", ollama is not None, "found" if ollama else "not installed"))

    env_exists = ENV_FILE.exists()
    rows.append(("Phase 5", ".env file", env_exists, "present" if env_exists else "copy .env.example to .env"))
    phase_for = {"GEMINI_API_KEY": "Phase 5", "YOUTUBE_API_KEY": "Phase 8"}
    for name, is_set in keys_set().items():
        rows.append((phase_for[name], name, is_set, "set" if is_set else "empty"))

    width = max(len(r[1]) for r in rows)
    print(f"{'Needed':<8} {'Item':<{width}}  Status   Detail")
    for phase, item, ok, det in rows:
        print(f"{phase:<8} {item:<{width}}  {'ready  ' if ok else 'MISSING'}  {det}")

    blocking = [r for r in rows if r[0] == "Phase 1" and not r[2]]
    print()
    if blocking:
        print(f"NOT READY for Phase 1: {len(blocking)} item(s) missing.")
        return 1
    print("READY for Phase 1. Later items can wait until their phase.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
