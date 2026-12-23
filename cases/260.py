# answered | env: apps
# "Couldn't find configuration 'Local'": the class is in config/settings/local.py
# but DJANGO_SETTINGS_MODULE is config.settings, which does not import it.
from _case import check, run

WSGI = """
    import os
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    os.environ.setdefault('DJANGO_CONFIGURATION', 'Local')
    from configurations.wsgi import get_wsgi_application
    application = get_wsgi_application()
"""
LOCAL = """
    from configurations import Configuration

    class Local(Configuration):
        SECRET_KEY = 'x'
        ALLOWED_HOSTS = ['*']
"""


def gunicorn(init):
    r = run('', setup=False, env={'DJANGO_SETTINGS_MODULE': 'config.settings',
                                  'DJANGO_CONFIGURATION': 'Local'},
            files={'config/__init__.py': '', 'config/wsgi.py': WSGI,
                   'config/settings/__init__.py': init,
                   'config/settings/local.py': LOCAL},
            code="""
                import subprocess, sys
                r = subprocess.run(
                    [sys.executable, '-m', 'gunicorn', '--check-config',
                     'config.wsgi'], capture_output=True, text=True)
                print(r.returncode, r.stderr[-600:])
            """)
    return r.stdout.strip()


without = gunicorn('')
with_import = gunicorn('from .local import Local\n')
check("Couldn't find configuration 'Local'" in without
      and with_import.startswith('0'),
      f'gunicorn, config/settings/__init__.py empty: '
      f'{without.splitlines()[-1].split(":  ")[0]}; '
      f'with "from .local import Local": exit code {with_import[:1]}')
