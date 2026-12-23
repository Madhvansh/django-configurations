# small change needed, do not merge as it is | env: base52 | pull request: 330
# It fixes 329 and 257, but every class gets Django's defaults again, so all
# Django settings of a parent class are lost. Its own tests pass.
from _case import check, last_line, run

SETTINGS = """
from configurations import Configuration, pristinemethod

class Base(Configuration):
    SECRET_KEY = 'x'
    INSTALLED_APPS = ['django.contrib.humanize']
    TIME_ZONE = 'Europe/Berlin'
    ANSWER = 'base'

    @pristinemethod
    def HOOK(x):
        return x

class A(Base):
    pass

class B(Base):
    ANSWER = 'b'

class Dev(A, B):
    pass
"""


def show(what):
    r = run(SETTINGS, code=f'from django.conf import settings; print({what})')
    return r.stdout.strip() or last_line(r)


fixed = show('settings.ANSWER, settings.HOOK(4)')
lost = show('settings.INSTALLED_APPS, settings.TIME_ZONE')
key = show('settings.SECRET_KEY')
check(fixed == 'b 4' and lost == '[] America/Chicago'
      and 'must not be empty' in key,
      f'329 and 257: {fixed}; INSTALLED_APPS and TIME_ZONE of the parent class '
      f'are lost: {lost}; SECRET_KEY as well: {key}')
