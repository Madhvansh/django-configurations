# fixed by pull request 386 (b8f66f7) | env: base50 | old: rel50
# An import error in the settings was hidden behind AppRegistryNotReady. The
# template from the issue imported distutils, which Python 3.12 removed.
from _case import check, last_line, run

r = run(
    """
    from distutils.util import strtobool
    from configurations import Configuration

    class Dev(Configuration):
        SECRET_KEY = 'x'
    """,
    manage=['migrate'],
    # setuptools brings its own distutils, so make sure that it is missing
    env={'SETUPTOOLS_USE_DISTUTILS': 'stdlib'})
check(last_line(r) == "ModuleNotFoundError: No module named 'distutils'",
      f'migrate: {last_line(r)[:150]}')
