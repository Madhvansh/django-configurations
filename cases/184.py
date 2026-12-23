# docs, same as 166 | env: base52 | needs the git clone, no network
# The project template that the docs offer is for Django 1.8. The branches
# templates/1.8.x and templates/1.11.x are the same commit.
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import django
from _case import check, last_line

TEMPLATE = '7005d5c13571aac0f6d83b86b41e9f7c5305a325'
clone = Path(os.environ['PYTHONPATH'])
with tempfile.TemporaryDirectory(prefix='djb-') as folder:
    archive = subprocess.run(['git', '-C', clone, 'archive', TEMPLATE],
                             capture_output=True, check=True).stdout
    template = Path(folder, 'template')
    template.mkdir()
    subprocess.run(['tar', 'x', '-C', template], input=archive, check=True)
    subprocess.run([sys.executable, '-m', 'django', 'startproject', 'mysite',
                    '--template', template], cwd=folder, check=True)
    r = subprocess.run([sys.executable, 'manage.py', 'check'],
                       cwd=f'{folder}/mysite', capture_output=True, text=True)
check("cannot import name 'url'" in last_line(r),
      f'template from the docs on Django {django.__version__}: manage.py '
      f'check: {last_line(r).split(" (")[0]}')
