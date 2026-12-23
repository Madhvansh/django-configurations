# small change needed | env: base52 | pull request: 364
# DOTENV as a dict: "override" and "required" work. "reload" does nothing: after
# a change of the .env file the restarted runserver still has the old value.
import os
import signal
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from _case import MANAGE, check, last_line, run

SETTINGS = """
from configurations import Configuration, values

class Dev(Configuration):
    SECRET_KEY = 'x'
    DEBUG = True
    ROOT_URLCONF = 'mysite.urls'
    COLOR = values.Value('default')
    DOTENV = {}

    @classmethod
    def post_setup(cls):
        print('COLOR', cls.COLOR, flush=True)
"""


def required():
    r = run(SETTINGS.format("{'path': 'missing', 'required': False}"),
            code='from django.conf import settings; settings.COLOR')
    return r.stdout.strip() or last_line(r)


def runserver(dotenv):
    """The colors of the first, the second and the restarted process."""
    with tempfile.TemporaryDirectory(prefix='djb-') as folder:
        folder = Path(folder)
        (folder / 'mysite').mkdir()
        (folder / 'manage.py').write_text(MANAGE)
        (folder / 'mysite/__init__.py').write_text('')
        (folder / 'mysite/settings.py').write_text(SETTINGS.format(dotenv))
        (folder / 'mysite/urls.py').write_text('urlpatterns = []\n')
        (folder / '.env').write_text('DJANGO_COLOR=old\n')
        env = {'PATH': os.environ['PATH'], 'HOME': str(folder),
               'PYTHONPATH': os.environ.get('PYTHONPATH', ''),
               'PYTHONDONTWRITEBYTECODE': '1'}
        log = folder / 'log'

        def wait_for(count, seconds):
            end = time.time() + seconds
            while time.time() < end:
                if log.read_text().count('COLOR') >= count:
                    return
                time.sleep(.2)

        with log.open('w') as out:
            server = subprocess.Popen(
                [sys.executable, 'manage.py', 'runserver', '127.0.0.1:0'],
                cwd=folder, env=env, stdout=out, stderr=subprocess.STDOUT,
                start_new_session=True)
            try:
                wait_for(2, 15)
                time.sleep(2)  # until the server watches the files
                (folder / '.env').write_text('DJANGO_COLOR=new\n')
                (folder / 'mysite/urls.py').write_text('urlpatterns = []\n# 2\n')
                wait_for(3, 15)
            finally:
                os.killpg(server.pid, signal.SIGKILL)
                server.wait()
        return [line.split()[1] for line in log.read_text().splitlines()
                if line.startswith('COLOR')]


with ThreadPoolExecutor(2) as pool:
    reload, override = pool.map(runserver, [
        "{'path': '.env', 'reload': True}", "{'path': '.env', 'override': True}"])
optional = required()
check(optional == 'COLOR default' and reload == ['old'] * 3
      and override == ['old', 'old', 'new'],
      f'missing file with required=False: {optional}; .env changed under '
      f'runserver: "reload": {reload}, "override": {override}')
