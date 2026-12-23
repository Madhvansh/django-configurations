# fixed by pull request 392 (63cac8d) | env: base52
# Test failure with dj-database-url 2.2.0 and newer.
from importlib.metadata import version

from _case import check, project_tests

r = project_tests('tests.test_values.ValueTests.test_database_url_value')
check(r.returncode == 0,
      f'dj-database-url {version("dj-database-url")}: the test '
      f'{"passes" if r.returncode == 0 else "fails"}')
