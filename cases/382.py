# answered | env: docs
# The documentation build failed with Django 5.0 on Python 3.9, a combination
# that Django does not support. The command is the one from the issue.
import subprocess
import sys
import tempfile
from pathlib import Path

import configurations
import django
from _case import check, last_line

docs = Path(configurations.__file__).parent.parent / 'docs'
with tempfile.TemporaryDirectory(prefix='djb-') as out:
    r = subprocess.run(
        [sys.executable, '-m', 'sphinx', '-n', '-T', '-b', 'man',
         str(docs), f'{out}/man', '-d', f'{out}/doctrees'],
        capture_output=True, text=True, timeout=50)
    pages = [p.name for p in Path(out, 'man').glob('*.1')]
check(r.returncode == 0 and bool(pages),
      f'Python 3.{sys.version_info[1]}, Django {django.__version__}: '
      f'sphinx-build writes {pages or last_line(r)}')
