# answered | env: base50
# "django-redis is needed for the redis tests on Django 5"
from importlib.metadata import version
from importlib.util import find_spec

import django
from _case import check, last_line, project_tests

r = project_tests('tests.test_values.ValueTests.test_cache_url_value')
installed = find_spec('django_redis') is not None
check(r.returncode == 0 and not installed,
      f'Django {django.__version__}, django-cache-url '
      f'{version("django-cache-url")}, django-redis '
      f'{"" if installed else "not "}installed: redis test '
      f'{"passes" if r.returncode == 0 else "fails"}')
