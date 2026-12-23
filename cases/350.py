# docs, the misleading error is fixed by pull request 386 | env: base52 | old: rel52
# DOTENV set in pre_setup() works. A missing file ended in AppRegistryNotReady.
from _case import check, last_line, run

SETTINGS = """
    from configurations import Configuration, values

    class Dev(Configuration):
        SECRET_KEY = 'x'
        COLOR = values.Value()

        @classmethod
        def pre_setup(cls):
            cls.DOTENV = '.env.dev'
            super().pre_setup()
"""
SHOW = 'from django.conf import settings; print(settings.COLOR)'
there = run(SETTINGS, code=SHOW, files={'.env.dev': 'DJANGO_COLOR=blue\n'})
missing = run(SETTINGS, manage=['migrate'])
check(there.stdout == 'blue\n'
      and "Couldn't read .env file with the path .env.dev" in last_line(missing),
      f'file exists: {there.stdout.strip() or last_line(there)}; '
      f'file missing: {last_line(missing)}')
