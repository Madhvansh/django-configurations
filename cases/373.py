# happens, only on Django 4.2 (no longer supported by Django) | env: base42
# Warnings about deprecated settings that the project never set.
import django
from _case import check, run

r = run(
    """
    from configurations import Configuration

    class Dev(Configuration):
        SECRET_KEY = 'x'
    """,
    manage=['check'], options=['-Wd'])
names = [n for n in ('USE_DEPRECATED_PYTZ', 'CSRF_COOKIE_MASKED', 'USE_L10N')
         if any(n in li and 'RemovedInDjango' in li
                for li in r.stderr.splitlines())]
check(bool(names), f'Django {django.__version__}: python -Wd manage.py check '
      f'warns about {names or "nothing"}')
