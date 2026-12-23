# answered | env: base52
# modify_settings() is for lists (append, prepend, remove). With DEBUG=True it
# fails in the same way without django-configurations; override_settings works.
from _case import check, last_line, run

TEST = """
from django.conf import settings
from django.test.utils import modify_settings, override_settings

with override_settings(DEBUG=True):
    print('override_settings', settings.DEBUG)
with modify_settings(INSTALLED_APPS={'append': 'django.contrib.humanize'}):
    print('modify_settings', settings.INSTALLED_APPS)
with modify_settings(DEBUG=True):
    pass
"""
ours = run(
    """
    from configurations import Configuration

    class Dev(Configuration):
        SECRET_KEY = 'x'
        DEBUG = False
        INSTALLED_APPS = []
    """, code=TEST)
plain = run("SECRET_KEY = 'x'\nDEBUG = False\nINSTALLED_APPS = []\n",
            code='import django\ndjango.setup()\n' + TEST, setup=False)
same = (ours.stdout, last_line(ours)) == (plain.stdout, last_line(plain))
check(same and 'override_settings True' in ours.stdout
      and last_line(plain).startswith('TypeError'),
      f'modify_settings(DEBUG=True): {last_line(ours)}; the same without '
      f'django-configurations: {same}; {ours.stdout.splitlines()}')
