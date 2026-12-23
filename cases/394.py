# fixed by pull request 418 (30ec965) | env: base52
# "python setup.py sdist" is deprecated.
import re
from pathlib import Path

import configurations
from _case import check

root = Path(configurations.__file__).parent.parent
found = []
for path in [root / 'tox.ini', *root.glob('.github/workflows/*.yml')]:
    for command in re.findall(r'python (?:setup\.py|-m build).*',
                              path.read_text()):
        found.append(f'{path.name}: {command}')
check(bool(found) and not any('setup.py' in f for f in found),
      f'build commands: {found}')
