# answered | env: base52
# A script that starts with django.setup() needs configurations.setup().
from _case import check, last_line, run

SETTINGS = """
    from configurations import Configuration

    class Dev(Configuration):
        SECRET_KEY = 'x'
        INSTALLED_APPS = ['django.contrib.auth', 'django.contrib.contenttypes']
"""
USE = "from django.contrib.auth.models import User; print(User.__name__)"
django = run(SETTINGS, setup=False,
             code=f'import django; django.setup(); {USE}')
ours = run(SETTINGS, setup=False,
           code=f'import configurations; configurations.setup(); {USE}')
check('importer wasn' in last_line(django) and ours.stdout == 'User\n',
      f'django.setup(): {last_line(django).split(": ")[0]}; '
      f'configurations.setup(): {ours.stdout.strip() or last_line(ours)}')
