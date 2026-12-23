# fixed by commit 27f67a5, released in 2.4.2 | env: base52 | old: old241
# Settings in a package without __init__.py could not be imported.
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration

    class Dev(Configuration):
        SECRET_KEY = 'x'
    """,
    manage=['check'], files={'mysite/__init__.py': None})
check(r.returncode == 0 and 'no issues' in r.stdout,
      f'mysite/ without __init__.py: '
      f'{r.stdout.strip() or last_line(r)}')
