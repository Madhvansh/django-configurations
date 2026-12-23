# happens | env: tox4 | needs no network
# tox 4 does not install the project because of "skipsdist = true" in tox.ini,
# so django-cadmin is missing. The test workflow pins tox<4.
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from _case import check

ini = Path(os.environ['PYTHONPATH']) / 'tox.ini'
with tempfile.TemporaryDirectory(prefix='djb-') as folder:
    shutil.copy(ini, folder)
    r = subprocess.run(
        [sys.executable, '-m', 'tox', 'run', '-e', 'py313-dj52',
         '-x', 'testenv.deps=', '-x', 'testenv.commands=django-cadmin version'],
        cwd=folder, capture_output=True, text=True, timeout=50)
lines = [li for li in r.stdout.splitlines()
         if 'django-cadmin' in li or 'FAIL' in li]
check(r.returncode != 0 and 'skipsdist = true' in ini.read_text(),
      f'tox 4: {lines[-1].strip() if lines else r.stdout[-200:]}')
