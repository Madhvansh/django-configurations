# happens | env: base52 | pull request: 330
# Every class gets a copy of all settings of its parents (base.py:29-33), so a
# setting is found on the first parent and not where Python would look for it.
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration

    class Base(Configuration):
        SECRET_KEY = 'x'
        DEBUG = False
        ANSWER = 'base'

    class Test(Base):
        DEBUG = True
        ANSWER = 'test'

    class Service(Base):
        pass

    class Dev(Service, Test):
        pass
    """,
    code="""
        from django.conf import settings
        print(settings.DEBUG, settings.ANSWER)
    """)
check(r.stdout == 'False base\n',
      f'DEBUG, ANSWER: {r.stdout.strip() or last_line(r)} '
      f'(plain Python classes: True test)')
