"""Where the app keeps its data. Set TEACHING_ROOT in the environment or in .env (default ./dev-data/Teaching).

The app reads only the keys it needs from .env and never prints their values.
"""

from __future__ import annotations

import os
import secrets
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
ENV_FILE = REPO / ".env"
DEFAULT_ROOT = REPO / "dev-data" / "Teaching"
APP_DIR_NAME = "_app"  # database, secret key and build work files, inside the teaching root


def env_value(key: str) -> str | None:
    """The process environment wins over .env, so tests and dev runs can pin the root."""
    if os.environ.get(key):
        return os.environ[key]
    if not ENV_FILE.is_file():
        return None
    for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
        name, sep, value = line.partition("=")
        if sep and name.strip() == key and not line.lstrip().startswith("#"):
            return value.strip().strip('"').strip("'") or None
    return None


def teaching_root() -> Path:
    raw = env_value("TEACHING_ROOT")
    root = Path(raw) if raw else DEFAULT_ROOT
    if not root.is_absolute():
        root = REPO / root
    return root.resolve()


def app_dir(root: Path) -> Path:
    path = root / APP_DIR_NAME
    path.mkdir(parents=True, exist_ok=True)
    return path


def secret_key(root: Path) -> str:
    """Made once per data folder; never printed."""
    path = app_dir(root) / "secret_key"
    if not path.exists():
        path.write_text(secrets.token_urlsafe(50), encoding="utf-8")
    return path.read_text(encoding="utf-8").strip()
