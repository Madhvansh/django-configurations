# fixed, needs the release of 2.6 | env: base52 | old: rel52
# A new release without the FORMS_URLFIELD_ASSUME_HTTPS warning and with
# Python 3.13 in the list of supported versions.
from importlib.metadata import metadata

from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration

    class Dev(Configuration):
        SECRET_KEY = 'x'
    """,
    manage=['check'], options=['-Werror'])
listed = 'Programming Language :: Python :: 3.13' in (
    metadata('django-configurations').get_all('Classifier'))
check(r.returncode == 0 and listed,
      f'python -Werror manage.py check: {last_line(r)[:150]}; '
      f'Python 3.13 listed: {listed}')
