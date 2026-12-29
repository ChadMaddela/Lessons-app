import os
import sys
import threading

from django.core.management.base import BaseCommand

from core.jobs import work
from privacy_gate import guard


def _exit_with_parent() -> None:
    """run_app.py gives the worker a pipe on stdin and never writes to it. When run_app ends in any way, even a
    crash that skips its clean-up, the pipe closes, this read returns, and the worker stops too. A job cut short
    is queued again when the next worker starts (core.jobs.requeue_interrupted)."""
    sys.stdin.buffer.read()
    os._exit(0)


class Command(BaseCommand):
    help = "Run background jobs (slide builds). --once: run what is queued, then stop."

    def add_arguments(self, parser):
        parser.add_argument("--once", action="store_true")
        parser.add_argument("--with-parent", action="store_true", help="stop when stdin closes (used by run_app)")
        parser.add_argument("--queue", choices=["main", "local"], required=True,
                            help="local: exam and PDF work, network locked to Ollama on 127.0.0.1; main: the rest")

    def handle(self, *args, once=False, with_parent=False, queue=None, **options):
        if queue == "local":
            guard.lock_local_only()  # before any job runs; cannot be undone in this process
        if with_parent:
            threading.Thread(target=_exit_with_parent, daemon=True).start()
        if not once:
            self.stdout.write("Worker running. Press Ctrl+C to stop.")
        n = work(once=once, queue=queue)
        self.stdout.write(f"Ran {n} job(s).")
