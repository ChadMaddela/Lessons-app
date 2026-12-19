"""Django's command-line tool. Examples: migrate, test, run_worker, seed_dev."""

import os
import sys

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "lessons_site.settings")
    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)
