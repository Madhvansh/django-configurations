# fixed by pull request 386 (b8f66f7) | env: base52 | old: rel52
# A missing package for a URL value was hidden behind "You must set
# settings.ALLOWED_HOSTS if DEBUG is False."
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration, values

    class Dev(Configuration):
        SECRET_KEY = 'x'
        DEBUG = True
        DATABASES = values.DatabaseURLValue('sqlite:///db.sqlite3')
    """,
    manage=['runserver', '127.0.0.1:0'], seconds=15,
    files={'dj_database_url.py': "raise ImportError('not installed')"})
check("Could not import 'dj_database_url.parse'" in last_line(r),
      f'runserver: {last_line(r)}')
