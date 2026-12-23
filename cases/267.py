# answered | env: types
# The mypy plugin of django-stubs loads the settings without django-configurations.
# A plugin file of three lines installs the importer first.
from importlib.metadata import version

from _case import check, run


def mypy(plugin):
    r = run(
        """
        from configurations import Configuration

        class Dev(Configuration):
            SECRET_KEY = 'x'
            INSTALLED_APPS = ['app']
        """,
        setup=False,
        files={
            'mypy.ini': f"""
                [mypy]
                plugins = {plugin}
                [mypy.plugins.django-stubs]
                django_settings_module = "mysite.settings"
            """,
            'mypy_configurations.py': """
                from configurations import importer
                from mypy_django_plugin.main import plugin
                importer.install()
            """,
            'app/__init__.py': '',
            'app/models.py': """
                from django.db import models

                class Author(models.Model):
                    name = models.CharField(max_length=10)

                class Book(models.Model):
                    author = models.ForeignKey('app.Author', models.CASCADE)

                    def author_name(self) -> str:
                        reveal_type(self.author.name)
                        return self.author.nothing
            """},
        code="""
            import subprocess, sys
            r = subprocess.run([sys.executable, '-m', 'mypy', 'app'],
                               capture_output=True, text=True)
            print(r.stdout, r.stderr)
        """)
    return r.stdout


without = mypy('mypy_django_plugin.main')
with_file = mypy('./mypy_configurations.py')
errors = [li for li in with_file.splitlines() if 'error:' in li]
check('Error constructing plugin' in without
      and 'Revealed type is "str"' in with_file and len(errors) == 1
      and 'has no attribute "nothing"' in errors[0],
      f'mypy {version("mypy")}, django-stubs {version("django-stubs")}: '
      f'mypy_django_plugin.main: {without.strip().splitlines()[0]}; '
      f'with the plugin file: {errors}')
