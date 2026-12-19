from django.core.management.base import BaseCommand

from core.jobs import work


class Command(BaseCommand):
    help = "Run background jobs (slide builds). --once: run what is queued, then stop."

    def add_arguments(self, parser):
        parser.add_argument("--once", action="store_true")

    def handle(self, *args, once=False, **options):
        if not once:
            self.stdout.write("Worker running. Press Ctrl+C to stop.")
        n = work(once=once)
        self.stdout.write(f"Ran {n} job(s).")
