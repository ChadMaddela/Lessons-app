"""Offline OCR adapter: Tesseract, run as a local program by its full path. Nothing here uses the network.

The network guard refuses every child program; program_window() lets exactly this one executable start, with a
fixed argument list (no shell). The page image is written to a temporary file in the app's work folder and deleted
afterwards. Errors name the problem, never page text.
"""

from __future__ import annotations

import os
import subprocess
import tempfile
from pathlib import Path

from django.conf import settings

from core.safe_errors import SafeError
from lessons_site.config import app_dir, env_value
from privacy_gate.guard import local_program, program_window

DEFAULT_EXE = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
TIMEOUT_SECONDS = 120


def executable() -> Path | None:
    """The Tesseract program, if installed: TESSERACT_PATH in .env, else its usual install folder."""
    configured = env_value("TESSERACT_PATH")
    path = Path(configured) if configured else DEFAULT_EXE
    return path if local_program(str(path)) else None


def available() -> bool:
    return executable() is not None


def read_image(image) -> str:
    """Text of one page image (a PIL image), in English. Raises SafeError if OCR is missing or fails."""
    exe = executable()
    if exe is None:
        raise SafeError("Tesseract OCR is not installed, so scanned pages could not be read.")
    work = app_dir(Path(settings.TEACHING_ROOT)) / "ocr"
    work.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(suffix=".png", dir=work)
    os.close(fd)
    try:
        image.save(name, format="PNG")
        env = {k: v for k, v in os.environ.items() if k.upper() in ("SYSTEMROOT", "TEMP", "TMP", "PATH")}
        with program_window(str(exe)) as path:
            done = subprocess.run([path, name, "stdout", "-l", "eng", "--psm", "3"], executable=path,
                                  capture_output=True, timeout=TIMEOUT_SECONDS, env=env, shell=False,
                                  creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        if done.returncode != 0:
            raise SafeError(f"Tesseract stopped with code {done.returncode}.")
        return done.stdout.decode("utf-8", errors="replace")
    except subprocess.TimeoutExpired as exc:
        raise SafeError("Tesseract took too long on one page.") from exc
    finally:
        try:
            os.remove(name)
        except OSError:
            pass
