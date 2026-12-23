# happens | env: base61 | pull request: 415
# A Value inside DATABASES breaks parallel tests on Python 3.14: Django sends
# the database settings to its worker processes with pickle, and a BooleanValue
# can't be unpickled. The pool starts dead workers again forever.
from _case import check, run

r = run(
    """
    from configurations import Configuration, values

    class Dev(Configuration):
        SECRET_KEY = 'x'
        INSTALLED_APPS = ['app']
        DATABASES = {'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': 'db.sqlite3',
            'ATOMIC_REQUESTS': values.BooleanValue(True),
        }}
    """,
    manage=['test', 'app', '--parallel=2'],
    seconds=6,
    files={
        # The import is at the top, so that 413b does not get in the way.
        'manage.py': """
            import os
            import sys

            os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
            os.environ.setdefault('DJANGO_CONFIGURATION', 'Dev')

            from configurations.management import execute_from_command_line

            if __name__ == '__main__':
                execute_from_command_line(sys.argv)
        """,
        'app/__init__.py': '',
        'app/tests.py': """
            from django.test import TestCase

            class One(TestCase):
                def test_one(self): pass

            class Two(TestCase):
                def test_two(self): pass
        """,
    })
errors = [li for li in r.stderr.splitlines() if li.startswith('ValueError')]
if errors:
    endless = ' (the run never ends)' if r.returncode is None else ''
    check(True, f'test --parallel: {errors[0]}{endless}')
check(False, f'test --parallel: exit code {r.returncode}')
