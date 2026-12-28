"""The folder tree under the teaching root, with names that are safe on Windows."""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path

from django.conf import settings

from core.safe_errors import SafeError

ROOT_FOLDERS = ["Question Bank", "Reference PDFs", "Backups"]
COURSE_FOLDERS = ["00 Syllabus", "01 Lessons", "02 Exams/Midterm", "02 Exams/Final"]
LESSONS_DIR = "01 Lessons"
MAX_NAME = 80
MAX_PATH = 240  # Windows' classic limit is 260; leave room for "Slides v12.pptx"-style names

_RESERVED = {"CON", "PRN", "AUX", "NUL"} | {f"{p}{i}" for p in ("COM", "LPT") for i in range(10)}
_BAD = re.compile(r'[<>"/\\|?*\x00-\x1f]')


def safe_name(text: str, max_len: int = MAX_NAME) -> str:
    """A folder or file name Windows accepts: no reserved characters or device names, no trailing dot or space."""
    s = unicodedata.normalize("NFC", text)
    s = "".join(ch for ch in s if unicodedata.category(ch) not in ("Cc", "Cf"))  # no bidi or control characters
    s = s.replace(":", " -")
    s = _BAD.sub(" ", s)
    s = re.sub(r"\s+", " ", s).strip(" .")
    if len(s) > max_len:
        cut = s[:max_len]
        s = (cut.rsplit(" ", 1)[0] if " " in cut[max_len // 2 :] else cut).strip(" .")
    if s.split(".")[0].upper() in _RESERVED:
        s = "_" + s
    return s or "Untitled"


def root() -> Path:
    return Path(settings.TEACHING_ROOT)


def resolve(relative: str) -> Path:
    """Absolute path of a stored relative folder; refuses anything outside the teaching root."""
    base = root().resolve()
    path = (base / relative).resolve()
    if path != base and base not in path.parents:
        raise SafeError("A stored path points outside the teaching folder.")
    return path


def _check_length(path: Path) -> None:
    if len(str(path)) > MAX_PATH:
        raise SafeError(f"The folder path would be {len(str(path))} characters; Windows allows about {MAX_PATH}. "
                        "Use a shorter name.")


def ensure_root() -> None:
    for name in ROOT_FOLDERS:
        (root() / name).mkdir(parents=True, exist_ok=True)


def course_folder(name: str, term: str) -> str:
    rel = f"{safe_name(name)}/{safe_name(term, 40)}"
    _check_length(root() / rel / LESSONS_DIR / ("W" * MAX_NAME))
    return rel


def make_course_tree(rel: str) -> None:
    ensure_root()
    for sub in COURSE_FOLDERS:
        resolve(f"{rel}/{sub}").mkdir(parents=True, exist_ok=True)


def lesson_folder(course_rel: str, week: int, title: str) -> str:
    rel = f"{course_rel}/{LESSONS_DIR}/{safe_name(f'Week {week:02d} - {title}')}"
    _check_length(root() / rel / "Sample Problems v99.docx")
    return rel


def make_lesson_folder(rel: str) -> Path:
    path = resolve(rel)
    path.mkdir(parents=True, exist_ok=True)
    return path
