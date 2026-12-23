# happens | env: base52
# A Value as the default of another Value: only the default is copied
# (values.py:63), not the value from the environment. The docs call it safe.
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration, values

    class Dev(Configuration):
        SECRET_KEY = 'x'
        CITY = values.Value('Chicago')
        CITY_SHORT = values.Value(CITY)
        DEBUG = values.BooleanValue(True)
        DEBUG_PROPAGATE_EXCEPTIONS = values.BooleanValue(DEBUG)
        NAME = values.Value()
        NAME_SHORT = values.Value(NAME)
    """,
    env={'DJANGO_CITY': 'Berlin', 'DJANGO_DEBUG': 'no', 'DJANGO_NAME': 'Ada'},
    code="""
        from django.conf import settings
        print(settings.CITY, settings.CITY_SHORT)
        print(settings.DEBUG, settings.DEBUG_PROPAGATE_EXCEPTIONS)
        print(settings.NAME, type(settings.NAME_SHORT).__name__)
    """)
lines = r.stdout.splitlines()
check(lines == ['Berlin Chicago', 'False True', 'Ada Value'],
      f'CITY=Berlin: {lines[0]}; the example from the docs with DEBUG=no: '
      f'{lines[1]}; without a default the setting is a Value object'
      if len(lines) == 3 else last_line(r))
