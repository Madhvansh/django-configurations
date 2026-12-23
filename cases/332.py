# fixed by pull request 337 (794b858), released in 2.4 | env: base52
# Tests for the redis backend of Django 4 and for EMAIL_TIMEOUT.
from importlib.metadata import version

from _case import check, project_tests

r = project_tests('tests.test_values.ValueTests.test_cache_url_value',
                  'tests.test_values.ValueTests.test_email_url_value')
check(r.returncode == 0,
      f'django-cache-url {version("django-cache-url")}, dj-email-url '
      f'{version("dj-email-url")}: both tests '
      f'{"pass" if r.returncode == 0 else "do not pass"}')
