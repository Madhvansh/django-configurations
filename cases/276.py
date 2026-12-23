# answered | env: lint
# pylint-django needs one more option to find the settings.
from importlib.metadata import version

from _case import check, run


def pylint(*options):
    r = run(
        """
        from configurations import Configuration

        class Dev(Configuration):
            SECRET_KEY = 'x'
            INSTALLED_APPS = ['app']
        """,
        setup=False,
        files={
            'app/__init__.py': '',
            'app/models.py': """
                from django.db import models

                class Author(models.Model):
                    name = models.CharField(max_length=10)

                class Book(models.Model):
                    author = models.ForeignKey('app.Author', models.CASCADE)

                    def author_name(self):
                        return self.author.name.upper() + self.author.nothing
            """},
        code=f"""
            import subprocess, sys
            r = subprocess.run(
                [sys.executable, '-m', 'pylint', '--errors-only',
                 '--load-plugins=pylint_django',
                 '--django-settings-module=mysite.settings', *{options}, 'app'],
                capture_output=True, text=True)
            print(r.stdout, r.stderr)
        """)
    return r.stdout


without = pylint()
with_hook = pylint('--init-hook=import configurations; configurations.setup()')
found = [li for li in with_hook.splitlines() if 'E1101' in li]
check('importer wasn' in without and len(found) == 1 and "'nothing'" in found[0],
      f'pylint {version("pylint")}, pylint-django {version("pylint-django")}: '
      f'without the option: {"fails" if "importer wasn" in without else "ok"}; '
      f'with --init-hook="import configurations; configurations.setup()": '
      f'{found}')
