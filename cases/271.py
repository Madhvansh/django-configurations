# happens | env: base52
# An error in a value does not say which setting or variable it is about.
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration, values

    class Dev(Configuration):
        SECRET_KEY = 'x'
        BROKER_URL = values.URLValue()
        TIMEOUT = values.IntegerValue(5)
    """,
    manage=['check'], env={'DJANGO_BROKER_URL': ''})
check("Cannot interpret URL value ''" in last_line(r)
      and 'BROKER_URL' not in r.stderr, last_line(r))
