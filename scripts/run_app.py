"""Start the Lessons app: the web server on http://127.0.0.1:8000 and the job worker. Ctrl+C stops both.

Usage: .venv\\Scripts\\python scripts\\run_app.py
Build the screens first (once, and after screen changes): cd frontend, npm install, npm run build.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "lessons_site.settings")
HOST, PORT = "127.0.0.1", int(os.environ.get("LESSONS_PORT", "8000"))  # local only, never 0.0.0.0


def main() -> int:
    manage = [sys.executable, str(ROOT / "manage.py")]
    subprocess.run([*manage, "migrate", "--noinput", "-v", "0"], check=True, cwd=ROOT)
    # stdin is a pipe this process holds open and never writes: if this process dies, even in a crash, the pipe
    # closes and the worker stops with it (no orphan worker running old code)
    worker = subprocess.Popen([*manage, "run_worker", "--with-parent"], cwd=ROOT, stdin=subprocess.PIPE)
    try:
        from waitress import serve

        from lessons_site.wsgi import application

        print(f"Lessons app: http://{HOST}:{PORT}  (Ctrl+C to stop)", flush=True)
        serve(application, host=HOST, port=PORT, threads=4)
    except KeyboardInterrupt:
        pass
    finally:
        worker.terminate()
        worker.wait(timeout=10)
    return 0


if __name__ == "__main__":
    sys.exit(main())
