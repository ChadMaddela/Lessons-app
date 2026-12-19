"""Error text that is safe to show or log: never the exception message unless the app wrote it.

Exception messages can carry lesson text (a pydantic error echoes the input, a KeyError shows a key). Private text
must never reach logs, job records or API replies, so only the exception type, the code location and messages
written by this app (SafeError, our own validators) get through.
"""

from __future__ import annotations

import logging
import traceback
from pathlib import Path

from pydantic import ValidationError
from rest_framework.response import Response
from rest_framework.views import exception_handler

from engine.particle import CheckFailed

REPO = Path(__file__).resolve().parent.parent
MAX_LINE = 200


class SafeError(Exception):
    """An error whose message was written by this app and holds no lesson text."""


def code_location(tb, frames: int = 6) -> str:
    """'file.py:12 in func' for the last few frames: file names, line numbers and function names only."""
    out = []
    for fr in traceback.extract_tb(tb)[-frames:]:
        path = Path(fr.filename)
        try:
            name = path.resolve().relative_to(REPO).as_posix()
        except ValueError:
            name = path.name
        out.append(f"{name}:{fr.lineno} in {fr.name}")
    return " <- ".join(reversed(out))


def describe_validation(err: ValidationError, limit: int = 5) -> list[str]:
    """Field path and rule broken, without the input value."""
    lines = []
    for e in err.errors(include_input=False, include_url=False, include_context=False)[:limit]:
        where = ".".join(str(p) for p in e["loc"]) or "spec"
        lines.append(f"{where}: {e['msg']}"[:MAX_LINE])
    extra = err.error_count() - limit
    if extra > 0:
        lines.append(f"and {extra} more")
    return lines


def safe_message(exc: BaseException) -> str:
    if isinstance(exc, ValidationError):
        return "The lesson spec is not valid: " + "; ".join(describe_validation(exc))
    if isinstance(exc, (SafeError, CheckFailed)):
        return str(exc)[: MAX_LINE * 2]
    if isinstance(exc, PermissionError):
        return "Windows refused access to a file. Is it open in PowerPoint? Close it and try again."
    return f"{type(exc).__name__} (details withheld because they may contain lesson text)"


class SafeLogFilter(logging.Filter):
    """Swap an exception record's message and traceback for its type and code location."""

    def filter(self, record: logging.LogRecord) -> bool:
        if record.exc_info and record.exc_info[1] is not None:
            exc = record.exc_info[1]
            record.msg = "%s: %s [%s]"
            record.args = (record.name, safe_message(exc), code_location(exc.__traceback__))
            record.exc_info = None
            record.exc_text = None
        return True


def api_exception_handler(exc, context):
    response = exception_handler(exc, context)  # DRF's own errors: app-written messages
    if response is not None:
        return response
    if isinstance(exc, ValidationError):
        return Response({"detail": "The lesson spec is not valid.", "errors": describe_validation(exc, 20)},
                        status=400)
    if isinstance(exc, SafeError):
        return Response({"detail": str(exc)}, status=getattr(exc, "status", 400))
    logging.getLogger("core.api").error("API error", exc_info=exc)
    return Response({"detail": safe_message(exc)}, status=500)
