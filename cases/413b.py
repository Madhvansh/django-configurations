# happens | env: base61 | not reported yet, found while testing 413
# Parallel tests on Python 3.14 fail with the manage.py from the documentation,
# without any Value in DATABASES: the worker process does not run the part
# under `if __name__ == "__main__"`, so the importer is not installed there.
from _case import check, run

r = run(
    """
    from configurations import Configuration

    class Dev(Configuration):
        SECRET_KEY = 'x'
        INSTALLED_APPS = ['app']
        DATABASES = {'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': 'db.sqlite3',
        }}
    """,
    manage=['test', 'app', '--parallel=2'],
    seconds=15,
    files={
        'app/__init__.py': '',
        'app/tests.py': """
            from django.test import TestCase

            class One(TestCase):
                def test_one(self): pass

            class Two(TestCase):
                def test_two(self): pass
        """,
    })
errors = [li for li in r.stderr.splitlines() if 'importer wasn' in li]
check(r.returncode != 0 and bool(errors),
      f'documented manage.py test --parallel: '
      f'{errors[0].split(": ", 1)[1][:70] if errors else r.returncode}')
