# happens, only on Django 4.2 and 5.0 (no longer supported by Django) | env: base42
# A project that still uses the old storage settings can't start.
import django
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration

    class Dev(Configuration):
        SECRET_KEY = 'x'
        DEFAULT_FILE_STORAGE = 'django.core.files.storage.FileSystemStorage'
    """,
    manage=['diffsettings'])
check('are mutually exclusive' in last_line(r),
      f'Django {django.__version__}: diffsettings: {last_line(r)}')
