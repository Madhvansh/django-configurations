# answered | env: base52
# Mixins that add to INSTALLED_APPS: a property with super() joins the lists,
# and a class can still replace the list instead.
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration

    class Avatar:
        @property
        def INSTALLED_APPS(self):
            return super().INSTALLED_APPS + ['avatar']

    class Toolbar:
        @property
        def INSTALLED_APPS(self):
            return super().INSTALLED_APPS + ['toolbar']

    class Base(Configuration):
        SECRET_KEY = 'x'
        INSTALLED_APPS = ['django.contrib.humanize']

    class Dev(Toolbar, Avatar, Base):
        pass
    """,
    files={'avatar/__init__.py': '', 'toolbar/__init__.py': ''},
    code='from django.conf import settings; print(settings.INSTALLED_APPS)')
check(r.stdout == "['django.contrib.humanize', 'avatar', 'toolbar']\n",
      f'INSTALLED_APPS: {r.stdout.strip() or last_line(r)}')
