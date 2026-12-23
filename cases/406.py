# fixed by pull request 414 | env: base52 | old: rel52
# Django 5.2 is listed as supported; the whole test suite passes with it too.
from importlib.metadata import metadata

import django
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration

    class Dev(Configuration):
        SECRET_KEY = 'x'
    """,
    manage=['check'])
listed = 'Framework :: Django :: 5.2' in (
    metadata('django-configurations').get_all('Classifier'))
check(r.returncode == 0 and django.VERSION[:2] == (5, 2) and listed,
      f'Django {django.__version__}: manage.py check: {last_line(r)}; '
      f'listed as supported: {listed}')
