# unclear | env: apps
# Settings from django-appconf work in normal use, so the reports can not be
# repeated. They are lost only if the settings file itself imports the library,
# and then plain Django loses them too.
from importlib.metadata import version

from _case import check, last_line, run

LIBRARY = {
    'library/__init__.py': '',
    'library/conf.py': """
        from appconf import AppConf
        from django.conf import settings

        class LibraryConf(AppConf):
            COLOR = 'blue'
    """,
    'library/models.py': 'from .conf import settings\n',
}
SHOW = """
import library.models
from django.conf import settings
print(getattr(settings, 'LIBRARY_COLOR', 'lost'))
"""
OURS = """
from configurations import Configuration
class Dev(Configuration):
    SECRET_KEY = 'x'
    INSTALLED_APPS = ['library']
"""
PLAIN = "SECRET_KEY = 'x'\nINSTALLED_APPS = ['library']\n"
IMPORT = 'from library import conf\n'


def ours(settings):
    r = run(settings, code=SHOW, files=LIBRARY)
    return r.stdout.strip() or last_line(r)


def plain(settings):
    r = run(settings, code='import django\ndjango.setup()\n' + SHOW,
            setup=False, files=LIBRARY)
    return r.stdout.strip() or last_line(r)


normal = ours(OURS), plain(PLAIN)
imported = ours(IMPORT + OURS), plain(IMPORT + PLAIN)
check(normal == ('blue', 'blue') and imported == ('lost', 'lost'),
      f'django-appconf {version("django-appconf")}, with and without '
      f'django-configurations: normal use {normal}, library imported in the '
      f'settings file {imported}')
