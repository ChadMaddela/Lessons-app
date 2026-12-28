"""Django settings. Single user, local only: bound to 127.0.0.1, no login, CSRF kept on."""

from __future__ import annotations

import os
from pathlib import Path

from lessons_site.config import REPO, app_dir, secret_key, teaching_root

TEACHING_ROOT = teaching_root()
SECRET_KEY = secret_key(TEACHING_ROOT)
DEBUG = os.environ.get("LESSONS_DEBUG") == "1"
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]
FRONTEND_DIST = REPO / "frontend" / "dist"

INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django.contrib.auth",  # DRF needs AnonymousUser; there is no login
    "rest_framework",
    "core",
    "privacy_gate",  # the only code allowed online; its ready() blocks every other connection
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "lessons_site.urls"
WSGI_APPLICATION = "lessons_site.wsgi.application"
TEMPLATES = [{"BACKEND": "django.template.backends.django.DjangoTemplates", "DIRS": [], "APP_DIRS": False}]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": app_dir(TEACHING_ROOT) / "lessons.sqlite3",
        "OPTIONS": {
            # WAL lets the web process read while the worker writes.
            "init_command": "PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;",
            "transaction_mode": "IMMEDIATE",
            "timeout": 20,
        },
    }
}
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Manila"
USE_TZ = True

# Uploads: lesson spec JSON only, small.
SPEC_UPLOAD_MAX_BYTES = 2 * 1024 * 1024
SYLLABUS_UPLOAD_MAX_BYTES = 20 * 1024 * 1024
LIBRARY_UPLOAD_MAX_BYTES = 400 * 1024 * 1024  # a whole textbook PDF
FILE_UPLOAD_TEMP_DIR = str(app_dir(TEACHING_ROOT) / "uploads")  # big uploads stay inside the teaching folder
Path(FILE_UPLOAD_TEMP_DIR).mkdir(parents=True, exist_ok=True)
DATA_UPLOAD_MAX_MEMORY_SIZE = 3 * 1024 * 1024
FILE_UPLOAD_MAX_MEMORY_SIZE = 3 * 1024 * 1024

CSRF_COOKIE_SAMESITE = "Strict"
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = "DENY"

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": ["core.csrf.EnforceCsrf"],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.AllowAny"],
    "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"],
    "DEFAULT_PARSER_CLASSES": ["rest_framework.parsers.JSONParser", "rest_framework.parsers.MultiPartParser"],
    "EXCEPTION_HANDLER": "core.safe_errors.api_exception_handler",
    "UNAUTHENTICATED_USER": None,
}

# Log records keep the exception type and code location, never the exception message (it may hold lesson text).
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "filters": {"safe": {"()": "core.safe_errors.SafeLogFilter"}},
    "handlers": {"console": {"class": "logging.StreamHandler", "filters": ["safe"]}},
    "root": {"handlers": ["console"], "level": "WARNING"},
    # Replace Django's default handlers so every record passes the filter.
    "loggers": {
        "django": {"handlers": ["console"], "level": "WARNING", "propagate": False},
        "django.server": {"handlers": ["console"], "level": "INFO", "propagate": False},
        # PDF readers log page contents at DEBUG level: never let those records through, whatever the root level.
        "pdfminer": {"level": "ERROR"},
        "pdfplumber": {"level": "ERROR"},
        "pypdfium2": {"level": "ERROR"},
        "PIL": {"level": "ERROR"},
    },
}

# Offline AI (Ollama on 127.0.0.1) by task; both must be in privacy_gate.local_ai.OLLAMA_MODELS.
# See docs/PHASE7_MODELS.md: 4B rewords fast (code rejects any change); 9B writes better conceptual questions.
LOCAL_MODELS = {"reword": "qwen3.5:4b", "conceptual": "qwen3.5:9b"}
